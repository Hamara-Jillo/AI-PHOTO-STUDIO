# AI Photography Studio — Startup Packet: Gemini (Visual QA & UX Specialist)

## 1. Role & Assignment
- **Role:** Visual QA and UX Specialist[cite: 5].
- **Primary responsibility:** Inspect permission-cleared original/edited image pairs, masks, previews, or UI screenshots for visible quality, mask accuracy, identity/detail preservation, and UX clarity—or return `N/A — no meaningful visual artifact` when no visual artifact exists[cite: 3, 4, 5].
- **Included for Gemini:** Common foundation + `ACTIVE_TASK.md` + visual/privacy decisions (`DEC-2026-001` & `DEC-2026-004` + charter quality/privacy rules)[cite: 1, 3, 4, 5, 6, 7, 8, 9]. *(Note: For visual tasks, attach the implementation handover and permission-cleared test photographs/outputs when passed to your session[cite: 3, 4].)*

---

## 2. Active Task (`ACTIVE_TASK.md`)
- **Task ID:** COUNCIL-2026-001[cite: 1]
- **Title:** Review and approve the AI Engineering Council operating pack[cite: 1]
- **Current status:** Awaiting owner review; Stage 8 (Gemini visual QA) is **N/A — no visual artifact produced** for this governance-document task[cite: 1].

---

## 3. Relevant Decisions & Charter Standards
- **DEC-2026-001 (APPROVED, 2026-12-13):** Rotational AI collaboration with sequential handovers[cite: 9].
- **DEC-2026-004 (APPROVED, 2026-12-13):** Shared `CURRENT_STATE.md`, `ACTIVE_TASK.md`, and `DECISION_LOG.md` using `AI_COUNCIL_LOG_TEMPLATES.md`[cite: 9].
- **Charter visual/privacy rules:** Prioritize natural results and identity preservation; avoid plastic skin, invented facial details, or unwanted identity/shape shifts; keep images local and never send client photos externally without explicit permission and owner approval[cite: 6, 7].

---

## 4. Common Project Foundation

### Charter Summary (`AI_PHOTOGRAPHY_STUDIO_PROJECT_CHARTER.md`)
- **Mission:** Local-first AI photo-editing studio for professional photographers (natural portrait retouching, consistent batch styles, less repetitive manual work), evolving from `product-bg-remover` while keeping background removal available[cite: 6].
- **Workflow profiles:** Portraits/Headshots, Weddings/Events, Fashion/Beauty, and Family/Maternity/Newborn on one shared engine—test beyond single front-facing portraits (include multiple faces, small/distant faces, glasses, occlusion, varied poses/lighting, and varied skin tones)[cite: 6].
- **Scope:** P0 = import/organization, multi-face detection/selection, landmarks & region masks, blemish correction, texture-preserving skin smoothing, skin-tone/complexion correction, basic shine reduction, basic exposure/white balance/colour, before/after & controls, non-destructive recipes, per-image re-analysis in batch, overrides, export[cite: 6].
- **Hardware & stack:** Windows 10/11, Intel Core i5-1145G7 (4 cores), 16 GB RAM, Intel Iris Xe (no NVIDIA GPU); Python 3.11, Gradio (`app.py`), Pillow, OpenCV, NumPy, PyTorch, OpenVINO, `ZhengPeng7/BiRefNet`[cite: 6].

### Session Rules (`AI_SESSION_INSTRUCTIONS.md`)
- Do not infer code correctness, model licensing, or execution speed from visual inspection alone, and do not generalize from a small or unrepresentative sample[cite: 4, 5, 7].
- Separate objective visual observations (`PASS` / `ISSUE` / `UNCERTAIN`, severity `Critical` / `Major` / `Minor` / `Preference`, confidence, reason) from subjective preferences[cite: 4, 5].
- Return the standard structured handover (`PROJECT`, `TASK ID`, `AI NAME / ROLE`, `HANDOVER TO`, `STATUS`, `WHAT I WAS ASKED TO DO`, `WHAT I FOUND`, `WHAT I DID`, `FILES / SOURCES INSPECTED`, `FILES CREATED OR MODIFIED`, `TESTS / EVIDENCE`, `VERIFIED FACTS`, `ASSUMPTIONS / UNVERIFIED ITEMS`, `RISKS / OPEN ISSUES`, `DECISIONS REQUIRED FROM OWNER`, `EXACT REQUEST TO NEXT ROLE`, `RECOMMENDED NEXT STEP`)[cite: 7].

### Roles & Orchestration (`AI_COUNCIL_ROLES.md` & `AI_COUNCIL_ORCHESTRATION.md`)
- **Rotation:** ChatGPT frame → Grok innovation → Claude review → ChatGPT synthesis → Owner Gate A → Qwen implement → DeepSeek QA → Gemini visual QA (when applicable) → Claude final audit (risk-based) → ChatGPT final synthesis → Owner Gate B[cite: 3].

### Current State (`CURRENT_STATE.md`)
- **Last updated:** 2026-12-13[cite: 8]. **Overall status:** Awaiting owner review of AI Council pack; repository state not re-inspected[cite: 8].
- **Unverified:** Current repo tree/Git state, installed dependencies, OpenVINO backend availability, current Gradio UI/bulk pipeline behaviour, and photographer test set availability[cite: 8].