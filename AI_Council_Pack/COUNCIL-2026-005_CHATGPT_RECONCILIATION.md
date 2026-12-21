# COUNCIL-2026-005 — ChatGPT Reconciliation of Claude's Independent Review

**Date:** 2026-12-19
**Coordinator:** ChatGPT — Council Coordinator and Technical Synthesis
**Input:** Claude's original review, preserved verbatim in COUNCIL-2026-005_CLAUDE_INDEPENDENT_REVIEW.md
**Claude verdict:** PASS WITH CONDITIONS
**Gate A:** NOT READY / NOT APPROVED
**Implementation:** NOT AUTHORIZED

## 1. Reconciliation boundary

Claude had no local checkout, repository or image access. Its review is independent of the local inspection but does not independently verify Copilot's local findings. Claude explicitly states that its VI label covers no local claims. DeepSeek's independent local verification remains pending.

This reconciliation does not rewrite Claude's original review, convert recommendations into owner decisions, or authorize implementation.

## 2. Owner-provided context to carry forward

1. **Commercial intent:** The owner confirms that the AI Photography Studio is intended to be sold. This material context was missing from the original brief/report and must be included in future licensing and Gate A records.
2. **Python 3.14 evidence boundary:** The owner reports that the existing application/background-removal stack was tested before the Python upgrade, including BiRefNet. That does not cover face candidates. The baseline confirms package/API imports but no candidate model inference. Face-candidate inference under the actual Python 3.14.7 project environment remains unverified.
3. **Existing image licence claim:** The owner reports that the available images carry a free licence. This is owner-asserted and unverified. It does not by itself establish permission for facial analysis or releases/consent from every identifiable person depicted.

## 3. Licensing findings and severity

| Candidate | Claude's proposed risk | Reconciliation |
|---|---|---|
| BiSeNet / CelebAMask-HQ | Critical | Treat as a commercial-product blocker if the exact weights' relationship to the non-commercial dataset is confirmed. The weights-to-dataset link is currently inferred/unknown, not conclusively established. Obtain primary evidence and legal review. |
| YuNet | High | A secondary source claims WIDER FACE training data with non-commercial terms; primary terms remain unread. MIT licensing of model-directory files does not resolve training-data rights or commercial redistribution. Treat commercial clearance as unknown pending primary-source and legal review. |
| MediaPipe bundle | Medium | Apache-2.0 source code does not establish rights for every model asset, task bundle, geometry metadata component or training dataset. Obtain Google's primary model cards, notices and exact asset terms. |

These are proposed risk ratings, not legal conclusions or owner-approved model selections. The four-part licence test remains mandatory: code, pretrained weights/assets, training-data provenance/licence, and redistribution/commercial-use rights.

## 4. Dataset permissions, consent and OneDrive

- The 28 input images and 1,305 downloads paths are metadata inventory only. No facial content coverage, annotations, individual image licence, facial-analysis permission or subject release has been established.
- Record the owner's free-licence statement as owner-asserted, unverified. Do not label any image permission-cleared until source, licence and applicable consent/release status have been checked.
- A licence permitting general reuse may not grant permission for facial analysis. Rights of identifiable people depicted must be assessed separately; do not assume a photographer/model release covers facial analysis or a commercial AI product.
- Create a one-row-per-image manifest: file identifier/path, source and URL, licence/terms, date checked, identifiable-person status, facial-analysis permission basis, release/consent status, owner/client provenance, reviewer and clearance status. Preserve licence/release evidence where available.
- Prefer a small owner-shot set with written consent from identifiable subjects, plus synthetic or face-free negatives. Claude's 20–30 image starter set is a recommendation, not a confirmed resource or a replacement for the eventual 60–100-image target.
- The project path is under OneDrive Documents, but sync status and whether image folders contain client material are unknown. This is an unresolved privacy risk, not proof that images have been uploaded. Confirm folder sync status. If sync is active or uncertain, keep the approved POC dataset in a separate non-synced local location.

## 5. Python 3.14 and candidate smoke tests

- The baseline establishes Python 3.14.7 and package/API imports. It does not establish that each face model loads and completes inference.
- Add a mandatory candidate smoke-test entry to the POC evidence plan: for each exact candidate approved for testing, load its model asset and run one inference on a permission-cleared representative image under the actual Python 3.14.7 project environment.
- Record Python executable/version, full package versions, model filename/version and SHA-256, backend/device, image dimensions, success/failure, latency and peak process RAM.
- Do not run smoke tests, install packages or download assets until the owner authorizes the bounded POC test stage and exact asset rights are cleared. A smoke test is a compatibility check, not an accuracy benchmark or proof of commercial rights.
- Qwen or Copilot may execute only if explicitly assigned and able to access the actual Windows checkout. Attribute the actual operator; do not attribute Copilot's assessment to Qwen.

## 6. Technical and inventory additions

1. Face Landmarker includes a built-in short-range detector. Any resulting small-face/group limitation is currently an inference. A future approved comparison may test the bundled detector and, separately, an externally detected face crop if the APIs support it. This is not an architecture decision.
2. Report min/median/max megapixels and resolution strata for input and downloads; include a full-resolution photography stratum.
3. Diagnose the 25 FileNotFoundError results and one OSError read-only: path lengths, existence, file attributes/cloud-placeholder indicators and exact exceptions. Do not modify files.
4. Do not infer web provenance from square dimensions or folder names.
5. Capture a complete package inventory and SHA-256 hashes for exact model assets in every approved benchmark.
6. Verify cv2.FaceDetectorYN exists in the installed OpenCV 5.1.0 environment using a read-only check. Do not rely on the dynamic-input YuNet/OpenCV 5.x claim until supported by primary documentation or a direct authorized smoke test.
7. Verify exact PyTorch/OpenVINO conversion support before proposing parser conversion. Review CelebA terms as well as CelebAMask-HQ terms if the parser provenance depends on that dataset.

## 7. Benchmark methodology extensions

Retain the baseline report's proposed metrics and add:
- Define what counts as a face, including partial/background faces, reflections and posters.
- Define small-face size after the detector's actual resize, not only in original-image pixels.
- Include a confidence-threshold sweep.
- Report per-stratum sample counts and uncertainty; do not overclaim rates from sparse 60–100-image strata.
- Map the 478-point topology to a hand-annotated subset before calculating landmark NME; measure inter-annotator agreement.
- Separate decode/preprocessing time from inference time; record power mode, thermal state, background load, and min/median/max latency.
- Include face-count scaling (1, 2, 5, 10 faces) where the dataset supports it.
- Distinguish exceptions, empty results, invalid landmarks and low-confidence outputs.
- For parsing, measure skin-mask leakage into eyes, lips and hair in addition to per-class IoU/Dice.
- Set no numeric pass thresholds until dataset and baseline evidence exist. Recall-priority remains a proposal for owner consideration, not an adopted criterion.

## 8. Copilot substitution governance

The report attributes execution to VS Code Copilot and states Qwen did not execute it. The reason given is Copilot's access to the actual Windows checkout. However, a separate explicit owner authorization record for this substitution has not been located in the current Council records. Mark authorization status as to-be-confirmed/documented; do not retroactively claim Qwen execution or infer approval from the fact that Copilot ran.

## 9. Consolidated Gate A blockers

Gate A remains NOT READY. Required evidence/actions:
1. Commercial intent recorded in the authoritative Council context.
2. OneDrive sync status and whether input/downloads contain client images.
3. Per-image rights/consent manifest; the owner-asserted free licence is not enough.
4. Permission-cleared, annotated dataset with face-size, group, pose, occlusion, lighting, no-face and full-resolution coverage.
5. Primary-source and legal review of exact MediaPipe assets, YuNet training-data terms and any parser's weight/dataset provenance; no unresolved non-commercial restriction for a sold product.
6. Diagnosis of unreadable inventory paths.
7. Reproducible Python 3.14.7 candidate smoke tests for exact rights-cleared assets, when authorized.
8. Measured quality, latency and memory baseline; complete environment and model hashes.
9. Owner-approved numeric acceptance criteria after baseline evidence.
10. Explicit record of who authorized the Copilot substitution.

## 10. Next council sequence

1. Owner clarifies OneDrive sync/client-image status and Copilot-substitution authorization; decide whether a small owner-shot consented starter set can be created.
2. DeepSeek independently verifies local inventory facts and reproducible read-only commands from the actual Windows checkout, including unreadable-file diagnosis, image resolution summaries, Python/package facts and cv2.FaceDetectorYN availability. DeepSeek must identify anything it cannot independently verify.
3. Obtain primary model cards, asset notices and training-data terms; legal review remains necessary for unresolved commercial rights.
4. ChatGPT reconciles DeepSeek's complete original response without overwriting Claude's review.
5. Owner decides whether and how to authorize a narrowly scoped Gate A test stage.

## 11. Explicit non-decisions

This reconciliation does not approve BiSeNet, YuNet, MediaPipe or any other model; conclude that a candidate is legally cleared for commercial distribution; declare existing images permission-cleared; confirm OneDrive sync or third-party exposure; commit the owner to providing 20–30 images; authorize model downloads, smoke tests, benchmarks, dependency changes or application implementation; or approve Gate A.

**Outcome:** Claude's PASS WITH CONDITIONS review is accepted as an independent review input. The baseline assessment remains suitable for owner review, but the project is not ready for Gate A. DeepSeek's independent verification and the listed owner/licensing/data clarifications are next.

---

## 12. Copilot local verification — owner-accepted evidence (2026-12-19)

### 12.1 Owner acceptance and attribution

The owner accepted the complete supplied VS Code Copilot local read-only assessment as the official local verification evidence for COUNCIL-2026-005. The report is preserved in [COUNCIL-2026-005_COPILOT_LOCAL_VERIFICATION_REPORT.md](COUNCIL-2026-005_COPILOT_LOCAL_VERIFICATION_REPORT.md).

- Execution operator: VS Code Copilot, using the actual Windows checkout.
- Qwen did not execute the assessment.
- The owner-approved handover designated Copilot as the local inspection operator; the owner's subsequent acceptance confirms the report as the official evidence.
- DeepSeek local verification is waived at the owner's direction because it cannot access either the local checkout or the repository. This is an access-based waiver, not a negative technical review and not an endorsement of Copilot's claims by DeepSeek.
- Claude's independent review remains complete and preserved verbatim. The report's statement that Claude and DeepSeek reviews are pending is a historical snapshot and is superseded by this Council update.

### 12.2 Copilot report — key locally verified findings

Copilot reports that it accessed:

`C:\Users\Administrator\OneDrive\Documents\Hubby's Stuff\Projects\product-bg-remover`

It verified:
- Branch `council/2026-002-git-baseline`, HEAD `7dc9edcaf4ca584c2b76fca73fb681de74582ad3`, clean worktree.
- `main` and `origin/main` both at `7fcdda14d5bb56fb14067935fa63c3465ff18eb1`; task branch and `main` are different commits.
- Annotated tag `baseline-20261219` points to the task-branch HEAD.
- Project virtual environment is Python 3.14.7 64-bit. The PowerShell session's default `python` resolves to base `C:\Python314\python.exe`; the venv was queried explicitly and was not activated in that session.
- MediaPipe 1.4.0 imports, including Tasks vision FaceDetector and FaceLandmarker APIs; OpenCV 5.1.0, NumPy 2.5.5, Pillow 13.0.0, PyTorch 2.15.0+cpu, OpenVINO 2026.5.0, Transformers 5.25.1, timm 1.0.31, Gradio 6.33.0 and Hugging Face Hub 2.5.0 were reported.
- `pip check` returned no broken requirements.
- PyTorch CUDA is unavailable. OpenVINO enumerated CPU and Intel Iris Xe GPU; OpenCV reported OpenCL availability. These are device/API availability findings, not candidate inference or performance evidence.
- `requirements.txt` does not explicitly list MediaPipe or OpenVINO and contains unpinned dependencies.
- `input` contained 28 image candidates; `downloads` contained 1,305 image paths. Metadata was read for 1,279 downloaded images. Twenty-five paths raised `FileNotFoundError` and one raised `OSError`; causes remain unknown.
- No face-specific model asset was identified in the inspected model inventory; no model was downloaded.
- No photographs were visually inspected, no inference was run and no benchmark was performed.

### 12.3 Conditions and omissions — not silently treated as verified

The following items remain open because Copilot's report did not provide the requested evidence or did not resolve the issue:

1. **OpenCV YuNet API:** The handover explicitly requested a read-only check for `cv2.FaceDetectorYN`. The report confirms OpenCV 5.1.0 and OpenCL/DNN target availability but does not state whether `cv2.FaceDetectorYN` exists. Record as NOT REPORTED / NOT VERIFIED, not as present or absent.
2. **Resolution summary:** Per-folder minimum, median and maximum megapixels and a full-resolution stratum were requested but not reported. The report gives common dimensions and unique-dimension counts only.
3. **Unreadable inventory paths:** The 25 `FileNotFoundError` and one `OSError` are disclosed but not diagnosed. The inventory is not fully reconciled.
4. **OneDrive and image provenance:** Sync status and whether folders contain client photographs remain unknown. No image permission/consent manifest or permission-cleared facial-analysis subset was established.
5. **Candidate inference:** Imports and device enumeration do not prove exact candidate assets run under Python 3.14.7, nor do they establish accuracy, latency, memory use or GPU acceleration.
6. **Licensing:** Copilot's report is a screening assessment, not legal clearance. Exact MediaPipe asset terms and training provenance, YuNet training-data terms, and parser weight/dataset provenance remain unresolved. CelebAMask-HQ's stated non-commercial restriction remains a material blocker for a sold product if the exact proposed weights are derived from it.
7. **No numerical acceptance thresholds:** Correctly, none were set before a permission-cleared annotated dataset and measured baseline exist.

### 12.4 Repository-state discrepancy

Copilot independently observed that the checked-out task branch contains stale Council documents relative to `main`. The task branch is clean at `7dc9edc`; `main` and `origin/main` match at `7fcdda1`, where the later owner-accepted Gate 0 closure is recorded. This does not invalidate the Git baseline. The current authoritative Council state is maintained on `main`; no task-branch switch, merge or source change is authorized by this report.

### 12.5 Incidental environment side effect

Copilot disclosed that Matplotlib created:

`C:\Users\Administrator\AppData\Local\matplotlib\fontlist-v3.11.0.json`

The report gives a size of 143,608 bytes and timestamp 2026-12-19 7:11:27 PM. It was not deleted. Record this as an incidental environment side effect; do not attempt cleanup solely to reverse the assessment.

### 12.6 Reconciled verdict and governance state

**Copilot local verification: PASS WITH CONDITIONS — accepted by owner as official local evidence.**

This verdict accepts the report as a useful and sufficiently grounded local inventory, subject to its explicit limitations and the omissions above. It does not mean every requested check was completed.

**DeepSeek status:** Local verification waived by owner due to access limitations. No DeepSeek review or verification is claimed.

**Gate 0:** Remains closed under DEC-2026-010.

**Gate A:** NOT READY / NOT APPROVED. Required evidence still includes a permission-cleared dataset and per-image rights/consent manifest, OneDrive/client-image privacy clarification, exact model asset/training-data/commercial rights review, diagnosis of unreadable paths, missing `cv2.FaceDetectorYN` result, complete resolution statistics, and later owner-approved inference/benchmark criteria.

No model is selected or legally cleared. No package change, model download, inference smoke test, benchmark, source edit or implementation is authorized by this reconciliation.


---

## 13. Owner clarification — OneDrive sync and professional photographs (2026-12-19)

### Owner-provided facts

The owner confirms that OneDrive synchronization is active and that `input` and `downloads` contain professional photographs intended for AI training.

This resolves the earlier unknown about active synchronization and the broad purpose/content category of these folders. It does not establish image ownership, photographer/client authority, AI-training licence, facial-analysis permission, subject notice/consent/release, or compliance with client/photographer contracts. The exact Microsoft account/tenant configuration, sharing permissions, retention and service terms have not been reviewed.

### Risk interpretation

- Treat the existing photographs as restricted and **not yet cleared** for Facial Intelligence POC use.
- OneDrive synchronization means the files are synchronized with Microsoft's cloud service. It is not evidence that they were sent to an AI model provider, used to train a Microsoft model, or accessed by an unauthorized party. Do not make those claims without evidence.
- Because the product is intended for commercial sale and the photographs are intended for AI training, permission must expressly cover the intended training and facial-analysis purposes; a generic free-use image licence is insufficient evidence by itself.

### Required controls and next steps

1. Do not transfer the existing photographs to external AI services or third-party council agents/tools.
2. Do not run facial-analysis smoke tests, annotation, benchmarks or model training on these images until provenance, contractual rights, applicable subject permissions and owner authorization are documented.
3. Preserve the existing folders; do not delete, move, rename or bulk-modify them as an immediate reaction.
4. Build a per-image manifest covering source/photographer, owner/client provenance, licence/terms, explicit AI-training and facial-analysis permissions, identifiable-person status, subject notice/consent/release evidence, contractual restrictions, reviewer and clearance status.
5. Review the OneDrive account/tenant type, folder sharing/access controls, retention and applicable Microsoft terms. Do not assume the account is private or public without checking.
6. If a separate POC dataset is needed before the current collection is cleared, propose a small owner-controlled dataset captured with documented written permission from each identifiable subject, or suitable synthetic data. Keep it in a dedicated, access-controlled local directory outside OneDrive sync.

### Gate A effect

The sync and professional-photo presence questions are answered, but the substantive rights and privacy blockers remain. Gate A remains **NOT READY / NOT APPROVED**. No image processing, external transfer, model training, inference, model download, dependency change or implementation is authorized by this clarification.

This is a factual owner clarification and handling constraint, not a new model-selection or architecture decision. No new DEC entry is created.


---

## 14. Owner clarification — friend-provided photographs and consent assertion (2026-12-19)

### Owner-provided statement

The owner states that the professional photographs in `input` and `downloads` were provided by a friend and that the owner has full consent to use them.

This is recorded as an owner-confirmed assertion for Council planning. It is not independently verified: no written permission, licence, release or evidence of the friend's authority has been reviewed. The Council will not treat the owner's statement as a reason to halt documentation work or demand proof before proceeding.

### Rights scope to record, not presume

The per-image register should record the friend as the stated source and capture the permission basis and scope as represented by the owner. It should distinguish:
- the friend's authority to provide or license the photographs;
- permission for commercial AI-model training and facial analysis;
- permission to retain or use derived datasets, annotations and model weights;
- any client/photographer contractual limits; and
- permissions/releases or other applicable rights for identifiable people depicted.

These are scope checks, not an assertion that consent is absent. Any available permission evidence can be recorded without requiring the owner to produce a particular document format before planning continues.

### Updated disposition

Proceed with the per-image provenance and permission register using the owner's statement as the starting point. Keep the existing files unchanged. Because OneDrive sync is active, continue to treat the photographs as restricted and do not transfer them to external services or council agents.

No facial inference, annotation, benchmarking, training, model download, dependency change or implementation is authorized by this clarification. Gate A remains **NOT READY / NOT APPROVED** pending the remaining rights-scope, privacy, licensing and benchmark evidence and a separate owner authorization for testing.

This is an owner-provided factual clarification and evidence-plan update, not a new model or architecture decision. No new DEC entry is created.


---

## 15. Copilot read-only inventory follow-up and owner-confirmed dataset scope (2026-12-19)

### 15.1 Exact POC dataset boundary

The owner clarified that only these photographs are intended for the Facial Intelligence POC:

- `input/benchmark/` — 26 photographs.
- `input/benchmark 2/` — 2 photographs.

Total intended POC photo set: **28 photographs**.

This narrows the broad recursive `input/` inventory. Other `input/` paths are excluded, and `downloads/` is excluded entirely from the current POC dataset. The `downloads/` scan is retained solely as read-only filesystem diagnostic evidence. Do not use it to select or process POC images.

### 15.2 New read-only findings

Copilot reports:
- `cv2.FaceDetectorYN` is available in the project virtual environment. No detector was instantiated; YuNet model availability, compatibility and inference remain unverified.
- Metadata-only scan: 28 readable images in `input/` (26 in `benchmark/`, 2 in `benchmark 2/`); 1,280 readable and 25 unresolvable paths in `downloads/`.
- No cloud-placeholder flags were observed among enumerated entries. OneDrive sync being ON remains owner-provided context, not a conclusion from this scan.
- `input/` min/median/max dimensions: 5.594107 / 24 / 60.217344 MP. `downloads/`: 0.064512 / 0.64 / 3.696640 MP. These are dimension statistics, not proof of original resolution.
- Current 25 `FileNotFoundError` cases in `downloads/web_downloads` remain unexplained and are not established as the same paths as the earlier 25. The historical single `OSError` was not reproduced.
- No image pixels were inspected and no inference or benchmark was run.

### 15.3 Evidence limitations

The follow-up report omits exact branch HEAD, Python version and OpenCV version/output. Final Git status was `main...origin/main [ahead 1, behind 2]` with no changed paths: the worktree was clean, but local and remote branch refs diverged. The report is owner-supplied Copilot evidence, not an independent ChatGPT filesystem inspection.

The owner's friend-source/full-consent statement remains an owner-confirmed assertion. It is not independently reviewed per-image legal clearance. The rights register and applicable subject/contractual scope review must focus on the 28 images in the two named directories. No other image path is within the current POC dataset scope.

### 15.4 Reconciled verdict and governance

**Read-only inventory follow-up: PASS with minor reporting omissions.** The new evidence closes the earlier `cv2.FaceDetectorYN` reporting gap and supplies resolution statistics. It does not resolve candidate model rights, image rights, subject permissions, candidate inference, or measured quality/performance.

Gate 0 remains **CLOSED** under DEC-2026-010. Gate A remains **NOT READY / NOT APPROVED**. No inference, annotation, benchmark, training, model download, dependency change or implementation is authorized. No new DECISION_LOG entry is required because this is owner-provided scope clarification and read-only evidence, not a new architecture/model decision.

Full dated record: `COUNCIL-2026-005_COPILOT_READ_ONLY_INVENTORY_FOLLOWUP_2026-12-19.md`.


---

## 16. Repeat POC photo dataset verification — 2026-12-19

### New owner-supplied evidence

Copilot performed a second read-only verification limited to `input/benchmark/` and `input/benchmark 2/`. The full dated report is preserved in `COUNCIL-2026-005_REPEAT_POC_PHOTO_DATASET_VERIFICATION_2026-12-19.md`. ChatGPT did not independently inspect the Windows filesystem.

### Reconciliation against the existing owner scope

The owner-defined POC scope remains 26 photographs in `input/benchmark/` and 2 in `input/benchmark 2/`, 28 total. The repeat scan found:
- First directory: 26 JPEGs; all 26 passed Pillow `Image.verify()`; two additional Markdown files.
- Second directory: 63 image files, comprising 36 DNG, 10 ARW, 5 NEF, 10 CR2 and 2 JPEGs.
- Combined: 89 image files; 79 passed Pillow verification; 10 ARW files failed with `UnidentifiedImageError`.
- The two JPEGs present in the second directory are `IMG_0997.jpg` and `IMG_1003.jpg`. Their presence matches the expected count but is not a new owner confirmation of their individual identity as the intended POC photographs.
- Successful Pillow identification of RAW files as TIFF does not establish full-resolution RAW decoding; small dimensions may represent embedded previews. Failed ARW identification does not establish corruption.

**Reconciled verdict: FAIL — folder contents do not reconcile to the established 26 + 2 POC scope.** The additional 61 RAW files remain outside the POC dataset unless the owner explicitly changes scope. No file operation or image processing is authorized.

### Integrity and cloud handling

No cloud placeholders were skipped and no hydration was requested. OneDrive sync remains owner-confirmed, not independently tested. Copilot reported a clean working tree and unchanged HEAD, with status `main...origin/main [ahead 1, behind 6]`; the behind count changed from 2 to 6 during inspection. No fetch occurred; cause is UNKNOWN. Exact HEAD SHA and Python version were omitted.

### Updated next action

Complete the existing per-image rights/provenance register for the 28 owner-scoped photographs only. Keep the register and permission evidence in a restricted local location; do not upload photographs or subject-identifying details to GitHub or external services. Record the friend's source/full-consent statement as owner-confirmed while distinguishing it from independently reviewed rights-holder authority, commercial AI-training/facial-analysis permissions, derived-asset rights, subject permissions and contractual restrictions.

Gate 0 remains CLOSED under DEC-2026-010. Gate A remains NOT READY / NOT APPROVED. No model is selected or cleared, and no implementation, dependency change, model download, inference, annotation, benchmark or training is authorized. No new DECISION_LOG entry is required; this is read-only evidence and reconciliation, not a new architecture/model decision.


---

## 17. Owner correction — full second-folder inclusion (2026-12-20)

The owner clarified that **all 63 image files in `input/benchmark 2/` are intended for the Facial Intelligence POC**, not only its two JPEGs. The current scope is 26 JPEGs in `input/benchmark/` plus all 63 files in `input/benchmark 2/` (36 DNG, 10 ARW, 5 NEF, 10 CR2 and 2 JPEG), **89 image files total**. `downloads/` and all other paths remain excluded.

The earlier verification result remains: 79 files passed the stated Pillow check and 10 ARW files failed with `UnidentifiedImageError`. All 10 remain in scope as unresolved readability/format cases; they must not be excluded or declared corrupt. Pillow verification of other RAW files does not establish full-resolution RAW decoding.

The next bounded task is a metadata-only rights/provenance register for all 89 files. Record the owner's friend-source/full-consent statement as an owner-confirmed assertion, while separately tracking any unresolved rights-holder authority, commercial AI-training/facial-analysis scope, derived-asset rights, identifiable-subject permissions and contractual restrictions. Keep the register and permission evidence restricted locally; do not upload photographs or subject-identifying details to GitHub or external services. No image pixels need to be inspected for this register task.

This correction does not authorize image processing, inference, annotation, benchmarking, training, model downloads, dependency changes or implementation. Gate 0 remains CLOSED under DEC-2026-010; Gate A remains NOT READY / NOT APPROVED. No new DECISION_LOG entry is required.


## 18. Owner clearance-status convention and current-state reconciliation — 2026-12-21

### 18.1 Authoritative status vocabulary

The owner supplied and approved the five-status convention preserved in `COUNCIL-2026-005_CLEARANCE_STATUS_CONVENTION.md`:

1. `OWNER-ASSERTED` — owner-stated basis, not independently verified and not sufficient by itself to clear a use.
2. `SOURCE IDENTIFIED` — a source is suggested/identified; this does not establish authority, releases or permission.
3. `LICENSE-REVIEWED (PENDING SCOPE VERIFICATION)` — licence text examined, but intended POC scope or unresolved rights remain pending explicit owner/Council approval.
4. `UNRESOLVED - EXCLUDE FROM POC` — unresolved rights/provenance; exclude from POC use until verified.
5. `CLEARED FOR SPECIFIC SCOPE` — supporting evidence and owner approval exist for a precisely documented scope only; not blanket clearance or legal approval.

### 18.2 Current register disposition

The owner supplied the updated convention and documented approval of the status treatment for 83 records: 26 Unsplash and 57 Signature Edits. Six records remain `UNRESOLVED - EXCLUDE FROM POC UNTIL VERIFIED`.

This approval concerns the status treatment/record disposition; it must not be represented as independent legal verification or blanket clearance. Licence authenticity and current online terms remain unverified unless separately evidenced. A reviewed general-use licence does not automatically establish AI/ML training, facial/biometric analysis, annotation/derived-data, model-weight, subject-release or client/contract permissions.

A row marked `CLEARED FOR SPECIFIC SCOPE` is limited to the owner-authorized local Facial Intelligence POC stated in `permitted_poc_scope`. It does not authorize model training or resulting weights, public deployment, resale, redistribution or a competing photo service.

### 18.3 Current POC scope and handling

The owner-approved dataset is 89 files: 26 in `input/benchmark/` and all 63 in `input/benchmark 2/` (36 DNG, 10 ARW, 5 NEF, 10 CR2, 2 JPEG). `downloads/` and all other paths are excluded. Ten ARW files remain included as unresolved Pillow identification/readability cases; they are not presumed corrupt.

The actual register and permission evidence remain restricted locally and are not to be committed. OneDrive sync is owner-confirmed ON. Do not upload photographs, the private CSV or subject-identifying details to GitHub or external services.

### 18.4 Gate and next actions

Gate 0 remains CLOSED under DEC-2026-010. COUNCIL-2026-005 remains ACTIVE. Gate A remains NOT READY / NOT APPROVED. No image processing, inference, annotation, benchmark, training, model selection/download, dependency/environment change or implementation is authorized.

Next bounded work is evidence-only reconciliation of the private register, then primary-source licence and permission-scope review, exact candidate model/code/weights/training-data rights review, and completion of Gate A evidence. Any execution/testing requires a separate bounded owner-approved task.

This update supersedes earlier 28-image scope summaries and earlier provisional status-label interpretations. Historical entries are retained; this is a dated reconciliation, not a silent rewrite. No new DECISION_LOG entry is required because this records owner-approved status vocabulary and evidence disposition, not a new architecture/model decision.
