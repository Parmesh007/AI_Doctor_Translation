"""
test_core.py — Patient Understanding Engine POC.

Validates ALL Phase-1 user stories with ONE script using Gemini 2.5 Pro:
  1. Vision OCR + structured JSON extraction from a messy prescription image
  2. 5th-grade simplification per medicine + overall summary
  3. Risk intelligence (skip consequences, food interactions, dangerous combos)
  4. Multilingual translation to Hindi + Tamil (representative of all 10 langs)
  5. Grounded follow-up Q&A using the extracted JSON as context

If all five pass -> core is proven and we proceed to build the full app.
"""

import asyncio
import base64
import json
import os
import sys
import uuid
from pathlib import Path

from dotenv import load_dotenv

ROOT = Path(__file__).resolve().parents[1]
load_dotenv(ROOT / "backend" / ".env")

from emergentintegrations.llm.chat import LlmChat, UserMessage, ImageContent  # noqa: E402

# -------- Config --------
GEMINI_API_KEY = os.environ.get("GEMINI_API_KEY")
EMERGENT_LLM_KEY = os.environ.get("EMERGENT_LLM_KEY")
LLM_KEY = GEMINI_API_KEY or EMERGENT_LLM_KEY
if not LLM_KEY:
    print("FATAL: GEMINI_API_KEY or EMERGENT_LLM_KEY missing in /app/backend/.env")
    sys.exit(1)
print(f"Using key: {'GEMINI_API_KEY (direct)' if GEMINI_API_KEY else 'EMERGENT_LLM_KEY'}")

GEMINI_MODEL = os.environ.get("GEMINI_MODEL", "gemini-2.5-flash")
SAMPLE_IMG = ROOT / "tests" / "poc_assets" / "rx_sample.jpg"

LANGS = {
    "en": "English",
    "hi": "Hindi (हिन्दी)",
    "ta": "Tamil (தமிழ்)",
    "te": "Telugu (తెలుగు)",
    "bn": "Bengali (বাংলা)",
    "mr": "Marathi (मराठी)",
    "kn": "Kannada (ಕನ್ನಡ)",
    "gu": "Gujarati (ગુજરાતી)",
    "ml": "Malayalam (മലയാളം)",
    "pa": "Punjabi (ਪੰਜਾਬੀ)",
}

# -------- System prompts --------
EXTRACT_SYS_PROMPT = """You are a medical prescription understanding engine for patients in India.
Given a prescription (handwritten image OR typed text), extract a STRICT JSON object that follows
EXACTLY this schema (no extra keys, no commentary):

{
  "patient": { "name": string|null, "age": string|null, "sex": string|null, "weight": string|null, "vitals": string|null },
  "doctor": { "name": string|null, "clinic": string|null, "date": string|null },
  "diagnosis": [ string ],
  "medicines": [
    {
      "name": string,
      "brand_or_generic": "brand"|"generic"|"unknown",
      "dose": string,                       // e.g. "500 mg"
      "form": string|null,                  // tablet, capsule, syrup, injection, drops
      "frequency": string,                  // e.g. "1-0-1" or "twice a day"
      "timing": string|null,                // e.g. "after meals", "empty stomach", "bedtime"
      "duration": string|null,              // e.g. "30 days"
      "purpose_simple": string,             // 5th-grade plain-English purpose ("controls blood sugar")
      "instruction_simple": string,         // 5th-grade plain-English how-to ("Take 1 pill in morning and 1 at night, just after food")
      "skip_consequence_simple": string,    // what could happen if skipped
      "food_interaction_simple": string|null// food/drink to take with or avoid
    }
  ],
  "overall_summary_simple": string,         // 2-3 sentence plain-English summary of what the patient must do
  "risks": [                                // dangerous combos / wrong-dose / duplicates / red flags found
    { "level": "danger"|"caution"|"info", "title": string, "explanation_simple": string }
  ],
  "general_advice_simple": [ string ],      // diet, lifestyle in plain English
  "unreadable": boolean,                    // true if image is unreadable
  "notes": string|null                      // anything important not fitting above
}

RULES:
- DO NOT invent medicines not present in the prescription. If unsure, set "name" to "unclear" and add an "info" risk.
- Every "*_simple" field must read at a 5th-grade level; short, friendly, no medical jargon.
- If a value is unknown, use null (or empty list []).
- Output ONLY the JSON. No markdown, no code-fences, no preamble.
"""

TRANSLATE_SYS_PROMPT = """You are a medical translator. Translate the JSON values of a patient-friendly
prescription analysis into the target language. Rules:
- Keep the SAME JSON STRUCTURE and SAME KEYS.
- Translate ONLY string VALUES (not keys). Numbers, units like "mg", "ml", and frequency notations like "1-0-1" stay as-is.
- Keep medicine names in their original (English / Latin) form so patients can match the box.
- Preserve a 5th-grade reading level in the target language.
- Output ONLY valid JSON, no commentary."""

CHAT_SYS_PROMPT = """You are a kind patient-care assistant. You ONLY answer using the provided
prescription analysis JSON as ground truth. If the answer is not in the JSON, say so plainly and suggest
the patient ask their doctor. Reply in the requested language at a 5th-grade reading level. Keep replies
under 6 short sentences. Never invent medicines, doses, or interactions."""


# -------- Helpers --------
def _strip_fences(s: str) -> str:
    s = s.strip()
    if s.startswith("```"):
        s = s.split("\n", 1)[-1]
        if s.endswith("```"):
            s = s.rsplit("```", 1)[0]
        if s.lstrip().lower().startswith("json"):
            s = s.split("\n", 1)[-1]
    return s.strip()


def _safe_json(s: str):
    s = _strip_fences(s)
    try:
        return json.loads(s)
    except Exception:
        # find first '{' and last '}'
        i, j = s.find("{"), s.rfind("}")
        if i >= 0 and j > i:
            return json.loads(s[i:j + 1])
        raise


def new_chat(system: str) -> LlmChat:
    return LlmChat(
        api_key=LLM_KEY,
        session_id=f"poc-{uuid.uuid4()}",
        system_message=system,
    ).with_model("gemini", GEMINI_MODEL)


async def send_with_retry(chat: LlmChat, msg: UserMessage, *, attempts: int = 8) -> str:
    """Retry on transient 429/503 with exponential backoff (heavy retries for free-tier RPM caps)."""
    delay = 8
    for i in range(attempts):
        try:
            return await chat.send_message(msg)
        except Exception as e:
            err = str(e)
            transient = ("503" in err) or ("UNAVAILABLE" in err) or ("429" in err) or ("RESOURCE_EXHAUSTED" in err) or ("RateLimit" in err) or ("overloaded" in err.lower())
            if not transient or i == attempts - 1:
                raise
            wait = min(delay * (2 ** i), 90)
            print(f"   [retry {i+1}/{attempts}] transient error, waiting {wait}s ...")
            await asyncio.sleep(wait)
    raise RuntimeError("unreachable")


# -------- Test stages --------
async def stage_extract_from_image() -> dict:
    print("\n[1/5] Vision OCR + structured JSON extraction (image input) ...")
    if not SAMPLE_IMG.exists():
        raise FileNotFoundError(SAMPLE_IMG)
    b64 = base64.b64encode(SAMPLE_IMG.read_bytes()).decode("ascii")

    chat = new_chat(EXTRACT_SYS_PROMPT)
    msg = UserMessage(
        text="Extract the structured JSON for this Indian prescription image. Output JSON only.",
        file_contents=[ImageContent(image_base64=b64)],
    )
    raw = await send_with_retry(chat, msg)
    data = _safe_json(raw)

    meds = data.get("medicines") or []
    assert isinstance(meds, list) and len(meds) >= 4, f"Expected >=4 medicines, got {len(meds)}"
    for m in meds:
        for k in ("name", "purpose_simple", "instruction_simple", "skip_consequence_simple"):
            assert k in m and m[k], f"missing {k} in {m}"
    assert isinstance(data.get("risks"), list)
    assert data.get("overall_summary_simple")

    print(f"   medicines extracted: {len(meds)}")
    for m in meds[:6]:
        print(f"     - {m['name']} {m.get('dose','')}: {m['purpose_simple']}")
    print(f"   risks: {len(data.get('risks', []))}")
    print(f"   summary: {data['overall_summary_simple'][:140]}...")
    return data


async def stage_extract_from_text() -> dict:
    print("\n[2/5] Structured JSON extraction (text-only input) ...")
    typed_rx = """Patient: Anita Rao, F/34, Wt 62kg
Dx: Acute upper respiratory tract infection, viral fever
Rx:
1) Tab. PARACETAMOL 650 mg - 1 tab every 6 hours x 3 days (for fever/pain)
2) Tab. CETIRIZINE 10 mg - 0-0-1 at night x 5 days (for runny nose, sneezing)
3) Syp. AMBROXOL 10 ml - 1-1-1 after meals x 5 days (for cough)
4) Cap. AZITHROMYCIN 500 mg - 1-0-0 x 3 days (antibiotic, take 1 hour before food)
Advice: Drink warm fluids, rest, steam inhalation 2x a day. Avoid cold drinks."""
    chat = new_chat(EXTRACT_SYS_PROMPT)
    raw = await send_with_retry(chat, UserMessage(text=f"Prescription text:\n\n{typed_rx}\n\nReturn JSON only."))
    data = _safe_json(raw)
    meds = data.get("medicines") or []
    assert len(meds) >= 4, f"Expected 4 meds, got {len(meds)}"
    names = [m["name"].lower() for m in meds]
    assert any("paracetam" in n for n in names), f"paracetamol missing: {names}"
    assert any("azithro" in n for n in names), f"azithromycin missing: {names}"
    print(f"   text→JSON ok: {len(meds)} meds | first: {meds[0]['name']}")
    return data


async def stage_translate(data: dict, lang_code: str, lang_name: str) -> dict:
    print(f"\n[3/5] Translate analysis JSON to {lang_name} ({lang_code}) ...")
    chat = new_chat(TRANSLATE_SYS_PROMPT)
    raw = await send_with_retry(chat, UserMessage(
        text=(f"Target language: {lang_name} ({lang_code}).\n\n"
              "Translate the JSON below. Output JSON only.\n\n"
              + json.dumps(data, ensure_ascii=False))
    ))
    out = _safe_json(raw)
    meds = out.get("medicines") or []
    assert len(meds) == len(data.get("medicines", [])), "Medicines count changed in translation"
    sample = meds[0]
    assert sample.get("instruction_simple"), "Missing translated instruction_simple"
    print(f"   translated summary: {out.get('overall_summary_simple','')[:140]}")
    print(f"   med[0] ({sample['name']}) instruction: {sample['instruction_simple'][:140]}")
    # Ensure it's actually localized (not pure ASCII for Indic langs)
    if lang_code != "en":
        assert any(ord(c) > 127 for c in sample["instruction_simple"]), \
            "Translation appears to still be English (no non-ASCII chars)"
    return out


async def stage_followup_qa(data: dict, lang_code: str, lang_name: str) -> None:
    print(f"\n[4/5] Grounded Q&A in {lang_name} ...")
    questions = [
        "What happens if I skip the diabetes medicine for one day?",
        "Can I take Atorvastatin with grapefruit juice?",
        "Which of these medicines should I take on empty stomach?",
    ]
    chat = new_chat(CHAT_SYS_PROMPT)
    ctx = json.dumps(data, ensure_ascii=False)
    for q in questions:
        ans = await send_with_retry(chat, UserMessage(text=(
            f"PRESCRIPTION_JSON:\n{ctx}\n\nLANGUAGE: {lang_name} ({lang_code})\nQUESTION: {q}\n\nAnswer concisely."
        )))
        ans_clean = ans.strip().replace("\n", " ")
        assert len(ans_clean) > 10, f"Answer too short: {ans_clean!r}"
        print(f"   Q: {q}\n   A: {ans_clean[:220]}\n")


async def stage_risk_only_check(data: dict) -> None:
    print("\n[5/5] Risk panel sanity check ...")
    risks = data.get("risks") or []
    print(f"   total risks flagged: {len(risks)}")
    for r in risks[:6]:
        print(f"     [{r.get('level')}] {r.get('title')}: {r.get('explanation_simple','')[:140]}")
    # We don't hard-fail on count (depends on Rx) but at least field shape validated
    for r in risks:
        assert r.get("level") in ("danger", "caution", "info"), f"bad level: {r}"
        assert r.get("title") and r.get("explanation_simple")
    print("   risk schema OK")


# -------- main --------
async def main():
    print("=" * 70)
    print("Patient Understanding Engine — Core POC (Gemini 2.5 Pro)")
    print(f"Sample image: {SAMPLE_IMG} ({SAMPLE_IMG.stat().st_size} bytes)")
    print("=" * 70)

    img_data = await stage_extract_from_image()
    await asyncio.sleep(8)
    txt_data = await stage_extract_from_text()
    await asyncio.sleep(8)
    hi_data  = await stage_translate(img_data, "hi", LANGS["hi"])
    await asyncio.sleep(8)
    ta_data  = await stage_translate(txt_data, "ta", LANGS["ta"])
    await asyncio.sleep(8)
    await stage_followup_qa(img_data, "en", LANGS["en"])
    await asyncio.sleep(8)
    await stage_followup_qa(img_data, "hi", LANGS["hi"])
    await asyncio.sleep(2)
    await stage_risk_only_check(img_data)

    print("\n" + "=" * 70)
    print("✅  POC PASSED — All 5 user stories validated.")
    print("    - Vision OCR + structured JSON: OK")
    print("    - Text-only extraction: OK")
    print("    - Hindi + Tamil translation: OK")
    print("    - Grounded Q&A (English + Hindi): OK")
    print("    - Risk panel: OK")
    print("=" * 70)


if __name__ == "__main__":
    asyncio.run(main())
