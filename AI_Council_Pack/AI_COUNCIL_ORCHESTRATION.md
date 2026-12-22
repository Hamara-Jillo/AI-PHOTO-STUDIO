# AI Photography Studio — Council Orchestration Protocol

**Status:** APPROVED by project owner on 2026-12-14  
**Collaboration:** Rotational  
**Primary repository implementer:** Qwen Coder (GitHub repository access; distinct from the separate Qwen service)  
**Local checkout operator:** Copilot (Windows working directory and local test execution)  
**Joint technical recommendation:** ChatGPT + Claude, sequential and evidence-backed  
**Final acceptance:** Project owner; ChatGPT coordinates the review  
**Ultimate authority:** Project owner

## 1. Purpose and authority

The council is a sequential engineering workflow for using six AI services efficiently without allowing them to change the product direction or approve their own work. It is not a democracy and does not use majority voting. Each model contributes its assigned expertise; evidence, repeatable tests and explicit owner decisions determine outcomes.

The six services do not automatically share sessions. The owner or coordinator must relay each handover. No model may claim another model has agreed unless that model's actual response was supplied and considered.

### Binding rules

- The project owner retains final authority over product direction, scope, architecture, risk acceptance and milestone acceptance.
- Qwen Coder is the primary implementation engineer for owner-approved repository tasks and has GitHub repository access. This means the repository-connected Qwen Coder agent, not the separate Qwen service.
- Copilot operates the local Windows checkout, including local-only/untracked files and local command/test execution.
- ChatGPT and Claude jointly develop technical recommendations through sequential review. Their original outputs and disagreements must remain visible.
- DeepSeek has no repository or local-checkout access; it may only review artifacts explicitly supplied to it and cannot independently verify implementation.
- Gemini performs visual QA when visual artifacts exist.
- Grok challenges product assumptions and explores alternatives; its ideas do not enter the roadmap without approval.
- Every material task must have a task ID, approved scope, acceptance criteria, handover record and outcome.
- No two AIs may edit the same working tree concurrently. Separate worktrees/branches require explicit assignment and an integration owner.
- Distinguish **proposed**, **owner-approved**, **implemented**, **tested**, **accepted** and **released**. These states are not interchangeable.

## 2. Gate 0 — repository safety and rollback baseline

**Gate 0 is a mandatory prerequisite to code implementation.** Read-only inspection and planning may occur before it. No AI may modify application code, perform broad refactoring, run destructive cleanup or begin a feature implementation until Gate 0 passes.

For the initial project setup, Gate 0 is Task `COUNCIL-2026-002` and is explicitly authorized by the owner's approval dated 2026-12-14.

### Gate 0 checklist

1. Locate and verify the actual project repository. Do not assume the historical path or directory tree is current.
2. Inspect the existing Git state, current branch, latest commits, remotes, uncommitted changes and `.gitignore`. Do not overwrite or reinitialize an existing repository.
3. Create a restorable backup before changing Git configuration or staging files. Record its location and what it includes/excludes.
4. Review untracked and modified files. Never blindly stage everything.
5. Ensure secrets (`.env`, API keys, credentials), private/client photographs, generated outputs, caches, temporary files, virtual environments and large model weights are excluded unless there is an explicit, justified, owner-approved versioning decision. Track source code, dependency manifests and configuration templates as appropriate.
6. If the repository has no Git history, initialize Git and create an initial baseline commit after reviewing the staged file list. If Git already exists, preserve its history and create a baseline commit only for intentionally reviewed changes; if it is already clean, tag the verified baseline commit rather than manufacturing a needless commit.
7. Create an annotated baseline tag, for example `baseline/pre-photo-studio-pivot-2026-12-14`, adjusted if an existing tag or repository convention conflicts.
8. Create a dedicated task branch for the next task, following `task/<TASK-ID>` naming unless the repository already has an established convention.
9. Verify the final commit hash, tag target, active branch and clean working-tree status. Do not push to a remote unless separately approved.
10. Report commands run, files included/excluded, backup location, commit hash, tag, branch and any unresolved concern.

**Gate 0 passes only when** a restorable backup is recorded, a verified baseline commit and tag exist, a task branch exists, sensitive/large files have been reviewed, and the working tree is in the reported state. If any condition cannot be met safely, stop and escalate. Never use `git reset --hard`, `git clean -fdx`, force-push or history rewriting as a shortcut.

For every subsequent code task, confirm the baseline still exists and create one isolated branch per task before Qwen Coder edits. Qwen Coder verifies the GitHub repository/branch context; Copilot verifies the corresponding local Windows checkout before local commands or tests. A task branch does not replace Gate A approval.

## 3. Standard rotation and owner gates

For a substantial feature, the default rotation is:

**ChatGPT task framing → Grok product challenge → Claude independent review → ChatGPT reconciliation (with Claude review verbatim) → Owner Gate A → Gate 0/task-branch check → Qwen Coder repository implementation → Copilot local verification/QA → DeepSeek desk review of supplied evidence (optional, where useful) → Gemini visual QA (when applicable) → Claude final audit (when triggered) → ChatGPT final synthesis → Owner Gate B.**

The initial Git baseline is established first as Task `COUNCIL-2026-002`. After that, the Gate 0 check for each task consists of verifying the baseline and creating the task branch.

### Stage 1 — ChatGPT: task framing

Create or update `ACTIVE_TASK.md`. Include:

- Problem and intended photographer value.
- In-scope work and explicit non-goals.
- Existing components to inspect (mark unverified until inspected).
- Constraints, alternatives, unknowns and evidence needed.
- Acceptance criteria and test plan.
- Initial risk class: Low, Medium or High, with reasons.
- Exact Grok and Claude review requests.

Do not start implementation or represent a recommendation as approved.

### Stage 2 — Grok: product challenge

Grok receives the same task brief and returns no more than three useful alternatives, the strongest counterargument, any unverified market assumptions and one low-cost validation experiment. Grok cannot change scope or roadmap.

### Stage 3 — Claude: independent technical review

Claude receives the original task brief and Grok note. It forms an independent assessment covering feasibility, architecture fit, model/library choices, performance, licensing, privacy, failure modes and testability. Claude must identify findings with severity, supporting evidence, proposed fix and rationale. Claude must not merely paraphrase ChatGPT.

### Stage 4 — ChatGPT/Claude reconciliation and transparency packet

ChatGPT receives Claude's actual review, not a summary alone. The Gate A packet must preserve:

1. Claude's full original review verbatim (unaltered; attach or paste the actual response).
2. ChatGPT's reconciliation, clearly separated from Claude's words.
3. Areas of agreement and disagreement, with disputed claims stated precisely.
4. Which claims need documentation, repository inspection or experiments.
5. Claude's response to the reconciliation if Claude disputes a material interpretation. One rebuttal round is the default; unresolved issues are shown to the owner rather than debated indefinitely.
6. Risk classification, proposed fixes, unresolved items and the explicit approval request.

A paraphrase is not a substitute for the original review. No AI may silently omit, soften or downgrade a finding. Any **High** finding from Claude or DeepSeek must be shown to the owner in its original wording/evidence. Only the owner may lower a High finding, and the reason must be recorded in `DECISION_LOG.md` or the task record.

### Gate A — owner design approval

Before substantial implementation, the owner approves or rejects:

- Task scope and non-goals.
- Architecture, model, runtime and library choices with material consequences.
- New dependencies and model downloads, including the required four-part licence note.
- Data flows, privacy controls and external services.
- Risk level and any High findings or explicit risk acceptance.
- Acceptance criteria, tests and benchmark method.

If licensing, privacy or other required evidence is unknown, the relevant dependency/model/data flow is not approved. Qwen Coder may perform only the specific safe investigation the owner authorizes; no production integration proceeds.

### Gate 0/task branch check before Qwen Coder edits

Qwen Coder verifies the GitHub repository baseline, target branch and repository state it can access. Copilot verifies the actual local Windows checkout, working-tree state and task branch before local execution. If the required state cannot be verified, stop and report the limitation. No code edits before this check.

### Stage 5 — Qwen Coder: implementation

Qwen Coder implements only the approved scope in the GitHub repository it can access. It must inspect that repository before editing, preserve existing behaviour unless explicitly changed, add tests and documentation, report exact files/commands/results from its actual environment and raise a change request if the approved plan proves inadequate. It must not claim access to local-only or untracked files unless they are supplied or made available in the repository. Qwen Coder must not silently add dependencies, download models, alter data flows or broaden scope.

### Stage 6 — Copilot: local checkout verification and QA

Copilot inspects the actual local Windows checkout, including files that are untracked or not yet present in GitHub. It verifies the relevant branch/HEAD/status, reviews the actual changed files, runs the authorized local tests and reports exact commands, results, side effects and limitations. Copilot does not change scope or self-approve the milestone.

#### Correction-round limit

The Qwen Coder → Copilot correction loop is limited to **two correction rounds per task** after the initial implementation. Each round must have a focused defect list and a retest result. If acceptance criteria still fail after two rounds, stop the loop and escalate to the owner with evidence, options and remaining risk. Do not continue consuming tokens in an unbounded cycle or silently expand scope.

### Stage 6A — DeepSeek: optional desk-based review (no repository access)

DeepSeek may challenge the complete code, diff, logs and test evidence explicitly supplied to it. It may identify logical gaps and propose additional tests, but it cannot inspect the repository, run local tests or independently verify the checkout. Missing source or execution evidence must be marked BLOCKED / NOT VERIFIED. DeepSeek's review supplements but does not replace Copilot's local verification.

### Stage 7 — Gemini: visual QA

For image, mask, preview or UI tasks, Gemini evaluates supplied permission-cleared samples and reports visible findings with sample identifiers, severity and confidence. For non-visual tasks, record **N/A — no meaningful visual artifact** and explain briefly. Gemini does not certify code correctness, privacy terms or performance from visual evidence.

### Stage 8 — Claude final audit (fixed triggers)

Claude final audit is **mandatory** whenever one or more triggers below applies. It is not left to an AI's informal judgment. If no trigger applies, Claude may be marked N/A with the relevant checklist recorded.

| Fixed audit trigger | Examples |
|---|---|
| Image-processing algorithm or pixel-output change | Retouching, segmentation, masks, colour processing, background removal, alpha, resize, sharpening, blur, inpainting, rendering, compression or output metadata behaviour |
| Model/runtime/dependency change | Adding/replacing a model, weights, inference backend, runtime, significant package dependency or model-loading path |
| RAW and colour pipeline change | RAW decoding, demosaicing, colour profiles, bit depth, working colour space, export profiles or format conversion |
| Batch/data integrity/performance change | Queueing, concurrency, caching, retries, file association, project storage or export orchestration where data loss, corruption or materially different performance is possible |
| External data flow or privacy change | Network calls, cloud APIs, telemetry, uploads, remote storage or any movement of image/client data outside the local application |
| Security, identity or access change | Credentials, secrets, authentication, update mechanism, permissions or local data protection |
| Persistence or architecture change | Database/schema migration, broad refactor, destructive data migration, removing existing functionality or changing core module boundaries |
| Commercial distribution/licensing change | Installer/packaging, redistribution, model bundling, licence obligations or commercial-use claims |

The risk class and audit trigger are separate. For example, a contained image-processing function may be Medium risk but still triggers Claude's final audit. ChatGPT assigns the initial risk class in the task brief. Any reviewer may raise it. **Only the owner may lower it**, with the rationale recorded.

### Stage 9 — ChatGPT final synthesis

ChatGPT combines Qwen Coder's repository implementation handover, Copilot's local verification, any optional DeepSeek desk review, Gemini's visual report and Claude's audit. Include original high-severity findings and do not hide disagreements. Recommend: Accept for owner review / Return to Qwen Coder / Partially complete / Blocked.

### Gate B — owner acceptance

The owner decides whether the task is accepted, returned, partially accepted with limitations or blocked. No AI may mark a milestone accepted or released without explicit owner approval. After the decision, update `CURRENT_STATE.md`, `ACTIVE_TASK.md` and `DECISION_LOG.md` as appropriate.

## 4. Privacy and external AI use

The default is local-first. Until a provider's current plan-specific data terms have been verified and logged:

- Use only synthetic or owner-owned test photographs for external AI image review.
- Strip EXIF, GPS, IPTC, XMP and other identifying metadata before any approved external image upload.
- Do not send client photographs to any external AI provider.
- Client photographs may be used in the local application only where the photographer has the appropriate permission and the project owner authorizes the test.

Client photographs remain blocked from third-party AI services until **both** conditions are met: (1) current terms for that exact provider and plan are checked and logged (including retention, training use, human review, deletion controls and relevant settings), and (2) written permission/consent covering that external processing exists. The owner must also explicitly authorize the specific use. A free tier must not be assumed private or excluded from training by default.

Record provider, plan/tier, terms URL, verification date, relevant settings and approval status in the task privacy note. Do not put private images or personal information into shared handover documents.

## 5. Licensing gate for dependencies and models

Before Gate A approves a new dependency or model download, attach a four-part licence note:

1. **Code licence:** repository/package licence, version and obligations.
2. **Weights licence:** exact pretrained-weight licence and restrictions.
3. **Dataset provenance/licence:** known training-data source, licence/consent basis and any restrictions or unknowns.
4. **Redistribution/commercial use:** whether the application may bundle, distribute, modify or commercially use the code and weights, including attribution, source disclosure, field-of-use and downstream restrictions.

Record source URLs, version/commit, date checked and status (`Confirmed`, `Restricted`, or `Unknown`). `Unknown` is not approval. Do not download/integrate a model or dependency for the product until the required licence note is complete and the owner approves it. Do not infer weight or dataset rights from the code repository's licence.

## 6. Risk classification and fixed audit logic

### Risk classes

- **Low:** documentation, labels or isolated presentation-only changes with no behavioural, data, dependency, security or image-output impact.
- **Medium:** bounded code/features with limited blast radius and no High trigger. A contained image-processing function may be Medium but still requires Claude audit under the fixed trigger table.
- **High:** architectural or inference-backend changes; model/dependency integration; RAW/colour pipeline changes; schema/data migrations; destructive changes; client-data/external processing; security/credential changes; commercial distribution/licensing issues; or any task where failure could corrupt or expose user/client data.

ChatGPT assigns the initial class; any council reviewer may raise it; only the owner may lower it. Record every change to classification and the reason. A High class requires full rotation, Gate A, Gate 0/task-branch verification, mandatory Claude audit, explicit QA and Gate B.

### Mandatory review vs. risk class

A fixed audit trigger always requires Claude's audit, even when the overall task class is Medium. This removes the earlier ambiguity about image-processing functions versus image-processing algorithms.

## 7. Benchmark protocol

Any performance claim must be supported by a reproducible benchmark using:

- The same fixed, permission-cleared image set and identical image dimensions/settings for compared configurations.
- Exact hardware, OS, Python/package versions, model/version, backend, device, precision and preprocessing/postprocessing settings.
- One separately reported cold-start measurement (including model-load time where applicable).
- Three measured warm runs on the same dataset after any stated warm-up. Report all three and the median; do not report only the best run.
- Total time, per-image time/throughput and peak process RAM. Report GPU memory only if a reliable measurement is available; otherwise state that it was not measured.
- Any failures, skipped images, thermal/power conditions or deviations from the protocol.

The recorded historical BiRefNet timings are not comparable proof by themselves. Re-run the baseline under the same protocol before claiming a speedup or extrapolating to new models. Target-machine benchmarks must identify the Intel Core i5-1145G7, 16 GB RAM and Iris Xe when that remains the active hardware.

## 8. Lightweight tasks and rotational discipline

| Task | Required path |
|---|---|
| Major feature/model/architecture change | Full rotation, Gate A, Gate 0/branch check, fixed Claude audit when triggered, Gate B |
| Medium multi-module change | ChatGPT → Grok → Claude → reconciliation → owner approval → Gate 0/branch check → Qwen Coder → Copilot → DeepSeek desk review if useful → Gemini if visual → Claude if trigger applies → ChatGPT → owner |
| Small isolated non-risky fix | Concise task brief → Gate 0/branch check → Qwen Coder → Copilot local verification → Gemini N/A if non-visual → ChatGPT; DeepSeek desk review optional; mark Grok/Claude N/A with reason if no trigger |
| Research-only task | ChatGPT → Grok → Claude → reconciliation → owner decision; no implementation |
| Privacy/licensing/model evaluation | Full relevant review; privacy and four-part licence notes before external sharing/download/integration |

A stage may be marked N/A only with a reason. Do not create empty reviews merely to satisfy a checklist.

## 9. Disagreement, source of truth and token discipline

- Do not use majority vote.
- Preserve original Claude and any supplied DeepSeek desk-review findings where severity is High; attach exact evidence in Gate A/final packets. Do not label DeepSeek findings as repository-verified.
- Separate facts, assumptions, preferences and proposals.
- Test disputable technical claims when feasible.
- Source-of-truth order: latest explicit owner decision; approved `DECISION_LOG.md`; project charter; verified `CURRENT_STATE.md`; approved `ACTIVE_TASK.md`; AI recommendations.
- Use task-specific excerpts, not the entire project history, for routine work.
- The owner relays outputs between AI services; no automatic cross-provider communication is assumed.

## 10. Required task handover

```text
PROJECT: AI Photography Studio
TASK ID / TITLE:
CURRENT MILESTONE:
STATUS:
OWNER-APPROVED SCOPE:
RISK CLASS (Low / Medium / High) AND REASON:
AUDIT TRIGGERS PRESENT / ABSENT:
GATE 0 STATUS (backup, baseline commit/tag, task branch, clean/known worktree):
GATE A STATUS:
FOUR-PART LICENCE NOTE (if applicable):
PRIVACY / DATA-FLOW NOTE (if applicable):
FILES / SOURCES INSPECTED OR CHANGED:
TESTS / BENCHMARKS / EVIDENCE:
CLAUDE ORIGINAL REVIEW (verbatim attachment/reference):
CHATGPT RECONCILIATION:
HIGH-SEVERITY FINDINGS AND OWNER VISIBILITY:
CORRECTION ROUND (0 / 1 / 2):
UNRESOLVED ISSUES:
DECISIONS REQUIRED FROM OWNER:
NEXT ROLE:
EXACT REQUEST TO NEXT ROLE:
```

## 11. Release evidence

Before the owner is asked to accept work, include exact code changes, commands and test results, unrun tests, visual evidence where relevant, reproducible performance measurements where claimed, licence/privacy records where applicable, rollback notes, unresolved High findings and the correction-round count. A passing unit test does not prove professional image quality; visual inspection does not prove code correctness, licence rights or performance.
