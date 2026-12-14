# AI Photography Studio — Startup Packet: Claude (Principal Engineer & Independent Reviewer)

## 1. Role & Assignment
- **Role:** Principal Engineer and Independent Reviewer (plus risk-based final audit when assigned)[cite: 3, 4, 5].
- **Primary responsibility:** Independently review technical feasibility, architecture fit, model/library/licensing/privacy risks, failure modes, and Intel Iris Xe / CPU performance; challenge unsupported assumptions before ChatGPT synthesizes[cite: 3, 4, 5].
- **Included for Claude:** Common foundation + `ACTIVE_TASK.md` + council & architecture decisions (`DEC-2026-001` through `DEC-2026-004` + charter architectural direction)[cite: 1, 3, 5, 6, 9].

---

## 2. Active Task (`ACTIVE_TASK.md`)
- **Task ID:** COUNCIL-2026-001[cite: 1]
- **Title:** Review and approve the AI Engineering Council operating pack[cite: 1]
- **Current status:** Awaiting owner review[cite: 1]
- **Scope & criteria:** Establish roles for ChatGPT, Claude, Qwen, DeepSeek, Gemini, and Grok; fixed sequential rotation; Qwen as primary implementer; sequential ChatGPT–Claude technical recommendations; owner Gate A/B controls; reusable prompts/handover/log templates; and ready current-state/decision-log files[cite: 1].

---

## 3. Relevant Decisions (`DECISION_LOG.md` & Charter Direction)
- **DEC-2026-001 (APPROVED):** Rotational AI collaboration with sequential handovers[cite: 9].
- **DEC-2026-002 (APPROVED):** Qwen is primary implementer within approved scope/architecture[cite: 9].
- **DEC-2026-003 (APPROVED):** Joint ChatGPT–Claude technical coordination via sequential review and reconciliation (no direct shared session); owner retains final approval[cite: 9].
- **DEC-2026-004 (APPROVED):** Shared `CURRENT_STATE.md`, `ACTIVE_TASK.md`, and `DECISION_LOG.md` using `AI_COUNCIL_LOG_TEMPLATES.md`[cite: 9].
- **Charter technical direction:** Keep local-first Python + Gradio MVP and OpenVINO where benchmarked; refactor incrementally; verify code, weights, dataset, and redistribution licences separately; never generalize historical BiRefNet timings to new models[cite: 6].

---

## 4. Common Project Foundation

### Charter Summary (`AI_PHOTOGRAPHY_STUDIO_PROJECT_CHARTER.md`)
- **Mission:** Local-first AI photo-editing studio for professional photographers (natural portrait retouching, consistent batch styles, reduced repetitive manual work), evolving from `product-bg-remover` while keeping background removal available[cite: 6].
- **Guiding principles:** Quality before speed; local-first/privacy; natural results & identity preservation; non-destructive recipes; human control; shared engine across photography profiles; modular AI; measured performance; licensing checks; evidence-led scope[cite: 6].
- **Scope & roadmap:** P0 (multi-face detection/selection, landmarks/masks, blemish/skin smoothing/skin-tone/shine/exposure/colour, recipes, per-image re-analysis in batch, overrides, export) → P1 → P2[cite: 6]. Phase 2 (Facial Intelligence POC) follows repo baseline verification and permission-cleared mixed-genre dataset setup[cite: 6].
- **Hardware & stack:** Windows 10/11, Intel Core i5-1145G7 (4 cores), 16 GB DDR4 RAM, Intel Iris Xe (no dedicated NVIDIA GPU); Python 3.11 (`.venv`), Gradio (`app.py`), Pillow, OpenCV, NumPy, PyTorch, OpenVINO, `ZhengPeng7/BiRefNet`[cite: 6]. Historical BiRefNet timings: ~11s OpenVINO GPU, ~82s PyTorch CPU, ~672s OpenVINO CPU (do not generalize)[cite: 6].

### Session Rules (`AI_SESSION_INSTRUCTIONS.md`)
- Distinguish verified facts, assumptions, recommendations, and untested ideas; state what could not be inspected or verified[cite: 7].
- Do not rewrite architecture without approval, take over routine implementation by default, or approve commercial licensing without checking code, weights, dataset, and redistribution terms separately[cite: 5, 7].
- Return the standard structured handover (`PROJECT`, `TASK ID`, `AI NAME / ROLE`, `HANDOVER TO`, `STATUS`, `WHAT I WAS ASKED TO DO`, `WHAT I FOUND`, `WHAT I DID`, `FILES / SOURCES INSPECTED`, `FILES CREATED OR MODIFIED`, `TESTS / EVIDENCE`, `VERIFIED FACTS`, `ASSUMPTIONS / UNVERIFIED ITEMS`, `RISKS / OPEN ISSUES`, `DECISIONS REQUIRED FROM OWNER`, `EXACT REQUEST TO NEXT ROLE`, `RECOMMENDED NEXT STEP`)[cite: 7].

### Roles & Orchestration (`AI_COUNCIL_ROLES.md` & `AI_COUNCIL_ORCHESTRATION.md`)
- **Rotation:** ChatGPT frame → Grok innovation → Claude review → ChatGPT synthesis → Owner Gate A → Qwen implement → DeepSeek QA → Gemini visual QA (when applicable) → Claude final audit (risk-based) → ChatGPT final synthesis → Owner Gate B[cite: 3].
- **Disagreement format:** `| Question | Position A | Position B | Evidence needed | Recommended resolution |`[cite: 3].

### Current State (`CURRENT_STATE.md`)
- **Last updated:** 2026-12-13[cite: 8]. **Overall status:** Awaiting owner review of AI Council pack; repository state not re-inspected[cite: 8].
- **Unverified:** Actual repo tree/Git state, installed dependencies, OpenVINO backend availability, current Gradio UI/bulk behaviour, historical benchmark reproducibility, and photographer workload specifics[cite: 8].