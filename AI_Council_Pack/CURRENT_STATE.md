# AUTHORITATIVE PROJECT STATUS ADDENDUM — 2026-12-30 (COUNCIL-033 STEP 5B.1 OWNER ACCEPTANCE)

**This addendum supersedes earlier Step 5B.1 status statements wherever they conflict.**

## Owner acceptance

- On 2026-12-30, the owner explicitly accepted COUNCIL-033 Step 5B.1 after Claude's independent review returned an overall technical **PASS**.
- **R2 — post-open identity test: CLOSED / TECHNICAL PASS / OWNER ACCEPTED.**
- **R3 — default acquisition-class guard: CLOSED / TECHNICAL PASS / OWNER ACCEPTED.**
- **COUNCIL-033 Step 5B.1: OWNER ACCEPTED**, limited to the R2/R3 correction scope.
- Claude independently ran the 118-test focused suite on Linux as root and non-root, repeated five times: 113 passed, 0 failed, 5 Windows-only skipped. The Windows 11 / CPython 3.14.7 result of 118/118 passed remains submitted execution evidence, not Claude's independent Windows run.
- Claude verified the original Step 5B test-file baseline hash against the recorded pre-change hash and compared it with the Step 5B.1 test file: the R2 test was rewritten and one R3 test added; no other tests were removed or weakened. Supplied production source files were unchanged.
- The malformed UTF-16/PowerShell step5b1_changes.diff was not relied upon. The Step 5B baseline package resolved the baseline comparison gap for this review.
- Review archive SHA-256: 3dcd723926037595cf919ea1122fc7c3a0b27b8ef0b37b1bcf9a2b76c2f2ee5c.
- Claude's review is technical evidence, not a substitute for owner acceptance; owner acceptance is now explicitly recorded above.

## Boundaries and remaining items

- Acceptance is limited to Step 5B.1 R2/R3. It does not accept all of Step 5B, close R1, or authorize Step 5C.
- R1 remains a documented low-severity residual traversal race.
- benchmark_openvino.py remains a separately identified modified file; owner attribution is known, but exact diff, timing and technical impact remain unverified.
- Current checkout storage compliance remains unverified; the checkout path is under OneDrive, contrary to the binding storage policy.
- Real inventory remains blocked pending storage verification and separate owner authorization.
- No additional code changes or evidence collection are required to close R2/R3. This status update does not authorize unrelated code changes, real-photo inventory, private-data processing, model inference/training, storage remediation, staging, source publication or other work outside the accepted scope.

## Repository synchronization

Documentation-only Council Pack update. No private photographs, image-level manifest data, hashes, annotations, permission evidence, identifying metadata, model weights, credentials, local inventory outputs or source code are included.
# AUTHORITATIVE PROJECT STATUS ADDENDUM — 2026-12-30

**This is the latest project snapshot.** Earlier entries are retained as historical records and are superseded wherever they conflict with this addendum.

## Current position

- COUNCIL-031 remains PAUSED by owner; resume phrase: `COUNCIL-031-RESUME`. It is not owner-accepted.
- COUNCIL-033 Step 5A remains NOT OWNER ACCEPTED.
- COUNCIL-033 Step 5A.1 correction was explicitly OWNER ACCEPTED on 2026-12-29, limited to that correction.
- COUNCIL-033 Step 5B implementation is reported complete locally. Claude's 2026-12-30 independent technical audit returned **PASS WITH CONDITIONS**. Step 5B is **NOT OWNER ACCEPTED**.
- No facial-analysis model has been selected or commercially cleared.

## COUNCIL-033 — Step 5B audit status (2026-12-30)

### Evidence reviewed by Claude

- Step 5B source/test archive SHA-256: `d80b124dee40445a478ca35dac7e18e402603c7f6f2ea9820da50bc28c0ad992`.
- Archive: 19 entries; CRC clean; all 18 payload entries listed in `SHA256SUMS.txt` matched.
- Claude's submitted Linux suite: 117 run, 111 passed, 1 failed, 5 skipped, 0 errors.
- A scratch-only test adjustment produced 117 run, 112 passed, 0 failed, 5 skipped. This was not a production-source correction or a clean submitted-suite pass.
- Codex-reported Windows direct-Python result: 117/117 passed. This was not independently reproduced by Claude.
- Claude verified the reported source changes and performed synthetic-only probes/mutation checks on scratch copies. No real photographs or private inventory were used.

### Findings and disposition

- **F1 CLOSED:** inventory output now round-trips through serialization and the public loader.
- **F2 CLOSED for demonstrated cases:** directory link swap, removal and replacement cases are detected and fail the inventory.
- **F3 CLOSED:** the traversal tests detect removal of the relevant identity/unvisited-folder checks.
- **F4 CLOSED in code:** owner-default eligibility is constrained by the owner's explicit policy decision. A remaining test gap is recorded as R3.
- **F5 CLOSED:** unreadable and unrecognized conditions are tested separately and affect completion status.
- **F6 CLOSED:** non-UTF-8/surrogate folder-link handling no longer crashes and staging cleanup was demonstrated.
- **F7 PARTIALLY CLOSED:** post-hash identity checks are exercised; the post-open identity test still fails on Linux because its trigger relies on an `lstat` call count.
- **F8 CLOSED:** schema 1 rejects the schema 2 `purposes` field.
- **R1 LOW — residual race:** deleting and recreating a folder during traversal can reuse the same inode on Linux, allowing a run to report complete with an incomplete record set. Claude recommends documenting this residual race.
- **R2 MEDIUM — OPEN:** `test_open_inventory_file_post_open_lstat_identity_recheck` fails on Linux because the test trigger counts `lstat` calls. Correct the test trigger to respond to the file having been opened, not a call count, then rerun the actual Linux suite.
- **R3 LOW — OPEN:** add a regression test proving that removing the default-acquisition-class guard is detected; Claude's mutation probe showed an owner training record could otherwise be accepted under an approved `synthetic` default.
- **R4 MEDIUM — OWNER ORIGIN CONFIRMED:** the owner clarified on 2026-12-30 that the `benchmark_openvino.py` modification was made by the owner. Do not attribute it to Codex or Step 5B. Its exact diff, timing and technical impact remain unverified; this clarification is not technical acceptance of the file.

### Deferred and residual risks

- Cloud-sync source preflight still fails open for unconfigured OneDrive for Business, Dropbox, Google Drive and iCloud roots.
- Hard links to outside files can be inventoried.
- Output check/use and source-walk races remain.
- Windows junction, fixed-drive and handle behaviour is based on Codex-reported execution, not Claude's independent Windows execution.
- Current checkout storage compliance has not been verified. The binding storage policy remains in force; verification/remediation is deferred.
- Real inventory remains prohibited until storage state is verified and separately accepted/authorized by the owner.

### Authorization boundary

- No Step 5C or further Step 5B correction cycle is authorized by this audit. The owner previously directed that no further correction cycle be initiated automatically.
- No real inventory, private-photo access, model inference/training, storage remediation, file migration, source publication or other Git changes are authorized by this status record.
- The owner-approved primary-dataset purposes remain local facial analysis, non-publishing annotations, local model evaluation and local model training, subject to stricter per-image, subject/privacy, client/contractual and third-party-content restrictions.
- No external transfer/publication/redistribution of private photographs or annotations is authorized. Derived-weight commercial deployment, redistribution or publication requires separate clearance and owner authorization.

## Repository synchronization

This is a documentation-only status update. It contains governance and non-identifying technical status only; no private photographs, image-level manifest rows, hashes, annotations, permission evidence, identifying metadata, model weights, credentials, local inventory outputs, source code or audit archives are included. It does not constitute technical acceptance of Step 5B or authorize real inventory.

---

# AUTHORITATIVE PROJECT STATUS ADDENDUM — 2026-12-29

**This is the latest project snapshot.** Earlier entries are retained as historical records and are superseded wherever they conflict with this addendum.

## Current position

- Project: AI Photography Studio — local-first, assisted professional editing (Option A), with architecture intended to support future high-automation workflows (Option B).
- Gate 0: CLOSED / OWNER ACCEPTED.
- Gate A: CLOSED / OWNER APPROVED WITH BOUNDED CONDITIONS.
- COUNCIL-006 model-agnostic facial-analysis foundation: Gate B CLOSED / OWNER ACCEPTED, limited to that foundation.
- COUNCIL-014 synthetic scoring harness: Gate B CLOSED / OWNER ACCEPTED WITH CONDITIONS, limited to that harness.
- COUNCIL-031: PAUSED by owner; not owner-accepted. Resume phrase: `COUNCIL-031-RESUME`.
- COUNCIL-033: Step 5A implementation package received and inspected. Step 5A is **NOT OWNER ACCEPTED**. A targeted Step 5A.1 correction is now owner-authorized and pending implementation evidence.
- No facial-analysis model has been selected or commercially cleared.

## COUNCIL-033 — Step 5A and Step 5A.1 status

### Step 5A package review

- The supplied Step 5A ZIP contained 27 entries; its CRC check passed and all 26 payload entries listed in its SHA-256 manifest matched.
- Coordinator independently ran the supplied focused test suite on Linux: 105 tests, 100 passed, 1 failed, 5 skipped, 0 errors.
- The failing test is `test_post_hash_path_and_handle_rechecks_reject_changed_targets`. The test's `Path.resolve` patch interferes with Linux opened-handle path lookup, causing an unexpected safety-error branch.
- Codex-reported Windows result: 106/106 passed. This was not independently reproduced on Windows by the coordinator.
- The Linux failure is a test-portability/evidence defect; it is not by itself proof that the production safeguard is defective. It nevertheless contradicts the claim that the portability issue was fully corrected.
- The real `os.walk` mid-traversal replacement test and separate unreadable/corrupt/unrecognized completion tests passed in the coordinator's Linux run.
- Step 5A remains implemented/reported but not owner-accepted. No Gate B acceptance is implied.

### Step 5A.1 authorization

On 2026-12-29, the owner authorized a narrowly scoped correction:
1. Separate the path-change and opened-handle-change test branches without globally patching `Path.resolve` in a way that interferes with handle lookup.
2. Preserve all production identity, size, containment, post-hash path and post-hash handle checks.
3. Demonstrate mutation sensitivity for both post-hash safeguards.
4. Run the complete focused suite on Linux where available and on Windows, reporting exact results separately.
5. Regenerate the source/test archive and SHA-256 manifest.

**Current Step 5A.1 status:** AUTHORIZED — IMPLEMENTATION EVIDENCE PENDING. No Step 5A.1 result has yet been supplied or verified. Do not report it as implemented or passed.

### Boundaries

- Synthetic fixtures only; no real photographic inventory, private photo access, model inference or training.
- No dependency changes, storage remediation, file migration, COUNCIL-031 changes, Git staging/commit/push/merge/rebase or source-code publication under Step 5A.1.
- No real inventory until the binding storage policy is verified and the owner separately accepts and authorizes that activity.
- The 2026-12-29 owner-approved primary-dataset purposes are local facial analysis, non-publishing annotations, local model evaluation and local model training, subject to stricter image-level restrictions, privacy/subject review, contractual and third-party-content restrictions. This does not authorize external transfer/publication of private data or commercial deployment/redistribution/publication of derived weights.
- Unsplash Lite and MIT–Adobe FiveK restrictions remain unchanged; Unsplash Full remains excluded.

## Repository synchronization

This branch is a documentation-only progress update. It records non-identifying governance and test status only. It contains no photographs, image-level manifest rows, hashes, annotations, permission evidence, model weights, credentials or local inventory outputs. It does not publish Step 5A/5A.1 source code or archives, and it does not constitute technical acceptance.

---

# AUTHORITATIVE PROJECT STATUS ADDENDUM — 2026-12-24

**Read this addendum as the current snapshot.** Older snapshots below are preserved as historical records; superseded restrictions and task states remain historical, not current authorization.

## Current position

- Project: AI Photography Studio, local-first and non-destructive.
- Gate 0: CLOSED / OWNER ACCEPTED (2026-12-19).
- Gate A: CLOSED / OWNER APPROVED WITH BOUNDED CONDITIONS (2026-12-21), supplemented by the owner's explicit 2026-12-24 activity authorization below.
- COUNCIL-006 model-agnostic facial-analysis foundation: Gate B CLOSED / OWNER ACCEPTED, limited to that foundation.
- COUNCIL-014 synthetic scoring harness: Gate B CLOSED / OWNER ACCEPTED WITH CONDITIONS, limited to that harness.
- COUNCIL-031: PAUSED by owner; not Gate B accepted. Resume phrase: `COUNCIL-031-RESUME`.
- COUNCIL-032D: dataset governance policy owner-approved; documentation synchronization in progress on `council/2026-032d-dataset-governance`.
- COUNCIL-033 Step 1: bounded reproducible evaluation data/annotation foundation instruction issued; implementation not yet evidenced.
- No facial-analysis model has been selected or commercially cleared.

## Owner-approved dataset policy

- `input/benchmark 3/`: primary owner-supplied photographs. Owner confirms personally taken/owned. Local processing, annotation, evaluation and internal model training authorized subject to subject/privacy, client/contractual and third-party-content flags.
- Unsplash Lite: secondary dataset; internal ML research/training under supplied licence. Commercial deployment of resulting weights unresolved.
- Synthetic fixtures: controlled known-answer testing.
- Unsplash Full: excluded.
- MIT–Adobe FiveK: separate research-only track; commercial/product permission unresolved.
- Existing COUNCIL-005 POC data: retain 83 approved for limited local facial analysis and non-publishing annotations; six excluded. No expansion to training.

## Owner authorization — 2026-12-24

The owner explicitly authorized photograph processing, model training, code changes and publication of project documentation to GitHub as broad activity categories. This supersedes older blanket statements that these activity categories were not authorized. It does not supersede dataset-specific restrictions, third-party rights, subject privacy requirements, model licensing or downstream commercial-use restrictions.

## Privacy and storage qualifications

- Keep private photographs, image-level manifests, hashes, annotations, consent/permission evidence and identifying metadata out of GitHub and external AI services.
- The project directory was previously reported OneDrive-synced. Do not claim fully local-only processing until the current sync state and scope are checked. This documentation sync does not change sync settings.
- The project is for editing assistance, not identity recognition, identity verification, cross-image face matching, surveillance or profiling. Any such scope change requires separate owner authorization and privacy/legal review.
- Public documentation contains policy and non-identifying status only.

## Repository synchronization boundary

The COUNCIL-032D branch is documentation-only. No photographs, private manifest rows, hashes, annotations, permission evidence, model weights or local inventory outputs are published. No model inference, training or private-photo inventory is performed by this documentation task. PR review/merge is separate from technical Gate B acceptance.

---

# AUTHORITATIVE PROJECT STATUS ADDENDUM — 2026-12-23

**Read this addendum as the current snapshot.** Older snapshots below are preserved as historical records; several contain superseded task and gate statements.

## Current position

- Project: AI Photography Studio, local-first and non-destructive.
- Gate 0: CLOSED / OWNER ACCEPTED (2026-12-19).
- Gate A: CLOSED / OWNER APPROVED WITH BOUNDED CONDITIONS (2026-12-21).
- COUNCIL-006 model-agnostic facial-analysis foundation: Gate B CLOSED / OWNER ACCEPTED (2026-12-22), limited to that foundation.
- COUNCIL-014 synthetic scoring harness: Gate B CLOSED / OWNER ACCEPTED (2026-12-22), limited to that harness.
- COUNCIL-031: PAUSED by owner (2026-12-23); not Gate B accepted. Resume phrase: COUNCIL-031-RESUME.
- No facial-analysis model has been selected or commercially cleared. No public deployment, resale or redistribution is authorized.

## COUNCIL-031 evidence snapshot

Codex reports Step 6 implemented locally and 65/65 focused tests passing. The final audit package was reported as a 17-entry ZIP with SHA-256 715110f0480089ae46ffcd2ad3291821b1fb91a400d59462a2e59bef55183b09; manifest SHA-256 a75cf9fbf9d105155593b9086320b9a282aabb63526a18d1ca5ad9ce7b6fedf1. These are reported package details, not independently revalidated in this repository synchronization.

Claude's Step 5 re-audit was PASS WITH CONDITIONS and predates Step 6. DeepSeek's subsequent desk review could not verify the full source or rerun tests. Therefore Step 6 changes remain pending targeted independent re-audit. N-1/N-2 are provisionally addressed by the reported correction; N-3, L-1–L-5 and I-1–I-3 remain documented. No owner acceptance has occurred.

## Repository synchronization boundary

This update is a documentation-only Council Pack synchronization. It does not publish source changes, local-only audit ZIPs, private photographs, the private rights register, permission evidence, model assets or credentials. COUNCIL-031 remains paused and separate from this documentation PR.

## Next steps

1. Keep COUNCIL-031 paused until COUNCIL-031-RESUME.
2. On resumption, obtain a targeted Claude Step 6 delta audit or record an explicit owner-approved waiver.
3. Reconcile findings and request owner Gate B acceptance.
4. Obtain separate authorization for any code publication or branch closure.
5. Continue model provenance and evaluation planning within existing Gate A restrictions; do not select or integrate uncleared models.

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

# Authoritative project snapshot — 2026-12-21

**Current task:** COUNCIL-2026-005 — Facial Intelligence POC baseline assessment and Gate A evidence preparation.  
**Gate 0:** CLOSED under DEC-2026-010 (owner accepted 2026-12-19).  
**Gate A:** NOT READY / NOT APPROVED.  
**Implementation:** NOT AUTHORIZED.

## Current dataset boundary

The owner-approved POC dataset is exactly 89 image files:
- `input/benchmark/`: 26 JPEG files.
- `input/benchmark 2/`: all 63 image files (36 DNG, 10 ARW, 5 NEF, 10 CR2, 2 JPEG).
- `downloads/` and all other paths are excluded.
- Ten ARW files previously failed Pillow identification. They remain in scope as unresolved readability/format cases; do not label them corrupt or remove them from the register.

## Rights register and clearance convention

The actual 89-row register and permission evidence remain restricted locally and must not be committed. The owner supplied the updated status convention in `COUNCIL-2026-005_CLEARANCE_STATUS_CONVENTION.md`. Status labels describe evidence/approval state, not blanket legal clearance.

Owner approval of the status treatment is documented for 83 rows (26 Unsplash and 57 Signature Edits). Six remain `UNRESOLVED - EXCLUDE FROM POC UNTIL VERIFIED`. A source licence review does not itself clear AI training, facial/biometric analysis, annotation, derived data, model weights, subject releases or contractual scope. Any `CLEARED FOR SPECIFIC SCOPE` entry must identify the precise owner-authorized local POC scope and supporting evidence. It does not authorize model training/weights, public deployment, resale, redistribution or a competing photo service. Licence authenticity/current terms remain unverified unless separately evidenced.

## Privacy and execution restrictions

OneDrive sync is owner-confirmed ON. Keep photographs, the private CSV and permission evidence restricted locally. Do not upload them to GitHub or external services. No image processing, visual inspection, inference, annotation, benchmark, training, model selection, model download, dependency/environment change or implementation is authorized.

## Next work

Reconcile the private register against the approved five-status convention and resolve evidence gaps without processing or transferring images. Then complete exact model/code/weights/training-data/licensing review, privacy and subject/contract scope review, candidate compatibility smoke-test planning, and benchmark design. Any test execution requires a separately approved bounded task and Gate A owner approval.

This dated snapshot supersedes earlier contradictory historical scope/status summaries in this file. Historical records are retained as evidence and are not silently rewritten.

---

# Current Project State

**Last updated:** 2026-12-19 (owner confirmed active OneDrive sync and professional photographs in input/downloads)  
**Updated by:** ChatGPT — Council Coordinator (Claude review and reconciliation; owner-provided context)  
**Current milestone:** COUNCIL-2026-005 — baseline assessment and reviews complete; owner confirmed active OneDrive sync and professional-photo training data; Gate A evidence preparation.  
**Overall status:** Gate 0 is closed under DEC-2026-010. Copilot local verification is owner-accepted; Claude review and ChatGPT reconciliation are complete; DeepSeek local verification was waived due to access limitations. Owner confirms OneDrive sync is active and `input`/`downloads` contain professional photographs intended for AI training. Dataset rights, subject permissions, contractual authority and cloud-sync controls remain unverified. Gate A is NOT READY; no implementation, model download, package change or inference test is authorized.

## Verified repository state

- GitHub repository: `Hamara-Jillo/AI-PHOTO-STUDIO`.
- Local Windows checkout was initially reported on 2026-12-15 at `bb12e038aec2a9ea85770200d3e2eb52c9efa625`. On the subsequent owner-reported synchronization, `git pull --ff-only` fast-forwarded it to `9bd62a35f0d60733afb61bf9991474a2e06aec5e` (`Clarify POC baseline brief execution status`); `git status -sb` showed `main...origin/main` with no divergence or working-tree changes. This is the latest supplied local Git evidence.
- Local remote: `origin https://github.com/Hamara-Jillo/AI-PHOTO-STUDIO.git` for fetch and push.
- GitHub `main` was independently checked and points to the same commit `bb12e038aec2a9ea85770200d3e2eb52c9efa625`; the local checkout is therefore synchronized with the remote at the time checked.
- The latest commit is `Update project state with backend smoke-test results` (2026-12-15 00:29:33 +0300). Its parent is `84f7964022f58e965c36be7d15500bc169a789bf` — `Removed double init of the models`. The current terminal output does not show a separate later application-source commit; do not describe `bb12e03` as a source-code commit.
- The latest GitHub history includes the duplicate-initialization change, but its effect has not been confirmed by a controlled local rerun.
- Git Gate 0 is **not complete**: a verified restorable backup, annotated baseline tag, dedicated task branch and independent verification have not been evidenced.
- The local `.gitignore` was previously found to contain malformed PowerShell wrapper lines around otherwise valid ignore patterns. Its current correction status has not been demonstrated.
- Model weights are local and should not be committed without an explicit decision. Do not commit private/client photographs, secrets, virtual environments, caches or generated outputs.

## Verified development environment

- OS: Windows; project path last supplied as `C:\Users\Administrator\OneDrive\Documents\Hubby's Stuff\Projects\product-bg-remover`.
- Hardware: Intel Core i5-1145G7, 16 GB RAM, Intel Iris Xe integrated graphics; no NVIDIA CUDA GPU.
- Python: 3.14.7 64-bit in the active virtual environment.
- Key packages reported: PyTorch 2.15.0+cpu, OpenVINO 2026.5.0, Transformers 5.25.1, timm 1.0.31, Pillow 13.0.0, OpenCV 5.1.0.95, NumPy 2.5.5, Gradio 6.33.0, Hugging Face Hub 2.5.0.
- `pip check` reported no broken requirements; required imports were successful.
- OpenVINO devices reported: CPU and GPU. CUDA unavailable.
- Local BiRefNet PyTorch checkpoint and OpenVINO IR files are present. Clean-install reproducibility and dependency pinning remain unverified.

## Completed inference smoke tests — 2026-12-15

All three backends successfully processed the same large benchmark photograph:

- Input: `input/benchmark/joey-zhou-7C7aPOaP8_k-unsplash.jpg`
- Original dimensions: 6336 × 9504 (approximately 60.2 megapixels).
- Each output preserved the original dimensions and was saved as an RGBA PNG.
- Transparency verification passed for all three outputs.

| Backend | Reported processing time | Fully transparent | Fully opaque | Partially opaque |
|---|---:|---:|---:|---:|
| OpenVINO GPU | 16.21 s | 85.47% | 1.15% | 13.38% |
| OpenVINO CPU | 33.35 s | 85.47% | 1.17% | 13.36% |
| PyTorch CPU | 62.94 s | 85.47% | 1.17% | 13.36% |

### Interpretation and limitations

- These are successful single-image smoke tests, not the council's standardized benchmark.
- OpenVINO GPU was fastest in these observed runs; the GPU result was about 2.06× faster than OpenVINO CPU and 3.88× faster than PyTorch CPU. Treat these ratios as preliminary, not as reproducible performance claims.
- Similar alpha distributions do **not** prove pixel-level equivalence, identical edge quality or professional retouching quality.
- The terminal showed model-initialization messages twice during each backend run. The latest GitHub commit is titled “Removed double init of the models”; whether it resolves the observed behavior must be verified using the updated local source and a controlled rerun.

### Output locations

- OpenVINO GPU: `output/joey-zhou-7C7aPOaP8_k-unsplash_removed.png`
- OpenVINO CPU: `output/backend-tests/openvino-cpu/joey-zhou-7C7aPOaP8_k-unsplash_removed.png`
- PyTorch CPU: `output/backend-tests/pytorch-cpu/joey-zhou-7C7aPOaP8_k-unsplash_removed.png`

## Initial visual report — QA-HAIR-001 (historical; superseded by COUNCIL-2026-004)

**Title:** Crown and perimeter extraction defect  
**Severity:** High  
**Status:** Historical initial owner report. Subsequent COUNCIL-2026-004 analysis revised the crown interpretation and tested two RGB-only halo-removal hypotheses.  
**Disposition:** Superseded by the COUNCIL-2026-004 negative experimental result and DEC-2026-009. No production implementation was authorized.

Reported visible concerns in the close-up:
- Grey/wispy region above the auburn crown creating an unnatural second outline (reported as severe crown contamination).
- Greyish fringe around upper and side hair boundaries (reported as significant perimeter halo).
- Individual hair strands remain visible, but preservation of all original flyaways is inconclusive.
- Ear and neck transitions may also require inspection.

The original unprocessed photograph paired with the exact corresponding output is required to distinguish genuine subject detail from retained background pixels. The current close-up alone does not establish that distinction.

### Alpha-channel verification and discrepancy

The owner reran `inspect_output.py` against all three exact original full-resolution output PNGs on the Windows project. Results reproduced the earlier measurements:

| Output | Fully transparent | Fully opaque | Partially opaque |
|---|---:|---:|---:|
| OpenVINO GPU | 85.47% | 1.15% | 13.38% |
| OpenVINO CPU | 85.47% | 1.17% | 13.36% |
| PyTorch CPU | 85.47% | 1.17% | 13.36% |

All three files were PNG, RGBA, 6336 × 9504, and passed the existing transparency verification.

A separate audit of a supplied close-up reported 2.03% fully transparent, 97.97% fully opaque and 0% partial alpha. That close-up is a separate artifact; its reported alpha values do not override the measurements from the original full-resolution PNGs. Whether the close-up was cropped, flattened, converted or otherwise transformed before inspection is unknown.

**Conclusion:** The original full-resolution outputs have substantial intermediate alpha. The claim that those exact outputs are binary-alpha is disproven by the reproducible Windows diagnostics. Soft alpha does not establish a correct hair matte: segmentation leakage, halos and edge-colour contamination can remain.

## COUNCIL-2026-003 — Initial hair extraction investigation (historical limitations)

- Qwen's read-only investigation ran in `/workspace` at a separate initial-commit sandbox with no remotes.
- The six requested local engine/pipeline files and the three original output PNGs were unavailable in that sandbox.
- Consequently, Qwen could not verify the actual local pipeline, inspect original output pixels or independently resolve alpha statistics.
- Qwen reported a pipeline description involving fixed stretch resize, no padding and ICC profile discard. This conflicts with the earlier direct inspection of GitHub `engine/inference.py`, which showed aspect-ratio-preserving resize into a 1024 × 1024 canvas, padding, crop of padding and LANCZOS mask resize. Since Qwen lacked the target source files, its alternative pipeline description is **not accepted as verified**.
- Qwen's suggestions about resolution limits, missing matting and edge decontamination are investigation hypotheses, not established root causes.
- The owner subsequently verified the original Windows output alpha statistics, confirming soft alpha on the three full-resolution PNGs.
- No code, model, dependency, configuration or project file was changed by the Qwen read-only investigation.

### Disposition of the initial hair investigation

The read-only source/image investigation described above is historical. COUNCIL-2026-004 subsequently ran two isolated RGB-only decontamination experiments on a matched original/output pair. Those experiments failed the no-new-fringing criterion and the owner accepted the negative result. The apex crop correction also refuted the separate crown-hole interpretation for the inspected region. See the COUNCIL-2026-004 section below for the evidence and limitations.

The halo thread is parked. Do not continue the investigation, run further un-mix variants, or modify the pipeline or quality gate without a new owner-approved task. Image-processing changes remain subject to mandatory Claude final audit.

## COUNCIL-2026-004 — BiRefNet hair halo experiments (complete; negative result)

**Owner disposition:** Accepted and parked under DEC-2026-009 on 2026-12-15.

The following findings are recorded from the consolidated experiment report supplied by the owner. ChatGPT has not independently rerun the scripts or re-inspected the local image files.

### Matched image pair and isolation

- Original: `input\\benchmark\\joey-zhou-7C7aPOaP8_k-unsplash.jpg`.
- Processed: `output\\joey-zhou-7C7aPOaP8_k-unsplash_removed.png`.
- Both images are reported as a matched 6336 × 9504 pair; ICC profile was present.
- Both experiments operated on this same pair and changed RGB only.
- Alpha integrity, dimensions integrity and ICC preservation passed in both experiments.
- Diagnostic scripts and outputs were kept under `temp\\`; no production files under `engine\\`, `services\\` or the project root were changed. The report states the Git worktree was clean at verification time.

### Experiment results

| Signal | Experiment 1 — global background estimate | Experiment 2 — per-row estimate |
|---|---:|---:|
| Ring-vs-core ΔE on black | -14.67 | -3.06 |
| Ring-vs-core ΔE on white | -23.49 | -3.86 |
| Edge colour spread | Not reported | 52.33 → 73.15 |

- Experiment 1's apparent ΔE improvement was accompanied by a visible blue-fringe artifact; the metric did not establish halo removal.
- Experiment 2 produced warm/orange speckling around stray hairs and the bun, plus a thin bright apex rim. The edge colour-spread regression guard increased, so the no-new-fringing acceptance criterion failed.
- The white-canvas ring-vs-core measurement is confounded by legitimate hair translucency and cannot independently certify success.
- The per-row estimator used a row-local median of `alpha == 0` pixels. The report found that this population can include transparent subject regions and that the studio background varies vertically in colour. These observations explain why a single global or row-local background estimate may be unsuitable, but the sole causal contribution of each factor has not been independently isolated.

### Crown finding correction

- The initial crown-hole interpretation is refuted for the supplied apex crop.
- The reported minimum subject y-coordinate was 4073 in a 9504-pixel-high image; the upper frame region was empty wall, not missing head content.
- The corrected apex crop showed a normal soft hair boundary rather than a distinct segmentation hole.
- This does not establish that every hair region is free of segmentation error; it removes the evidence for a separate crown hole in this inspected sample.

### Final disposition and limitations

- The two tested constant-background un-mixing variants are rejected for this image. Do not run another un-mix variant as a continuation of this task.
- The perimeter halo is consistent with background colour remaining in partially transparent RGB edge pixels, but the experiments do not prove that one mechanism fully explains every visible edge artifact or that the halo is universally unavoidable.
- LANCZOS ringing was not isolated and remains untested as a possible contributor to halo width.
- Full-frame visual validation was incomplete; the report's visual assessment relied on the supplied crop and available metrics.
- No model replacement, alpha modification, resolution change, dependency change or production code change is authorized.
- Edge-colour extension is deferred and would require a new task and explicit owner approval.
- An RGB-contamination metric for `edge_metrics.py` is deferred; do not modify the quality gate under this decision.

### Authorized next planning task

The owner authorized preparation of the read-only Facial Intelligence POC baseline assessment. The brief is:

`AI_Council_Pack/COUNCIL-2026-005_FACIAL_INTELLIGENCE_POC_BASELINE_ASSESSMENT.md`.

Preparation is complete; no Qwen assessment has been executed or claimed in this update. COUNCIL-2026-002 remains the active Git Gate 0 task. The POC baseline brief does not authorize code changes, package installation, model downloads or implementation. The POC requires separate Gate A approval after Gate 0 owner acceptance.

## Existing product direction

- Local-first AI Photography Studio for portrait/headshot, wedding/event, fashion/beauty, family/maternity and commercial photography.
- Shared editing engine with workflow profiles/presets; background removal remains one module.
- Priority capability remains the Facial Intelligence POC: detect all visible faces, face boxes, landmarks and facial-region masks; inspect each face; handle no-face, low-confidence and occlusion cases; benchmark on actual hardware.
- Candidate technologies remain unselected. Any new model/dependency/download requires the four-part licence review (code, weights, dataset provenance/licence, redistribution/commercial use) and owner Gate A approval.
- Preserve originals, use non-destructive recipes, maintain human control and prioritize identity/skin-texture preservation.
- No client photographs may be sent to external AI services without verified provider/plan terms, written permission and explicit owner authorization.

## AI Council governance

The owner-approved rotational council remains in force: ChatGPT coordinates and synthesizes; Claude independently reviews; Qwen implements approved tasks; DeepSeek performs independent QA; Gemini performs visual QA where relevant; Grok challenges product assumptions. The owner retains final authority.

Approved decisions:
- DEC-2026-001 — Rotational AI collaboration.
- DEC-2026-002 — Qwen as primary implementer.
- DEC-2026-003 — Sequential ChatGPT–Claude technical review.
- DEC-2026-004 — Shared handover and decision log.
- DEC-2026-005 — Deterministic risk classes and mandatory audit triggers.
- DEC-2026-006 — Review transparency and privacy safeguards.
- DEC-2026-007 — Git rollback baseline, pre-approval licensing, bounded QA and benchmark method.
- DEC-2026-008 — Owner approval of the revised council operating framework.

## Current active task and implementation gate

- **Task ID:** COUNCIL-2026-002
- **Title:** Establish verified Git baseline, backup and task-branch workflow.
- **Assigned implementer:** Qwen.
- **Status:** Owner-approved; local repository is now confirmed clean and synchronized with `origin/main`, but Gate 0 remains incomplete.
- **Outstanding Gate 0 evidence:** restorable backup and location/scope; safe `.gitignore`; reviewed tracked/untracked/staged files; annotated baseline tag; dedicated task branch; independent DeepSeek verification.
- **Constraint:** No new application feature implementation until Gate 0 passes and the owner accepts it. Read-only investigation and planning may continue.

## Immediate next steps

1. Complete remaining COUNCIL-2026-002 Gate 0 items and obtain DeepSeek verification; a clean synchronized `main` branch alone is not a completed rollback baseline.
2. The COUNCIL-2026-005 Facial Intelligence POC baseline assessment brief has been prepared. Qwen's read-only assessment execution has not yet been claimed; the handoff should use the actual Windows checkout, and Qwen must stop if it cannot access the real source/environment.
3. Do not install MediaPipe or other packages, download model weights, alter the environment or implement POC code during the baseline assessment.
4. Have Claude review material licensing, privacy, compatibility and risk claims; have DeepSeek independently verify factual inventory/results where applicable. ChatGPT then reconciles the actual reviews and prepares a proposed Gate A packet.
5. After Gate 0 owner acceptance and completion/review of the POC assessment, present a separate Gate A proposal. No POC implementation or new dependency/model download before owner approval.
6. Keep the BiRefNet halo thread parked. Edge-colour extension and RGB-contamination metrics in `edge_metrics.py` require separate proposals and explicit owner approval.
7. For formal backend performance claims, use the approved protocol: fixed permission-cleared dataset/settings, one separately reported cold-start measurement, three warm measured runs and median, exact environment/model/backend/precision, per-image and total time, and peak process RAM.

## Not yet established

- The relative contribution of original RGB edge-colour contamination, model alpha uncertainty and interpolation to the observed perimeter halo.
- Whether LANCZOS interpolation materially increases halo width; it was not isolated.
- Whether a different foreground-matting or edge-colour method would improve hair cutouts without introducing artifacts; no such method has been approved or tested.
- Visual equivalence or professional edge quality across backends.
- Standardized comparative throughput, memory usage or batch reliability.
- Whether the latest GitHub duplicate-initialization change resolves the repeated initialization messages.
- A verified restorable backup, annotated baseline tag, dedicated task branch and independent Gate 0 verification.
- Clean-install reproducibility and dependency compatibility outside the current environment.
- Any Facial Intelligence implementation or validated face-analysis capability.


---

## Latest Gate 0 progress update — 2026-12-19

**This dated section is the authoritative progress snapshot and supersedes older status statements above where they conflict.** It records evidence supplied by the owner in the continuing Windows PowerShell session; ChatGPT has not independently accessed the Windows filesystem.

### Repository and local Git evidence

- Repository: `Hamara-Jillo/AI-PHOTO-STUDIO`.
- Latest supplied synchronized commit: `3224a0df23b4192faa12200026eb757954806a29` (`3224a0d`); local `main`, `origin/main` and `council/2026-002-git-baseline` were reported fast-forwarded to this commit.
- Annotated tag `baseline-20261216` remains at `9bd62a35f0d60733afb61bf9991474a2e06aec5e`, preserving the earlier baseline.
- The pre-existing Git bundle at `backup\baseline-20261216\repo.bundle` was reported as verified, with SHA-256 `BB5A2EB28256C8ADA92AC6C23C565BAE40AB59764FF51BCA9AE54124CF817E6D`. The bundle contains complete Git history; it is not a backup of ignored working assets.
- The latest reported local status was `M .gitignore` and `?? backup/` on `council/2026-002-git-baseline`. No commit or push of these changes was reported.
- The `.gitignore` correction was locally verified with `git check-ignore`; `.env.example` is intentionally not ignored.

### External USB backup — destination checked, copy pending

- D: and E: are partitions on the same physical USB device, reported as `VendorCo ProductCode`, BusType USB, Healthy.
- D: is the NTFS `VENTOY` partition: 15,694,032,896 bytes total and 8,243,707,904 bytes free at inspection.
- E: is the small FAT `VTOYEFI` partition and is not a backup destination.
- Existing personal files and folders were found at the D: root. They must remain untouched; no formatting, repartitioning, mirroring or deletion is authorized.
- The proposed destination `D:\AI-PHOTO-STUDIO-BACKUP` was confirmed absent.
- A recursive project inventory reported 49,835 files and 5.28 GiB total. A full copy would leave approximately 2.39 GiB free on D: based on the contemporaneous volume reading.
- **No Robocopy execution result, completed external copy, destination inventory or SHA-256 comparison has been supplied.** The USB backup is therefore pending, not verified.
- The next operation is the previously supplied non-destructive Robocopy copy into a dated project subfolder, followed by review of Robocopy's exit code and summary, then file-count/size and SHA-256 verification. Do not use `/MIR` or `/PURGE`.

### Gate 0 disposition

**Gate 0 remains OPEN / NOT ACCEPTED.** The external USB backup is not yet complete or verified. The final local Git review, independent DeepSeek verification and owner Gate B acceptance are also outstanding. Do not start implementation or claim Gate 0 acceptance until all required evidence is reviewed and the owner accepts it.

### Immediate next steps

1. Complete the non-destructive copy to the D: Ventoy data partition without touching existing files.
2. Verify copied file counts, sizes and SHA-256 hashes; record any inaccessible or changing files and resolve discrepancies.
3. Perform the final local Git review, including `git status --short --branch`, `git diff -- .gitignore`, staged/untracked inventory, branch/ref/tag targets and confirmation that no sensitive files are staged.
4. Obtain DeepSeek's independent verification against the actual evidence; do not fabricate or infer its approval.
5. Present the consolidated Gate 0 evidence to the owner for Gate B acceptance.
6. Only after acceptance, proceed with the read-only COUNCIL-2026-005 assessment on the actual Windows checkout. No implementation, dependency installation or model download is authorized by this progress update.


---

## Authoritative Gate 0 progress update — 2026-12-19 (latest)

**This section supersedes earlier Gate 0 status statements in this file, including the earlier 2026-12-19 snapshot, wherever they conflict.** Evidence below was supplied by the owner from the actual Windows PowerShell session. ChatGPT has not independently accessed the Windows filesystem.

### Local repository and baseline

- Project checkout: `C:\Users\Administrator\OneDrive\Documents\Hubby's Stuff\Projects\product-bg-remover`.
- Active local task branch: `council/2026-002-git-baseline`.
- Baseline commit: `7dc9edcaf4ca584c2b76fca73fb681de74582ad3` — `Establish verified Git safety baseline`.
- The baseline commit changes only `.gitignore`.
- Final supplied `git status --short --branch` output: `## council/2026-002-git-baseline` (clean worktree).
- Local `main` remains at `3eb162c64b28b901b981c1b076b533d618c1b830`, tracking `origin/main` as of the last local branch check. The task branch baseline commit has not been pushed.
- Annotated tag `baseline-20261219` exists and resolves to `7dc9edcaf4ca584c2b76fca73fb681de74582ad3`.
- Earlier annotated tag `baseline-20261216` remains intact and points to `9bd62a35f0d60733afb61bf9991474a2e06aec5e`.
- The corrected `.gitignore` was reviewed and tested: `.env` is ignored; `.env.example` is intentionally not ignored; virtual environments, caches, generated input/output/temp/log assets, model assets, quality reports and the backup folder are excluded. Earlier filename-pattern checks found no tracked paths matching the inspected sensitive-file or image/model patterns. These checks are not a comprehensive secret scan.

### Fresh Git recovery bundle

- Path: `backup\baseline-20261219\repo.bundle`.
- Size: 153,981 bytes.
- SHA-256: `EAD126457BEA5B6F5031BFF14C9595FB38FECADB9782EF20BD498F9D59DEFA59`.
- `git bundle verify` succeeded and reported: `The bundle records a complete history.`
- Bundle contains four refs:
  - `refs/heads/council/2026-002-git-baseline` → `7dc9edcaf4ca584c2b76fca73fb681de74582ad3`
  - `refs/heads/main` → `3eb162c64b28b901b981c1b076b533d618c1b830`
  - `refs/tags/baseline-20261219` → annotated tag object `100f8d31b25059956fd6e1cc1722c10e5e095bd5`
  - `refs/tags/baseline-20261216` → annotated tag object `9020e49518e76595b28410af5eaa8118d6225fdb`
- The peeled target of `baseline-20261219` was separately verified as the baseline commit above.

### Existing external USB backup

- The full project copy already exists at `D:\AI-PHOTO-STUDIO-BACKUP\product-bg-remover-20261219`.
- Previously supplied verification covered 49,835 source files (5.28 GiB): zero missing files and zero SHA-256 mismatches.
- Per the owner's explicit direction, no further USB check or repeat copy is planned for this Gate 0 review.

### Current Gate 0 disposition

**Gate 0 remains OPEN / NOT ACCEPTED.** The local Git baseline, annotated tag, clean worktree and fresh recovery bundle are evidenced; the existing external backup has previously been hash-verified. Remaining items are:

1. DeepSeek independent review of the supplied evidence, including limitations and unverified assumptions.
2. ChatGPT reconciliation of DeepSeek's original findings against the evidence.
3. Explicit owner Gate B acceptance.

The earlier filename-pattern checks must not be described as a comprehensive secret scan. The external backup evidence is owner-supplied and is not independently re-run in this review. No implementation, dependency installation, model download, source-code change or task-branch push is authorized.

### Documentation synchronization note

The owner explicitly authorized this progress update on GitHub. Only these council status documents are being updated on the remote default branch; this is not a push of the local task branch or application source. The local checkout's `main` may need a later fetch/fast-forward to incorporate these documentation-only remote commits before further Git work.

### Next action

Submit the independent Gate 0 verification brief to DeepSeek. Preserve its complete original response, then reconcile findings and request the owner's explicit Gate B decision. Only after Gate 0 acceptance may COUNCIL-2026-005 proceed as a read-only Facial Intelligence POC baseline assessment; implementation remains subject to separate Gate A approval.


---

## Gate 0 closure — owner acceptance — 2026-12-19

**Status: CLOSED / ACCEPTED BY OWNER.** The owner explicitly accepted Gate 0 after reviewing the DeepSeek independent verification verdict (**PASS WITH CONDITIONS**) and ChatGPT's reconciliation.

### Acceptance evidence

- Baseline commit: `7dc9edcaf4ca584c2b76fca73fb681de74582ad3`; the commit changes only `.gitignore`.
- Annotated tag `baseline-20261219` resolves to that commit; the earlier `baseline-20261216` tag remains intact.
- The task branch is `council/2026-002-git-baseline`; the supplied final worktree status was clean.
- Recovery bundle: `backup\\baseline-20261219\\repo.bundle`, 153,981 bytes, SHA-256 `EAD126457BEA5B6F5031BFF14C9595FB38FECADB9782EF20BD498F9D59DEFA59`. `git bundle verify` reported complete history and the expected refs.
- Existing USB project backup at `D:\\AI-PHOTO-STUDIO-BACKUP\\product-bg-remover-20261219` was previously verified across 49,835 files with zero missing files and zero SHA-256 mismatches. Per owner instruction, no repeat verification was performed.
- DeepSeek verdict: **PASS WITH CONDITIONS**. Its concern that the tag target was unverified is resolved by the supplied peeled-tag and commit-change evidence.

### Accepted residual risks and limitations

1. **No verified offsite backup:** the existing USB copy is an external physical backup, but not an offsite backup. This residual single-location risk is accepted for Gate 0.
2. **No comprehensive content-based secret scan:** the recorded filename-pattern checks and manual review do not prove that no secrets exist in tracked file contents.
3. **No test restore of the Git bundle:** bundle integrity and complete-history verification passed, but a separate clone/restore test has not been performed.

These are recorded as accepted residual risks, not as completed hardening actions. A test restore and broader secret scan may be proposed separately; neither is a retroactive condition of this acceptance.

### Authorization and next gate

- COUNCIL-2026-002 Gate 0 is closed.
- The next authorized task is **COUNCIL-2026-005**, limited initially to a **read-only Facial Intelligence POC baseline assessment** on the actual Windows checkout.
- No application source changes, dependency installation, model downloads or implementation are authorized by Gate 0 closure.
- Any implementation or new dependency/model download requires a separate owner-approved Gate A decision, including the required four-part licence review.
- Before further local Git work, synchronize the local `main` safely with the documentation-only commits already made to remote `main`; do not reset, force-update refs, or merge `main` into the task branch without a deliberate plan.

---

## COUNCIL-2026-005 — Claude independent review received and reconciled — 2026-12-19

**Latest authoritative Facial Intelligence progress snapshot.**

- **COUNCIL-2026-002 / Gate 0:** CLOSED and owner-accepted under DEC-2026-010. Do not reopen or repeat USB checks.
- **COUNCIL-2026-005 baseline assessment:** Copilot-executed read-only report completed against the actual Windows checkout. Qwen did not execute it.
- **Claude independent review:** RECEIVED; verdict **PASS WITH CONDITIONS**. Original review preserved verbatim in [COUNCIL-2026-005_CLAUDE_INDEPENDENT_REVIEW.md](COUNCIL-2026-005_CLAUDE_INDEPENDENT_REVIEW.md). Claude had no local checkout/repository/image access; its independent verification covers public documentation only.
- **ChatGPT reconciliation:** RECORDED in [COUNCIL-2026-005_CHATGPT_RECONCILIATION.md](COUNCIL-2026-005_CHATGPT_RECONCILIATION.md).
- **DeepSeek independent local verification:** PENDING.
- **Gate A:** NOT READY / NOT APPROVED. No implementation, model selection, model download, package change or inference smoke test is authorized by this update.

### Owner-provided context

1. The intended AI Photography Studio product is commercial / intended to be sold. This was missing from the original brief and report and materially raises licensing risk.
2. The owner reports that the existing application/background-removal stack was tested before the Python upgrade. That does not cover face candidates; package/API imports are not candidate inference.
3. The owner reports that available images carry a free licence. This is owner-asserted, unverified and does not establish facial-analysis permission or subject consent/releases.

### Material review findings

- **Critical proposed risk:** BiSeNet/CelebAMask-HQ if the exact weights are confirmed to be trained on or derived from the non-commercial dataset. The weights-to-dataset link remains inferred/unknown pending primary evidence and legal review.
- **High proposed risk:** YuNet training-data rights. The WIDER FACE non-commercial claim is secondary-source only; primary terms remain unread. MIT model-file terms do not settle training-data or commercial rights.
- **Medium proposed risk:** MediaPipe model bundle/asset terms remain unresolved beyond source-code licensing.
- **High unresolved privacy risk:** the project path is under OneDrive Documents, but sync status and image-folder provenance are unknown. Do not claim cloud exposure as verified.
- Dataset permission, facial-analysis consent, coverage, annotations and full-resolution representativeness are unestablished.
- 25 metadata FileNotFoundError results and one OSError remain undiagnosed.
- Benchmark additions include confidence sweeps, face/small-face definitions, per-stratum counts/uncertainty, mapped landmark ground truth, inter-annotator agreement, decode/inference timing, thermal/power conditions, face-count scaling and parser leakage measures.

### Next actions

1. Owner clarifies OneDrive sync status and whether input/downloads contain client images.
2. Record who authorized Copilot as the local inspection operator; do not attribute the assessment to Qwen.
3. DeepSeek independently verifies local inventory and reproducible read-only checks, including resolution summaries, unreadable-path diagnosis, Python/package inventory and cv2.FaceDetectorYN availability.
4. Obtain primary model cards, asset notices and training-data terms; legal review is required for unresolved commercial rights.
5. Prepare a one-row-per-image rights/consent manifest. A 20–30 image owner-shot starter set is a recommendation only; the 60–100 target remains unfulfilled.
6. Add Python 3.14.7 inference smoke tests for each exact candidate to the approved POC plan. Run only after explicit owner authorization and rights clearance.
7. After DeepSeek's complete original review, ChatGPT reconciles and presents remaining issues to the owner.

**Governance boundary:** No model is selected; no candidate has completed inference under Python 3.14.7; no image is confirmed permission-cleared for facial analysis; no legal clearance is established; Gate A remains unapproved.

---

## COUNCIL-2026-005 — Copilot local verification accepted (2026-12-19)

**Owner acceptance:** The owner accepted VS Code Copilot's supplied local read-only assessment as the official local verification evidence for COUNCIL-2026-005. Copilot is recorded as the local inspection operator; Qwen did not execute this assessment. The complete supplied report is archived at [COUNCIL-2026-005_COPILOT_LOCAL_VERIFICATION_REPORT.md](COUNCIL-2026-005_COPILOT_LOCAL_VERIFICATION_REPORT.md).

**Verification outcome:** PASS WITH CONDITIONS. Copilot accessed the actual Windows checkout and reported a clean worktree on `council/2026-002-git-baseline` at `7dc9edcaf4ca584c2b76fca73fb681de74582ad3`. It verified the project venv's Python 3.14.7 64-bit environment, relevant package imports, CPU-only PyTorch/CUDA unavailability, OpenVINO CPU and Intel Iris Xe device enumeration, and bounded image metadata counts (28 files in `input`; 1,305 candidate paths in `downloads`).

**Important reconciliation:** Copilot's report is a historical snapshot and says Claude/DeepSeek reviews are pending. Claude's review and ChatGPT reconciliation were already recorded separately. DeepSeek local verification is waived at the owner's direction because DeepSeek cannot access the local checkout or repository. Copilot's report is the accepted local evidence; this does not imply DeepSeek reviewed or verified it.

**Outstanding verification gaps:** The report does not state the result of the specifically requested `cv2.FaceDetectorYN` attribute check. It also does not provide min/median/max megapixels per folder or diagnose the 25 `FileNotFoundError` and one `OSError` inventory failures. These remain open. Dataset permission, facial-content coverage, OneDrive sync status, exact model-asset/training-data rights, candidate inference compatibility, quality, latency and memory remain unverified.

**Incidental side effect:** Copilot disclosed creation of `C:\Users\Administrator\AppData\Local\matplotlib\fontlist-v3.11.0.json`. It was not removed. No project source, dependency, configuration or Git state change was reported.

**Gate status:** Gate 0 remains closed under DEC-2026-010. COUNCIL-2026-005 local baseline verification is complete with the above conditions. Gate A remains NOT READY / NOT APPROVED. No model selection, download, dependency change, inference test, benchmark or implementation is authorized.


---

## COUNCIL-2026-005 — Owner clarification: OneDrive sync and professional-photo dataset (2026-12-19)

**Owner-provided clarification:** The owner confirms that OneDrive synchronization is active and that the project's `input` and `downloads` folders contain professional photographs intended for AI training.

### Interpretation and limits

- This resolves the earlier unknown about whether OneDrive sync is active and whether the folders contain professional photographs.
- It does **not** establish that the photographs are client-owned, owner-owned, licensed for AI training, or cleared for facial analysis. It also does not establish that every identifiable person has given the required notice/consent/release, or that photographer/client contracts permit model training.
- Active OneDrive sync means the project folders are synchronized with Microsoft's cloud service. The exact account type, tenant controls, retention, sharing/access configuration and applicable service terms have not been reviewed. Do not equate this with disclosure to an AI model provider, and do not claim unauthorized access or training by Microsoft.
- Treat all current `input` and `downloads` photographs as **restricted / not yet cleared for facial-intelligence POC use** until a per-image provenance and rights review is complete.

### Required handling

1. Do not upload these photographs to external AI services or share them with council agents/tools that require third-party transfer.
2. Do not run facial-analysis smoke tests, benchmarks, annotation or training on these photographs until the owner has verified the relevant rights, permissions and subject notices/consents and explicitly authorized the use.
3. Do not delete, move, rename, or bulk-modify the existing folders as an immediate response; preserve current project data and Git state.
4. Prepare a per-image manifest recording source/photographer, owner/client provenance, applicable licence and terms, AI-training permission, facial-analysis permission, identifiable-person status, subject release/consent/notice evidence, contractual restrictions, reviewer and clearance status.
5. If a POC dataset is needed before the existing collection is cleared, create a separate small dataset from newly captured owner-controlled photographs with documented written permission from each identifiable subject, or use suitable synthetic data. Keep it in a dedicated non-OneDrive local directory with controlled access; do not copy the existing collection wholesale.
6. Review OneDrive account/tenant and folder-sharing settings and the applicable Microsoft terms with the owner/organization before deciding whether any change to storage location is required.

**Gate A impact:** The privacy/provenance question is no longer unknown: OneDrive sync is active and professional photos are present. However, dataset permission and cloud-control evidence remain unresolved. Gate A remains NOT READY / NOT APPROVED. This clarification does not authorize any image processing, model training, inference, external transfer, model download, dependency change or implementation.

**Decision-log status:** This is an owner-provided factual clarification and handling constraint, not a new architecture/model-selection or implementation decision. No new DEC number is created.


---

## COUNCIL-2026-005 — Owner clarification: photographs supplied by a friend (2026-12-19)

The owner states that the professional photographs in `input` and `downloads` were provided by a friend and that the owner has full consent to use them.

**Evidence classification:** Owner-confirmed assertion; not independently verified and no written permission instrument has been reviewed. This is accepted as the owner's representation for planning and documentation. It does not, by itself, establish that the friend holds or can sublicense every relevant right, or that permission specifically covers commercial AI-model training, facial analysis, retention of derived datasets/weights, and identifiable subjects' rights.

**Next step:** Proceed with a proportionate per-image provenance and permission register, recording the friend as the stated source and marking rights-holder authority, licence/permission scope, subject permissions/releases and commercial AI-training coverage as owner-asserted / evidence pending until the available basis is documented. Do not require the owner to re-prove the statement before this documentation work proceeds.

**Handling boundary:** Existing photos remain restricted pending that register. No external transfer, facial inference, annotation, benchmarking, training, model download, dependency change or implementation is authorized by this clarification. Preserve the current folders and files.

**Gate A:** NOT READY / NOT APPROVED. No new DEC entry is created; this records an owner-provided provenance/consent assertion and updates the evidence plan, not a final legal clearance.


### Follow-on artifact — dataset rights register template (2026-12-19)

Created `COUNCIL-2026-005_DATASET_RIGHTS_MANIFEST_TEMPLATE.md` on `main`. It records the owner's friend-source/full-consent statement as an owner-confirmed assertion, separates assertion from reviewed evidence, and provides per-image fields for rights-holder authority, commercial AI training, facial analysis, derived data/model weights, subject permissions and contractual restrictions. It contains no image files or subject-identifying details and does not clear any image. No image processing or implementation was performed.


---

## Local Git ignore repair — completed locally (2026-12-19)

**Evidence source:** Owner-supplied Windows PowerShell output from the actual project checkout. The coordinator did not independently access the local filesystem or Git object database.

- A dedicated local branch was created: `council/2026-003-gitignore-repair`.
- The malformed committed `.gitignore` PowerShell here-string was replaced with actual Git ignore patterns for Python virtual environments/caches, project data directories, and local repository bundles under `backup/`.
- The owner verified all ten intended sample paths with `git check-ignore -v`: `.venv/`, `__pycache__/`, `downloads/`, `input/`, `output/`, `temp/`, `logs/`, `models/`, `quality_reports/`, and `backup/`.
- The two local repository bundle files remained physically present; the reported inventory was 2 files totaling 304,392 bytes. They no longer appear as untracked files because `backup/` is ignored.
- `git diff --check` and `git diff --cached --check` returned no whitespace errors. Git emitted an LF-to-CRLF working-copy warning on Windows; this was informational.
- The owner committed the one-file change as `db4cbf1` — `Fix malformed gitignore rules`. The supplied `git show --stat` showed only `.gitignore` changed (7 insertions, 2 deletions), and `git status --short --branch` showed a clean worktree on the repair branch.

**Publication status:** This commit is local only. The repair branch has not been pushed, merged, or published to GitHub. The Council Pack update records the owner-supplied local evidence; it does not publish the repair commit or change remote application code.

**Governance impact:** This is a narrow repository-maintenance correction, not an application implementation or architecture decision. It does not reopen Gate 0, change DEC-2026-010, or alter COUNCIL-2026-005. Facial Intelligence Gate A remains NOT READY / NOT APPROVED; implementation remains unauthorized.


---

## Local main branch cherry-pick — owner-supplied verification (2026-12-19)

**Maintenance update:** The owner subsequently synchronized local `main` with the then-current `origin/main` at `762afa821587ce3369a1bd86aa05a6c9d58d4c70`, then cherry-picked the already-reviewed local `.gitignore` repair onto `main`.

- New local `main` commit: `6662713` — `Fix malformed gitignore rules`.
- Original repair commit `db4cbf1` remains on local branch `council/2026-003-gitignore-repair`; the cherry-pick created a distinct commit on `main`.
- Owner-supplied `git status --short --branch` showed `main...origin/main [ahead 1]` with no other status entries. Thus local `main` was one commit ahead of the remote and the worktree was clean at the time of that output.
- Owner-supplied `git check-ignore -v` confirmed that `backup/baseline-20261219/repo.bundle` and `input/test.jpg` are ignored by the corrected rules.
- Backup files were not deleted or modified. No application source, dependency, model asset, baseline tag or Gate A decision was changed.
- No push was performed. Remote `main` remains at `762afa821587ce3369a1bd86aa05a6c9d58d4c70` in the supplied evidence; local `main` commit `6662713` remains unpublished.

**Evidence qualification:** All local branch, commit, ignore-check and worktree statements above are based on PowerShell output supplied by the owner. The coordinator did not independently inspect the Windows checkout.

**Governance:** This is a maintenance-only Git correction; no new decision-log entry is required. Gate 0 remains CLOSED under DEC-2026-010. The active task remains COUNCIL-2026-005. Facial Intelligence Gate A remains NOT READY / NOT APPROVED; no implementation, model download, package change, inference, annotation or benchmark is authorized.


---

## COUNCIL-2026-005 — Read-only inventory follow-up and exact POC dataset scope (2026-12-19)

**Owner scope clarification:** The only photographs intended for Facial Intelligence POC use are the 26 files in `input/benchmark/` and the 2 files in `input/benchmark 2/` (28 photographs total). The recursive `input/` inventory is not blanket permission to use other paths. The `downloads/` collection is excluded from the POC dataset and must not be used for facial inference, annotation, benchmarking or training under the current scope.

**Copilot read-only follow-up:** Owner-supplied report confirms `cv2.FaceDetectorYN` API availability in the project venv (no detector instantiated); API availability does not verify YuNet model availability, compatibility or inference. Metadata-only inventory reported 28 readable images under `input/` (26 in `benchmark`, 2 in `benchmark 2`) and 1,280 readable / 25 unresolvable paths under `downloads/`. The latter inventory is for diagnosis only and is outside the POC dataset. No cloud-placeholder flags were observed. No image pixels were inspected.

**Resolution statistics:** `input/`: min/median/max 5.594107 / 24 / 60.217344 MP; 25 images ≥10 MP, 17 ≥20 MP and 1 ≥40 MP. `downloads/`: min/median/max 0.064512 / 0.64 / 3.696640 MP. These describe dimensions, not proof of original/full-resolution status.

**Inventory errors:** The current scan reproduced 25 `FileNotFoundError` cases in `downloads/web_downloads`; cause unknown. They are not established as the same paths as the earlier 25 failures. The earlier `OSError` was not reproduced. No cleanup or modification is authorized.

**Integrity/evidence qualification:** Copilot reports no project writes, dependency changes, image modifications, model downloads, external-service access or Git mutations. Final status was `main...origin/main [ahead 1, behind 2]` with no changed paths: clean worktree but branch divergence. Exact branch HEAD, Python version and OpenCV version were omitted. This is owner-supplied Copilot evidence; ChatGPT did not independently inspect the local checkout.

**Rights and governance:** The owner's friend-source/full-consent statement remains an owner-confirmed assertion, not independently reviewed per-image clearance. The rights register and subject/contractual scope checks apply to the 28 images in the two named folders. Do not treat the remaining `input/` or `downloads/` files as POC candidates. Gate 0 remains CLOSED (DEC-2026-010); Gate A remains NOT READY / NOT APPROVED. No inference, annotation, benchmark, training, model download, dependency change or implementation is authorized.

Full follow-up record: `COUNCIL-2026-005_COPILOT_READ_ONLY_INVENTORY_FOLLOWUP_2026-12-19.md`.


---

## COUNCIL-2026-005 — Repeat POC photo dataset verification — 2026-12-19

**Latest development:** Owner-supplied Copilot report from a second read-only inspection of only the two owner-approved POC directories. Full evidence: [COUNCIL-2026-005_REPEAT_POC_PHOTO_DATASET_VERIFICATION_2026-12-19.md](COUNCIL-2026-005_REPEAT_POC_PHOTO_DATASET_VERIFICATION_2026-12-19.md).

### Owner-defined scope remains unchanged

- `input/benchmark/`: 26 intended photographs.
- `input/benchmark 2/`: 2 intended photographs.
- Total: 28 intended POC photographs.
- All other `input/` paths and all of `downloads/` remain excluded.

### Repeat verification findings

- First directory: 26 JPEG image files, all passed Pillow `Image.verify()`; two additional Markdown files.
- Second directory: 63 image files (36 DNG, 10 ARW, 5 NEF, 10 CR2, 2 JPEG), rather than the expected two.
- Combined: 89 image files; 79 passed Pillow verification; 10 ARW files failed with `UnidentifiedImageError`.
- The two JPEGs in the second directory are `IMG_0997.jpg` and `IMG_1003.jpg`. Their presence matches the expected count, but the inventory does not independently establish their identity as the two intended POC photographs.
- Pillow verification of RAW files is not full-resolution RAW decoding; some TIFF dimensions are consistent with embedded previews. ARW identification failures do not prove corruption.
- No cloud placeholders were skipped and no cloud hydration was requested. OneDrive sync remains owner-confirmed, not independently tested by this scan.

**Verdict:** FAIL — the contents of the second directory do not reconcile with the previously declared 2-photo count. This is a folder-content discrepancy, not authorization to expand the POC dataset. Preserve all files unchanged.

### Git/evidence qualification

Copilot reported `main...origin/main [ahead 1, behind 6]` with no staged, unstaged or untracked paths. The behind count changed from 2 to 6 during the inspection; no fetch occurred and the cause is UNKNOWN. HEAD and working tree were reported unchanged. Exact HEAD SHA and Python version were omitted. ChatGPT did not independently inspect the local checkout.

### Governance and next task

Gate 0 remains CLOSED (DEC-2026-010). Gate A remains NOT READY / NOT APPROVED. No implementation, model selection, package change, download, inference, annotation, benchmark or training is authorized.

The next bounded task is completing the existing rights/provenance register for the 28 owner-scoped photographs only, in a restricted local location. No photographs or subject-identifying details belong in GitHub. The friend's source/full-consent statement remains owner-confirmed, not independently reviewed per-image legal clearance. No new DECISION_LOG entry is required.


## Owner correction — full second-folder inclusion (2026-12-20)

The owner clarified that all 63 image files in `input/benchmark 2/` are intended for the Facial Intelligence POC, not only the two JPEGs. The current scope is 26 JPEGs in `input/benchmark/` plus all 63 files in `input/benchmark 2/` (36 DNG, 10 ARW, 5 NEF, 10 CR2 and 2 JPEG), **89 files total**. The `downloads/` directory and other paths remain excluded.

The ten ARW files that failed the earlier Pillow verification remain in scope as unresolved readability/format cases. They are not to be excluded or declared corrupt. The rights/provenance register must cover all 89 files and remain restricted locally; no photographs or subject-identifying details are to be uploaded to GitHub or external services. This is a scope clarification only. Gate 0 remains CLOSED; Gate A remains NOT READY / NOT APPROVED; no image processing, inference, annotation, benchmarking, training, model downloads, dependency changes or implementation is authorized.


---

## COUNCIL-2026-006 — Foundation accepted, committed and published (2026-12-22)

**Current status: FOUNDATION OWNER-ACCEPTED, COMMITTED AND PUSHED.** This section is the latest authoritative status and supersedes earlier statements in this file that the foundation files were untracked, uncommitted, or not published.

### Owner acceptance and implementation

- The owner explicitly accepted COUNCIL-2026-006 on 2026-12-22. Gate B is CLOSED / OWNER-ACCEPTED for the model-agnostic facial-analysis foundation only.
- The four authorized changed files were committed with message `feat: establish facial analysis foundation`.
- Commit: `1b5610a9128c18e728c6087120c5c6d7edbbe24a`.
- Branch: `council/2026-006-facial-intelligence-foundation`.
- Copilot's final reported focused test result: 22 tests passed, zero failures.
- The committed scope contains only `face_analysis/contracts.py`, `face_analysis/input_validation.py`, `face_analysis/pipeline.py`, and `tests/test_face_analysis_foundation.py`. The package initializer was already part of the earlier foundation structure; the final authorized commit report identified the four modified/staged files.

### Publication verification — owner-supplied Copilot report

- Push succeeded; remote branch advanced from `1525ba4` to `1b5610a`.
- Local HEAD and remote branch SHA both equal `1b5610a9128c18e728c6087120c5c6d7edbbe24a`.
- Local tracking status: `0 0` ahead/behind; working tree clean.
- No merge into `main`, no file modifications during push, and no force-push were reported.
- Evidence qualification: these local Git and push facts are based on the Copilot report supplied by the owner. ChatGPT did not directly inspect the Windows checkout or independently execute Git commands.

### Acceptance boundary remains unchanged

This Gate B acceptance covers the model-agnostic contracts, provider protocols, input validation, non-destructive orchestration foundation and synthetic test coverage. It does not authorize model selection/integration, model or weight downloads, dependency/environment changes, private-photo inference/annotation/benchmarking, training/fine-tuning, public deployment, resale or redistribution. Existing background-removal functionality remains isolated.

### Next active work

Proceed to a bounded model and asset provenance clearance task. Qwen is the GitHub repository-access agent for repository-visible research and review; Copilot remains the local Windows checkout operator. Research must identify exact candidate code, checkpoint/weight files, training datasets and applicable primary-source licence/terms, including commercial use, redistribution, derived assets and restrictions. No candidate is selected by this status update. No download, execution, integration, dependency change or private-photo processing is authorized. Present evidence and a recommendation to the owner before any selection or acquisition.

---

## COUNCIL-2026-007 through COUNCIL-2026-013 — provenance, compatibility and dataset evidence (2026-12-22)

### COUNCIL-2026-007 — model and asset provenance research

Research-only review completed. COUNCIL-007 did not select or integrate a model; the separately authorized COUNCIL-011 asset acquisition is recorded below. Findings:

- MediaPipe Face Landmarker provides face landmarks/geometry, not semantic facial-region parsing.
- The exact official Face Landmarker asset evaluated later was `face_landmarker.task`, SHA-256 `64184E229B263107BC2B804C6625DB1341FF2BB731874B0BCC2FE6544E0BC9FF`.
- MediaPipe source/model licensing evidence does not establish complete training-data provenance. Commercial/legal clearance remains unresolved where exact data rights are not established.
- YuNet checkpoint provenance and rights remain unresolved; do not infer training-dataset terms from evaluation-dataset references.
- InsightFace code licensing does not grant commercial rights to non-commercial pretrained model-zoo weights.
- CelebAMask-HQ terms present material non-commercial and redistribution restrictions; it is not a commercially cleared route on the evidence reviewed.
- PP-HumanSeg is general human segmentation, not semantic facial parsing.
- No commercially cleared facial semantic parser was established among the candidates reviewed. This is not a universal claim about all possible parsers.

### COUNCIL-2026-008 and COUNCIL-2026-009 — MediaPipe compatibility

- Local environment reported Python 3.14.7 and MediaPipe 1.4.0.
- MediaPipe 1.4.0 exposed the supported FaceLandmarker API and imported successfully.
- MediaPipe 0.10.21 Windows wheel/runtime constraints did not justify downgrading the existing environment.
- No dependency downgrade or environment mutation was authorized or performed.

### COUNCIL-2026-010 and COUNCIL-2026-011 — asset inspection and synthetic smoke test

- No existing official task asset was found in the bounded local search.
- The owner authorized acquisition of the exact official asset and one synthetic smoke test.
- Asset stored outside the project at `%LOCALAPPDATA%\AI-PHOTO-STUDIO-MODELS\mediapipe\face_landmarker\1\face_landmarker.task`.
- Download succeeded; size 3,758,596 bytes; SHA-256 recorded above.
- FaceLandmarker IMAGE-mode construction and one synthetic geometric-image inference succeeded; zero faces were detected, as expected for the synthetic fixture.
- This establishes API/asset smoke-test feasibility only, not production suitability or private-photo benchmark performance.
- No private photographs were processed.

### COUNCIL-2026-012 — Facial Intelligence Benchmark Protocol

Protocol design received Grok product challenge and Claude technical review. Claude's final verdict was PASS WITH CONDITIONS and identified three High pre-approval conditions: prohibit model-assisted ground-truth annotation (or disclose it and exclude the affected candidate), explicitly decide evaluation-only MediaPipe permission, and validate the scoring harness against synthetic known-answer fixtures. Additional methodological issues and owner parameter decisions were recorded.

The owner explicitly permitted bounded local evaluation-only use of the existing MediaPipe asset before remaining training-data provenance questions were resolved, with no training, redistribution, publication, external transfer or commercial deployment. This permission did not authorize real-photo annotation or benchmarking and is not full legal clearance. COUNCIL-012 protocol execution and private-photo benchmark authorization remain separate owner decisions.

### COUNCIL-2026-013 — private dataset register reconciliation

Copilot performed the owner-authorized read-only register reconciliation:

- 89 unique image records; 83 marked cleared for the specifically described POC scope; 6 unresolved and excluded.
- Ten ARW records: nine among the 83 approved records and one among the six excluded records.
- No duplicate or unmatched IDs/paths were reported in the register.
- Register SHA-256 was unchanged.
- The task did not re-enumerate live image directories or compare the register against current filesystem contents. It is not a full filesystem reconciliation.
- No photographs were opened or processed; no external transfer or Git change occurred.
- Verdict: PASS WITH CONDITIONS. Formal owner acceptance of COUNCIL-013 was not recorded.

---

## COUNCIL-2026-014 through COUNCIL-2026-019 — synthetic scoring harness and independent audits (2026-12-22)

### COUNCIL-2026-014 — synthetic scoring harness

The owner authorized implementation and synthetic validation of a model-independent scoring harness. The work covers detection matching/scoring, landmark scoring, coordinate conventions and transformations, EXIF orientation, perturbation/determinism metrics, and synthetic known-answer tests.

- COUNCIL-014 initial implementation and correction rounds COUNCIL-015, COUNCIL-016 and COUNCIL-017 produced the current reported implementation.
- Claude independently audited correction rounds. H1 pixel-centre coordinate mapping was closed; subsequent numeric, regression and documentation findings were corrected or retained as explicitly open limitations.
- Copilot reported 43 focused tests passed, 0 failed, 0 skipped, with no warnings on Python 3.14.7, NumPy 2.5.5, Pillow 13.0.0 and OpenCV 5.1.0.
- Claude independently reran the 43-test suite on supplied copies under Python 3.12.3/Linux and performed additional mathematical/property checks. Claude did not verify the Windows execution itself.
- The 43-test result is COUNCIL-017 historical evidence. It was not rerun in COUNCIL-018, COUNCIL-019 or COUNCIL-020.

### COUNCIL-018 and COUNCIL-019 — documentation corrections

- COUNCIL-018 corrected audit-documentation issues and received Claude's PASS WITH CONDITIONS documentation audit.
- COUNCIL-019 corrected historical attribution and wording. Claude's independent audit dated 2026-12-22 returned PASS WITH CONDITIONS. E1–E4 were closed.
- Claude identified G1–G4 as low-severity record-keeping errata: (G1) semantics-report pointer was added in COUNCIL-018, not COUNCIL-019; (G2) COUNCIL-019 also replaced the COUNCIL-017 C2 bullet; (G3) COUNCIL-019 replaced the COUNCIL-018 F1 paragraph in place; and (G4) the COUNCIL-015/EXIF-vs-NME distinction was added after the original COUNCIL-016 report.
- The owner/coordinator disposition is to record G1–G4 as errata without another correction round. No critical, high or medium findings were reported.
- M4, M5, C3 and earlier unresolved low-severity findings remain open.

### COUNCIL-014 owner decision — Gate B closed with conditions

On 2026-12-22, the owner explicitly stated: “I formally accept COUNCIL-014 with the conditions listed above.”

**Status: ACCEPTED WITH CONDITIONS; Gate B CLOSED for the synthetic scoring harness only.**

Conditions:
- M4 remains open: no multi-face landmark-to-face association or aggregation layer.
- M5 remains open: missing landmarks can be omitted from NME; NME must not be used alone and must be reported with missing-prediction and visible-ground-truth counts.
- C3 remains open: extreme finite numerical values can overflow during distance aggregation and produce infinite mean displacement/NME.
- Earlier unresolved low-severity findings remain documented.

This acceptance does not authorize private-photo annotation or benchmarking, model selection/integration, training/fine-tuning, dependency/environment changes, deployment, resale or redistribution. Those activities require separate owner authorization and applicable gates.

---

## COUNCIL-2026-020 — final evidence fingerprint and local Git verification (2026-12-22)

Copilot supplied the following read-only local verification report:

- Branch: `council/2026-006-facial-intelligence-foundation`.
- HEAD: `1b5610a9128c18e728c6087120c5c6d7edbbe24a`.
- Status: no staged or tracked modifications; eleven listed paths were untracked (eight Council reports plus the three scoring harness source/test files).
- Git emitted the existing warning that `C:\Users\Administrator\.config\git\ignore` was inaccessible; status completed successfully.
- No staging, commit, push, merge, rebase, branch switch, file modification, test execution or private-data access occurred during this read-only verification.

### COUNCIL-014 source/test SHA-256 fingerprints

| File | SHA-256 |
|---|---|
| `tests/scoring_harness.py` | `ACD232B366C6D9105FE0F9D28D9BA55DC89FE35402684977B2801CD5813EDAF5` |
| `tests/test_scoring_harness.py` | `04F4EF4783EF9F10AA4F85A313BEAF07F71F12597EF6A55A31502BD6CE3BC31A` |
| `tests/test_scoring_coordinates.py` | `8A3E027DF4575C0B9CF70DF720408FD7E305B5EBD47742FA9D22071943E6F6FA` |

### Final report SHA-256 fingerprints

| Report | SHA-256 |
|---|---|
| COUNCIL-014 scoring semantics correction | `01736CC5B668655FF9A29FB4AB73BAF6AE697A764722DF3F35F91121484D3629` |
| COUNCIL-015 implementation | `D288DDA32BC98F3CF7D5FEF72A567B46C9002C77FDBCCAA34A0C02146616BE47` |
| COUNCIL-016 implementation | `BCBFAC478F6F39FB02AD1910CCB838CDEE67773AA1BCECE0BAECA609604D9031` |
| COUNCIL-017 implementation | `F975FCA93B198140C7FDE0FDABBAFA1419FC55289BFC7AA02D9A475AD8333102` |
| COUNCIL-018 implementation | `0BBBC3108D7D6DA0FEB17A65313EFC9A8F8B4BEB26EB66E688EC955B093DFB46` |
| COUNCIL-019 implementation | `F81AD51F8944F9D6AF8BC4009A7C7E80659FA704FF23968B00768372F17FAADE` |

**Comparison limitation:** COUNCIL-017 did not record earlier SHA-256 values for the source/test files. Exact byte-for-byte comparison with COUNCIL-017 is therefore unavailable. COUNCIL-018 and COUNCIL-019 reports state that source/tests were unchanged in their documentation-only rounds, but the current fingerprints alone cannot prove continuity back to COUNCIL-017.

The report files and scoring harness files remain local/untracked according to the supplied COUNCIL-020 status. This synchronization does not publish those files.

---

## Current authoritative disposition — 2026-12-22

- Gate 0: CLOSED / owner-accepted.
- Gate A: CLOSED / approved with bounded conditions.
- COUNCIL-006 foundation: Gate B CLOSED / owner-accepted; committed and pushed on its feature branch, not merged into `main`.
- COUNCIL-014 synthetic scoring harness: Gate B CLOSED / owner-accepted with conditions.
- COUNCIL-019 independent documentation audit: PASS WITH CONDITIONS; G1–G4 recorded as errata, no further correction round recommended.
- COUNCIL-020 evidence fingerprint: completed as a Copilot-supplied local verification report; Git/local facts are not independently executed by ChatGPT.
- Open findings: M4, M5, C3 and earlier unresolved low-severity findings.
- No private-photo benchmark, annotation, model selection, model integration, training, deployment, resale or redistribution is authorized by COUNCIL-014 acceptance.
- The COUNCIL-014 local artifacts are not published to GitHub by this status update.
- No new engineering task is authorized by this status update. The next milestone requires a separate owner decision and task-specific scope/authorization.
