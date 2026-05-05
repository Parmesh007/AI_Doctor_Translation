# AI Doctor Translator – Patient Understanding Engine (plan.md)

## 1) Objectives
- Convert prescription **image or text** into **structured JSON** + **5th-grade** patient instructions.
- Provide **multilingual output (10 Indian languages)** and **voice narration** via **Web Speech API**.
- Add **patient risk intelligence**: skip consequences, food timing, duplicate meds, dangerous combos, obvious dose anomalies.
- Enable **context-aware chat** grounded in the extracted prescription.
- Deliver a **publicly deployable** web app (FastAPI + Mongo + React) with a judge-friendly **before/after demo flow**.
- **Quota-resilient demo:** Ensure the demo works repeatedly even when live LLM quota is exhausted by using **pre-seeded samples + cached translations**.

---

## 2) Implementation Steps

### Phase 1 — Core Workflow POC (Isolation) (COMPLETED)
**Goal:** Prove Gemini can do vision OCR → structured extraction → simplification → risk intelligence → translation → grounded Q&A.

**What we built & validated**
1. **Created `tests/test_core.py`**
   - Generates/uses a prescription image and also tests a typed Rx.
   - Calls Gemini (via `emergentintegrations`) for:
     - **Vision extraction → strict JSON** using a fixed schema.
     - **5th-grade simplification** per medicine + overall summary.
     - **Risk detection**.
     - **Translation** (Hindi confirmed working perfectly).
     - **Grounded Q&A** against extracted JSON.
2. **Handled real-world constraints**
   - User’s Gemini free-tier has a tight daily cap (~20 req/day). POC hit quota, but **core extraction + schema + prompts are proven**.

**Phase 1 user stories (DONE)**
1. Upload prescription image → get structured breakdown.
2. Get 5th-grade instructions per medicine.
3. See key risks.
4. Translate reliably (Hindi validated; translation path confirmed).
5. Ask follow-up Q&A grounded to the prescription.

---

### Phase 2 — V1 App Development (no auth yet; build around proven core) (COMPLETED)
**Goal:** Working MVP with wow-factor page (before/after), multilingual, voice, chat. Persist prescriptions anonymously in Mongo.

#### 2.1 Backend (FastAPI + Motor + MongoDB)
**Implemented endpoints (DONE)**
- `GET /api/health` – service + DB ping
- `GET /api/languages` – returns 10 languages with native-script labels + speech locale
- `GET /api/samples` – list pre-seeded demo prescriptions
- `POST /api/prescriptions/analyze` – analyze image_base64 or text (live LLM if quota available)
- `POST /api/prescriptions/{id}/translate` – translate and cache by language
- `POST /api/prescriptions/{id}/chat` – grounded answer and append chat history
- `GET /api/prescriptions` – list (optionally include samples)
- `GET /api/prescriptions/{id}` – fetch full document
- `DELETE /api/prescriptions/{id}` – delete non-sample only

**Persistence & caching (DONE)**
- MongoDB persistence for prescriptions.
- Translation caching in `translations[lang_code]`.
- Chat history stored per prescription.

**Quota-aware behavior (DONE)**
- LLM service retry/backoff (3 attempts; max wait ~12s) to avoid long UX hangs.
- Clear 429 responses and UX guidance (“try sample prescriptions”).

#### 2.2 Sample prescriptions (quota-free demo foundation)
**Implemented (DONE)**
- 3 pre-seeded sample prescriptions stored in MongoDB with fully structured Analysis JSON requiring **ZERO LLM calls**:
  1. Diabetes + Hypertension (senior)
  2. Viral fever + cough (adult)
  3. Child cold + ear pain (pediatric)
- **Pre-cached translations** for the headline diabetes sample:
  - English + **Hindi + Tamil + Marathi** (no LLM calls).

**Result:** The demo can run **unlimited times** using samples even when live LLM quota is exhausted.

#### 2.3 Frontend (React + shadcn/ui + Tailwind)
**Pages (DONE)**
- Landing
  - Hero with before/after preview
  - 10-language strip (native scripts)
  - 3-step “How it works”
  - Sample gallery (3 samples)
- Analyze
  - Image upload OR text paste tabs
  - 10 native-script language chips
  - Animated processing panel
  - Submits to backend analyze and navigates to detail
- Detail (core wow page)
  - Before/After strip (image thumb or text)
  - Language switch with cached translations
  - Medicine cards grid
  - Severity-coded risk panel
  - Voice player controls
  - Chat panel with presets + free input
- Saved
  - Lists user-created (anonymous) prescriptions + sample prescriptions
- 404

**Voice (DONE)**
- Web Speech API narration
- Play/pause/resume/stop/restart
- Speed presets: **0.75x / 1x / 1.25x**
- Highlights currently-spoken section/medicine

**Design system (DONE)**
- Warm clinic aesthetic (teal + saffron accent)
- Solid surfaces (no glass UI)
- High readability and large tap targets
- Google Fonts: Space Grotesk + Figtree + Noto Sans script families
- Subtle paper-grain background texture

#### 2.4 Testing
**Completed (DONE)**
- `testing_agent_v3` report: **17/21 passing**.
- Remaining “failures” are **expected LLM-quota gated** calls (analyze/translate/chat) and are handled gracefully.
- Sample flows + pre-cached translations bypass the quota entirely.

**Phase 2 user stories (DONE)**
1. User can choose image upload or text paste.
2. User can select any of the 10 languages (native scripts visible).
3. User sees a clear before/after transformation with readable medicine cards.
4. User can play voice narration and control speed.
5. User can ask questions (chat UI works; backend works when quota available).

---

### Phase 3 — Add Google OAuth + user data isolation (Emergent Managed Google Auth) (NEXT / NOT STARTED)
**Goal:** Google sign-in, secure per-user access, saved prescriptions across devices.

**Important decision (required before implementation):**
- OAuth improves privacy + persistence but adds **demo friction** (judges must sign in before analyzing new Rx).
- Samples should remain public and usable without login.

#### Proposed Phase 3 approach
1. **Auth backend**
   - `POST /api/auth/*` – session exchange, set HttpOnly cookie
   - `GET /api/auth/me`
   - `POST /api/auth/logout`
2. **User scoping**
   - Add `user_id` to prescriptions.
   - Enforce access control:
     - Samples: readable by anyone
     - User prescriptions: only the owner
3. **Frontend auth UX**
   - “Continue with Google” button
   - Optional “Skip sign-in (try samples)” path for judges
   - Dashboard shows only user-owned + samples
4. **Testing**
   - Validate protected routes and ownership checks
   - Manual verification of Google login in-browser

**Phase 3 user stories (PENDING)**
1. Sign in with Google.
2. Prescriptions are private per user.
3. Revisit old prescriptions and replay voice.
4. Delete saved prescription.
5. Stay signed in across refresh.

---

### Phase 4 — Stabilization, Demo polish, Public deployment readiness (PENDING)
**Goal:** Improve robustness and ensure the app is judge-ready under quota constraints.

Planned tasks
1. **Demo polish**
   - Expand sample gallery (optional: 6–10 samples)
   - Add a “Demo mode” banner explaining samples work offline/quota-free
2. **Error states  UX**
   - Better 429 UI: “Live AI is busy — try samples”
   - Voice availability warnings (if certain languages have no voice on device)
3. **Performance**
   - Ensure image downscale client-side before upload
   - Cache translations aggressively
4. **Documentation**
   - README: demo script, limitations (quota), how to deploy
5. **Final testing pass**
   - Re-run testing agent after any Phase 3/4 changes
   - Manual voice checks

**Phase 4 user stories (PENDING)**
1. Sample prescriptions open instantly.
2. Clear guidance when image is unreadable or quota is exceeded.
3. Language switching works smoothly (cached where possible).
4. App feels fast and reliable.
5. Public deployment works end-to-end.

---

## 3) Next Actions (immediate)
1. **Pause for a decision:** proceed with **Google OAuth now** (Phase 3) OR keep the demo **open-access** until after judging.
2. Regardless of auth choice: do **Phase 4** polish + README + deployment readiness.
3. If OAuth is enabled: keep samples accessible without login and require login only for saving/analyzing new user prescriptions.

---

## 4) Success Criteria
- **POC (DONE):** Script proves vision OCR → strict JSON → simplified instructions → risks → translation → grounded Q&A.
- **V1 (DONE):** Public app supports image/text input, 10-language UI, voice playback controls, risk panel, and chat UI; before/after transformation is clear.
- **Quota-resilient demo (DONE):** Sample prescriptions + pre-cached translations (EN/HI/TA/MR) work unlimited times without LLM calls.
- **Auth (PENDING):** Google login works; prescriptions are user-scoped; dashboard lists/replays prior analyses.
- **Quality:** No hallucinated medicines; unknown info marked as unknown; graceful errors; high readability and mobile-first UX.
