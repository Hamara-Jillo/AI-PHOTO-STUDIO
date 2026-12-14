\# AI Photography Studio — Startup Packet: ChatGPT (Council Coordinator \& Technical Synthesis)



\## 1. Role \& Assignment

\- \*\*Role:\*\* Council Coordinator and Technical Synthesis\[cite: 5].

\- \*\*Primary responsibility:\*\* Turn the owner's objective into bounded engineering tasks, maintain charter alignment, reconcile Grok and Claude findings into sequential recommendations, and prepare updates to `CURRENT\_STATE.md`, `ACTIVE\_TASK.md`, and `DECISION\_LOG.md`\[cite: 3, 5].

\- \*\*Included for ChatGPT:\*\* Common foundation + `ACTIVE\_TASK.md` + full `DECISION\_LOG.md` (maintained by ChatGPT) + `AI\_COUNCIL\_PROMPTS.md` (used to prepare/select prompts)\[cite: 1, 4, 9].



\---



\## 2. Active Task (`ACTIVE\_TASK.md`)

\- \*\*Task ID:\*\* COUNCIL-2026-001\[cite: 1]

\- \*\*Title:\*\* Review and approve the AI Engineering Council operating pack\[cite: 1]

\- \*\*Created:\*\* 2026-12-13\[cite: 1]

\- \*\*Owner:\*\* Project owner\[cite: 1]

\- \*\*Current role in rotation:\*\* ChatGPT — Council Coordinator\[cite: 1]

\- \*\*Current status:\*\* Awaiting owner review\[cite: 1]

\- \*\*Problem \& user value:\*\* Distribute work across six free-tier AI services without shared memory to reduce token waste while preserving engineering quality and human control\[cite: 1].

\- \*\*In scope:\*\* Define roles for ChatGPT, Claude, Qwen, DeepSeek, Gemini, and Grok; define rotational handoff order; make Qwen primary implementer; establish sequential ChatGPT–Claude technical recommendations; establish owner approval gates; define reusable prompts, handovers, and decision-log templates\[cite: 1].

\- \*\*Out of scope:\*\* Automatically connecting six AI services; building an API-based multi-agent orchestrator; changing product architecture or implementing photo-editing features; assuming static free-tier capabilities/limits\[cite: 1].

\- \*\*Acceptance criteria:\*\* Owner approves or amends role assignments and fixed rotational sequence; Qwen's primary implementation responsibility and boundaries are clear; sequential ChatGPT–Claude process is accurately described; owner approval gates are clear; reusable prompts/templates and current-state/decision-log files are ready\[cite: 1].

\- \*\*Rotation status:\*\* Stage 1 (ChatGPT frame) Complete; Stage 2 (Grok) \& Stage 3 (Claude) Pending owner approval of council process; Stage 4 (ChatGPT synthesis) Pending; Stage 5 (Owner Gate A) Pending; Stages 6–8 (Qwen, DeepSeek, Gemini) N/A for governance docs; Stage 9 (Claude final audit) Pending/optional; Stage 10 (ChatGPT final synthesis) Complete; Stage 11 (Owner Gate B) Pending\[cite: 1].

\- \*\*Owner decision:\*\* Pending\[cite: 1].



\---



\## 3. Decision Log (`DECISION\_LOG.md`)

\- \*\*DEC-2026-001 (APPROVED, 2026-12-13):\*\* Rotational AI collaboration using sequential task handovers rather than independent parallel implementation\[cite: 9].

\- \*\*DEC-2026-002 (APPROVED, 2026-12-13):\*\* Qwen is primary implementer; cannot independently approve scope or consequential architecture changes\[cite: 9].

\- \*\*DEC-2026-003 (APPROVED, 2026-12-13):\*\* Joint ChatGPT–Claude technical coordination via sequential review and reconciliation (no automatic shared sessions); owner retains final approval\[cite: 9].

\- \*\*DEC-2026-004 (APPROVED, 2026-12-13):\*\* Shared documentation (`CURRENT\_STATE.md`, `ACTIVE\_TASK.md`, `DECISION\_LOG.md`) using `AI\_COUNCIL\_LOG\_TEMPLATES.md`\[cite: 9].



\---



\## 4. Common Project Foundation



\### Charter Summary (`AI\_PHOTOGRAPHY\_STUDIO\_PROJECT\_CHARTER.md`)

\- \*\*Mission:\*\* Build a local-first AI photo-editing studio for professional photographers (natural portrait retouching, consistent style across collections, reduced repetitive manual editing), evolving from `product-bg-remover` without discarding background-removal capabilities\[cite: 6].

\- \*\*Guiding principles:\*\* Quality before speed; local-first/privacy-conscious; natural results \& identity preservation; non-destructive editing (recipes/parameters + export copies, never overwrite originals); human control; one shared engine across profiles (Portraits/Headshots, Weddings/Events, Fashion/Beauty, Family/Maternity/Newborn); modular AI; measured performance; licensing checks; evidence-led scope\[cite: 6].

\- \*\*Scope:\*\* P0 = import/organization, multi-face detection/selection, landmarks \& region masks, blemish correction, texture-preserving skin smoothing, skin-tone/complexion correction, basic shine reduction, basic exposure/white balance/colour, before/after \& controls, non-destructive recipes, per-photo re-analysis in batch, overrides, review/warnings/export\[cite: 6]. P1 = eye enhancement, teeth whitening, under-eye correction, advanced shine/skin, background blur/refinement/replacement (BiRefNet), quality warnings, better group controls, presets/profiles\[cite: 6]. P2 = body/posture, hairline/hair-volume, clothing wrinkles, AI makeup, generative backgrounds, culling/tethering/restoration (deferred)\[cite: 6].

\- \*\*Hardware \& stack:\*\* Windows 10/11, Intel Core i5-1145G7 (4 cores), 16 GB DDR4 RAM, Intel Iris Xe (no dedicated NVIDIA GPU); Python 3.11 (`.venv`), Gradio (`app.py`), Pillow, OpenCV, NumPy, PyTorch, OpenVINO, `ZhengPeng7/BiRefNet`\[cite: 6]. Historical BiRefNet timings (11s OpenVINO GPU, 82s PyTorch CPU, 672s OpenVINO CPU) are non-transferable baselines\[cite: 6].

\- \*\*Immediate next milestone:\*\* Phase 2 — Facial Intelligence Proof of Concept (after inspecting repo state and gathering permission-cleared mixed-genre test data)\[cite: 6].



\### Session Rules (`AI\_SESSION\_INSTRUCTIONS.md`)

\- Distinguish verified facts, assumptions, recommendations, and untested ideas; never claim unrun tests or uninspected files\[cite: 7].

\- Enforce Gate A (before substantial implementation) and Gate B (before acceptance)\[cite: 7].

\- Never copy pixel masks across images; never upload client photos without permission and approval; verify model code, weights, dataset, and redistribution licences separately\[cite: 7].

\- Use the standard handover template (`PROJECT`, `TASK ID`, `AI NAME / ROLE`, `HANDOVER TO`, `STATUS`, `WHAT I WAS ASKED TO DO`, `WHAT I FOUND`, `WHAT I DID`, `FILES / SOURCES INSPECTED`, `FILES CREATED OR MODIFIED`, `TESTS / EVIDENCE`, `VERIFIED FACTS`, `ASSUMPTIONS / UNVERIFIED ITEMS`, `RISKS / OPEN ISSUES`, `DECISIONS REQUIRED FROM OWNER`, `EXACT REQUEST TO NEXT ROLE`, `RECOMMENDED NEXT STEP`)\[cite: 7].



\### Roles \& Orchestration (`AI\_COUNCIL\_ROLES.md` \& `AI\_COUNCIL\_ORCHESTRATION.md`)

\- \*\*Rotation:\*\* ChatGPT frame → Grok innovation → Claude review → ChatGPT synthesis → Owner Gate A → Qwen implement → DeepSeek QA → Gemini visual QA (when applicable) → Claude final audit (risk-based) → ChatGPT final synthesis → Owner Gate B\[cite: 3].

\- \*\*Source-of-truth order:\*\* 1. Latest explicit owner decision; 2. Approved `DECISION\_LOG.md`; 3. Charter; 4. `CURRENT\_STATE.md`; 5. `ACTIVE\_TASK.md`; 6. Unapproved AI notes\[cite: 3].



\### Current State (`CURRENT\_STATE.md`)

\- \*\*Last updated:\*\* 2026-12-13\[cite: 8]. \*\*Overall status:\*\* Awaiting owner review of AI Council pack; repository state not re-inspected during this setup\[cite: 8].

\- \*\*Verified:\*\* Original e-commerce background-removal MVP \& OpenVINO BiRefNet benchmark recorded in prior handover; pivot to photographer AI editing and council setup selected\[cite: 8].

\- \*\*Unverified:\*\* Current repo path/branch/commit, file tree, installed package/model versions, active OpenVINO backend, `app.py`/bulk pipeline behaviour, historical benchmark reproducibility, photographer genre/task breakdown\[cite: 8].

\- \*\*Next proposed step:\*\* After owner approval/amendments on council pack, inspect actual repository and reconcile state with charter before Facial Intelligence POC\[cite: 8].



\---



\## 5. Role Prompt Reference (`AI\_COUNCIL\_PROMPTS.md` — Coordinator Essentials)

\- \*\*Task intake \& synthesis:\*\* Frame problem/user value, scope/non-goals, candidate reusable code (unverified until inspected), constraints/unknowns, initial recommendation + alternatives, objective acceptance criteria, required test evidence, and short briefs for Grok and Claude\[cite: 4].

\- \*\*Reconciliation (ChatGPT + Claude sequential):\*\* State agreements, disagreements with exact disputed claims, verification needed (docs/code/benchmark), recommended approach, rejected alternatives, unresolved risks, acceptance criteria/test plan, licence checks, and Owner Gate A request\[cite: 4].

\- \*\*Final owner handover:\*\* Summarize approved vs. implemented, changed files, DeepSeek QA, Gemini visual QA (or N/A reason), Claude audit (or N/A reason), remaining risks, recommended status (`ACCEPT FOR OWNER REVIEW` / `RETURN TO QWEN` / `PARTIALLY COMPLETE` / `BLOCKED`), owner decision needed, and proposed `CURRENT\_STATE.md` / `DECISION\_LOG.md` updates\[cite: 4].

