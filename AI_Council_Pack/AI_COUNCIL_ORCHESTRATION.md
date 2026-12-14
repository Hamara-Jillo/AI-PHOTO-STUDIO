# AI Photography Studio — Council Orchestration Protocol

**Status:** Proposed operating protocol for owner approval  
**Selected collaboration mode:** Rotational  
**Primary implementer:** Qwen  
**Technical coordination:** ChatGPT + Claude jointly  
**Final review partnership:** Project owner + primary ChatGPT collaboration  
**Ultimate approval:** Project owner

## 1. Operating model

The council works as a sequential engineering pipeline. Each AI performs a distinct role, returns a structured handover and passes the same task packet plus its findings to the next role.

The council is not a democracy. A majority vote does not determine architecture or product direction. Decisions are based on evidence, tests and trade-offs. The project owner and primary ChatGPT collaboration conduct the final review; the owner has ultimate approval authority. Claude contributes the independent technical challenge and joint recommendation, not a separate approval.

### Non-negotiable rules

- The owner approves scope and consequential technical decisions.
- Qwen is the primary implementer for approved tasks.
- ChatGPT and Claude jointly recommend technical direction; neither can approve on the owner's behalf.
- DeepSeek verifies implementation; Qwen does not self-certify.
- Gemini reviews visual outputs when a task produces images, masks or UI changes.
- No two AIs edit the same working tree concurrently unless the owner explicitly establishes separate branches/worktrees and assigns integration responsibility.
- Each handoff must contain the task, current state, decisions, changed files (if any), evidence and unresolved items.
- The council must distinguish **proposed**, **approved**, **implemented**, **tested** and **accepted** states.

---

## 2. Fixed rotation for a substantial feature or milestone

The default rotation is:

**ChatGPT → Grok → Claude → ChatGPT synthesis → Owner Gate A → Qwen → DeepSeek → Gemini → Claude review (risk-based) → ChatGPT synthesis → Owner Gate B**

The fixed rotation is sequential. Do not run all models simultaneously on the same task. The owner relays the handover from one service to the next.

### Stage 0 — Owner defines the need

The owner describes the outcome or problem. ChatGPT clarifies it using existing project context and opens an `ACTIVE_TASK.md` record.

### Stage 1 — ChatGPT: frame the task

Deliver:

- Problem statement and user value.
- Scope and explicit non-goals.
- Existing project components to inspect or reuse.
- Proposed options and initial recommendation.
- Risks, unknowns and required research.
- Acceptance criteria and test evidence required.
- Exact question for Grok and Claude.

Do not write a large implementation at this stage.

### Stage 2 — Grok: product and alternative exploration

Grok receives the same task brief and is asked to:

- Challenge whether the feature solves a real photographer problem.
- Identify a simpler or more differentiated alternative.
- Give up to three practical ideas.
- Identify the strongest objection and a cheap validation experiment.

Grok's ideas are options, not roadmap changes. If it has no meaningful contribution, it must say so briefly.

### Stage 3 — Claude: independent engineering review

Claude receives the original task brief and Grok's note, but should form an independent technical judgment. It reviews:

- Feasibility and architecture fit.
- Model/library options and licensing concerns.
- Failure modes and data flow.
- Performance implications on the documented Intel hardware.
- Scope, maintainability and testability.

Claude should state whether it agrees with ChatGPT's initial recommendation, disagrees or proposes an alternative. It must give reasons and evidence needs.

### Stage 4 — ChatGPT + Claude technical reconciliation

ChatGPT receives Claude's actual review and Grok's note. It prepares a reconciliation that includes:

- Areas of agreement.
- Areas of disagreement.
- Which claims can be verified through documentation, code inspection or experiments.
- Recommended option and why.
- Alternatives rejected and reasons.
- Risks that remain.
- Exact approval request for the owner.

Do not describe this as direct ChatGPT–Claude communication. It is a documented sequential review.

### Stage 5 — Owner Gate A: approve design before implementation

The owner approves, rejects or requests revision of:

- Feature scope.
- Architecture/model/library choices with material consequences.
- New dependencies or large model downloads.
- Data/privacy implications.
- Acceptance criteria.

**Qwen must not begin substantial implementation until Gate A is approved.** Small reversible investigation or a prototype explicitly requested by the owner may proceed without treating it as production approval.

### Stage 6 — Qwen: implement

Qwen receives the approved design, acceptance criteria, current repository state and relevant files. It must:

- Inspect before editing.
- Implement only the approved scope.
- Preserve existing behaviour unless a change is approved.
- Add tests and documentation.
- Record files changed and commands actually run.
- Produce an implementation handover for DeepSeek.

If a material issue requires changing the approved design, Qwen pauses and raises a change request instead of silently improvising.

### Stage 7 — DeepSeek: technical QA

DeepSeek receives the approved acceptance criteria, Qwen's handover, changed files and test results. It independently checks:

- Functional behaviour and edge cases.
- Error handling and failure recovery.
- Image integrity and metadata where applicable.
- Regression risks and test completeness.
- Resource use and performance evidence where applicable.

DeepSeek returns a severity-ranked QA report. If defects are found, Qwen receives the reproduction steps and makes a focused correction, then DeepSeek retests. This correction loop continues until the agreed criteria pass or the task is marked blocked/partially complete.

### Stage 8 — Gemini: visual QA

Gemini inspects actual output images, masks, previews or UI screenshots when the task has a visual result.

For a non-visual task, Gemini must return **N/A — no meaningful visual artifact** with a short reason. This preserves the rotational record without wasting tokens on irrelevant image review.

For image/retouching work, provide representative originals and outputs with permission. Gemini reports visible defects, not code correctness.

### Stage 9 — Claude: risk-based final audit

Claude performs a focused final review for substantial changes, model integrations, architecture changes, image-processing algorithms, security/privacy changes or new dependencies. For a trivial low-risk patch, record this stage as **N/A — low-risk change**, with a reason.

### Stage 10 — ChatGPT: final synthesis and owner handover

ChatGPT combines Qwen's implementation record, DeepSeek's QA report, Gemini's visual report and Claude's audit. It identifies any disagreement and recommends one of:

- Accept for owner review.
- Return to implementation.
- Partially accept with documented limitations.
- Block pending a decision or missing evidence.

### Stage 11 — Owner Gate B: accept the result

The owner decides whether the work is accepted, needs correction, or remains incomplete. No AI may mark a milestone owner-accepted without that approval.

After acceptance, update `CURRENT_STATE.md` and append the decision/result to `DECISION_LOG.md`.

---

## 3. Lightweight tasks and rotation discipline

The owner selected a rotational process, but not every small task deserves full-length reports from six models. Preserve the role order while scaling the depth of each handoff:

| Task size | Rotation treatment |
|---|---|
| Major feature, model integration, architecture change | Full rotation and both owner approval gates. |
| Medium change across several modules | ChatGPT brief → Grok short challenge → Claude review → owner approval → Qwen → DeepSeek → Gemini if visual → ChatGPT result. Claude final audit if risk warrants. |
| Small isolated bug fix | ChatGPT or owner provides concise task → Qwen → DeepSeek → Gemini N/A if non-visual → ChatGPT result. Grok and Claude receive explicit N/A entries unless the fix exposes a design risk. |
| Research-only task | ChatGPT frame → Grok alternatives → Claude technical review → ChatGPT synthesis → owner decision. No Qwen implementation until separately approved. |

A stage may be marked **N/A** only when its role is genuinely irrelevant or the task is low-risk. State the reason. Do not silently skip an AI and pretend the rotation occurred.

---

## 4. Task risk levels and approval requirements

### Low risk

Examples: typo fix, isolated UI label change, unit test addition, documentation correction.

- Owner or ChatGPT may assign directly to Qwen.
- DeepSeek verifies the change where code is affected.
- No design gate needed if the task is clearly scoped and reversible.

### Medium risk

Examples: new editing control, service module, image-processing function, batch workflow change.

- Use the defined rotational review in compact form.
- Owner approves approach before implementation.
- DeepSeek tests; Gemini reviews when visual output changes.

### High risk

Examples: changing the model/inference backend, schema/database migration, major architecture changes, RAW workflow, client-data handling, cloud dependency, commercial model integration, deletion or migration of existing functionality.

- Full rotation is mandatory.
- Gate A approval is mandatory.
- Claude performs a final audit.
- DeepSeek tests with explicit rollback/failure cases.
- Gate B approval is mandatory before release/merge/distribution.

---

## 5. Handoff packet standard

Every AI-to-AI handoff must contain these fields:

```text
PROJECT: AI Photography Studio
TASK ID:
TASK TITLE:
CURRENT MILESTONE:
TASK STATUS: Proposed / Approved / In progress / Implemented / QA failed / QA passed / Accepted / Blocked
OWNER-APPROVED SCOPE:
RELEVANT PROJECT FACTS:
FILES TO INSPECT OR CHANGED FILES:
PREVIOUS AI'S FINDINGS:
DECISIONS ALREADY APPROVED:
OPEN QUESTIONS / RISKS:
NEXT AI ROLE:
EXACT REQUEST TO NEXT AI:
REQUIRED OUTPUT FORMAT:
```

Relay only the needed context. Do not make every model read the entire discussion history. The charter is stable context; `CURRENT_STATE.md` is the changing implementation snapshot; `ACTIVE_TASK.md` is the task-specific context.

---

## 6. Source-of-truth hierarchy

When documents or AI outputs disagree, use this order:

1. Latest explicit owner decision.
2. `DECISION_LOG.md` entries marked **APPROVED**.
3. `AI_PHOTOGRAPHY_STUDIO_PROJECT_CHARTER.md`.
4. `CURRENT_STATE.md` for verified implementation status.
5. `ACTIVE_TASK.md` for the current approved task scope.
6. AI recommendations, research notes and unapproved proposals.

An AI suggestion is never an approved decision solely because it appears in a handover.

If the charter is stale compared with the actual repository, report the discrepancy and ask for or propose an owner-approved update. Do not silently rewrite historical facts.

---

## 7. Disagreement protocol

Do not resolve disagreements by counting how many models support each option.

For every material disagreement:

1. State the disputed claim precisely.
2. Separate factual questions from preferences and assumptions.
3. Request supporting evidence or a reproducible test.
4. Prefer an experiment on the target hardware/test set when feasible.
5. Compare quality, performance, complexity, licensing, privacy and maintainability.
6. ChatGPT synthesizes the evidence with Claude's independent position.
7. The owner decides if the trade-off remains material.

Use this format:

| Question | Position A | Position B | Evidence needed | Recommended resolution |
|---|---|---|---|---|

---

## 8. Token and context budget rules

- Do not repeat the full project charter in every handoff.
- Use the same task ID across all AI sessions for one task.
- Pass changed files or focused excerpts, not entire source trees, unless needed.
- Ask each AI one role-specific question; avoid generic prompts like “review everything.”
- Ask Grok for concise ideas, Claude for high-value review, Qwen for implementation, DeepSeek for tests and Gemini for visuals.
- Do not ask multiple AIs to independently implement the same feature.
- Do not send large client photo sets to multiple external AI services. Select a small, permission-cleared visual sample and respect the privacy policy.
- Ask the AI to state what it could not inspect or execute.

---

## 9. Minimum release evidence

Before a change is recommended for acceptance, the handover should identify:

- Exact code changes.
- Exact test commands and outcomes.
- Any unrun tests and why.
- Representative visual evidence if image output is affected.
- Performance measurements if performance is claimed.
- Model/library versions and licence status if new components are introduced.
- Known limitations and rollback/recovery notes for material changes.
- Open decisions requiring owner input.

A valid file output does not prove professional image quality. A successful unit test does not prove user acceptance. Keep those claims separate.
