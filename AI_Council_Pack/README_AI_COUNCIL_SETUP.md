# AI Photography Studio — AI Council Setup

**Status:** Owner-approved operating framework (2026-12-14).  
**Immediate active task:** `COUNCIL-2026-002` — establish the Git baseline.

## 1. Purpose

This pack defines a rotational AI Engineering Council using the owner's available AI subscriptions while preserving human decision authority, repository safety, privacy, licensing checks and independent QA.

## 2. Owner-approved council configuration

- **Collaboration:** Rotational, with task-specific handovers.
- **Primary implementation:** Qwen.
- **Joint technical recommendations:** ChatGPT + Claude through sequential review and reconciliation; original Claude findings remain visible.
- **QA:** DeepSeek independently verifies implementation; Gemini reviews visual artifacts; Claude performs a final audit when fixed triggers apply; Grok challenges product assumptions.
- **Shared memory:** `CURRENT_STATE.md`, `ACTIVE_TASK.md`, `DECISION_LOG.md` and handover templates.
- **Final authority:** The project owner. A model recommendation or majority view is never owner approval.

## 3. Approved governance controls

1. **Gate 0:** Backup, verified Git baseline commit/tag, reviewed `.gitignore` and one task branch before code edits.
2. **Gate A:** Owner approves scope, architecture, dependencies/models, privacy, risk and acceptance criteria. New dependencies/model downloads require a four-part licence note before approval.
3. **Implementation:** Qwen works only within the approved scope.
4. **QA/audit:** DeepSeek tests; Gemini performs visual review where applicable; Claude performs final audit when fixed triggers apply. Qwen–DeepSeek correction loop is capped at two rounds.
5. **Gate B:** Owner decides accept, return, partial accept or block.

Risk classification is separate from audit triggers. ChatGPT assigns the initial risk; any reviewer can raise it; only the owner can lower it. See `AI_COUNCIL_ORCHESTRATION.md` for the deterministic audit trigger list.

## 4. Privacy rule

Use synthetic or owner-owned test photographs for external AI image review until exact provider/plan terms have been verified and logged. Strip EXIF, GPS, IPTC, XMP and identifying metadata before any approved upload. Client photos remain blocked from third-party AI until current provider/plan terms are checked and logged, written permission/consent exists and the owner authorizes that specific use. Do not assume a free tier is private or excludes training.

## 5. Files in this pack

| File | Purpose |
|---|---|
| `AI_PHOTOGRAPHY_STUDIO_PROJECT_CHARTER.md` | Mission, scope, roadmap, technical constraints and product handover. |
| `AI_SESSION_INSTRUCTIONS.md` | Binding global rules for every AI session. |
| `AI_COUNCIL_ROLES.md` | Individual model responsibilities and boundaries. |
| `AI_COUNCIL_ORCHESTRATION.md` | Gates, rotational sequence, audit triggers and operating rules. |
| `AI_COUNCIL_PROMPTS.md` | Copy-ready prompts for each role. |
| `AI_COUNCIL_LOG_TEMPLATES.md` | Task, review, QA, handover and decision templates. |
| `CURRENT_STATE.md` | Verified status and blockers; update after work. |
| `ACTIVE_TASK.md` | Current approved assignment. |
| `DECISION_LOG.md` | Append-only owner-approved decisions. |
| `GOVERNANCE_REVIEW_REGISTER.md` | Claude's six relayed findings, approvals and implementation mapping. |

## 6. Installation

Copy these files into the project's `AI_CONTEXT/` directory. Keep source code, model files and project images outside this folder. Commit council documents to Git only after Gate 0 file review; do not commit secrets, private photographs, large model weights or generated output by default.

## 7. Token-efficient session startup

Do not send every document to every model for every task.

For a new session, provide:

- `AI_SESSION_INSTRUCTIONS.md`.
- The assigned role from `AI_COUNCIL_ROLES.md`.
- The current task packet from `ACTIVE_TASK.md`.
- Relevant approved decisions and a concise `CURRENT_STATE.md` excerpt.
- The original handover from the previous AI.

For major architecture/model work, also provide the relevant charter section and orchestration rules. Preserve Claude's verbatim review in any Gate A packet. Pass only permission-cleared images to Gemini or other external services.

## 8. Immediate next step

Qwen must complete `COUNCIL-2026-002`: inspect the actual repository, create a restorable backup, establish or verify the baseline commit and annotated tag, create a dedicated task branch, verify `.gitignore` and report evidence. DeepSeek checks the report. The owner decides Gate B. The Facial Intelligence POC remains queued and must receive its own Gate A approval after Gate 0 passes.

## 9. Limitations

The six AI platforms do not automatically share memory or communicate. The owner/coordinator relays handovers. This pack is a human-operated workflow, not an automated multi-agent runtime. Free-tier capabilities and terms may change; verify them when relevant.
