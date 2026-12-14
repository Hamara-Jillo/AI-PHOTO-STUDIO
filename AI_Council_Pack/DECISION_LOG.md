# AI Photography Studio — Decision Log

This file records decisions explicitly selected or approved by the project owner. AI proposals remain recommendations until the owner approves them.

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
- **Status:** APPROVED — collaboration mode selected by owner
- **Owner's decision:** Use a rotational workflow in which AI roles receive sequential task handovers rather than independently implementing the same task.
- **Implementation details:** The fixed handoff sequence and exception rules are proposed in `AI_COUNCIL_ORCHESTRATION.md` and await final owner approval.

### DEC-2026-002: Qwen as primary implementer
- **Date decided:** 2026-12-13
- **Status:** APPROVED — primary implementation assignment selected by owner
- **Owner's decision:** Qwen handles the majority of approved implementation work.
- **Boundary:** Qwen does not independently approve scope or consequential architecture changes. Other models may propose focused patches only when explicitly assigned.

### DEC-2026-003: Joint ChatGPT–Claude technical coordination
- **Date decided:** 2026-12-13
- **Status:** APPROVED — joint recommendation model selected by owner
- **Owner's decision:** ChatGPT and Claude jointly develop technical recommendations through sequential review and reconciliation.
- **Boundary:** They do not automatically share sessions. Actual outputs must be relayed. The owner and primary ChatGPT collaboration form the final review partnership; the owner retains ultimate approval. Claude is not a separate approver.

### DEC-2026-004: Shared handover and decision log
- **Date decided:** 2026-12-13
- **Status:** APPROVED — shared documentation requirement selected by owner
- **Owner's decision:** Maintain a current-state snapshot, active task packet and owner-approved decision log.
- **Implementation details:** Use the templates in `AI_COUNCIL_LOG_TEMPLATES.md`.

## Future decisions

Append new decisions below. Do not overwrite prior decisions. Mark older entries `SUPERSEDED` when an owner-approved decision replaces them.
