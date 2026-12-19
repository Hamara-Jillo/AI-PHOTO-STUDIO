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