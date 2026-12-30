# ACTIVE TASK STATUS ADDENDUM — 2026-12-30 (COUNCIL-033 STEP 5B.1 ACCEPTED)

## Latest owner decision

**COUNCIL-033 Step 5B.1 is OWNER ACCEPTED.** The owner explicitly confirmed acceptance on 2026-12-30 following Claude's independent technical PASS.

- R2 — post-open identity test: technically closed and owner accepted.
- R3 — default acquisition-class guard: technically closed and owner accepted.
- Claude's Linux execution: 118 tests, 113 passed, 0 failed, 5 Windows-only skipped; repeated five times as root and non-root.
- Windows 11 / CPython 3.14.7: 118/118 passed in submitted transcript; not independently run by Claude.
- Claude verified the true Step 5B baseline test-file hash and established the exact test delta: R2 rewrite plus one R3 test addition, with no other tests removed or weakened.
- Archive SHA-256: 3dcd723926037595cf919ea1122fc7c3a0b27b8ef0b37b1bcf9a2b76c2f2ee5c.

## Current task boundary

The Step 5B.1 acceptance is limited to R2 and R3. No Step 5C, unrelated fixes, source-code changes, staging/commit/push/merge/rebase, real-photo inventory, private-data processing, model inference/training or storage remediation is authorized by this acceptance.

Outstanding outside-scope items:
1. R1 low-severity residual traversal race remains documented.
2. benchmark_openvino.py owner attribution is known; exact diff, timing and impact remain unverified.
3. Checkout remains under OneDrive; storage-policy compliance is not verified.
4. Real inventory remains blocked pending storage verification and separate owner authorization.

**Next action:** no further Step 5B.1 correction is required. Any new implementation step requires a separately bounded owner authorization. The owner remains final decision authority.

---
# AUTHORITATIVE ACTIVE TASK ADDENDUM — 2026-12-30

**Current workstream:** COUNCIL-033 — Reproducible Facial-Analysis Evaluation Foundation.

## Step 5B status

- Implementation: reported complete locally by Codex; archive and evidence were reviewed in Claude's 2026-12-30 audit.
- Claude verdict: **PASS WITH CONDITIONS**. Step 5B is **NOT OWNER ACCEPTED**.
- Archive SHA-256: `d80b124dee40445a478ca35dac7e18e402603c7f6f2ea9820da50bc28c0ad992`.
- Claude Linux execution as supplied: 117 run, 111 passed, 1 failed, 5 skipped, 0 errors.
- Scratch-only adjustment to the test trigger: 117 run, 112 passed, 0 failed, 5 skipped. This is not a production correction or a clean pass of the submitted suite.
- Codex-reported Windows direct-Python execution: 117/117 passed; not independently reproduced by Claude.

## Open audit items

1. **R2 — Medium:** Linux post-open identity test is coupled to an `lstat` call count and fails. If a correction cycle is later authorized, trigger on the file having been opened and rerun the actual Linux suite.
2. **R3 — Low:** add a mutation-sensitive test for the default-acquisition-class guard. The audit showed the mutation can otherwise allow a training record under an approved `synthetic` default.
3. **R1 — Low residual:** directory delete/recreate can reuse an inode during traversal on Linux; document the race and its limitation.
4. **R4 — provenance resolved:** owner confirmed the `benchmark_openvino.py` modification is owner-originated, not a Codex/Step5B change. Exact diff, timing and technical impact remain unverified.

## Closed findings

F1 inventory serialization/loader round-trip; F2 demonstrated directory replacement/removal handling; F3 traversal identity/unvisited-folder mutation sensitivity; F4 owner-default eligibility implementation; F5 separate incomplete-status tests; F6 non-UTF-8 path handling and staging cleanup; F8 schema-version rejection. F7 is only partially closed because the post-open test fails on Linux.

## Direction and boundaries

- Do not initiate Step 5C or another correction cycle automatically; the owner has not authorized one.
- No real inventory or private-photo processing.
- No model inference, training, downloads or dependency changes.
- No storage remediation, path migration or file move/copy/rename/delete.
- No COUNCIL-031 work; it remains paused until `COUNCIL-031-RESUME`.
- No source publication, implementation branch changes, staging, commit, push or merge as part of this status update.
- Storage policy remains binding; current compliance is unverified and real inventory remains prohibited pending verification and separate owner authorization.
- No private photographs, image-level manifest data, private permission evidence or identifying metadata may be published.

This addendum records the current evidence and boundaries; it is not Step 5B owner acceptance or authorization for further implementation.

---

# AUTHORITATIVE ACTIVE TASK ADDENDUM — 2026-12-29

**Latest active technical workstream: COUNCIL-033 — Reproducible Facial-Analysis Evaluation Foundation.**

## Current task status

### Step 5A
- Status: IMPLEMENTATION PACKAGE RECEIVED; COORDINATOR REVIEW FOUND ONE REMAINING LINUX TEST FAILURE; NOT OWNER ACCEPTED.
- Archive inspection: 27 ZIP entries, CRC clean, 26 payload manifest entries verified.
- Coordinator Linux execution: 105 tests; 100 passed, 1 failed, 5 skipped, 0 errors.
- Failure: `test_post_hash_path_and_handle_rechecks_reject_changed_targets`, caused by test patching of `Path.resolve` interfering with Linux opened-handle path lookup.
- Codex-reported Windows execution: 106/106 passed; not independently reproduced by coordinator.
- Other checked Step 5A tests, including real `os.walk` replacement and independent unreadable/corrupt/unrecognized completion cases, passed in the coordinator's Linux execution.

### Step 5A.1
- Status: OWNER AUTHORIZED 2026-12-29 — IMPLEMENTATION EVIDENCE PENDING.
- Scope is limited to correcting the Linux post-hash test portability issue while preserving production security checks, demonstrating mutation sensitivity for both post-hash checks, running complete focused suites on Linux and Windows where available, and regenerating the evidence archive and manifest.
- Required command:
  `python -B -m unittest -v tests.test_face_analysis_dataset tests.test_face_analysis_foundation`
- Windows command:
  ` .\.venv\Scripts\python.exe -B -m unittest -v tests.test_face_analysis_dataset tests.test_face_analysis_foundation`
- Report actual Linux and Windows results separately. Do not infer Linux success from Windows.
- No further audit, acceptance, publication or implementation is authorized automatically after delivery; coordinator must reconcile evidence and recommend the next gate.

## Owner-approved purpose model

The primary owner-supplied dataset may independently support:
- `local_facial_analysis`
- `nonpublishing_annotations`
- `local_model_evaluation`
- `local_model_training`

Permissions are represented as a collection of independently granted purposes at dataset-default and image-record levels. Image-level restrictions remain binding and may narrow defaults. Unknown purposes/acquisition classes fail closed. This does not alter existing POC limits, Unsplash Lite/Full or FiveK boundaries, external-transfer/publication restrictions, or separate derived-weight commercial clearance.

## Standing boundaries

- Synthetic fixtures only for Step 5A.1.
- No real photo inventory or private dataset processing.
- No model inference/training, downloads or dependency changes.
- No storage remediation, path migration or file move/copy/rename/delete.
- No COUNCIL-031 work.
- No staging, commit, push, merge, rebase or code publication by the Step 5A.1 operator.
- Storage policy remains binding; verification/remediation remains deferred. Do not claim current storage compliance.
- COUNCIL-031 remains paused until `COUNCIL-031-RESUME`.

---

# AUTHORITATIVE STATUS ADDENDUM — 2026-12-24

**This addendum supersedes older task-status snapshots below wherever they conflict. Older entries are retained as historical records.**

## Current active coordination position

- **Immediate workstream:** COUNCIL-032D — dataset governance specification and documentation synchronization.
- **Owner decision:** COUNCIL-032D dataset policy approved. The owner confirms `input/benchmark 3/` as the primary owner-supplied dataset; Unsplash Lite as secondary internal ML research/training data; synthetic fixtures for controlled testing; Unsplash Full excluded; MIT–Adobe FiveK kept separate as a research-only track; existing COUNCIL-005 POC scope unchanged.
- **Owner authorization (2026-12-24):** Photograph processing, model training, code changes and publication of project documentation to GitHub are authorized as broad activity categories, subject to dataset-specific permissions and the restrictions recorded in `COUNCIL-2026-032D_DATASET_GOVERNANCE.md`.
- **Primary-photo rule:** Where the owner personally took the photograph and is its rights holder, no separate per-image photographer copyright-licence check is required by default. Identifiable people, children, client/contractual restrictions, third-party content and uncertain source/rights remain flagged for purpose-specific review.
- **Unsplash Lite:** Internal ML training/research only under the supplied licence. Commercial deployment of Lite-trained weights remains unresolved and is not authorized by this synchronization.
- **FiveK:** Separate research-only track; written permission/rights clarification remains pending for product-oriented or commercial use.
- **Privacy/storage:** Private photos, image-level manifests, hashes, annotations and permission evidence remain outside GitHub and external AI services. The project directory was previously reported OneDrive-synced; do not claim fully local-only handling until sync status is checked.
- **COUNCIL-031:** Remains PAUSED by owner; not owner-accepted. Resume phrase remains `COUNCIL-031-RESUME`.
- **Next technical milestone:** COUNCIL-033 Step 1 — reproducible evaluation data/annotation foundation. Its bounded implementation instruction has been issued; implementation evidence has not yet been supplied or accepted.

## Documentation synchronization boundary

This branch contains governance/status documentation only. It does not contain photographs, image-level manifest records, hashes, annotations, permission evidence, model weights or private metadata. It does not perform inventory, inference, annotation, evaluation or training. Review and merge remain separate from owner acceptance of technical implementation.

---

# AUTHORITATIVE STATUS ADDENDUM — 2026-12-23

**This addendum supersedes older task-status snapshots below wherever they conflict.** Older entries are retained as historical records.

## Current active coordination position

- **Current workstream:** COUNCIL-031 — scoring-harness corrections (M4, M5, C3; subsequent findings N-1/N-2).
- **Owner direction:** PAUSE COUNCIL-031 at the current findings. Resume phrase: COUNCIL-031-RESUME.
- **Implementation:** Step 6 is reported by Codex as implemented locally. This coordinator has not independently inspected the live Windows source.
- **Tests:** Codex reports 65/65 focused tests passing locally. This remains reported evidence, not independently reproduced here.
- **Independent review:** Claude Step 5 re-audit was PASS WITH CONDITIONS, but predates Step 6. DeepSeek's Step 6 desk review was consistent with reported corrections but could not inspect complete source or rerun tests. Targeted Claude Step 7 delta audit remains pending.
- **Outstanding:** N-3, L-1–L-5 and I-1–I-3 remain recorded limitations/findings. N-1/N-2 are addressed in the reported Step 6 correction but have not been independently re-audited after that correction.
- **Acceptance:** COUNCIL-031 is NOT owner-accepted. No Gate B acceptance has been granted.
- **Git:** No COUNCIL-031 remote implementation branch exists. No COUNCIL-031 code, local audit ZIP or private material is included in this documentation synchronization.
- **Publication boundary:** This synchronization is documentation-only. It does not merge, accept, close or publish the COUNCIL-031 implementation branch.

## Next action on resumption

Use the resume phrase above. First choose between (a) a targeted Claude Step 6 delta audit or (b) an explicit owner-approved audit waiver with the limitation recorded. Then reconcile findings and present Gate B acceptance. Any code branch closure, implementation publication or merge requires separate owner authorization.

## Project-wide restrictions remain in force

No model selection or integration, private-dataset inference/benchmarking, dependency/environment change, public deployment, resale or redistribution is authorized by this status synchronization. Existing owner-approved Gate 0, Gate A and earlier bounded Gate B decisions retain only their original scope. Keep private photographs, the rights register and permission evidence outside GitHub and external agents.

---

## Current agent-access assignment — owner correction (2026-12-22)

- **Qwen:** confirmed by the owner to have GitHub repository access. Assign repository-level implementation, inspection and review tasks to Qwen. Do not attribute local Windows command execution or untracked-file inspection to Qwen unless that evidence is separately supplied.
- **Copilot:** designated local Windows checkout operator. Assign inspection of the actual working directory, untracked/local-only files, Git status and authorized local test execution to Copilot.
- **DeepSeek:** does not have repository access. Do not assign repository inspection, local checkout verification or independent execution-based QA to DeepSeek. It may review only complete code/evidence explicitly supplied and must label its work desk-based.

For COUNCIL-2026-006, assign the work as follows: (1) Qwen performs a read-only GitHub-repository inspection of the existing application structure, including app.py, engine/ and any existing test conventions, and reports the verified integration boundary and any architectural concerns. Qwen must not claim to have reviewed the five new files because they are currently untracked and not uploaded. (2) Copilot performs the immediate read-only source review of all five untracked local files and reproduces the authorized seven-test unittest run, reporting exact commands and results. (3) DeepSeek receives no repository-verification task; it may be used later only for desk review of complete supplied source/evidence. No agent may edit, stage, commit, push, install dependencies or process private photographs under these review assignments.

---

# OWNER DECISION — GATE A APPROVED WITH BOUNDED CONDITIONS (2026-12-21)

**Owner decision:** Gate A is CLOSED / APPROVED for a bounded implementation phase. This is the project owner's final authorization and supersedes earlier statements in this file that Gate A is pending or not approved. The Council must not keep the whole project frozen while residual items are handled.

## Authorized work starting now

- Begin implementation planning and model-agnostic POC scaffolding in the existing application.
- Qwen is the primary implementer, within the existing Council workflow.
- The first implementation slice must be bounded, non-destructive and reviewable: inspect the current application structure, identify the appropriate integration point, and implement only reusable face-analysis interfaces/data contracts, input validation/error handling, and test scaffolding that do not depend on an uncleared model asset.
- Use synthetic or otherwise clearly permission-cleared test fixtures for scaffolding tests.
- Preserve originals; keep processing non-destructive; keep all project photographs, private rights register and permission evidence local/restricted.
- No transfer of photographs to external AI services or Council agents.

## Explicit limits — not authorized by this Gate A decision

- The 83 owner-approved records are authorized for local facial analysis and non-publishing annotations within this POC scope, as explicitly confirmed by the owner on 2026-12-21. This is an owner-approved project scope, not a claim that every subject release or legal right has been independently verified.
- The six unresolved records remain excluded.
- The 10 ARW files remain in the 89-file inventory; decoding/readability is unresolved. Do not declare them corrupt or silently exclude them.
- Do not use a model, checkpoint, weight file or dataset-derived asset for which the applicable code, weights, training-data provenance/licence and commercial/redistribution terms have not been reviewed. Do not download or integrate unresolved candidates.
- No model training, fine-tuning, weight creation, public deployment, resale, redistribution or competing service is authorized.
- No dependency installation, upgrade, downgrade or environment mutation without a specific owner-approved task.
- No inference, annotation or benchmark on the private 89-file collection until the selected runtime/model assets are cleared and a specific test task is issued. The owner's scope approval is not a blanket instruction to run every image immediately.

## Remaining controlled work

1. Reconcile the private 89-row register to the owner's explicit scope decision; retain 83 approved for the defined local POC and six excluded. Keep the CSV private.
2. Complete primary-source review of exact candidate model/code/weight/training-data rights before integrating or executing any candidate.
3. Resolve the 10 ARW decoding cases and define RAW/JPEG ingestion behavior without modifying source photographs.
4. Establish baseline measurements and numeric acceptance criteria before running the permission-cleared dataset.
5. Complete implementation, independent QA and mandatory Claude audit for applicable risk triggers; owner retains Gate B acceptance.

**Operational status:** Gate 0 CLOSED. Gate A APPROVED WITH BOUNDED CONDITIONS. Bounded implementation may begin now. Candidate-model execution and private-dataset processing remain gated by the restrictions above. No new architecture or model selection is implied.

---

# Active Council Task

**Task ID:** COUNCIL-2026-005  
**Title:** Facial Intelligence POC baseline assessment and Gate A readiness review  
**Created:** 2026-12-15  
**Owner:** Project owner  
**Coordinator:** ChatGPT — Council Coordinator and Technical Synthesis  
**Current status (latest snapshot 2026-12-19):** Baseline assessment and repeat read-only POC photo inventory completed by Copilot; Claude review received and reconciled; DeepSeek local verification waived by owner. Dataset folder-content discrepancy recorded. Rights register is the next bounded task. Gate A NOT READY / NOT APPROVED; implementation not authorized.
**Governance authority:** DEC-2026-006 through DEC-2026-010; separate owner Gate A approval required

> **Historical record:** The COUNCIL-2026-002 Git baseline task below is closed and retained for audit history. Its older progress statements are historical; DEC-2026-010 and the latest COUNCIL-2026-005 snapshot at the end of this file are authoritative.

## Historical COUNCIL-2026-002 record — problem and user value

The project must have a verified rollback point before any further application-code implementation. The current repository path and Git state have not been inspected in this council task. The Git baseline is therefore not yet confirmed and blocks implementation of the Facial Intelligence POC or other code features.

## Scope

### In scope

1. Locate the actual `product-bg-remover` / AI Photography Studio project directory and confirm it is the correct working copy.
2. Inspect Git status, branch, commit history, remotes, tracked/untracked files and existing ignore rules.
3. Create a restorable backup before changing repository state.
4. Review and update `.gitignore` safely, excluding secrets, private/client photographs, virtual environments, caches, temporary outputs and large model weights unless explicitly approved for versioning.
5. Preserve existing Git history if present. If no Git repository exists, initialize one only after backup and inspection.
6. Review the staging list; create a baseline commit if needed, and an annotated baseline tag.
7. Create a dedicated task branch according to the repository's conventions.
8. Verify commit hash, tag, branch and working-tree status.
9. Produce an auditable report of commands run, backup location, files tracked/excluded, tag and branch.

### Explicitly out of scope

- Any application feature implementation.
- Refactoring or changing runtime code.
- Deleting files, resetting history or cleaning generated files.
- Pushing to a remote, changing remote URLs or publishing the repository.
- Uploading photographs, source code or model assets to external services.
- Committing credentials, client images, virtual environments, caches or model weight binaries without a separate owner decision.

## Safety constraints

- Start with read-only inspection.
- Do not assume a historical path is current; verify it.
- If the repository path is not available to the AI session, stop and request the exact local path or access method.
- If the working tree contains unexplained or user changes, preserve them and ask before staging/committing.
- Do not overwrite/reinitialize an existing Git repository.
- Do not run `git reset --hard`, `git clean -fdx`, force-push or history rewriting.
- Do not push to a remote.
- If secrets or identifiable photographs are discovered in history, do not rewrite history automatically; report the exposure and recommend a separate owner-approved remediation.

## Acceptance criteria

- [ ] Correct project directory is confirmed.
- [ ] Pre-change backup exists and its location/content are reported.
- [ ] Existing Git history is preserved, or Git is initialized only if absent.
- [ ] `.gitignore` safely excludes secrets, virtual environments, temporary outputs, private/client images and large model weights unless approved otherwise.
- [ ] Baseline commit exists or an existing clean commit is identified as the baseline.
- [ ] Annotated baseline tag exists and points to the reported commit.
- [ ] A dedicated task branch exists and is active.
- [ ] Working-tree status is reported; preferably clean, otherwise every remaining change is explained.
- [ ] No remote push or destructive history operation occurred.
- [ ] Qwen provides exact commands, commit hash, tag, branch, backup location and file inclusion/exclusion summary.

## Required council rotation

This is a tightly scoped infrastructure-safety task, already authorized by the owner. Read-only checks and the baseline operation itself are in scope. If a material ambiguity or destructive action is encountered, stop and escalate rather than improvise.

| Order | AI / Role | Status | Handover |
|---|---|---|---|
| 1 | ChatGPT — task definition | Complete | Task and safeguards prepared |
| 2 | Grok — innovation review | N/A | No product decision or feature design |
| 3 | Claude — risk review | Required if repository has existing history, sensitive files or risky state; otherwise focused review of Qwen plan | Pending |
| 4 | ChatGPT — reconciliation | Pending | Preserve Claude's original wording if supplied |
| 5 | Owner — Gate A / task authorization | Approved 2026-12-14 for this defined baseline task | DEC-2026-007/008 |
| 6 | Qwen — repository inspection and baseline | Pending repository access | |
| 7 | DeepSeek — verify Git/ignore/backup report | Pending | |
| 8 | Gemini — visual QA | N/A | No visual artifact |
| 9 | Claude — final audit | Required if audit trigger or High finding arises | Pending / N/A with reason |
| 10 | ChatGPT — final synthesis | Pending | |
| 11 | Owner — Gate B | Pending | |

## Owner approval record

Approved by the project owner on **2026-12-14**: establish the Git baseline and rollback process before any further application-code implementation. This approval does not authorize deleting files, rewriting history, pushing to remotes or including sensitive/large files in Git.

## Gate 0 completion record

Do not fill until actual repository evidence is supplied:

- Repository path:
- Backup path and scope:
- Existing Git state:
- Baseline commit hash:
- Annotated tag:
- Task branch:
- `.gitignore` changes:
- Files tracked/excluded:
- Final `git status`:
- Commands run:
- DeepSeek verification:
- Owner Gate B decision:

## Next task after acceptance

Prepare the Facial Intelligence Proof of Concept task brief. It must undergo the standard council review, include a four-part licence note for any proposed model/dependency/download, and receive a separate Gate A approval before implementation.


---

## Progress update — 2026-12-19

This section supersedes the original "awaiting actual repository inspection/access" status above. It records owner-supplied Windows terminal evidence; the coordinator has not independently accessed the Windows filesystem.

### Completed / evidenced

- Correct Windows project directory was identified and used for Git and asset inventory commands.
- Local Git branch reconciliation was reported complete: local `main`, `origin/main` and `council/2026-002-git-baseline` at `3224a0df23b4192faa12200026eb757954806a29`.
- Annotated tag `baseline-20261216` points to `9bd62a35f0d60733afb61bf9991474a2e06aec5e`.
- Existing Git bundle was verified; SHA-256: `BB5A2EB28256C8ADA92AC6C23C565BAE40AB59764FF51BCA9AE54124CF817E6D`.
- Local `.gitignore` correction was verified with `git check-ignore`; it remains a local modification in the last reported status.
- USB destination inspection established that D: and E: belong to the same healthy physical USB drive. D: is the NTFS VENTOY partition with 7.68 GiB free; E: is the small EFI partition and must not be used.
- D: contains existing personal files/projects. The proposed backup folder does not exist.
- Project inventory: 49,835 files, 5.28 GiB. Estimated free space after a complete copy: 2.39 GiB.

### Still pending — do not mark Gate 0 complete

- External USB copy has **not** been evidenced as run. No Robocopy exit code or summary is available.
- External copy has not been verified by file count, byte count and SHA-256 comparison.
- Final local Git working-tree/staging review remains outstanding. Last reported status: modified `.gitignore`, untracked `backup/`.
- DeepSeek independent verification is pending.
- Owner Gate B acceptance is pending.

### Next action

Run the approved non-destructive Robocopy operation into a dated folder under `D:\AI-PHOTO-STUDIO-BACKUP\product-bg-remover-20261219`. Preserve all existing USB contents. Do not use `/MIR`, `/PURGE`, formatting, deletion or cleanup commands. After copying, inspect the Robocopy exit code and summary, then perform SHA-256 verification. If the copy fails or the drive runs out of space, stop and report the exact result; do not delete existing USB files to make room.

No remote push, application-source edit, dependency change, model download or feature implementation is authorized by this progress update.


---

## Latest Gate 0 evidence update — 2026-12-19

**This is the latest authoritative task snapshot and supersedes earlier progress/status statements above wherever they conflict.** Evidence was supplied by the owner from the actual Windows PowerShell session; the coordinator has not independently accessed the local Windows filesystem.

### Local baseline — verified from supplied terminal output

- Repository path: `C:\Users\Administrator\OneDrive\Documents\Hubby's Stuff\Projects\product-bg-remover`.
- Active branch: `council/2026-002-git-baseline`.
- Baseline commit: `7dc9edcaf4ca584c2b76fca73fb681de74582ad3` — `Establish verified Git safety baseline`.
- Commit contains only the `.gitignore` change.
- Annotated tag: `baseline-20261219`; its peeled target equals the baseline commit.
- Existing `baseline-20261216` tag remains intact.
- Final worktree status: clean; `git status --short --branch` printed only `## council/2026-002-git-baseline`.
- Local `main` remains at `3eb162c64b28b901b981c1b076b533d618c1b830` tracking `origin/main` from the last local branch verification. The task branch commit has not been pushed.

### Ignore rules and staging review

- The malformed PowerShell wrapper lines in `.gitignore` were corrected.
- `.env` is ignored; `.env.example` is explicitly allowed.
- Virtual environments, caches, generated input/output/temp/log assets, model assets, quality reports and `backup/` are ignored.
- The baseline commit's only changed path is `.gitignore`.
- Earlier tracked-path pattern checks found no paths matching the inspected sensitive-file or image/model extension patterns. These checks are not a comprehensive content-based secret scan and must not be represented as one.

### Recovery bundle — verified

- Path: `backup\baseline-20261219\repo.bundle`.
- Size: 153,981 bytes.
- SHA-256: `EAD126457BEA5B6F5031BFF14C9595FB38FECADB9782EF20BD498F9D59DEFA59`.
- `git bundle verify` succeeded and explicitly reported complete history.
- Included refs: task branch at `7dc9edc`, local `main` at `3eb162c`, and both annotated baseline tags.

### Existing external backup — previously verified

- Full project copy: `D:\AI-PHOTO-STUDIO-BACKUP\product-bg-remover-20261219`.
- Previous verification covered 49,835 source files (5.28 GiB), with zero missing files and zero SHA-256 mismatches.
- The owner explicitly directed that USB checks not be repeated. Treat this as previously supplied verification evidence; do not claim a fresh re-verification.

### Acceptance criteria status

- [x] Correct project directory identified and used.
- [x] Pre-change full project backup exists; location and scope reported; 49,835 files previously hash-verified with zero missing/mismatches.
- [x] Existing Git history preserved.
- [x] `.gitignore` corrected and reviewed; note that filename-pattern checks are not a comprehensive secret scan.
- [x] Baseline commit created and identified.
- [x] Annotated baseline tag exists and resolves to the baseline commit.
- [x] Dedicated task branch exists and is active.
- [x] Working tree clean.
- [x] Fresh Git bundle contains both branches and both baseline tags; complete history and SHA-256 recorded.
- [x] No destructive history operation or application-source change was reported.
- [x] DeepSeek independent verification received and reconciled.
- [x] Owner Gate B acceptance recorded.

### Remote documentation update

The owner explicitly authorized updating `CURRENT_STATE.md` and `ACTIVE_TASK.md` on GitHub. This authorization applies to these council progress documents only; it does not authorize pushing the local task branch or application source. The documentation-only remote commits will make the local checkout's `main` stale until it is later fetched/fast-forwarded. Do not overwrite or force-update refs.

### Current disposition and next action

**Gate 0 is NOT CLOSED.** Technical baseline and recovery evidence are complete based on supplied outputs; independent DeepSeek review and explicit owner acceptance remain mandatory.

1. Send DeepSeek the independent verification brief and all relevant evidence.
2. Preserve DeepSeek's complete original response.
3. ChatGPT reconciles the findings, retaining unresolved/high-severity findings without silently downgrading them.
4. Present the consolidated result to the owner for explicit Gate B acceptance.

No application implementation, dependency installation, model download, source change, or local task-branch push is authorized. After Gate 0 acceptance, COUNCIL-2026-005 may begin as a read-only baseline assessment; implementation still requires separate Gate A approval.


---

## Gate 0 closure — owner acceptance — 2026-12-19

**Task status: CLOSED.** The owner explicitly accepted Gate 0 after reviewing DeepSeek's **PASS WITH CONDITIONS** verdict and ChatGPT's reconciliation.

### DeepSeek findings and disposition

- **Medium — no verified offsite backup:** accepted residual risk. The existing USB backup remains accepted based on prior hash verification; no repeat USB checks are required.
- **Low — no comprehensive content-based secret scan:** accepted limitation. Filename-pattern checks/manual review are not represented as a comprehensive secret scan.
- **Low — no test restore:** accepted verification gap. `git bundle verify` passed and confirmed complete history, but no test clone has been performed.
- **Informational — USB evidence:** accepted as previously supplied; no re-verification was requested.
- **Tag-target assumption:** resolved by supplied evidence showing `baseline-20261219^{}` equals the baseline commit and the commit changes only `.gitignore`.

### Gate 0 acceptance

- [x] DeepSeek independent review received and reconciled.
- [x] Owner explicitly accepted Gate 0 on 2026-12-19.
- [x] Gate 0 closed with residual risks recorded.

### Next authorized task

Proceed to **COUNCIL-2026-005 — Facial Intelligence POC baseline assessment**, read-only only, using the actual Windows checkout. No code edits, package installation, model downloads or implementation are authorized. A separate owner-approved Gate A is mandatory before implementation or new dependency/model acquisition.

The GitHub documentation-only updates on remote `main` mean the local checkout must be safely fetched/fast-forwarded before further local Git work. Do not push the task branch or application source under this authorization.

---

## COUNCIL-2026-005 — Latest active task status — 2026-12-19

**This section is the latest authoritative active-task snapshot. The COUNCIL-2026-002 Gate 0 material above is retained as historical evidence; Gate 0 is CLOSED under DEC-2026-010.**

**Task ID:** COUNCIL-2026-005  
**Title:** Facial Intelligence POC baseline assessment and Gate A readiness review  
**Owner:** Project owner  
**Coordinator:** ChatGPT — Council Coordinator and Technical Synthesis  
**Local inspection operator:** VS Code Copilot; Qwen did not execute the baseline assessment  
**Status:** Baseline assessment complete; Claude independent review received and reconciled; DeepSeek independent local verification pending.  
**Gate A:** NOT READY / NOT APPROVED.  
**Implementation:** NOT AUTHORIZED.

### Completed

- Copilot completed a read-only inventory using the actual Windows checkout.
- The assessment report records Python 3.14.7, package/import status, Intel CPU/Iris Xe/OpenVINO device discovery, CUDA unavailability, image-folder metadata and unresolved permission/content coverage.
- The report disclosed an incidental Matplotlib cache side effect.
- Claude returned **PASS WITH CONDITIONS**. Its complete original review is preserved in COUNCIL-2026-005_CLAUDE_INDEPENDENT_REVIEW.md.
- ChatGPT's separate reconciliation is recorded in COUNCIL-2026-005_CHATGPT_RECONCILIATION.md.
- Owner context records commercial intent, an unverified free-image-licence claim, and that previous Python 3.14 app testing does not establish face-candidate inference compatibility.

### Open findings

1. Commercial licensing: BiSeNet/CelebAMask-HQ is a critical proposed blocker if the exact weights' relationship to the non-commercial dataset is confirmed. YuNet training-data rights remain unresolved; MediaPipe asset/bundle rights remain unresolved.
2. Image permissions: the owner-asserted free licence is unverified and does not establish facial-analysis permission or subject consent. Build a per-image manifest.
3. OneDrive: confirm sync status and whether input/downloads contain client images. If sync is active or uncertain, keep the approved POC dataset in a separate non-synced local directory.
4. Dataset: no permission-cleared, annotated facial dataset is established. The 60–100 image target remains outstanding. A 20–30 owner-shot consented starter set is a proposal, not an owner commitment.
5. Inventory: diagnose the 25 FileNotFoundError results and one OSError read-only; report min/median/max megapixels and a full-resolution stratum.
6. Python 3.14: add one-image smoke inference per exact candidate to the approved POC test plan, with package versions, model SHA-256, backend, latency and peak RAM. Do not run until authorized and rights-cleared.
7. Reproducibility: capture full package inventory and model hashes; verify cv2.FaceDetectorYN in installed OpenCV 5.1.0; verify exact OpenVINO/conversion compatibility from primary sources.
8. Benchmark: add confidence sweeps, face/small-face definitions, sample counts/uncertainty, landmark mapping and inter-annotator agreement, decode/inference separation, thermal/power context, face-count scaling and parsing leakage metrics.
9. Governance: document explicit authorization status for the Copilot substitution; do not attribute Copilot's work to Qwen.

### Next sequence

1. Obtain owner clarifications on OneDrive/client-image status and Copilot-substitution authorization.
2. Send DeepSeek a bounded independent verification task focused on local inventory facts and reproducible read-only checks. No environment changes or model downloads.
3. Obtain primary licensing/asset evidence and legal review for commercial use.
4. ChatGPT reconciles DeepSeek's complete original response with the preserved Claude review.
5. Present a bounded Gate A proposal to the owner only after critical dataset/privacy/licensing gaps are addressed.

### Strict boundaries

No application edits, package installation, model download, model selection, inference smoke test, benchmark, dataset processing or architecture change is authorized by this task snapshot. Any later POC test stage requires explicit owner approval and rights-cleared inputs. Gate A is separate from Gate 0 and remains unapproved.

---

## COUNCIL-2026-005 — Copilot local verification accepted (2026-12-19)

**Owner acceptance:** Copilot's supplied local read-only report is accepted as the official local verification evidence. Execution operator: VS Code Copilot. Qwen did not execute this assessment. The full supplied report is archived in `COUNCIL-2026-005_COPILOT_LOCAL_VERIFICATION_REPORT.md`.

**Local verification verdict:** PASS WITH CONDITIONS. Verified findings include actual checkout path/branch/HEAD/clean worktree, project venv Python 3.14.7 64-bit, relevant installed package imports, OpenVINO CPU/Iris Xe device enumeration, PyTorch CPU-only/CUDA unavailable, and image metadata counts (28 under `input`; 1,305 candidate paths under `downloads`).

**Review sequence correction:** Claude's independent review and ChatGPT reconciliation are complete. DeepSeek local verification is waived by the owner because DeepSeek cannot access the actual local checkout or repository. Do not continue requesting DeepSeek to perform this task.

**Open gaps retained:** `cv2.FaceDetectorYN` availability was requested but its result is not present in Copilot's report; per-folder min/median/max megapixels were not reported; the 25 missing-path and one unreadable-file errors remain unexplained; OneDrive sync/client-image status remains unknown; dataset permissions and candidate model rights remain unresolved.

**Side effect disclosed:** Matplotlib created `C:\Users\Administrator\AppData\Local\matplotlib\fontlist-v3.11.0.json`; it was left untouched. No project source/dependency/configuration/Git changes were reported.

**Current governance:** Gate 0 closed (DEC-2026-010). COUNCIL-2026-005 local verification accepted with conditions. Gate A NOT READY / NOT APPROVED. No model selection/download, package change, inference/smoke test, benchmark or implementation is authorized.


---

## COUNCIL-2026-005 — Owner clarification: synced professional photographs (2026-12-19)

The owner confirms:
- OneDrive sync is ON for the project location.
- `input` and `downloads` contain professional photographs intended for AI training.

**Status update:** The previous unknown about sync and broad photo purpose is resolved. Ownership/provenance, client or photographer contractual authority, AI-training rights, facial-analysis permission, identifiable-subject notices/consents/releases, and OneDrive account/tenant sharing and retention controls remain unverified.

**Handling boundary:** Treat all photographs in these folders as restricted and not cleared for Facial Intelligence POC use. Do not send them to external AI services or council agents, and do not use them for facial-analysis smoke tests, annotation, benchmarks or training until the per-image rights/consent review is complete and the owner explicitly authorizes the use. Do not delete, move, rename or bulk-modify the existing folders as a quick fix.

**Next bounded work:** (1) create a per-image provenance/rights/consent manifest; (2) establish the source and contractual rights for each image; (3) verify subject permissions for AI training and facial analysis; (4) review OneDrive account/tenant controls and folder sharing; (5) if needed, propose a separate non-OneDrive POC dataset made from owner-controlled captures with documented subject permission or appropriate synthetic data.

**Gate A:** NOT READY / NOT APPROVED. This clarification does not authorize dataset processing, training, inference, external transfer, model downloads, package changes or implementation. No new DEC entry is created; this records owner-provided facts and constraints, not a new model or architecture decision.


---

## COUNCIL-2026-005 — Owner clarification: friend-provided photographs and consent assertion (2026-12-19)

The owner states that the professional photographs in `input` and `downloads` were given to them by a friend and that they have full consent to use the photographs.

### Recording and evidence status

- Record the friend as the stated source of the photographs.
- Record the owner's statement of full consent as an **owner-confirmed assertion**.
- No written permission, licence, release or evidence of the friend's authority has been independently reviewed. Do not describe the assertion as independently verified or as completed legal clearance.
- For the register, capture the permission scope as stated and identify whether it expressly covers commercial AI training, facial analysis, creation/retention of derived datasets and model weights, and any identifiable people depicted. Record any evidence the owner has available; do not presume gaps are refusals.

### Next work

Proceed with the per-image provenance/permission register using the owner's account as the starting point. The owner is not required to re-prove the statement before this documentation work proceeds. Keep unresolved authority/scope/subject-permission fields visible and distinguish owner assertion from reviewed evidence.

### Restrictions and gate

Preserve the existing OneDrive-synced folders. Do not transfer photographs externally or perform facial inference, annotation, benchmarking or training until the permission basis and applicable subject rights have been recorded and the owner authorizes the bounded test stage. No model download, package change or implementation is authorized.

Gate A remains **NOT READY / NOT APPROVED** pending the remaining dataset, licensing, privacy and benchmark evidence. This clarification is not a new architecture/model decision; no new DEC entry is created.


### Next bounded documentation step — rights register

A blank per-image rights/permission register template has been created at `AI_Council_Pack/COUNCIL-2026-005_DATASET_RIGHTS_MANIFEST_TEMPLATE.md`. Use it to record the owner's friend-source and full-consent assertion without treating it as independently verified legal clearance. No image content is to be copied into the repository. The actual register should be completed in a controlled local location, using stable image IDs and restricted evidence references. No image processing is authorized.


---

## Local Git ignore repair — completed locally (2026-12-19)

**Maintenance status:** Local correction committed; remote publication not authorized or performed.

- Branch: `council/2026-003-gitignore-repair` (local only).
- Commit: `db4cbf1` — `Fix malformed gitignore rules`.
- Owner-supplied commit summary: exactly one file changed, `.gitignore` (7 insertions, 2 deletions).
- The corrected rules were tested with `git check-ignore -v` against all ten intended paths: `.venv/`, `__pycache__/`, `downloads/`, `input/`, `output/`, `temp/`, `logs/`, `models/`, `quality_reports/`, and `backup/`.
- Both local backup bundles remained present (2 files; 304,392 bytes total). They are ignored by Git, not deleted.
- Staged whitespace validation passed. The final owner-supplied status showed a clean worktree on the repair branch.
- Git's LF-to-CRLF warning was informational; no whitespace errors were reported.

**Evidence qualification:** These are results from terminal output supplied by the owner; the coordinator did not independently inspect the local checkout. The repair commit has not been pushed or merged. No application source, dependencies, model assets, baseline tags or existing backup contents were changed by this maintenance task.

**Task boundary:** This maintenance correction does not reopen Gate 0 or change DEC-2026-010. The active project task remains COUNCIL-2026-005. Facial Intelligence Gate A remains NOT READY / NOT APPROVED; no implementation, model download, dependency change, inference, annotation or benchmark is authorized.


---

## Local main branch cherry-pick — owner-supplied verification (2026-12-19)

The owner supplied PowerShell output confirming that the corrected `.gitignore` repair was cherry-picked onto local `main` after synchronizing it with GitHub `main`.

- Remote base at synchronization: `762afa821587ce3369a1bd86aa05a6c9d58d4c70`.
- Local `main` cherry-pick: `6662713` — `Fix malformed gitignore rules`.
- Original maintenance commit `db4cbf1` remains on local `council/2026-003-gitignore-repair`.
- `git status --short --branch` showed `main...origin/main [ahead 1]` and no other entries: clean worktree, local main one commit ahead.
- `git check-ignore -v` confirmed the `backup/` and `input/` rules.
- No push was performed; local commit `6662713` remains unpublished. Backup contents were left intact.

**Evidence qualification:** This is based on owner-supplied terminal output; the coordinator did not independently access the local checkout.

**Disposition:** Maintenance only. No DECISION_LOG change is required. Gate 0 remains CLOSED (DEC-2026-010). COUNCIL-2026-005 remains the active task; Gate A remains NOT READY / NOT APPROVED. The next work remains read-only Gate A evidence preparation. No application edits, package changes, model downloads, inference, annotation, benchmarks or implementation are authorized.


---

## COUNCIL-2026-005 — Read-only inventory follow-up and dataset scope correction (2026-12-19)

**Owner-confirmed POC photo scope:**
- `input/benchmark/`: 26 photographs.
- `input/benchmark 2/`: 2 photographs.
- Total: 28 photographs.

Only these two directories are in scope for the Facial Intelligence POC. Other paths under `input/` and the entire `downloads/` collection are excluded from the current POC dataset. The `downloads/` inventory was performed for read-only filesystem diagnosis only; it is not permission or authorization to use those images.

**Copilot follow-up results:** `cv2.FaceDetectorYN` API availability confirmed; no detector/model was instantiated or run. Metadata-only scan found 28 readable `input/` images (26 + 2) and 1,280 readable plus 25 unresolvable `downloads/` paths. Current 25 `FileNotFoundError` cases remain unexplained and are not proven identical to the historical failures; the earlier `OSError` was not reproduced. Resolution statistics and file-attribute checks are recorded in the dated follow-up report. No image pixels were inspected.

**Reporting omissions:** Exact branch HEAD, Python version and OpenCV version were not included. Final status was `main...origin/main [ahead 1, behind 2]` with no changed paths, meaning clean working tree but divergent branch refs.

**Rights status:** The friend's source/full-consent statement remains owner-confirmed, not independently reviewed per-image clearance. The rights register must cover the 28 scoped images only and record permission scope, rights-holder authority, commercial AI training/facial analysis, derived data/weights, identifiable subjects and contractual restrictions.

**Boundaries:** Gate 0 CLOSED (DEC-2026-010). Gate A NOT READY / NOT APPROVED. No inference, annotation, benchmark, training, model download, dependency change or implementation is authorized. Preserve the existing OneDrive-synced folders and files.


---

## COUNCIL-2026-005 — Repeat POC photo dataset verification — 2026-12-19

**Latest authoritative status:** Copilot completed a second read-only verification of only `input/benchmark/` and `input/benchmark 2/`. The full report is archived at [COUNCIL-2026-005_REPEAT_POC_PHOTO_DATASET_VERIFICATION_2026-12-19.md](COUNCIL-2026-005_REPEAT_POC_PHOTO_DATASET_VERIFICATION_2026-12-19.md).

### Result

- The owner-defined POC scope remains exactly 26 photographs in `input/benchmark/` plus 2 photographs in `input/benchmark 2/` (28 total). This scope has not been changed.
- `input/benchmark/`: 26 JPEGs; all 26 passed Pillow `Image.verify()`. The directory also contains two non-image Markdown files.
- `input/benchmark 2/`: 63 image files, not 2: 36 DNG, 10 ARW, 5 NEF, 10 CR2 and 2 JPEG.
- Across both directories: 89 image files; 79 passed Pillow verification and 10 ARW files failed with `UnidentifiedImageError`.
- The two JPEGs found in the second directory are `IMG_0997.jpg` and `IMG_1003.jpg`. Their presence matches the previously declared two-photo count, but the inventory itself is not a new owner confirmation of their individual identity as the intended POC images.
- The 61 additional RAW files are not automatically included in the POC. Preserve all files; no deletion, move, rename, conversion, repair or processing is authorized.
- Pillow's successful identification of many RAW files as TIFF with small dimensions may reflect embedded previews. `Image.verify()` does not establish full-resolution RAW decoding. The ten ARW failures do not prove corruption.
- No cloud placeholders were skipped and no hydration was requested. OneDrive sync remains owner-confirmed, not independently tested in this run.

### Git and evidence integrity

- Final status supplied by Copilot: `main...origin/main [ahead 1, behind 6]`, with no staged, unstaged or untracked paths.
- Behind count changed from 2 to 6 during the inspection. No fetch occurred; cause is UNKNOWN.
- HEAD and working tree were reported unchanged. Exact HEAD SHA and exact Python version were omitted.
- This is owner-supplied Copilot local evidence; ChatGPT did not independently access the Windows filesystem.

### Reconciled disposition

**Repeat verification verdict: FAIL — directory contents do not reconcile to the owner-defined 26 + 2 scope.** The 28-photo scope itself remains authoritative; the additional 61 RAW files are a folder-content discrepancy, not an approved scope expansion.

- Gate 0: CLOSED under DEC-2026-010.
- COUNCIL-2026-005: ACTIVE.
- Gate A: NOT READY / NOT APPROVED.
- No model selection, dependency change, download, inference, annotation, benchmark, training or implementation is authorized.
- No new DECISION_LOG entry is required; this is read-only evidence and reconciliation, not a new architecture/model decision.

### Next bounded task

Complete the existing per-image rights/provenance register for the 28 owner-scoped POC photographs only. Keep the actual register and any permission evidence in a restricted local location; do not put photographs or subject-identifying details in the GitHub repository. Record the owner's friend-source/full-consent statement as owner-confirmed, and distinguish it from reviewed evidence about rights-holder authority, commercial AI training, facial analysis, derived assets, subject permissions and contractual restrictions. Completing documentation does not authorize image processing.


---

## Latest owner correction — POC dataset scope (2026-12-20)

The owner clarified that **all 63 image files in `input/benchmark 2/` are intended for the Facial Intelligence POC**, not only its two JPEG files. Current scope is 26 JPEGs in `input/benchmark/` plus all 63 image files in `input/benchmark 2/` (36 DNG, 10 ARW, 5 NEF, 10 CR2 and 2 JPEG): **89 files total**. `downloads/` and all other paths remain excluded.

The ten ARW files that failed the previous Pillow check remain in scope and must be listed as unresolved readability/format cases, not excluded or presumed corrupt. The rights/provenance register must cover all 89 files. Keep the register and permission evidence restricted locally. No image processing, inference, annotation, benchmark, training, model download, dependency change or implementation is authorized. Gate 0 CLOSED; Gate A NOT READY / NOT APPROVED.


## Latest authoritative task update — COUNCIL-2026-005 — 2026-12-21

**Status:** ACTIVE — documentation and Gate A evidence preparation.  
**Gate 0:** CLOSED under DEC-2026-010.  
**Gate A:** NOT READY / NOT APPROVED.  
**Implementation authorization:** NONE.

### Current owner-approved POC dataset
- `input/benchmark/`: 26 JPEG files.
- `input/benchmark 2/`: all 63 image files (36 DNG, 10 ARW, 5 NEF, 10 CR2, 2 JPEG).
- Total: 89 image files.
- `downloads/` and all other paths are excluded.
- Ten ARW Pillow identification failures remain in scope as unresolved format/readability cases.

### Rights register handling
The private 89-row CSV and permission evidence remain local/restricted and must not be uploaded to GitHub. Apply the authoritative convention in `COUNCIL-2026-005_CLEARANCE_STATUS_CONVENTION.md`:
- `OWNER-ASSERTED`
- `SOURCE IDENTIFIED`
- `LICENSE-REVIEWED (PENDING SCOPE VERIFICATION)`
- `UNRESOLVED - EXCLUDE FROM POC`
- `CLEARED FOR SPECIFIC SCOPE`

The owner has approved the status treatment for 83 rows (26 Unsplash, 57 Signature Edits); six remain excluded pending verification. This is not blanket legal clearance. A source licence review does not by itself establish permission for AI/ML training, facial/biometric analysis, annotations, derived data, model weights, identifiable subjects or contractual uses. Specific-scope clearance must identify the exact local POC scope and evidence. It does not authorize training/resulting weights, public deployment, resale, redistribution or a competing service.

### Next bounded actions
1. Reconcile the local private register labels and notes to the five-status convention; correct contradictions between licence review evidence and notes without overstating rights.
2. Keep unresolved records excluded; do not change the 89-file inventory or remove the ten ARW cases.
3. Continue evidence-only review of individual source pages, licence authenticity/current terms, rights-holder authority, subject releases and client/contract restrictions.
4. Complete candidate code, pretrained-weight, training-dataset provenance/licence, and commercial redistribution review.
5. Prepare the remaining Gate A evidence and a bounded test proposal with acceptance criteria only after the evidence baseline is available.

### Prohibited until separate owner authorization
No photo pixels opened/processed, no facial inference, annotation, benchmarking or training; no model selection/download; no dependency or environment mutation; no implementation; no external transfer of photographs, private register or permission evidence.

This update supersedes earlier 28-image scope statements in this file. Those statements remain historical evidence only.

---



---

## ACTIVE TASK — Model and asset provenance clearance (post COUNCIL-2026-006)

**Task ID:** COUNCIL-2026-007 (proposed task identifier; task scope below is a coordination brief, not authorization to acquire or execute assets)  
**Status:** READY FOR OWNER TASK CONFIRMATION  
**Coordinator:** ChatGPT — Council Coordinator and Technical Synthesis  
**Repository research/operator:** Qwen  
**Local environment operator:** Copilot, only if a bounded local read-only inventory is separately assigned  
**Decision owner:** Project owner

### Prerequisite status

- Gate 0: CLOSED / owner-accepted.
- Gate A: CLOSED / approved with bounded conditions.
- COUNCIL-2026-006 foundation: Gate B CLOSED / owner-accepted.
- Foundation commit `1b5610a9128c18e728c6087120c5c6d7edbbe24a` is pushed to `council/2026-006-facial-intelligence-foundation`; local and remote tracking branches were reported synchronized (0 ahead / 0 behind), with clean working tree.
- No merge into `main` occurred.

### Objective

Establish an evidence-backed shortlist and provenance/licensing assessment for candidate facial-analysis components before the owner selects any model/runtime/assets. Evaluate each component separately; do not assume an open-source code licence also covers pretrained weights or training data.

### Qwen assignment — research only, no acquisition

1. Inspect repository-visible application architecture and identify the integration boundary already established by COUNCIL-2026-006. Do not modify repository files.
2. Identify plausible candidate components for the required capabilities (face detection, landmarks, facial-region/semantic parsing) without prematurely selecting a stack.
3. For each exact candidate, identify the upstream project/repository, exact code licence, exact model/checkpoint/weight source and licence, training dataset(s), dataset terms, and primary-source evidence for commercial use, redistribution, derivative works and restrictions.
4. Distinguish verified primary-source facts from secondary reports, assumptions and unknowns. A permissive source-code licence is not proof that weights or training data are commercially usable.
5. Record runtime/platform requirements and known compatibility constraints from authoritative project documentation. Do not install, download, execute or benchmark anything.
6. Recommend a shortlist with explicit blockers, residual risks and evidence links. Do not make the owner's model-selection decision.

### Copilot boundary

No local environment changes are authorized. If exact installed package/version or existing local asset inventory becomes necessary, prepare a separate read-only request first. Do not download weights, run inference, change dependencies, or inspect/process private photo pixels under this task.

### Explicit prohibitions

- No model/checkpoint/weight downloads or execution.
- No dependency installation, upgrade, downgrade or environment mutation.
- No model integration or source-code changes.
- No private dataset inference, annotation, benchmarking or training.
- No external transfer of photographs, private rights register or permission evidence.
- No public deployment, resale or redistribution.

### Required deliverable

A candidate-by-candidate provenance matrix with primary-source citations/URLs, exact versions/asset identifiers where known, code/weights/training-data licence distinctions, commercial and redistribution status, runtime constraints, unresolved questions, and a recommendation. Clearly label any candidate as BLOCKED where material rights cannot be established. Preserve source material and review comments; do not silently convert unknowns into approval.

### Owner decision required after research

The owner will decide whether to select a candidate and authorize a separate bounded acquisition/integration task. This active-task entry itself is not that authorization.

---

## COUNCIL-2026-006 — publication complete (2026-12-22)

The owner authorized pushing the accepted foundation commit to its existing feature branch without merging into `main`. Copilot reported successful push and verification:
- Branch: `council/2026-006-facial-intelligence-foundation`.
- Local and remote SHA: `1b5610a9128c18e728c6087120c5c6d7edbbe24a`.
- Remote advanced from `1525ba4` to `1b5610a`.
- Ahead/behind: `0 / 0`; final worktree clean.
- No merge or file modifications occurred.

This publication does not change the model-agnostic Gate B acceptance boundary. The next work is provenance research only, subject to owner confirmation of the proposed COUNCIL-2026-007 task.


---

## COUNCIL-2026-007 — owner authorization (2026-12-22)

**Status: AUTHORIZED — RESEARCH ONLY.** The owner explicitly authorized the proposed task by replying “I do” on 2026-12-22. This supersedes the earlier “READY FOR OWNER TASK CONFIRMATION” status above.

Qwen is assigned the repository-visible, evidence-only research described in this task. The assignment does not authorize any downloads, installations, model execution, benchmarks, code edits, dependency changes, environment modifications, or private-photo inference/annotation/benchmarking. No photographs, private rights register or permission evidence may be transferred to Qwen or any external service.

The research must separately assess exact upstream source code, pretrained weights/checkpoints and training datasets. Use primary-source evidence wherever possible; identify exact versions/asset identifiers, licence terms, commercial-use and redistribution permissions, derivative-work restrictions, runtime constraints and unresolved facts. Mark candidates BLOCKED where material rights are not established. Do not select a model on the owner's behalf.

**Deliverable:** a candidate-by-candidate provenance matrix and evidence-backed shortlist/recommendation, with citations/URLs and explicit unknowns. After the report, the owner will make any model-selection decision and separately authorize or reject a future acquisition/integration task.

No local Copilot task is currently assigned; do not inspect local-only files or mutate the local environment.

---

## COUNCIL-2026-021 — Council Pack synchronization (2026-12-22)

**Status: IMPLEMENTED ON REVIEW BRANCH — PULL REQUEST REVIEW / MERGE PENDING.**  
**Owner authorization:** The owner explicitly replied “Proceed” to the bounded documentation-only synchronization proposal.


### Superseding status of earlier active work

- **COUNCIL-2026-007:** Research-only provenance review is complete. No candidate was selected or integrated under that task. The separately authorized official asset acquisition and synthetic smoke test were performed under COUNCIL-2026-011.
- **COUNCIL-2026-008 through COUNCIL-2026-011:** Compatibility, bounded asset inspection and the authorized synthetic smoke test are complete as recorded in `CURRENT_STATE.md`. No private-photo inference or benchmarking occurred.
- **COUNCIL-2026-012:** Protocol design and independent review are complete, but the protocol has not been treated as authorization to annotate or benchmark private photographs. The owner's evaluation-only MediaPipe permission is limited and is not full legal clearance.
- **COUNCIL-2026-013:** Read-only register reconciliation is complete with PASS WITH CONDITIONS; formal owner acceptance was not recorded. The result was not a live filesystem reconciliation.
- **COUNCIL-2026-014:** Synthetic scoring harness is owner-accepted with conditions; Gate B is closed for that bounded deliverable only.
- **COUNCIL-2026-019 and COUNCIL-2026-020:** Documentation audit and local evidence fingerprint are complete, with their qualifications and open findings preserved.

There is no currently authorized private-photo benchmark, model selection/integration or new engineering implementation task. Any next technical milestone requires a separate owner decision and task-specific authorization.

### Objective and scope

Synchronize the five authoritative Council Pack documents on a branch created from the current `main` commit. Preserve the divergent foundation feature branch; do not merge, rebase or cherry-pick it.

### Source-of-truth updates

- `CURRENT_STATE.md`: appended the COUNCIL-007–020 research, compatibility, dataset, synthetic-harness, audit, owner-acceptance and evidence-fingerprint history.
- `ACTIVE_TASK.md`: recorded COUNCIL-014/019/020 as completed, documented their boundaries, and stated that no new engineering task is authorized automatically.
- `DECISION_LOG.md`: appended DEC-2026-013 recording the owner's explicit COUNCIL-014 acceptance with conditions.
- `AI_COUNCIL_ROLES.md`: clarified Qwen Coder as the GitHub repository-access implementation agent; retained Copilot as local Windows operator and DeepSeek as supplied-artifact desk reviewer.
- `AI_COUNCIL_ORCHESTRATION.md`: aligned repository-access naming and workflow references with the same role boundaries.

### Important qualifications retained

- COUNCIL-014's 43 passing tests remain historical COUNCIL-017 evidence, not new COUNCIL-019/020 test results.
- COUNCIL-020 fingerprints identify current local files; exact byte-for-byte comparison with COUNCIL-017 is unavailable because earlier source/test hashes were not recorded.
- COUNCIL-019 G1–G4 remain documented as historical errata; no further correction round was opened.
- M4, M5, C3 and earlier low-severity findings remain open.
- COUNCIL-014 acceptance does not authorize private-photo benchmarking, model selection/integration or deployment.
- The local scoring harness and reports remain untracked/local-only and are not published by this documentation task.

### Restrictions

Documentation only. No application source, tests, local files, private photographs, rights register, dependencies or environment were changed. No operation was performed on the foundation feature branch. No merge into `main` is included in this task.

### Next step

Review the pull request diff and merge only after separate approval. Publication of COUNCIL-014 local artifacts and integration of the COUNCIL-006 foundation remain separate tasks requiring their own scope and authorization.
