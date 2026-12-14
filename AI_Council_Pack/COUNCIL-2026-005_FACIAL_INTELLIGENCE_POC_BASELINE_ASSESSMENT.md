# COUNCIL-2026-005 — Facial Intelligence POC Baseline Assessment

**Status:** Brief prepared under owner authorization; Qwen assessment execution not yet started; implementation not authorized  
**Owner approval:** 2026-12-15  
**Milestone:** Phase 2 — Facial Intelligence Proof of Concept  
**Coordinator:** ChatGPT — Council Coordinator and Technical Synthesis  
**Read-only investigator:** Qwen, once connected to the actual Windows project checkout  
**Independent review:** Claude for risk/licensing assessment; DeepSeek for independent verification of the inventory where applicable  
**Repository:** `Hamara-Jillo/AI-PHOTO-STUDIO`

## 1. Purpose

Re-establish the technical and data baseline for the Facial Intelligence POC before selecting or installing any new dependency or model.

The POC is intended to identify all visible faces, produce face bounding boxes and landmarks, investigate facial-region parsing/masks, report confidence and failure conditions, and save reusable analysis results. It must handle single-face and group photographs, small faces, pose variation, glasses, occlusion, no-face images and low-confidence results.

This task is an **assessment and planning task only**. It does not authorize implementation, package installation, model downloads, model selection, architecture changes or changes to the existing background-removal pipeline.

## 2. Governance and gates

- COUNCIL-2026-002 remains the active prerequisite task. Git Gate 0 has not yet been evidenced as complete.
- Read-only inventory and planning may proceed.
- No application-code implementation may begin until Gate 0 is completed and accepted by the owner.
- A separate Gate A approval is required before any POC implementation or new dependency/model download.
- Any proposed dependency or model must include the four-part licensing review: (1) code licence, (2) pretrained-weight licence/terms, (3) training dataset provenance/licence, and (4) redistribution/commercial-use rights.
- Do not infer that a code licence grants rights to model weights or training data.
- Do not upload client photographs or send them to external AI services. Use only synthetic or owner-owned images for any external review, subject to the existing Council privacy decision.
- Preserve original photographs and all existing project files.

## 3. Investigation scope

### A. Verify the actual environment

Work only from the real Windows project checkout. Report the exact repository path, branch, commit, working-tree status and Python executable/environment.

Re-check, without changing the environment:
- Python version and architecture.
- Installed versions and import status for MediaPipe, OpenCV, NumPy, Pillow, PyTorch and relevant already-installed packages.
- Whether the existing environment is Python 3.14.7 or has changed.
- Available inference devices and whether CUDA is present.
- Available system RAM and relevant hardware details.
- Any compatibility/import errors that would block a POC.

The last recorded environment was Windows, Intel Core i5-1145G7, 16 GB RAM, Intel Iris Xe, Python 3.14.7 64-bit, OpenCV 5.1.0.95, NumPy 2.5.5 and Pillow 13.0.0. Treat these as historical observations and verify them locally.

**Do not run pip install, pip uninstall, upgrade, downgrade, model download, conversion or environment mutation.** If MediaPipe or another candidate is absent, report it as absent.

### B. Audit test-data readiness

Inspect the available test-data folders and produce a metadata-only inventory:
- Number of candidate images and formats.
- Resolution distribution and image orientation.
- Whether the available images contain single people, groups, small/distant faces, profile views, glasses, occlusion and varied lighting, where this can be established safely.
- Whether each image is synthetic, owner-owned, licensed, client-provided or of unknown permission status.
- Whether existing images are appropriate for facial analysis or were collected only for background-removal testing.

Do not assume that images in the existing benchmark folder are permission-cleared for facial analysis. Flag unknown permission status. Do not expose images externally.

The eventual evaluation dataset target is approximately 60–100 permission-cleared images, subject to real availability. Do not manufacture a claim that the target has been met. Identify coverage gaps and propose a small initial POC subset only if its permission is established.

### C. Evaluate candidate technology categories — do not select yet

Assess separately:
1. Face detection — bounding boxes and confidence for all visible faces.
2. Facial landmarks — facial geometry and per-face outputs.
3. Facial parsing/segmentation — semantic region masks such as skin, eyes, eyebrows, lips and hair.

MediaPipe Face Landmarker is a candidate for landmarks; it must not be described as a semantic face-parsing solution. OpenCV is supporting image-processing infrastructure, not by itself a complete facial-intelligence model.

For each concrete candidate, report:
- Official project and model documentation.
- Current supported Python/platform/version requirements.
- Supported input formats, face sizes, poses and multiple-face behaviour.
- Model/runtime footprint and expected memory considerations.
- CPU/Intel GPU/OpenVINO compatibility only where documented or measured.
- The four-part licensing assessment, with primary-source links and unresolved terms clearly marked.
- Known limitations and likely failure modes.

Do not download model weights or infer commercial rights from an unrelated repository licence.

### D. Define evaluation methodology

Propose how to measure:
- Face-detection precision, recall and missed-face rate against manually reviewed annotations.
- False positives and duplicate detections.
- Landmark coverage and normalized landmark error, only where an appropriate ground-truth annotation set exists.
- Performance by face size, pose, occlusion, glasses, lighting and group size.
- No-face and low-confidence handling.
- Processing time, cold/warm behaviour, peak process RAM and failure rate.

Do not invent acceptance thresholds before seeing dataset coverage and baseline results. Recommend measurable thresholds for owner review in the subsequent Gate A packet.

Use the Council benchmark discipline when running performance tests: fixed permission-cleared dataset/settings, one separately reported cold-start run, three measured warm runs and median, exact environment/model/backend/precision and peak process RAM. For this baseline assessment, do not run model benchmarks if no approved model is already installed.

## 4. Required deliverables

Produce a factual report containing:

1. Repository and environment inventory, with exact commands and outputs or a clear statement of unavailable access.
2. Installed/missing dependency table; no environment changes.
3. Test-data inventory and permission-status gaps.
4. Candidate technology comparison across detector, landmarks and parsing, keeping the three capabilities distinct.
5. Four-part licence notes for each concrete model/dependency candidate, with primary sources.
6. Hardware compatibility and memory/performance risks for the actual laptop.
7. Proposed evaluation dataset composition and annotation approach.
8. Proposed acceptance metrics and thresholds for owner consideration.
9. Explicit unknowns, blockers and failure cases.
10. A recommendation for a narrowly scoped Gate A POC implementation proposal.

Every statement must be labelled or clearly distinguishable as **verified**, **source-documented**, **inferred**, **recommended** or **unknown**. Do not claim that an environment, model or dataset was tested unless the relevant test was actually run.

## 5. Out of scope

- Writing or modifying application code.
- Installing/upgrading/removing dependencies.
- Downloading or converting model weights.
- Selecting or adopting a final detector, landmark model or face parser.
- Changing Gradio UI, architecture, database or project structure.
- Implementing automatic retouching.
- Sending photographs to cloud services.
- Any changes to BiRefNet or the e-commerce background-removal module.

## 6. Handover and review sequence

1. ChatGPT prepares and coordinates this bounded assessment.
2. When the owner directs the handoff, Qwen performs the read-only inventory from the actual Windows checkout; if it cannot access that checkout, it must stop and report the limitation.
3. Claude reviews material licensing, privacy, compatibility and risk claims; preserve its original review verbatim beside ChatGPT's reconciliation.
4. DeepSeek independently checks the factual inventory and any reproducible commands/results where appropriate.
5. ChatGPT reconciles findings and prepares a proposed Gate A packet.
6. The owner decides whether to approve the POC scope, technology, dependencies, dataset, acceptance criteria and implementation.

The owner retains final authority. No AI may treat a recommendation as an owner decision.

## 7. Definition of done

This assessment is complete when the owner receives a verifiable picture of the actual environment, available and permitted test data, candidate technology/licensing constraints, hardware risks and a measurable POC test plan — without any project code or environment changes.

**Next gate:** Owner review and separate Gate A approval, after COUNCIL-2026-002 Gate 0 has been completed and accepted.
