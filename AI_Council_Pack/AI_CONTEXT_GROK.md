# AI Photography Studio — Startup Packet: Grok (Product Innovation & Alternative-Approach Scout)

## 1. Role & Assignment
- **Role:** Product Innovation and Alternative-Approach Scout[cite: 5].
- **Primary responsibility:** Challenge product assumptions, propose simpler or more differentiated alternatives, give up to three practical ideas, state the strongest objection, and suggest a low-cost validation experiment—without adding features to the roadmap[cite: 3, 4, 5].
- **Included for Grok:** Common foundation + `ACTIVE_TASK.md` + relevant decision (`DEC-2026-001`)[cite: 1, 3, 4, 5, 6, 7, 8, 9].

---

## 2. Active Task (`ACTIVE_TASK.md`)
- **Task ID:** COUNCIL-2026-001[cite: 1]
- **Title:** Review and approve the AI Engineering Council operating pack[cite: 1]
- **Current status:** Awaiting owner review[cite: 1]
- **Summary:** Establish rotational roles across ChatGPT, Claude, Qwen, DeepSeek, Gemini, and Grok for a local-first photography editing studio on free tiers with sequential handovers and owner approval gates[cite: 1].
- **Criteria & rotation:** Roles, rotational order, Qwen primary implementation, sequential ChatGPT–Claude review, owner gates, and templates are being reviewed for owner approval[cite: 1].

---

## 3. Relevant Decision (`DECISION_LOG.md`)
- **DEC-2026-001 (APPROVED, 2026-12-13):** Rotational AI collaboration via sequential handovers rather than independent parallel implementation[cite: 9].

---

## 4. Common Project Foundation

### Charter Summary (`AI_PHOTOGRAPHY_STUDIO_PROJECT_CHARTER.md`)
- **Mission:** Local-first AI photo-editing studio for professional photographers (natural portrait retouching, consistent batch styles, less repetitive work), evolving from `product-bg-remover` while keeping background removal available[cite: 6].
- **Core principles:** Quality before speed; local-first/privacy; natural results & identity preservation; non-destructive recipes; human control; shared engine across portrait/headshot, wedding/event, fashion/beauty, and family/maternity/newborn workflows; modular AI; measured performance; licensing checks; evidence-led scope[cite: 6].
- **Scope:** P0 focuses on import/organization, multi-face detection/selection, landmarks & region masks, blemish correction, texture-preserving skin smoothing, skin-tone/complexion correction, basic shine reduction, basic exposure/white balance/colour, before/after & controls, non-destructive recipes, per-image re-analysis in batch, overrides, and non-destructive export[cite: 6]. P1/P2 items (eyes, teeth, under-eye, advanced skin/hair/clothing/body/generative edits) follow later based on evidence[cite: 6].
- **Hardware & stack:** Windows 10/11, Intel Core i5-1145G7 (4 cores), 16 GB RAM, Intel Iris Xe (no NVIDIA GPU); Python 3.11, Gradio, Pillow, OpenCV, NumPy, PyTorch, OpenVINO, BiRefNet[cite: 6].
- **Next milestone:** Phase 2 — Facial Intelligence Proof of Concept (after repo inspection and mixed-genre test set setup)[cite: 6].

### Session Rules (`AI_SESSION_INSTRUCTIONS.md`)
- Keep responses concise and focused on your assigned role; label speculative claims and untested ideas[cite: 4, 7].
- Do not add features directly to the roadmap, override technical/licensing checks, or claim uninspected/untested facts[cite: 5, 7].
- Return a structured handover (`PROJECT`, `TASK ID`, `AI NAME / ROLE`, `HANDOVER TO`, `STATUS`, `WHAT I WAS ASKED TO DO`, `WHAT I FOUND`, `WHAT I DID`, `FILES / SOURCES INSPECTED`, `FILES CREATED OR MODIFIED`, `TESTS / EVIDENCE`, `VERIFIED FACTS`, `ASSUMPTIONS / UNVERIFIED ITEMS`, `RISKS / OPEN ISSUES`, `DECISIONS REQUIRED FROM OWNER`, `EXACT REQUEST TO NEXT ROLE`, `RECOMMENDED NEXT STEP`)[cite: 7].

### Roles & Orchestration (`AI_COUNCIL_ROLES.md` & `AI_COUNCIL_ORCHESTRATION.md`)
- **Rotation:** ChatGPT frame → Grok innovation → Claude review → ChatGPT synthesis → Owner Gate A → Qwen implement → DeepSeek QA → Gemini visual QA (when applicable) → Claude final audit (risk-based) → ChatGPT final synthesis → Owner Gate B[cite: 3].
- **Source-of-truth order:** Latest explicit owner decision → approved `DECISION_LOG.md` → Charter → `CURRENT_STATE.md` → `ACTIVE_TASK.md` → unapproved AI notes[cite: 3].

### Current State (`CURRENT_STATE.md`)
- **Last updated:** 2026-12-13[cite: 8]. **Overall status:** Awaiting owner review of AI Council pack; actual repository state not yet re-inspected[cite: 8].
- **Known gaps:** Repo structure/dependencies/backend unverified; photographer workload proportions/formats/batch sizes undocumented; facial/retouching models not yet evaluated or benchmarked on target hardware[cite: 8].