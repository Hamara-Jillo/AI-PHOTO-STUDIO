# Current Project State

**Last updated:** 2026-12-14  
**Updated by:** ChatGPT — Council Coordinator  
**Current milestone:** Council governance approved; Git baseline is the active prerequisite before product implementation.  
**Overall status:** Implementation blocked pending Gate 0 completion.

## Verified repository state

- Repository path/branch/commit: Not inspected in this council session; requires Qwen repository access/owner-provided local path.
- Git initialized/history/remote: Unknown; not to be assumed.
- Backup: Not yet created or verified.
- Baseline commit/tag: Not yet created or verified.
- Task branch: Not yet created or verified.
- Python/environment/dependency versions: Historical project handover records Python 3.11; current environment not re-verified.
- UI/backend: Historical handover reports Gradio and BiRefNet with OpenVINO GPU default; current runtime not re-verified.

## Completed and verified in the council workflow

- Owner-approved mixed-photography direction: a local-first photo-editing studio for portrait, wedding/event, fashion/beauty, family and commercial photography through a shared engine and configurable workflows.
- Owner-approved rotational AI council: ChatGPT coordinator, Claude independent reviewer, Qwen primary implementer, DeepSeek QA, Gemini visual QA and Grok product innovation.
- Owner-approved governance amendments on 2026-12-14: transparent preservation of Claude's original review; privacy restrictions for external image review; deterministic risk classification and audit triggers; pre-approval licensing checks; Git rollback baseline; two-round QA cap and standardized benchmarking.
- DEC-2026-005 through DEC-2026-008 recorded as approved.
- Revised orchestration, session instructions, role definitions, prompts, templates and task records prepared.

## Existing application state — historical, not re-verified

The original handover reported a completed e-commerce background-removal MVP using BiRefNet, OpenVINO, Gradio, single/bulk processing, quality checks and a catalog downloader. Treat these as historical handover facts until the actual repository is inspected and the application is run.

## Current task

- **Task ID:** COUNCIL-2026-002
- **Title:** Establish verified Git baseline, backup and task-branch workflow.
- **Assigned implementer:** Qwen.
- **Status:** Owner-approved task; awaiting actual repository inspection/access.
- **Implementation gate:** No application feature work until Gate 0 passes.

## Known issues / blockers

- Actual project repository path and Git state are unverified.
- No current rollback baseline, backup, annotated tag or task branch has been evidenced in this council session.
- Photographer sample images, formats, batch sizes and highest-value editing tasks still need to be gathered.
- Face detector, landmark, parsing and retouching model choices remain unapproved and unbenchmarked in the repository.

## Hardware / performance observations

- Recorded development target: Windows 10/11, Intel Core i5-1145G7, 16 GB RAM and Intel Iris Xe integrated graphics; no dedicated NVIDIA GPU.
- Historical BiRefNet figures in the original handover: PyTorch CPU approximately 82 seconds/image, OpenVINO CPU approximately 672 seconds/image and OpenVINO GPU approximately 11 seconds/image. These are historical figures only; methodology has not been standardized/reproduced here.
- Future performance claims must use the approved benchmark protocol: fixed permission-cleared image set; one separate cold-start measurement; three measured warm runs with all results and median; exact hardware/software/model/backend/precision; total and per-image time; peak process RAM.

## Approved governance decisions

- DEC-2026-001 — Rotational AI collaboration.
- DEC-2026-002 — Qwen as primary implementer.
- DEC-2026-003 — Joint ChatGPT–Claude technical recommendations, sequentially relayed.
- DEC-2026-004 — Shared handover and decision log.
- DEC-2026-005 — Deterministic risk classes and fixed audit triggers.
- DEC-2026-006 — Review transparency and privacy safeguards.
- DEC-2026-007 — Git baseline, pre-approval licensing, bounded QA and benchmark method.
- DEC-2026-008 — Owner approval of the amended council operating framework.

## Next approved step

Complete COUNCIL-2026-002 Gate 0: verify repository, create backup, establish baseline commit/tag and task branch, then independently verify the report. Only after owner Gate B acceptance should the council prepare and seek Gate A approval for the Facial Intelligence POC.

## Not yet verified

- Repository path, Git history, remotes, ignore rules and worktree.
- Backup completeness/restorability.
- Current source tree and application behaviour.
- Current Python/package/model versions and OpenVINO device availability.
- Reproducibility of historical performance figures.
