# AI Doctor Translator – Patient Understanding Engine (plan.md)

## 1) Objectives
- Convert prescription **image or text** into **structured JSON** + **5th-grade** patient instructions.
- Provide **multilingual output (10 Indian languages)** and **voice narration** via **Web Speech API**.
- Add **patient risk intelligence**: skip consequences, food timing, duplicate meds, dangerous combos, obvious dose anomalies.
- Enable **context-aware chat** grounded in the extracted prescription.
- Deliver a **publicly deployable** web app (FastAPI + Mongo + React) with a judge-friendly **before/after demo flow**.

---

## 2) Implementation Steps

### Phase 1 — Core Workflow POC (Isolation) (must pass before app)
**Goal:** Prove Gemini 2.5 Pro can do vision OCR → structured extraction → simplification → risk intelligence → translation → grounded Q&A.

1. **Web research (short)**
   - Check Gemini 2.5 Pro vision JSON-mode best practices + emergentintegrations examples (strict JSON, schema prompting, image size limits).
2. **Create `test_core.py`** (single script, no web app)
   - Input options:
     - Download 1–2 **real** messy Rx images (public web source) OR include a local sample image.
     - Also include one **typed Rx** text sample.
   - Call Gemini 2.5 Pro (emergentintegrations):
     - **Vision extract → JSON** with schema: medicines[{name,dose,frequency,duration,purpose,simple_instruction}], summary, risks[], food_interactions[], skip_consequences[].
     - Validate JSON parse + required keys.
     - **Translate** JSON content to **Hindi + Tamil** (sample).
     - **Follow-up Q&A**: ask “What if I skip?” and “Can I take with food?” grounded to the JSON.
   - Print: extracted JSON, translations, and Q&A answers.
3. **Iterate until stable**
   - Tighten prompts for: legibility handling, unknown fields as `null`, dosage unit normalization, “don’t hallucinate” rules.
   - Add retry/repair: if JSON parse fails → ask model to self-repair JSON.

**Phase 1 user stories**
1. As a patient, I can upload a messy prescription image and receive a structured breakdown.
2. As a patient, I get simple 5th-grade instructions per medicine.
3. As a patient, I can view key risks (food timing, skip consequences, interactions).
4. As a patient, I can translate results to Hindi and Tamil reliably.
5. As a patient, I can ask a follow-up question and get an answer grounded in my prescription.

---

### Phase 2 — V1 App Development (no auth yet; build around proven core)
**Goal:** Working MVP with wow-factor page (before/after), multilingual, voice, chat. Persist prescriptions anonymously (temporary) in Mongo.

1. **Backend (FastAPI + Motor)**
   - Endpoints:
     - `POST /api/prescriptions/analyze` (image_base64? | text?, language) → analysis JSON (+ store).
     - `POST /api/prescriptions/translate` (prescription_id, language) → translated analysis.
     - `POST /api/prescriptions/chat` (prescription_id, question, language) → grounded answer.
     - `GET /api/prescriptions/{id}` and `GET /api/prescriptions` (recent list).
   - Data model: Prescription {raw_input_type, original_text?, image_thumb?, analysis, translations, chat_history, created_at}.
   - Gemini prompts:
     - Prompt A: extract+simplify+risk → strict JSON.
     - Prompt B: translate structured output (keep structure, translate values only).
     - Prompt C: chat grounded to stored JSON (cite medicine names; refuse if not in Rx).
2. **Frontend (React + shadcn/ui + Tailwind)**
   - Pages:
     - Landing (demo CTA + language picker).
     - Analyze (main): upload image OR paste text, select language, run, show before/after.
     - Detail: revisit, re-translate, replay voice, continue chat.
   - UI components:
     - Split pane: BEFORE (image/text) vs AFTER (cards).
     - Medicine cards: purpose, timing, duration, simple instruction.
     - Risk panel: red/yellow chips + short explanations.
     - Chat panel: preset chips + freeform.
3. **Voice (Web Speech API)**
   - Map langs: en-IN, hi-IN, ta-IN, te-IN, bn-IN, mr-IN, kn-IN, gu-IN, ml-IN, pa-IN.
   - Controls: play/pause/resume/restart, speed slider (0.75–1.25).
   - Narration text: summary + each medicine instruction + key risks.
4. **End-to-end testing (agent)**
   - Run one full flow: text Rx analyze → translate → chat.
   - Run image flow if feasible (base64 upload) and validate output rendering.

**Phase 2 user stories**
1. As a user, I can choose image upload or text paste to start.
2. As a user, I can select any of the 10 languages (native script labels).
3. As a user, I see a clear before/after transformation with readable medicine cards.
4. As a user, I can play voice narration and control speed.
5. As a user, I can ask questions and get answers that reference my extracted medicines.

---

### Phase 3 — Add Google OAuth + user data isolation (Emergent Managed Google Auth)
**Goal:** Sign-in, save/revisit across devices, secure per-user access.

1. **Auth backend**
   - `POST /api/auth/*` (session exchange) → set HttpOnly cookie.
   - `GET /api/auth/me`, `POST /api/auth/logout`.
   - Update Prescription model: add `user_id`, enforce access checks.
2. **Frontend auth**
   - Google sign-in button; route guards for dashboard.
   - Dashboard: list saved prescriptions, delete.
3. **Migration behavior**
   - Anonymous prescriptions remain local-only (or prompt user to re-run after login).
4. **Testing (agent)**
   - Validate auth endpoints + protected access control logic; manual verify actual Google login in browser if needed.

**Phase 3 user stories**
1. As a user, I can sign in with Google in one click.
2. As a user, my prescriptions are private and only visible to me.
3. As a user, I can revisit old prescriptions and replay voice.
4. As a user, I can delete a saved prescription.
5. As a user, I stay signed in across refreshes via secure session cookie.

---

### Phase 4 — Stabilization, Demo polish, Public deployment
1. Add **sample Rx gallery** for instant judge demo.
2. Add robust error states: unreadable image, partial extraction, missing duration, language voice not available.
3. Performance: image downscale before sending; cache translations.
4. Deploy: frontend + backend publicly; set allowed origins; verify env vars.
5. Final testing pass (agent) + manual voice checks.

**Phase 4 user stories**
1. As a demo user, I can click a sample prescription and see results instantly.
2. As a user, I get clear guidance when the image is unreadable.
3. As a user, I can switch languages without re-uploading.
4. As a user, results load quickly and feel reliable.
5. As a judge, I can access the app publicly and run the full flow end-to-end.

---

## 3) Next Actions (immediate)
1. Implement `test_core.py` and run it until JSON extraction + Hindi/Tamil translation + grounded Q&A are stable.
2. Freeze the JSON schema + prompts (A/B/C) based on POC results.
3. Build Phase 2 MVP (no auth) with Analyze page + voice + chat.
4. Run testing agent end-to-end; fix failures.
5. Add Google OAuth (Phase 3) and retest.

---

## 4) Success Criteria
- **POC:** One script reliably parses structured JSON from a messy Rx image; produces 5th-grade instructions; shows risks; translates to Hindi/Tamil; answers 2 follow-up questions grounded to extracted meds.
- **V1:** Public app supports image/text input, 10-language translation, voice playback, risk panel, and contextual chat; before/after demo is clear.
- **Auth:** Google login works; prescriptions are user-scoped; dashboard lists/replays prior analyses.
- **Quality:** No hallucinated medicines; missing info is explicitly marked unknown; errors are user-friendly; core flow works end-to-end.
