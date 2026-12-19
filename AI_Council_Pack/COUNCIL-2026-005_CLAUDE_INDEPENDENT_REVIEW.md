I'm reading the assessment report now, since only the brief came through in your message.

# COUNCIL-2026-005: Independent Review (Claude)

**Task:** COUNCIL-2026-005, Facial Intelligence POC Baseline Assessment
**Role:** Independent reviewer
**Handover to:** ChatGPT (reconciliation)
**Status:** Read-only. No Gate A approval. No implementation authorization.

**Labels:** SD = source-documented (I read the source). INF = inferred. REC = recommended. UNK = unknown. VI = verified independently. I have no checkout, repo or image access, so **VI covers nothing local**. Every "VERIFIED" in the report is Copilot's self-report, pending DeepSeek's check. I checked the report's claims against public documentation only.

## 1. Overall verdict: PASS WITH CONDITIONS

## 2. Executive assessment

The report is suitable for owner review as a **baseline assessment**. It labels its claims consistently, runs no inference, selects nothing, and discloses the Copilot substitution and the Matplotlib side effect. I found no material factual errors in the claims I could check against public sources.

Its weaknesses are understatements and omissions, mainly on licensing and privacy. It is **not** a sound basis for Gate A, and the report says so itself. I agree with its central conclusion: Gate A is blocked until dataset rights, model-asset rights and a measured baseline exist.

## 3. Findings by severity

| # | Severity | Finding and evidence | Correction |
|---|---|---|---|
| 1 | **Critical** (a risk, and the report agrees) | BiSeNet weights trained on CelebAMask-HQ. The dataset is non-commercial research only and also bars commercial exploitation of derived data. You told me today the product is intended to be sold. That fact appears in neither the brief nor the report. | Add an explicit rule that CelebAMask-HQ-trained weights are not eligible for a shipped product without legal clearance. Record the commercial intent in the Council docs. |
| 2 | **High** | **OneDrive exposure is unassessed.** The report's verified path is under a OneDrive Documents folder. Whether sync or backup is active, and whether `input` or `downloads` hold client images, is unknown (INF). If they do, photos already sit on a third-party cloud, which conflicts with the local-first principle whatever the AI-service rules say. | The owner confirms the sync status per folder. REC: keep the POC dataset in a non-synced local folder. |
| 3 | **High** | **YuNet training data is understated as UNKNOWN.** A third-party card lists WIDER FACE as YuNet's training set, with licence CC-BY-NC-ND-4.0. That is a secondary source, and I haven't read the primary WIDER FACE terms either. The report's redistribution cell says MIT permits sale, labelled SD. That is true for the files, but it reads as a rights conclusion for a sold product. | Relabel the training-data cell as INF (WIDER FACE, terms unread). Relabel the redistribution cell UNK pending legal review. |
| 4 | Medium | **MediaPipe asset terms are UNK**, which I agree with. But the report relies on community mirrors for model-card details. A public forum post asks Google whether Apache-2.0 covers the whole Face Landmarker bundle, including its geometry metadata. I saw no answer. | Obtain Google's primary model cards and bundle notices. The short-range BlazeFace card is a PDF at storage.googleapis.com (link in section 11). |
| 5 | Medium | **Detector and landmarker can't be treated as separate boxes.** The Face Landmarker bundle contains the BlazeFace short-range detector. The report points to full-range as the wider-coverage option but doesn't connect it to this. INF: group-photo and small-face limits of the landmarker may come from its built-in detector. | Add this to the risks. Test the landmarker alone, and separately with faces found by another detector (an untested idea, not a proposal). |
| 6 | Medium | **Dataset doesn't match the target workload.** The readable `downloads` images are mostly 800×800 (678) and 640×640 (354), per the report. Professional photos are much larger (INF). The brief asked for a resolution distribution, but the report gives no sizes for `input` beyond "22 unique". Square web-sized images named `downloads` suggest web-sourced imagery (INF). A retailer's model release is not consent for facial analysis. | Report min/median/max megapixels per folder. The POC set needs a full-resolution stratum. |
| 7 | Medium | **25 `FileNotFoundError` and 1 `OSError` have no known cause.** INF candidates are paths over 260 characters, the apostrophe in `Hubby's Stuff`, or OneDrive cloud-only placeholders. | Diagnose read-only (path lengths, file attributes) before calling the inventory reconciled. |
| 8 | Medium | **Reproducibility.** The report verified that `requirements.txt` is unpinned and omits MediaPipe and OpenVINO. A benchmark on a brand-new Python 3.14 stack can't be reproduced from that manifest. | REC: record a full package list and SHA-256 hashes of each model file in every benchmark run. |
| 9 | Low | **Compatibility evidence is uneven.** Only MediaPipe's Python 3.14 support is cited. OpenVINO has documented Python 3.14 support since release 2025.4. PyTorch 2.15 and OpenCV 5.1 aren't cited, and I couldn't confirm those version numbers. The OpenVINO release notes I saw list PyTorch 2.13 support, so PyTorch-to-OpenVINO conversion of any parser is UNK. The report quotes a CPU range of "11th–14th gen". The page I retrieved says 6th–14th. The conclusion holds because the i5-1145G7 is 11th gen. | Add primary citations. Check `cv2.FaceDetectorYN` exists in OpenCV 5.1.0 (a read-only check). I couldn't corroborate the report's dynamic-input YuNet note for OpenCV 5.x. |
| 10 | Low | **BiSeNet weights-to-dataset link is INF.** The README shows CelebAMask-HQ training steps and a separate pretrained download. The report labels the dataset concern SD. That errs on the safe side but should say INF. CelebAMask-HQ also derives from CelebA, whose terms neither of us has read. | Relabel. Add CelebA terms to the primary-source list. |
| 11 | Low | **Governance records.** The report doesn't record who authorized the Copilot substitution. The report finds the branch's council docs stale against `main`. The charter and my own startup packet still say Python 3.11. | The owner or ChatGPT records the authorization and refreshes the charter. I edit nothing. |
| 12 | Info | The Matplotlib cache file was disclosed candidly and is harmless. It was likely triggered by an import in the venv probe (INF). | Log it only. |

## 4. Technical candidate review

**Detection (separate)**
- **MediaPipe Face Detector, BlazeFace:** The report says short-range suits selfie-like images and full-range suits broader scenes. Its input sizes (128 and 192) and file sizes (230 KB and 1.08 MB) are reported, not independently verified. File size is not runtime memory.
- **YuNet:** Its card says it detects faces from roughly 10×10 to 300×300 pixels. The ONNX file has a fixed input shape, and OpenCV infers on the exact image shape.
- **Likely failures (INF):** tiny faces lost after downscaling, profiles, occlusion, duplicate boxes, and reflections or posters counted as faces.

**Landmarks (separate)**
- Face Landmarker outputs a 478-point mesh and 52 blendshape scores per face. It does not produce semantic regions.
- The default minimum detection confidence is 0.5. Declare any value you use.
- The `num_faces` default of 1 is the report's claim. I didn't recheck it.

**Parsing (separate)**
- BiSeNet is the **only** parsing candidate. That narrowness is itself a Gate A risk.
- A third-party conversion card lists 19 classes, a 512×512 input and about 13.3M parameters. That is not a primary source.
- INF: CelebAMask-HQ is celebrity imagery, so event or wedding photography is a domain gap.
- REC: survey parsers with permissively licensed training data. I haven't verified any, so I name none.

## 5. Licensing matrix (my assessment)

| Candidate | Code | Weights | Training data | Redistribution / commercial |
|---|---|---|---|---|
| MediaPipe Face Detector / Landmarker | Apache-2.0 (the report cites the repo; I didn't open it) | **UNK**, bundle coverage unanswered | **UNK**, undisclosed per a secondary source | **UNK** until primary cards are read |
| YuNet | MIT for all files in the zoo directory | MIT (same source) | **INF** WIDER FACE with reported non-commercial terms (secondary); primary unread | **UNK**, needs legal review |
| BiSeNet (zllrunning) | MIT per third-party sources; LICENSE file not read by me | **UNK** | **INF** CelebAMask-HQ, non-commercial | **Blocked** for a sold product pending legal clearance |

A downstream project warns that another CelebAMask-HQ-derived parser is restricted to non-commercial research and education. I'd treat BiSeNet's weights the same way. None of this is legal clearance.

## 6. Dataset and privacy assessment

The inventory establishes counts and metadata only. It establishes no permission, no face coverage and no annotations, which the report says. The 60–100 image target is still a target.

REC for composition, in order of preference:
1. **Owner-shot images with written consent from identifiable subjects.** This is cleanest for a sold product.
2. **Synthetic or face-free negatives.**
3. **Licensed images** whose licence explicitly allows analysis.
4. **Client images** only with written consent. Never upload them anywhere external.

You told me the existing images carry a "free licence". I'm recording that as owner-asserted, unverified. A one-row-per-image manifest (source, licence, date checked, identifiable people, release status, who owns it) is the cheapest fix. REC: annotate with local tools only.

## 7. Hardware and compatibility

- **SD:** MediaPipe's Windows GPU delegate uses WebGPU over Direct3D 12 and does not silently fall back to CPU. OpenVINO lists Iris Xe as supported, but the GPU driver is not bundled. These are separate runtimes, so benchmark each backend on its own.
- **Reported:** OpenVINO enumerates the CPU and the Iris Xe GPU, and the free RAM was about 4.3 GiB.
- **INF:** latency and memory on large images are dominated by decode and resize, not the small face models. Multi-face cost scales with face count. Running face models next to BiSeNet or BiRefNet, Gradio and OneDrive sync may press RAM.
- **UNK:** every actual measurement.

## 8. Benchmark methodology review

The report's strata, IoU matching, NME and cold/warm discipline are sound. These gaps remain:
1. **Define "small face"** in pixels after the detector's resize, not in the original image.
2. **Define what counts as a face**: partial faces, background faces, reflections, posters.
3. **Add a confidence-threshold sweep.** A single operating point hides the trade-off.
4. **Sample size.** With 60–100 images, many strata hold a handful of faces. Report counts per stratum with confidence intervals, and don't claim per-stratum rates.
5. **Landmark ground truth.** The 478-point topology has no standard human-annotated set. NME needs a mapped, hand-annotated subset.
6. **Inter-annotator agreement** should be measured, not just double-reviewed.
7. **Performance conditions:** power mode, thermal throttling, background apps, decode time versus inference time, and a face-count scaling curve (1, 2, 5, 10 faces). A median of three warm runs hides tail latency, so also report min and max.
8. **Failure definitions:** an exception, an empty result and an invalid landmark are different failures.
9. **Parsing:** per-class IoU is good. Also measure skin-mask leakage into eyes, lips and hair, because that is the retouching harm.
10. **Thresholds:** no numeric threshold is justifiable yet. One qualitative proposal for the owner: favour recall over precision, because a missed face goes unretouched, while a false positive can be deselected under the charter's human-control principle.

## 9. Disagreements and unresolved questions

| Question | Position A (report) | Position B (me) | Evidence needed | Recommended resolution |
|---|---|---|---|---|
| YuNet training data | UNK | INF: WIDER FACE with reported NC terms | Primary WIDER FACE terms; libfacedetection.train README | Relabel INF and escalate to legal |
| YuNet "permits sale" | SD, conditional | UNK until training-data rights are clear | Legal opinion | Relabel UNK |
| BiSeNet dataset concern | SD | INF (weights-to-dataset link not stated outright) | Pretrained weights' model card or author statement | Relabel INF and keep the block |

**Open questions for the owner:**
- Is the OneDrive folder syncing, and do `input` and `downloads` include client images?
- Who authorized the Copilot substitution?

## 10. Gate A readiness: NOT READY

The report is not at fault here. Missing evidence:
1. A permission-cleared, annotated dataset with a manifest and a full-resolution stratum.
2. Primary-source licence and asset terms for MediaPipe, YuNet and any parser, plus a legal read on training-data restrictions for a sold product.
3. A recorded commercial-intent statement and OneDrive/privacy resolution.
4. A diagnosed cause for the unreadable files.
5. A measured baseline: a smoke inference under Python 3.14, memory and latency, using pinned versions and model hashes.
6. Owner-set numeric thresholds after (5).

**Exact request to ChatGPT:** reconcile this review beside the original report, keeping my review verbatim, and prepare the Gate A packet only after items 1–3 are addressed.

**Challenge to you:** the weakest assumption in the plan is that the POC needs the existing images at all. A small consented, owner-shot set could unblock items 1 and 6 faster than clearing 1,305 downloads. Do you have, or can you shoot, 20–30 consented images with a range of group sizes, to start?

## 11. Primary and secondary sources

- MediaPipe Python setup: https://developers.google.cn/edge/mediapipe/solutions/setup_python
- Face Landmarker guide: https://ai.google.dev/mediapipe/solutions/vision/face_landmarker
- Bundle licence question: https://discuss.ai.google.dev/t/mediapipe-face-landmarker-license-coverage-and-third-party-hosting-clarification/197824
- BlazeFace short-range model card (link seen, not opened): https://storage.googleapis.com/mediapipe-assets/MediaPipe%20BlazeFace%20Model%20Card%20(Short%20Range).pdf
- YuNet card: https://huggingface.co/opencv/face_detection_yunet
- WIDER FACE licence (secondary): https://huggingface.co/Blaize-AI/YUNet_Widerface
- CelebAMask-HQ terms: https://github.com/switchablenorms/CelebAMask-HQ
- BiSeNet repo: https://github.com/zllrunning/face-parsing.PyTorch (I read only mirrors)
- Downstream restriction warning: https://pypi.org/project/hairtone/
- OpenVINO requirements: https://docs.openvino.ai/system_requirements
- OpenVINO 2025.4 notes: https://docs.openvino.ai/2025/about-openvino/release-notes-openvino.html
- OpenVINO 2026.4 notes: https://docs.openvino.ai/releasenotes