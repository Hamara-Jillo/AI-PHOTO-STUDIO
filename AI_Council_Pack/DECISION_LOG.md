# AI Photography Studio — Decision Log

This file records decisions explicitly approved by the project owner. AI proposals remain recommendations until approved. Append new records; do not silently rewrite prior decisions.

## Decision entry template

### DEC-[YYYY]-[NNN]: [Short title]
- **Date proposed:** YYYY-MM-DD
- **Date decided:** YYYY-MM-DD
- **Status:** PROPOSED / APPROVED / REJECTED / SUPERSEDED
- **Decision owner:** Project owner
- **Task ID:** PHOTO-YYYY-NNN
- **Context/problem:**
- **Options considered:**
- **AI recommendations:**
  - ChatGPT:
  - Claude:
  - Other relevant roles:
- **Evidence considered:**
- **Owner's decision:**
- **Reason:**
- **Consequences / follow-up:**
- **Supersedes:** None / DEC-...

---

## Initial AI council configuration

### DEC-2026-001: Rotational AI collaboration
- **Date decided:** 2026-12-13
- **Status:** APPROVED
- **Owner's decision:** Use a rotational workflow in which AI roles receive sequential task handovers rather than independently implementing the same task.

### DEC-2026-002: Qwen as primary implementer
- **Date decided:** 2026-12-13
- **Status:** APPROVED
- **Owner's decision:** Qwen handles the majority of approved implementation work.
- **Boundary:** Qwen does not independently approve scope or consequential architecture changes.

### DEC-2026-003: Joint ChatGPT–Claude technical coordination
- **Date decided:** 2026-12-13
- **Status:** APPROVED
- **Owner's decision:** ChatGPT and Claude jointly develop technical recommendations through sequential review and reconciliation.
- **Boundary:** Actual outputs must be relayed between sessions. The owner retains final decision authority.

### DEC-2026-004: Shared handover and decision log
- **Date decided:** 2026-12-13
- **Status:** APPROVED
- **Owner's decision:** Maintain current-state, active-task and owner-approved decision-log documents.

---

## Governance decisions approved 2026-12-14

### DEC-2026-005: Deterministic risk classification and mandatory audit triggers
- **Date proposed:** 2026-12-14
- **Date decided:** 2026-12-14
- **Status:** APPROVED
- **Decision owner:** Project owner
- **Task ID:** COUNCIL-2026-001
- **Context/problem:** The earlier protocol made image-processing functions Medium risk while separately listing image-processing algorithms as a final-audit trigger. The audit requirement was therefore ambiguous.
- **Evidence considered:** Six governance findings from Claude, supplied by the owner, and ChatGPT's reviewed refinements.
- **Owner's decision:** Adopt the fixed Claude final-audit trigger list in `AI_COUNCIL_ORCHESTRATION.md`. ChatGPT assigns initial risk class; any reviewer may raise it; only the owner may lower it, with a recorded rationale.
- **Reason:** Risk classification and mandatory audit triggers are separate. A Medium-risk image-processing change can still require a Claude audit.
- **Consequences / follow-up:** All task briefs must include risk class and trigger check. High-risk tasks require full rotation and both owner gates.
- **Supersedes:** Earlier ambiguous audit wording in the draft orchestration protocol.

### DEC-2026-006: Review transparency and privacy safeguards
- **Date proposed:** 2026-12-14
- **Date decided:** 2026-12-14
- **Status:** APPROVED
- **Decision owner:** Project owner
- **Task ID:** COUNCIL-2026-001
- **Context/problem:** ChatGPT's reconciliation could obscure or soften Claude's findings; operational rules for external use of client photographs were insufficient.
- **Evidence considered:** Claude findings 1 and 2 as supplied by the owner, plus ChatGPT's refinements.
- **Owner's decision:** Gate A packets must include Claude's actual original review verbatim beside ChatGPT's clearly separated reconciliation. If Claude contests a material interpretation, include one rebuttal round and show unresolved issues to the owner. A High finding from Claude or DeepSeek must be presented to the owner in original wording/evidence; only the owner may lower it, with reasons recorded.
- **Privacy decision:** Use only synthetic or owner-owned test photographs for external AI review until provider-specific plan terms are checked and logged. Strip EXIF, GPS, IPTC, XMP and identifying metadata before approved external uploads. Client photographs remain blocked from third-party AI services until current terms for the exact provider/plan are verified and logged, written consent/permission exists and the owner authorizes the specific use. Local use also requires appropriate permission and owner authorization.
- **Reason:** Preserve independent scrutiny and prevent unauthorized or poorly understood disclosure of identifiable photographs.
- **Consequences / follow-up:** Add privacy notes to task packets and provider-term verification records. Do not assume free-tier plans are private or exclude training.
- **Supersedes:** None.

### DEC-2026-007: Git rollback baseline, pre-approval licensing and bounded QA/benchmarking
- **Date proposed:** 2026-12-14
- **Date decided:** 2026-12-14
- **Status:** APPROVED
- **Decision owner:** Project owner
- **Task ID:** COUNCIL-2026-001
- **Context/problem:** The project repository had not been confirmed as Git-controlled; licensing was checked too late; QA correction loops and performance methodology were not bounded or standardized.
- **Evidence considered:** Claude findings 4, 5 and 6 as supplied by the owner, plus ChatGPT's refinements.
- **Owner's decision:** (1) Gate 0 requires repository inspection, restorable backup, reviewed staging, baseline commit and annotated tag, and one dedicated branch per task before code implementation. (2) A four-part licence note—code, weights, dataset provenance/licence, redistribution/commercial use—is mandatory before Gate A approves any new dependency or model download. Unknown status blocks approval. (3) Qwen–DeepSeek correction loops are capped at two rounds; unresolved failures escalate to the owner. (4) Performance claims use a fixed permission-cleared image set, one separately reported cold-start run, three measured warm runs with median, exact hardware/software/model/backend/precision details and peak process RAM.
- **Reason:** Code changes must be reversible, commercial rights must be considered before adoption, QA must terminate in a clear owner decision, and performance claims must be reproducible.
- **Consequences / follow-up:** Task `COUNCIL-2026-002` is the mandatory initial Git baseline task. No feature implementation begins until Gate 0 passes. Update every benchmark report to the standardized method.
- **Supersedes:** Earlier draft procedures that allowed implementation without a verified rollback baseline, delayed licence review or indefinite correction loops.

### DEC-2026-008: Owner approval of the revised AI Council operating framework
- **Date proposed:** 2026-12-14
- **Date decided:** 2026-12-14
- **Status:** APPROVED
- **Decision owner:** Project owner
- **Task ID:** COUNCIL-2026-001
- **Context/problem:** The council's initial operating pack required amendments after Claude's governance review.
- **Owner's decision:** Approve Claude's six findings with ChatGPT's refinements and adopt the revised five-gate operating framework (Gate 0, Gate A, implementation, QA/audit, Gate B) and associated records.
- **Reason:** Establish an auditable and reversible operating process before substantive product implementation.
- **Consequences / follow-up:** The council documentation is adopted as the current operating standard. The immediate next task is `COUNCIL-2026-002` (Git baseline). The Facial Intelligence POC remains queued behind Gate 0 and its own Gate A approval.
- **Supersedes:** Proposed status of the earlier council pack; does not supersede DEC-2026-001 through DEC-2026-004.

---

## Future decisions

Append new decisions below. Do not reuse IDs. Mark older entries `SUPERSEDED` only when a new owner-approved decision explicitly replaces them.
