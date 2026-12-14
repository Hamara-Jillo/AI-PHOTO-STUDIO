# AI Photography Studio — AI Council Setup

**Status:** Council configuration selected by the owner; detailed operating protocol prepared for approval.  
**Date:** 13 December 2026

## 1. What this pack is

This pack establishes a rotational AI Engineering Council for the AI Photography Studio project. It is designed to use the owner's available free AI subscriptions efficiently while keeping product, architecture and release decisions under human control.

The pack supplements the project charter. It does not replace the charter or authorize a change to the product mission.

## 2. Owner-selected council configuration

The following choices have been explicitly selected by the owner:

- **Collaboration:** Rotational. Work moves through assigned AI roles in a defined sequence rather than asking every model to solve the same task independently.
- **Primary implementation:** Qwen.
- **Technical coordination:** ChatGPT and Claude jointly develop and challenge technical recommendations.
- **Shared memory:** Maintain a current-state handover and decision log.
- **Final review partnership:** The project owner and primary ChatGPT collaboration evaluate the council output and make the final recommendation. The owner retains ultimate approval authority. Claude contributes the joint technical recommendation but is not an independent approver.

The exact gates, review sequence and document templates in this pack are the proposed operating details and are presented for the owner's approval.

## 3. Files in this pack

| File | Purpose |
|---|---|
| `AI_PHOTOGRAPHY_STUDIO_PROJECT_CHARTER.md` | Mission, product scope, current handover facts, roadmap and technical constraints. |
| `AI_SESSION_INSTRUCTIONS.md` | Rules that apply to every AI session. |
| `AI_COUNCIL_ROLES.md` | Responsibilities, boundaries and efficient use of each AI. |
| `AI_COUNCIL_ORCHESTRATION.md` | Rotational workflow, approval gates, handoffs and conflict resolution. |
| `AI_COUNCIL_PROMPTS.md` | Copy-and-paste prompts for starting and handing off work to each model. |
| `AI_COUNCIL_LOG_TEMPLATES.md` | Templates for active tasks, current state, decisions and completion handovers. |
| `CURRENT_STATE.md` | Initial status snapshot; clearly flags facts that still need repository verification. |
| `ACTIVE_TASK.md` | The current council-setup task, awaiting owner review. |
| `DECISION_LOG.md` | Initial owner-selected council configuration and append-only decision records. |

## 4. Suggested installation into the project

Create or use this folder in the project root:

```text
AI_CONTEXT/
├── AI_PHOTOGRAPHY_STUDIO_PROJECT_CHARTER.md
├── AI_SESSION_INSTRUCTIONS.md
├── AI_COUNCIL_ROLES.md
├── AI_COUNCIL_ORCHESTRATION.md
├── AI_COUNCIL_PROMPTS.md
├── AI_COUNCIL_LOG_TEMPLATES.md
├── CURRENT_STATE.md
├── ACTIVE_TASK.md
└── DECISION_LOG.md
```

Copy the six governance/context documents from this pack into `AI_CONTEXT/`. The pack includes starter copies of `CURRENT_STATE.md`, `ACTIVE_TASK.md` and `DECISION_LOG.md`. Review and maintain these files as work proceeds; use the templates in `AI_COUNCIL_LOG_TEMPLATES.md` when creating future task records.

Keep the actual source code outside `AI_CONTEXT/`. The council documents describe how to work on the source code; they are not a replacement for Git, backups or tests.

## 5. Token-efficient startup

Do not attach every document to every small task. At the beginning of a new AI session, provide:

1. `AI_SESSION_INSTRUCTIONS.md`
2. The assigned AI's role section from `AI_COUNCIL_ROLES.md` (or the full file if convenient)
3. The relevant task packet from `ACTIVE_TASK.md`
4. Only the specific current-state excerpt or source files needed for the task

For a new milestone or a major architectural task, also provide the project charter and the orchestration protocol.

## 6. Important limitation

The six AI services do not automatically share memory or communicate with one another. The owner (or a designated coordinator session) must relay each model's handover to the next model. Never claim that one AI has directly consulted another unless the relevant output was actually provided in that session.

## 7. Approval checklist

Before adopting this pack as the permanent workflow, the owner should approve or amend:

- [ ] The role assignments in `AI_COUNCIL_ROLES.md`.
- [ ] The fixed handoff order and approval gates in `AI_COUNCIL_ORCHESTRATION.md`.
- [ ] The rule that Qwen is the sole primary implementer unless explicitly reassigned.
- [ ] The task handover and decision-log requirements.
- [ ] The prompt templates and level of detail expected from each AI.

The owner may approve the pack as a whole or request changes to individual sections.
