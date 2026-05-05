"""LLM service for Patient Understanding Engine.

Uses the official Gemini SDK to:
  - Extract structured prescription JSON from image OR text
  - Translate analysis JSON to any of 10 Indian languages
  - Answer follow-up questions grounded in extracted JSON

Quota-aware: retries on 429/503-like failures, prefers gemini-2.5-flash by default.
"""
from __future__ import annotations

import asyncio
import base64
import json
import os
import logging
from typing import Any, Dict, Optional

import google.generativeai as genai

from prompts import EXTRACT_SYS_PROMPT, TRANSLATE_SYS_PROMPT, CHAT_SYS_PROMPT

logger = logging.getLogger(__name__)

GEMINI_API_KEY = os.environ.get("GEMINI_API_KEY")
EMERGENT_LLM_KEY = os.environ.get("EMERGENT_LLM_KEY")
LLM_KEY = GEMINI_API_KEY or EMERGENT_LLM_KEY
GEMINI_MODEL = os.environ.get("GEMINI_MODEL", "gemini-2.5-flash")

class LLMQuotaError(Exception):
    pass

class LLMUnreadableError(Exception):
    pass


def _strip_fences(s: str) -> str:
    s = (s or "").strip()
    if s.startswith("```"):
        s = s.split("\n", 1)[-1]
        if s.endswith("```"):
            s = s.rsplit("```", 1)[0]
        if s.lstrip().lower().startswith("json"):
            s = s.split("\n", 1)[-1]
    return s.strip()


def _safe_json(s: str) -> Dict[str, Any]:
    s = _strip_fences(s)
    try:
        return json.loads(s)
    except Exception:
        i, j = s.find("{"), s.rfind("}")
        if i >= 0 and j > i:
            try:
                return json.loads(s[i : j + 1])
            except Exception:
                pass
        raise


def _configure_client() -> None:
    if not LLM_KEY:
        raise RuntimeError("LLM key missing (GEMINI_API_KEY or EMERGENT_LLM_KEY)")
    genai.configure(api_key=LLM_KEY)


def _extract_response_text(resp: Any) -> str:
    text = (getattr(resp, "text", None) or "").strip()
    if text:
        return text
    candidates = getattr(resp, "candidates", None) or []
    chunks: list[str] = []
    for cand in candidates:
        content = getattr(cand, "content", None)
        parts = getattr(content, "parts", None) or []
        for part in parts:
            part_text = getattr(part, "text", None)
            if part_text:
                chunks.append(part_text)
    return "\n".join(chunks).strip()


def _generate_once(system: str, prompt: str, image_base64: Optional[str] = None) -> str:
    _configure_client()
    model = genai.GenerativeModel(model_name=GEMINI_MODEL, system_instruction=system)
    if image_base64:
        b64 = image_base64.split(",", 1)[-1] if "," in image_base64[:64] else image_base64
        image_bytes = base64.b64decode(b64)
        content = [
            {"text": prompt},
            {"mime_type": "image/jpeg", "data": image_bytes},
        ]
    else:
        content = prompt
    resp = model.generate_content(content)
    text = _extract_response_text(resp)
    if not text:
        raise RuntimeError("Gemini returned an empty response.")
    return text


async def _send_with_retry(
    system: str, prompt: str, *, image_base64: Optional[str] = None, attempts: int = 3, base: int = 3
) -> str:
    for i in range(attempts):
        try:
            return await asyncio.to_thread(_generate_once, system, prompt, image_base64)
        except Exception as e:
            err = str(e)
            transient = any(t in err for t in ("503", "UNAVAILABLE", "overloaded", "RateLimit", "timeout"))
            quota = any(t in err for t in ("429", "RESOURCE_EXHAUSTED", "exceeded your current quota", "Budget has been exceeded"))
            if i == attempts - 1:
                if quota:
                    raise LLMQuotaError(err) from e
                raise
            if not (transient or quota):
                raise
            wait = min(base * (2 ** i), 12)
            logger.warning("LLM transient/quota error, retry %s/%s after %ss: %s", i + 1, attempts, wait, err[:200])
            await asyncio.sleep(wait)
    raise RuntimeError("unreachable")


async def extract_from_image(image_base64: str) -> Dict[str, Any]:
    raw = await _send_with_retry(
        EXTRACT_SYS_PROMPT,
        "Extract the structured patient-friendly JSON for this Indian prescription image. JSON only, no commentary.",
        image_base64=image_base64,
    )
    data = _safe_json(raw)
    if data.get("unreadable") and not (data.get("medicines") or []):
        raise LLMUnreadableError("Prescription image is unreadable or empty.")
    return data


async def extract_from_text(text: str) -> Dict[str, Any]:
    raw = await _send_with_retry(EXTRACT_SYS_PROMPT, f"Prescription text:\n\n{text.strip()}\n\nReturn the JSON only.")
    data = _safe_json(raw)
    if not (data.get("medicines") or []):
        raise LLMUnreadableError("Could not extract any medicine from the text.")
    return data


async def translate_analysis(analysis: Dict[str, Any], lang_code: str, lang_name: str) -> Dict[str, Any]:
    raw = await _send_with_retry(
        TRANSLATE_SYS_PROMPT,
        (
            f"Target language: {lang_name} (code: {lang_code}).\n\n"
            "Translate the JSON below. Return JSON only, same schema, same keys.\n\n"
            + json.dumps(analysis, ensure_ascii=False)
        ),
    )
    return _safe_json(raw)


async def answer_question(
    analysis: Dict[str, Any],
    question: str,
    lang_code: str,
    lang_name: str,
    history: Optional[list] = None,
) -> str:
    history_text = ""
    if history:
        for turn in history[-6:]:
            role = turn.get("role", "user")
            content = turn.get("content", "")
            history_text += f"\n{role.upper()}: {content}"
    prompt = (
        f"PRESCRIPTION_JSON:\n{json.dumps(analysis, ensure_ascii=False)}\n\n"
        f"LANGUAGE: {lang_name} (code: {lang_code})\n"
        f"PRIOR_TURNS:{history_text or ' (none)'}\n\n"
        f"QUESTION: {question.strip()}\n\n"
        "Answer concisely (max 5 short sentences) in the requested language. "
        "Only use facts from PRESCRIPTION_JSON. If unknown, say so and suggest asking the doctor."
    )
    return (await _send_with_retry(CHAT_SYS_PROMPT, prompt)).strip()
