# AI Photography Studio — Council Logs and Handover Templates

Use these templates in `AI_CONTEXT/`. Keep records concise, factual and evidence-linked. Only the project owner can mark decisions approved or accept milestones.

---

# Template 1 — `CURRENT_STATE.md`

```markdown
# Current Project State
Last updated: YYYY-MM-DD
Updated by: [Owner / AI role]
Current milestone: [Milestone]
Overall status: [Not started / In progress / Blocked / Awaiting owner decision]

## Verified repository state
- Repository path / branch / commit:
- Backup location and scope:
- Baseline commit and annotated tag:
- Active task branch:
- Working-tree status:
- Python/environment and dependencies:
- Inference backend/device:

## Completed and verified
- [Feature] — evidence/test/commit

## Implemented but not fully verified
- [Feature] — remaining verification

## Current task
- Task ID / title / assigned AI / status:
- Gate 0 status:
- Gate A status:
- Correction round (0/1/2):

## Known issues / blockers
- [Issue] — severity, evidence and owner decision needed

## Hardware / performance observations
- Hardware / OS:
- Model/version/backend/precision:
- Fixed test dataset and image dimensions:
- Cold-start timing:
- Warm runs (all three) and median:
- Peak process RAM / GPU memory measurement method:

## Privacy / licensing
- Provider/plan terms checked and date:
- Image-sharing authorization status:
- Code / weights / dataset / redistribution licence status:

## Approved decisions
- [Decision ID] — summary

## Next approved step
- [One next step]
```

---

# Template 2 — `ACTIVE_TASK.md`

```markdown
# Active Council Task
Task ID:
Title:
Created:
Owner:
Assigned implementer:
Status: Proposed / Awaiting Gate A / Approved / In progress / QA / Awaiting Gate B / Accepted / Blocked

## Problem and intended value

## Scope
### In scope
### Explicitly out of scope

## Relevant project context
- Current milestone:
- Relevant modules/files:
- Constraints:
- Related approved decisions:

## Risk and audit
- Initial risk class (ChatGPT): Low / Medium / High
- Rationale:
- Any reviewer-raised risk:
- Owner-approved downgrade (if any) and reason:
- Fixed Claude audit triggers present:

## Gate 0 / repository safety
- Backup:
- Baseline commit/tag:
- Task branch:
- Working-tree status:
- `.gitignore` review:

## Gate A evidence
- Claude original review attached verbatim:
- ChatGPT reconciliation:
- Claude rebuttal (if any):
- Four-part licence note (code/weights/dataset/redistribution):
- Privacy/data-flow note:
- Acceptance criteria:
- Owner approval/date/conditions:

## QA and benchmark criteria
- Tests and expected results:
- Fixed benchmark set/settings (if applicable):
- Cold-start measurement:
- Three warm measured runs and median:
- Peak process RAM / measurable GPU memory:
- Maximum correction rounds: 2

## Council rotation and handovers
| Order | Role | Status | Handover/evidence |
|---|---|---|---|
| 1 | ChatGPT — task frame | Pending | |
| 2 | Grok — challenge | Pending / N/A with reason | |
| 3 | Claude — independent review | Pending / N/A with reason | |
| 4 | ChatGPT — reconciliation | Pending | |
| 5 | Owner — Gate A | Pending | |
| 6 | Gate 0/task branch check | Pending | |
| 7 | Qwen — implementation | Pending | |
| 8 | DeepSeek — QA | Pending | |
| 9 | Gemini — visual QA | Pending / N/A with reason | |
| 10 | Claude — mandatory audit if triggered | Pending / N/A with reason | |
| 11 | ChatGPT — final synthesis | Pending | |
| 12 | Owner — Gate B | Pending | |

## Correction rounds
- Round 1 defect list / fix / retest:
- Round 2 defect list / fix / retest:
- Escalation if still failing:

## Final owner decision
```

---

# Template 3 — `DECISION_LOG.md`

```markdown
### DEC-[YYYY]-[NNN]: [Title]
- Date proposed:
- Date decided:
- Status: PROPOSED / APPROVED / REJECTED / SUPERSEDED
- Decision owner:
- Task ID:
- Context:
- Options:
- ChatGPT recommendation:
- Claude original review reference:
- ChatGPT reconciliation:
- Other AI inputs:
- Evidence:
- Owner decision and rationale:
- Consequences/follow-up:
- Supersedes:
```

---

# Template 4 — AI handover

```text
PROJECT: AI Photography Studio
TASK ID:
AI ROLE:
HANDOVER TO:
STATUS: Complete / Partial / Blocked / N/A
WHAT I WAS ASKED TO DO:
WHAT I FOUND:
WHAT I DID:
FILES / SOURCES INSPECTED:
FILES CREATED / MODIFIED:
COMMANDS RUN:
TESTS / EVIDENCE:
VERIFIED FACTS:
ASSUMPTIONS / UNVERIFIED ITEMS:
RISK CLASS / AUDIT TRIGGERS:
GATE 0 STATUS:
LICENCE NOTE (if applicable):
PRIVACY NOTE (if applicable):
CLAUDE ORIGINAL REVIEW (reference/attachment):
CHATGPT RECONCILIATION:
HIGH-SEVERITY FINDINGS (original text/evidence):
CORRECTION ROUND (0 / 1 / 2):
OPEN ISSUES:
DECISIONS REQUIRED FROM OWNER:
EXACT REQUEST TO NEXT ROLE:
RECOMMENDED NEXT STEP:
```

---

# Template 5 — QA defect report

```text
DEFECT ID:
TASK ID:
SEVERITY: Blocker / Critical / Major / Minor / Advisory
AFFECTED FILE / FEATURE:
EXPECTED RESULT:
ACTUAL RESULT:
REPRODUCTION STEPS:
TEST ENVIRONMENT:
EVIDENCE:
LIKELY CAUSE (if known):
RECOMMENDED CORRECTION:
RETEST REQUIRED:
CORRECTION ROUND: 1 / 2
STATUS: Open / Fixed awaiting retest / Verified / Escalated to owner / Accepted risk
```

---

# Template 6 — Four-part licence note

```text
TASK / MODEL / DEPENDENCY:
VERSION / COMMIT:
SOURCE URL:
DATE CHECKED:
CODE LICENCE and obligations:
PRETRAINED WEIGHTS LICENCE and restrictions:
TRAINING DATASET provenance/licence/known limitations:
REDISTRIBUTION / MODIFICATION / COMMERCIAL USE rights:
ATTRIBUTION / SOURCE DISCLOSURE / FIELD-OF-USE obligations:
STATUS: Confirmed / Restricted / Unknown
UNRESOLVED QUESTIONS:
OWNER APPROVAL:
```

---

# Template 7 — Provider privacy verification

```text
PROVIDER:
EXACT PLAN / TIER:
TERMS / PRIVACY URL:
DATE VERIFIED:
Image retention:
Use for training:
Human review/access:
Deletion controls:
Relevant account settings:
Data region / subprocessors if material:
Metadata stripped before upload:
Photograph ownership/permission:
Written client consent (if client images):
OWNER AUTHORIZATION FOR THIS USE:
STATUS: Not verified / Verified with restrictions / Approved for specified use / Blocked
```

---

# Template 8 — Benchmark report

```text
TASK / MODEL / VERSION:
HARDWARE / OS:
PYTHON / PACKAGE VERSIONS:
BACKEND / DEVICE / PRECISION:
PREPROCESS / POSTPROCESS SETTINGS:
FIXED IMAGE SET (IDs, count, dimensions, formats):
COLD-START RUN (include model load where applicable):
WARM RUN 1:
WARM RUN 2:
WARM RUN 3:
MEDIAN WARM TIME:
TOTAL TIME / PER-IMAGE TIME / THROUGHPUT:
PEAK PROCESS RAM:
GPU MEMORY (method or not measurable):
FAILURES / SKIPPED IMAGES:
DEVIATIONS / LIMITATIONS:
```

---

# Template 9 — Change request

```text
CHANGE REQUEST ID:
TASK ID:
REQUESTED BY:
CHANGE:
WHY APPROVED PLAN IS INSUFFICIENT:
AFFECTED MODULES / DEPENDENCIES:
SCOPE / QUALITY / PERFORMANCE / LICENSING / PRIVACY IMPACT:
OPTIONS:
RECOMMENDATION:
OWNER DECISION: Pending / Approved / Rejected
DATE:
```

## Logging rules

1. Only the owner may set a decision to `APPROVED`, accept a milestone or lower a High finding/risk class.
2. Preserve original Claude reviews and High DeepSeek findings in the relevant task packet; do not replace them with paraphrases.
3. Record source URLs and dates for licence and provider-term checks.
4. Keep decision records append-only where practical; supersede instead of silently rewriting.
5. Never store credentials, private client images or unnecessary personal information in council logs.
6. Update `CURRENT_STATE.md` after verified state changes, not merely after proposed work.
7. Stop the Qwen–DeepSeek correction loop after two rounds and escalate unresolved failures to the owner.
