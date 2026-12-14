# AI Photography Studio — Council Logs and Handover Templates

Use these templates inside the project's `AI_CONTEXT/` folder. Keep them short and factual. The owner or designated coordinator updates the shared versions after a decision or milestone.

---

# Template 1 — `CURRENT_STATE.md`

```markdown
# Current Project State

Last updated: YYYY-MM-DD
Updated by: [Owner / AI role]
Current milestone: [Milestone]
Overall status: [Not started / In progress / Blocked / Awaiting owner decision]

## Verified repository state
- Repository path/branch/commit:
- Python/environment version:
- Relevant installed dependency versions:
- Confirmed active inference backend:
- Confirmed UI entry point:

## Completed and verified
- [Feature] — [evidence/test or commit]

## Implemented but not fully verified
- [Feature] — [what exists and what remains untested]

## Current work
- Task ID:
- Task title:
- Assigned AI:
- Status:

## Known issues / technical debt
- [Issue] — severity and evidence

## Hardware / performance observations
- Machine:
- Model/version:
- Backend/precision:
- Test image dimensions:
- Warm/cold timing:
- Peak memory:
- Notes:

## Approved decisions that affect current work
- [Decision ID] — [short description]

## Next approved step
- [Single next step]

## Not yet verified
- [Claim or feature that must not be treated as complete]
```

---

# Template 2 — `ACTIVE_TASK.md`

```markdown
# Active Council Task

Task ID: PHOTO-YYYY-NNN
Title:
Created:
Owner:
Current role in rotation:
Current status: Proposed / Awaiting Gate A / Approved / In progress / QA / Awaiting Gate B / Accepted / Blocked

## Problem and user value
[What problem does this solve for photographers?]

## Scope
### In scope
- ...

### Explicitly out of scope
- ...

## Relevant project context
- Current milestone:
- Relevant modules/files:
- Constraints:
- Related decisions:

## Acceptance criteria
- [ ] ...
- [ ] ...

## Required evidence
- [ ] Unit/integration tests
- [ ] Negative/edge-case tests
- [ ] Visual comparison (if applicable)
- [ ] Performance/memory benchmark (if applicable)
- [ ] Licence/privacy review (if applicable)

## Council rotation and handovers
| Order | AI / Role | Status | Handover link or summary |
|---|---|---|---|
| 1 | ChatGPT — task frame | Pending | |
| 2 | Grok — innovation challenge | Pending / N/A with reason | |
| 3 | Claude — independent review | Pending / N/A with reason | |
| 4 | ChatGPT — technical synthesis | Pending | |
| 5 | Owner — Gate A | Pending | |
| 6 | Qwen — implementation | Pending | |
| 7 | DeepSeek — QA | Pending | |
| 8 | Gemini — visual QA | Pending / N/A with reason | |
| 9 | Claude — final audit | Pending / N/A with reason | |
| 10 | ChatGPT — final synthesis | Pending | |
| 11 | Owner — Gate B | Pending | |

## Approved design / Gate A record
[Owner's explicit approval, date and conditions. Do not fill before approval.]

## Change requests during implementation
- [Request, reason, impact, approval status]

## Final outcome / Gate B record
[Owner decision, date, limitations and follow-up task.]
```

---

# Template 3 — `DECISION_LOG.md`

```markdown
# AI Photography Studio — Decision Log

This file records decisions explicitly approved by the project owner. Proposals and AI recommendations belong in task handovers until approved.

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

## Initial council configuration decisions

### DEC-2026-001: Rotational AI collaboration
- **Date decided:** 2026-12-13
- **Status:** APPROVED — collaboration mode selected by owner
- **Owner's decision:** Use a rotational workflow in which AI roles receive sequential task handovers rather than independently implementing the same task.
- **Implementation details:** The fixed sequence and exception rules are defined in `AI_COUNCIL_ORCHESTRATION.md` and remain subject to owner approval.

### DEC-2026-002: Qwen as primary implementer
- **Date decided:** 2026-12-13
- **Status:** APPROVED — primary implementation assignment selected by owner
- **Owner's decision:** Qwen handles the majority of approved implementation work.
- **Boundary:** Qwen does not independently approve scope or consequential architecture changes. Other models may propose focused patches only when explicitly assigned.

### DEC-2026-003: Joint ChatGPT–Claude technical coordination
- **Date decided:** 2026-12-13
- **Status:** APPROVED — joint recommendation model selected by owner
- **Owner's decision:** ChatGPT and Claude jointly develop technical recommendations through sequential review and reconciliation.
- **Boundary:** They do not automatically share sessions. Actual outputs must be relayed. The owner remains final decision-maker.

### DEC-2026-004: Shared handover and decision log
- **Date decided:** 2026-12-13
- **Status:** APPROVED — shared documentation requirement selected by owner
- **Owner's decision:** Maintain a current-state snapshot, active task packet and owner-approved decision log.
- **Implementation details:** Use the templates in `AI_COUNCIL_LOG_TEMPLATES.md`.
```

---

# Template 4 — AI role handover

```text
PROJECT: AI Photography Studio
TASK ID:
AI NAME / ROLE:
HANDOVER TO:
STATUS: Complete / Partial / Blocked / N/A

WHAT I WAS ASKED TO DO:

WHAT I FOUND:

WHAT I DID:

FILES / SOURCES INSPECTED:

FILES CREATED OR MODIFIED:

TESTS / EVIDENCE:

VERIFIED FACTS:

ASSUMPTIONS / UNVERIFIED ITEMS:

RISKS / OPEN ISSUES:

DECISIONS REQUIRED FROM OWNER:

EXACT REQUEST TO NEXT ROLE:

RECOMMENDED NEXT STEP:
```

---

# Template 5 — QA defect report

```text
DEFECT ID:
TASK ID:
SEVERITY: Blocker / Critical / Major / Minor
AFFECTED FILE / FEATURE:
EXPECTED RESULT:
ACTUAL RESULT:
REPRODUCTION STEPS:
TEST ENVIRONMENT:
EVIDENCE (traceback, screenshot, output file, metric):
LIKELY CAUSE (if known):
RECOMMENDED CORRECTION:
RETEST REQUIRED:
STATUS: Open / Fixed awaiting retest / Verified / Accepted risk
```

---

# Template 6 — Change request

```text
CHANGE REQUEST ID:
TASK ID:
REQUESTED BY:
CHANGE:
WHY THE APPROVED PLAN IS INSUFFICIENT:
AFFECTED MODULES / DEPENDENCIES:
IMPACT ON SCOPE:
IMPACT ON QUALITY / PERFORMANCE / LICENSING / PRIVACY:
OPTIONS:
RECOMMENDATION:
OWNER DECISION: Pending / Approved / Rejected
DATE:
```

## Logging rules

1. Only the owner can set a decision status to `APPROVED`.
2. AI outputs must be recorded as recommendations, not decisions.
3. Keep entries append-only where practical; supersede old decisions rather than silently rewriting history.
4. Record why a consequential decision was made, not just what was selected.
5. Do not place credentials, API keys, passwords, private client data or identifiable customer photographs in these logs.
6. Keep `CURRENT_STATE.md` concise and current; archive old task details in the task handover or Git history.
