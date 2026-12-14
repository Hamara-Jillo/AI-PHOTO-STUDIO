# Active Council Task

Task ID: COUNCIL-2026-001  
Title: Review and approve the AI Engineering Council operating pack  
Created: 2026-12-13  
Owner: Project owner  
Current role in rotation: ChatGPT — Council Coordinator  
Current status: Awaiting owner review

## Problem and user value

The project owner wants to distribute project work across six free-tier AI services to reduce token usage while maintaining engineering quality and human control. The services do not share memory, so the project needs defined roles, a rotational workflow and persistent handover/decision records.

## Scope

### In scope

- Define roles for ChatGPT, Claude, Qwen, DeepSeek, Gemini and Grok.
- Define the standard rotational handoff order.
- Make Qwen the primary implementation engineer.
- Establish sequential joint ChatGPT–Claude technical recommendations.
- Establish owner approval gates.
- Define reusable prompts, handovers and decision-log templates.

### Explicitly out of scope

- Automatically connecting the six AI services.
- Building an API-based multi-agent orchestrator.
- Changing the product architecture or implementing photo-editing features.
- Assuming the free-tier capabilities or limits will remain static.

## Acceptance criteria

- [ ] Owner approves or amends the role assignments.
- [ ] Owner approves or amends the fixed rotational sequence.
- [ ] Qwen's primary implementation responsibility and approval boundaries are clear.
- [ ] ChatGPT–Claude joint recommendation process is accurately described as sequential, not automatic direct communication.
- [ ] Owner approval gates are clear.
- [ ] Reusable task prompts and handover templates are available.
- [ ] Current-state and decision-log files are ready for ongoing use.

## Council rotation and handovers

| Order | AI / Role | Status | Handover link or summary |
|---|---|---|---|
| 1 | ChatGPT — task frame | Complete | Prepared council pack for owner review |
| 2 | Grok — innovation challenge | Pending owner approval of council process | |
| 3 | Claude — independent review | Pending owner approval of council process | |
| 4 | ChatGPT — technical synthesis | Pending | |
| 5 | Owner — Gate A | Pending | |
| 6 | Qwen — implementation | N/A — this task creates governance documents, not project code | |
| 7 | DeepSeek — QA | N/A — no application code changed | |
| 8 | Gemini — visual QA | N/A — no visual artifact produced | |
| 9 | Claude — final audit | Pending owner approval; optional review of governance docs | |
| 10 | ChatGPT — final synthesis | Complete | Pack and individual files prepared |
| 11 | Owner — Gate B | Pending | |

## Proposed council configuration

- Collaboration: rotational.
- Primary implementation: Qwen.
- Technical coordination: ChatGPT + Claude recommendations through sequential review and reconciliation.
- Final authority: project owner; ChatGPT is the primary coordinator and final synthesis partner.
- Shared documentation: `CURRENT_STATE.md`, `ACTIVE_TASK.md` and `DECISION_LOG.md`.

## Owner decision

Pending. The owner may approve the pack as a whole or request changes to individual documents.
