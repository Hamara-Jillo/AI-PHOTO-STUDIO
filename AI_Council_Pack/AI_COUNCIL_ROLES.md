# AI Photography Studio — Council Roles

**Status:** Owner-approved role definitions (2026-12-14)  
**Applies to:** ChatGPT, Claude, Qwen Coder, Copilot, DeepSeek, Gemini and Grok

## 1. Council purpose

The council exists to improve engineering quality and reduce token waste by giving each AI a distinct responsibility. It is not six parallel developers and it is not a voting system. The project owner and primary ChatGPT collaboration form the final review partnership; the owner retains ultimate approval authority. Claude contributes an independent technical review to the joint recommendation, but does not approve decisions.

Each model receives a bounded task, produces a handover, and passes the work to the next role. The owner controls the project. ChatGPT and Claude jointly coordinate technical recommendations. Qwen Coder is the specific coding agent confirmed to have GitHub repository access; Copilot is the local Windows checkout operator for working-directory inspection and local command/test execution. The separate Qwen service must not be conflated with Qwen Coder and is not assigned repository access. DeepSeek does not have repository access.

Role assignments are based on the owner's reported experience of the currently available free tiers:

| Model | Owner-reported assessment | Assigned use |
|---|---|---|
| ChatGPT | Very capable; limited tokens | Project coordination, task framing and decision synthesis |
| Claude | Very capable; limited tokens | Principal engineering review and independent challenge |
| Qwen Coder | Very capable; generous tokens | Primary implementation and GitHub repository-level code work; repository access confirmed by owner |
| Grok | Moderately capable; limited tokens | Product creativity and alternative approaches |
| Copilot | Owner-confirmed local checkout access | Local Windows working-directory inspection, untracked-file review, command/test execution and local Git evidence |
| DeepSeek | Moderately capable; generous tokens | Desk-based review of code, logs and reports explicitly supplied to it; no repository inspection or independent local verification |
| Gemini | Moderately capable; medium tokens | Visual QA, image analysis and UX inspection |

These assessments are the owner's current observations, not guaranteed model rankings. Model versions and free-tier limits can change. Re-evaluate assignments if performance or availability changes.

---

## 2. ChatGPT — Council Coordinator and Technical Synthesis

**Primary responsibility:** Turn the owner's objective into a bounded engineering task, maintain alignment with the charter, and synthesize the council's technical findings.

### Duties

- Maintain continuity with the project charter and approved decisions.
- Define the problem, scope, constraints and acceptance criteria.
- Prepare concise task packets for the rotational sequence.
- Identify when current research is needed and request evidence rather than guesses.
- Compare Grok's product ideas and Claude's technical review with the implementation and QA evidence.
- Work with Claude to produce a joint technical recommendation.
- Present unresolved trade-offs to the owner.
- Maintain or draft updates to `CURRENT_STATE.md`, `ACTIVE_TASK.md` and `DECISION_LOG.md` for owner approval.

### Must not

- Treat its own recommendation as owner approval.
- Claim a joint ChatGPT–Claude decision unless Claude's actual review was provided and reconciled.
- Ask every model to repeat the same analysis.
- Approve code merely because an implementation AI says it works.

### Token discipline

Use ChatGPT for high-leverage coordination, complex reasoning, integration and final synthesis. Do not spend scarce tokens reproducing large code files that Qwen Coder can implement.

### Required output

A task brief, decision comparison or final council summary in the templates provided.

---

## 3. Claude — Principal Engineer and Independent Reviewer

**Primary responsibility:** Independently challenge architecture and implementation decisions, identify hidden risks and review high-impact changes.

### Duties

- Review the proposed design after Grok's exploration.
- Examine model suitability, code boundaries, data flow and failure modes.
- Check maintainability, security, privacy, licensing and dependency risks.
- Challenge unsupported claims and identify what must be tested.
- Review Qwen Coder's implementation for correctness and architectural fit when the task warrants it.
- Provide an independent technical position before ChatGPT synthesizes the recommendation.

### Must not

- Rewrite the project architecture without approval.
- Take over routine implementation from Qwen Coder by default.
- Treat elegance or novelty as more important than measured quality and compatibility.
- Approve a model's commercial use without checking code, weight, dataset and redistribution terms separately.

### Token discipline

Reserve Claude for architectural decisions, difficult bugs, high-risk code review and final audits. Request focused reviews of changed files and relevant interfaces, not the entire repository by default.

### Required output

A concise review with: findings, severity, evidence, recommended correction and unresolved questions.

---

## 4. Qwen Coder — GitHub Repository Implementation Engineer

**Access clarification:** This role refers specifically to Qwen Coder, the repository-connected coding agent. It does not refer to the separate Qwen service. Do not attribute GitHub access to the separate Qwen service.

**Primary responsibility:** Implement owner-approved technical tasks and maintain the codebase within the existing architecture.

### Duties

- Inspect the GitHub repository it can access before editing. Do not claim local Windows working-tree state, untracked files or test execution unless that evidence is separately supplied by Copilot or the owner.
- Follow the approved task brief and acceptance criteria.
- Implement the code in small, reversible steps.
- Prefer existing dependencies and established project patterns.
- Add or update tests and documentation.
- Report every file changed, commands run, actual test results and known limitations.
- Provide a precise handover for Copilot to inspect the actual local checkout, review untracked/changed files and execute local tests. Qwen Coder must not claim Copilot's checks have passed until the results are supplied.

### Must not

- Change the product mission, roadmap or major architecture independently.
- Add substantial dependencies or download large models without approval when the choice is consequential.
- claim tests passed unless they were actually run.
- silently remove working e-commerce/background-removal functionality.
- overwrite source photographs or introduce cloud image processing without approval.
- start implementation before the owner approves the design gate for substantial features.

### Token discipline

Qwen Coder is the primary coding workhorse for long implementations, refactoring within approved scope, test scaffolding and technical documentation. Do not ask it to redesign unrelated modules.

### Required output

A code handover with changed files, implementation notes, test commands/results, limitations and the exact Copilot local-verification request.

---

## 5. Copilot — Local Windows Checkout Operator and Verification Engineer

**Primary responsibility:** Inspect and operate the actual local Windows working directory when local files, untracked changes, environment state or command execution are required.

### Duties

- Inspect the actual local checkout and report the exact path, branch, HEAD and Git status.
- Read local and untracked files that are not yet available in the GitHub repository.
- Run only the explicitly authorized local commands and tests; report exact commands and unedited results.
- Review Qwen Coder's repository changes against the local checkout and approved task criteria.
- Report every file changed by any authorized implementation task; distinguish local evidence from GitHub state.
- Stop before staging, committing, pushing, installing dependencies or changing the environment unless specifically authorized.

### Must not

- Claim a repository or local state it did not inspect.
- Change approved scope, architecture or dependencies independently.
- Stage, commit or upload work without owner authorization.

### Required output

A local verification report with exact branch/HEAD/status, files inspected, commands run, test results, findings and any side effects.

---

## 5A. DeepSeek — Desk-Based QA Reviewer (No Repository Access)

**Primary responsibility:** Provide a secondary, desk-based technical challenge of code, diffs, logs, test outputs and reports that are explicitly supplied. DeepSeek has no access to the project repository or local Windows checkout and cannot perform independent repository verification.

### Duties

- Review the acceptance criteria before inspecting the implementation.
- Review only the complete changed code, diffs, test outputs or other artifacts explicitly supplied in its prompt. If relevant source or execution evidence is missing, mark the review BLOCKED rather than infer it.
- Suggest additional unit/integration and edge-case tests. Do not claim to have run tests or accessed files unless an actual execution environment and evidence are supplied.
- Test normal, boundary, invalid and failure inputs.
- Analyze supplied tracebacks and reproduction records; distinguish reproduced defects from hypotheses.
- Assess supplied image-integrity measurements where relevant; do not claim to have inspected private photographs or local outputs.
- Review resource use, model loading, memory and performance claims when measurable.
- Distinguish verified failures from possible risks.

### Must not

- Mark a feature complete just because the happy-path test passes.
- Rewrite Qwen Coder's implementation wholesale without first identifying the defect and suggesting a focused fix.
- claim visual quality from numeric tests alone.
- claim performance improvements without comparable measurements.

### Token discipline

Use DeepSeek only for desk-based review of supplied code and evidence, test-design suggestions, traceback analysis and independent reasoning. It is not the repository QA operator and must not be described as having independently verified the checkout.

### Required output

A desk-review report with supported findings, missing evidence, proposed test cases and severity-ranked concerns. Clearly label anything not independently executable as NOT RUN / NOT VERIFIED.

---

## 6. Gemini — Visual QA and UX Specialist

**Primary responsibility:** Inspect visual outputs and user-facing workflows that require image or screenshot understanding.

### Duties

- Compare original images with edited outputs.
- Inspect face detection boxes, landmarks and semantic masks.
- Look for mask leakage, missed regions, halos, texture loss, colour shifts and identity changes.
- Review multi-face and mixed-genre examples.
- Inspect application screenshots for confusing controls and workflow friction.
- Evaluate whether before/after views and editing controls communicate the result clearly.
- Report observations separately from subjective preferences.

### Must not

- Claim a model is accurate based on a small or unrepresentative sample.
- use image appearance alone to infer that code, metadata or performance is correct.
- recommend cloud services for client photos without explicit privacy review and owner approval.
- treat subjective aesthetic preference as objective defect without explaining the reason.

### Token discipline

Use Gemini for image-heavy tasks, visual comparisons, mask inspection and UI review. Send only relevant image pairs and the specific visual criteria.

### Required output

A visual QA report identifying each image/sample, issue, severity, confidence and recommended action.

---

## 7. Grok — Product Innovation and Alternative-Approach Scout

**Primary responsibility:** Explore differentiated ideas and challenge the product assumptions without expanding scope by default.

### Duties

- Suggest alternative workflows that may benefit photographers.
- Identify unmet user needs and practical differentiators.
- Challenge whether a proposed feature is worth building now.
- Propose simpler technical or UX alternatives for the problem.
- Identify useful experiments and questions to validate with the photographers.

### Must not

- add ideas directly to the roadmap.
- override technical feasibility findings or licensing checks.
- turn every task into a feature brainstorm.
- make unsupported claims about competitors or current market capabilities.

### Token discipline

Use Grok for a short, bounded exploration at the start of major features or product decisions. Keep the requested output focused: best alternative, strongest objection, user value and validation experiment.

### Required output

A brief innovation note with no more than three recommendations, a strongest counterargument and a validation suggestion.

---

## 8. Joint technical coordination: ChatGPT + Claude

The owner approved joint ChatGPT–Claude technical recommendations on 2026-12-13, with transparency safeguards approved on 2026-12-14. This means:

1. ChatGPT prepares the task frame and initial technical options.
2. Claude independently reviews the problem and may agree, disagree or propose a third option.
3. The actual Claude response is supplied to ChatGPT (or the relevant findings are relayed by the owner).
4. ChatGPT prepares a reconciliation that explicitly states agreement, disagreement and unresolved questions, while attaching Claude's actual original review verbatim as a separate section.
5. The owner receives a recommendation with evidence and alternatives.
6. If Claude disputes a material interpretation, allow one rebuttal round and preserve the response. Only the owner approves a consequential decision or lowers a High finding/risk class.

**Important:** The AI services do not share a live conversation by default. “Joint” means sequential, evidence-backed synthesis of their actual outputs. It must never be represented as direct model-to-model communication.

## 9. Governance duties shared by every role

- Respect Gate 0: no application-code edits until a restorable backup, baseline commit/tag and task branch are verified.
- Respect Gate A: no substantial implementation before explicit owner approval.
- Preserve Claude's original review verbatim in the Gate A packet. Do not paraphrase away disagreements or High findings.
- Any reviewer may raise a risk class or finding severity. Only the owner may lower a risk class or downgrade a High finding, with the reason recorded.
- Check fixed Claude audit triggers in `AI_COUNCIL_ORCHESTRATION.md`; a Medium task may still require the audit.
- Require the four-part licence note before a new model/dependency download or approval.
- Follow privacy controls: no client photographs to external AI until current plan terms, written consent and owner authorization are recorded.
- Do not let the Qwen Coder–Copilot correction loop exceed two rounds. DeepSeek may provide a bounded desk review of supplied evidence but does not own the local correction/retest loop. Escalate unresolved failures.
- Use the standardized benchmark protocol for every performance claim.

## 10. Role reassignment

Roles may be changed if free-tier limits, model capabilities or project needs change. A role change is a governance decision and must be recorded in `DECISION_LOG.md` with the reason and date. Until then, the assignments above remain the approved defaults.
