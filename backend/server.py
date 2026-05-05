"""FastAPI server for Patient Understanding Engine."""
from __future__ import annotations

import asyncio
import base64
import io
import logging
import os
import uuid
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional

from dotenv import load_dotenv
from fastapi import APIRouter, FastAPI, HTTPException, Query
from motor.motor_asyncio import AsyncIOMotorClient
from pydantic import BaseModel
from starlette.middleware.cors import CORSMiddleware

ROOT_DIR = Path(__file__).parent
load_dotenv(ROOT_DIR / ".env")

from db_utils import deserialize_from_mongo, serialize_for_mongo  # noqa: E402
from languages import LANGUAGES, VALID_CODES, get_lang  # noqa: E402
from llm_service import (  # noqa: E402
    LLMQuotaError,
    LLMUnreadableError,
    answer_question,
    extract_from_image,
    extract_from_text,
    translate_analysis,
)
from models import AnalyzeRequest, ChatRequest, TranslateRequest  # noqa: E402
from sample_data import SAMPLE_PRESCRIPTIONS  # noqa: E402
from sample_translations import PRECACHED_TRANSLATIONS  # noqa: E402

logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(name)s - %(levelname)s - %(message)s")
logger = logging.getLogger("pue.server")

# --- DB ---
mongo_url = os.environ["MONGO_URL"]
client = AsyncIOMotorClient(mongo_url)
db = client[os.environ["DB_NAME"]]
rx_collection = db["prescriptions"]

# --- App ---
app = FastAPI(title="Patient Understanding Engine")
api = APIRouter(prefix="/api")


def _now() -> datetime:
    return datetime.now(timezone.utc)


def _summary(rx: Dict[str, Any]) -> Dict[str, Any]:
    a = rx.get("analysis", {}) or {}
    return {
        "id": rx["id"],
        "title": rx.get("title"),
        "base_language": rx.get("base_language", "en"),
        "raw_input_type": rx.get("raw_input_type", "text"),
        "medicine_count": len(a.get("medicines") or []),
        "risk_count": len(a.get("risks") or []),
        "is_sample": bool(rx.get("is_sample")),
        "created_at": rx.get("created_at"),
    }


def _strip_id(doc: Dict[str, Any]) -> Dict[str, Any]:
    if not doc:
        return doc
    doc = {k: v for k, v in doc.items() if k != "_id"}
    return deserialize_from_mongo(doc)


async def _seed_samples():
    for s in SAMPLE_PRESCRIPTIONS:
        existing = await rx_collection.find_one({"id": s["id"]})
        precached = PRECACHED_TRANSLATIONS.get(s["id"], {})
        translations = {"en": s["analysis"], **precached}
        if existing:
            # Make sure pre-cached translations are present (helps after pulling new code)
            existing_clean = _strip_id(existing)
            existing_translations = existing_clean.get("translations") or {}
            missing = {k: v for k, v in translations.items() if k not in existing_translations}
            if missing:
                merged = {**existing_translations, **missing}
                await rx_collection.update_one(
                    {"id": s["id"]},
                    {"$set": {"translations": serialize_for_mongo(merged), "updated_at": _now().isoformat()}},
                )
                logger.info("Patched sample %s with %d new pre-cached translations", s["id"], len(missing))
            continue
        doc = {
            "id": s["id"],
            "title": s["title"],
            "user_id": None,
            "is_sample": True,
            "raw_input_type": s.get("raw_input_type", "text"),
            "original_text": s.get("original_text"),
            "image_b64_thumb": None,
            "base_language": s.get("base_language", "en"),
            "analysis": s["analysis"],
            "translations": translations,
            "chat_history": [],
            "created_at": _now(),
            "updated_at": _now(),
        }
        await rx_collection.insert_one(serialize_for_mongo(doc))
        logger.info("Seeded sample %s with %d translations", s["id"], len(translations))


@app.on_event("startup")
async def on_startup():
    try:
        await rx_collection.create_index("id", unique=True)
        await rx_collection.create_index("created_at")
        await rx_collection.create_index("is_sample")
        await _seed_samples()
        logger.info("DB ready, %s samples", len(SAMPLE_PRESCRIPTIONS))
    except Exception as e:
        logger.error("startup error: %s", e)


@app.on_event("shutdown")
async def on_shutdown():
    client.close()


# ---------------- Endpoints ----------------

@api.get("/")
async def root():
    return {"app": "Patient Understanding Engine", "status": "ok"}


@api.get("/health")
async def health():
    try:
        await db.command("ping")
    except Exception as e:
        raise HTTPException(503, f"db unreachable: {e}")
    return {"status": "ok", "time": _now().isoformat()}


@api.get("/languages")
async def list_languages():
    return {"languages": LANGUAGES}


@api.get("/samples")
async def list_samples():
    docs = await rx_collection.find({"is_sample": True}).sort("id", 1).to_list(100)
    return {"items": [_summary(_strip_id(d)) for d in docs]}


@api.post("/prescriptions/analyze")
async def analyze(req: AnalyzeRequest):
    if (not req.image_base64) and (not (req.text or "").strip()):
        raise HTTPException(400, "Provide either image_base64 or text.")
    if req.language not in VALID_CODES:
        raise HTTPException(400, f"Unsupported language: {req.language}")

    raw_type = "image" if req.image_base64 else "text"
    try:
        if req.image_base64:
            # Strip data URL prefix if present
            b64 = req.image_base64.split(",", 1)[-1] if "," in req.image_base64[:64] else req.image_base64
            analysis = await extract_from_image(b64)
            thumb = b64[:200000] if len(b64) <= 400000 else b64[:200000]  # store small thumb
        else:
            analysis = await extract_from_text(req.text or "")
            thumb = None
    except LLMUnreadableError as e:
        raise HTTPException(422, f"Could not read prescription: {e}")
    except LLMQuotaError:
        raise HTTPException(429, "AI service is rate-limited right now. Please try a sample prescription, or try again later.")
    except Exception as e:
        logger.exception("analyze failed")
        raise HTTPException(500, f"Analysis failed: {e}")

    rx_id = str(uuid.uuid4())
    title = req.title or _auto_title(analysis)
    translations = {"en": analysis} if req.language == "en" else {"en": analysis}
    if req.language != "en":
        try:
            lang = get_lang(req.language)
            translated = await translate_analysis(analysis, req.language, lang["name"])
            translations[req.language] = translated
        except LLMQuotaError:
            pass  # fallback to English; user can re-translate later
        except Exception as e:
            logger.warning("initial translate failed: %s", e)

    doc = {
        "id": rx_id,
        "title": title,
        "user_id": None,
        "is_sample": False,
        "raw_input_type": raw_type,
        "original_text": req.text,
        "image_b64_thumb": thumb,
        "base_language": "en",
        "analysis": analysis,
        "translations": translations,
        "chat_history": [],
        "created_at": _now(),
        "updated_at": _now(),
    }
    await rx_collection.insert_one(serialize_for_mongo(doc))
    return _strip_id(doc)


@api.post("/prescriptions/{rx_id}/translate")
async def translate(rx_id: str, req: TranslateRequest):
    if req.language not in VALID_CODES:
        raise HTTPException(400, f"Unsupported language: {req.language}")
    doc = await rx_collection.find_one({"id": rx_id})
    if not doc:
        raise HTTPException(404, "Prescription not found")
    doc = _strip_id(doc)
    cached = (doc.get("translations") or {}).get(req.language)
    if cached:
        return {"language": req.language, "analysis": cached, "cached": True}
    base = doc.get("analysis") or {}
    try:
        lang = get_lang(req.language)
        translated = await translate_analysis(base, req.language, lang["name"])
    except LLMQuotaError:
        raise HTTPException(429, "Translation rate-limited. Sample prescriptions support all languages — try those, or wait and retry.")
    except Exception as e:
        logger.exception("translate failed")
        raise HTTPException(500, f"Translation failed: {e}")
    await rx_collection.update_one(
        {"id": rx_id},
        {
            "$set": {
                f"translations.{req.language}": serialize_for_mongo(translated),
                "updated_at": _now().isoformat(),
            }
        },
    )
    return {"language": req.language, "analysis": translated, "cached": False}


@api.post("/prescriptions/{rx_id}/chat")
async def chat(rx_id: str, req: ChatRequest):
    if not req.question.strip():
        raise HTTPException(400, "Empty question")
    if req.language not in VALID_CODES:
        raise HTTPException(400, f"Unsupported language: {req.language}")
    doc = await rx_collection.find_one({"id": rx_id})
    if not doc:
        raise HTTPException(404, "Prescription not found")
    doc = _strip_id(doc)
    base = (doc.get("translations") or {}).get("en") or doc.get("analysis") or {}
    history = doc.get("chat_history") or []
    try:
        lang = get_lang(req.language)
        answer = await answer_question(base, req.question, req.language, lang["name"], history=history)
    except LLMQuotaError:
        raise HTTPException(429, "AI is busy. Please wait a moment and try again.")
    except Exception as e:
        logger.exception("chat failed")
        raise HTTPException(500, f"Chat failed: {e}")
    now_iso = _now().isoformat()
    new_turns = [
        {"role": "user", "content": req.question, "language": req.language, "ts": now_iso},
        {"role": "assistant", "content": answer, "language": req.language, "ts": now_iso},
    ]
    await rx_collection.update_one(
        {"id": rx_id},
        {"$push": {"chat_history": {"$each": new_turns}}, "$set": {"updated_at": now_iso}},
    )
    return {"answer": answer, "history": history + new_turns}


@api.get("/prescriptions")
async def list_prescriptions(limit: int = Query(20, ge=1, le=100), include_samples: bool = True):
    q: Dict[str, Any] = {}
    if not include_samples:
        q["is_sample"] = False
    docs = await rx_collection.find(q).sort("created_at", -1).limit(limit).to_list(limit)
    return {"items": [_summary(_strip_id(d)) for d in docs]}


@api.get("/prescriptions/{rx_id}")
async def get_prescription(rx_id: str):
    doc = await rx_collection.find_one({"id": rx_id})
    if not doc:
        raise HTTPException(404, "Prescription not found")
    return _strip_id(doc)


@api.delete("/prescriptions/{rx_id}")
async def delete_prescription(rx_id: str):
    doc = await rx_collection.find_one({"id": rx_id})
    if not doc:
        raise HTTPException(404, "Prescription not found")
    if doc.get("is_sample"):
        raise HTTPException(400, "Cannot delete sample prescriptions")
    await rx_collection.delete_one({"id": rx_id})
    return {"deleted": True}


def _auto_title(analysis: Dict[str, Any]) -> str:
    name = (analysis.get("patient") or {}).get("name")
    dx = analysis.get("diagnosis") or []
    bits: List[str] = []
    if name:
        bits.append(name)
    if dx:
        bits.append(" / ".join(dx[:2]))
    if not bits:
        meds = analysis.get("medicines") or []
        if meds:
            bits.append("Rx: " + ", ".join(m.get("name", "") for m in meds[:3]))
    return (" — ".join(bits))[:120] or "Prescription"


# Wire up
app.include_router(api)
app.add_middleware(
    CORSMiddleware,
    allow_credentials=True,
    allow_origins=os.environ.get("CORS_ORIGINS", "*").split(","),
    allow_methods=["*"],
    allow_headers=["*"],
)
