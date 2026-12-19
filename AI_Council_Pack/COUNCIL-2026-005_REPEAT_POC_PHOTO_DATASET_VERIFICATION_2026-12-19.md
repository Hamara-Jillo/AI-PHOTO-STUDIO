# COUNCIL-2026-005 — Repeat POC Photo Dataset Verification

**Date:** 2026-12-19  
**Execution operator:** VS Code Copilot, using the actual Windows checkout  
**Coordinator:** ChatGPT — Council Coordinator and Technical Synthesis  
**Evidence status:** Owner-supplied Copilot report; not independently inspected by ChatGPT  
**Scope:** Read-only verification restricted to `input/benchmark/` and `input/benchmark 2/`. No image pixels were inspected, no inference or benchmark was run, and no project files, dependencies, images or Git refs were modified.

## 1. Governing dataset scope

The owner previously defined the Facial Intelligence POC dataset as exactly:
- `input/benchmark/` — 26 photographs.
- `input/benchmark 2/` — 2 photographs.
- **Total intended POC dataset: 28 photographs.**

All other `input/` paths and the entire `downloads/` collection remain excluded. This repeat check did not change that owner-defined scope. The additional files discovered in the second directory are not automatically added to the POC dataset.

## 2. Checkout and Git integrity

Copilot reported:
- Final `git status --short --branch`: `## main...origin/main [ahead 1, behind 6]`.
- No staged, unstaged or untracked paths were reported.
- The behind count was first observed as 2 and later as 6 during the inspection.
- No fetch was performed. The reason for the tracking-status change is **UNKNOWN**.
- HEAD and working tree remained unchanged.

The report does not provide the exact HEAD SHA or exact Python version. Do not infer either. The project virtual-environment interpreter was invoked with `.venv\Scripts\python.exe -B`.

## 3. Directory reconciliation

All counts exclude directory entries.

| Metric | `input/benchmark/` | `input/benchmark 2/` | Combined |
|---|---:|---:|---:|
| Expected photographs | 26 | 2 | 28 |
| Files directly inside | 28 | 63 | 91 |
| Files recursively | 28 | 63 | 91 |
| Actual image files | 26 | 63 | 89 |
| Pillow verification passed | 26 | 53 | 79 |
| Failed image verifications | 0 | 10 | 10 |
| Skipped cloud placeholders | 0 | 0 | 0 |
| Non-image files | 2 | 0 | 2 |
| Zero-byte files | 0 | 0 | 0 |
| Duplicate filename groups | 0 | 0 | 0 |
| Total file size (bytes) | 91,155,962 | 1,490,691,913 | 1,581,847,875 |

Formats:
- `input/benchmark/`: 26 JPEG files.
- `input/benchmark 2/`: 36 DNG, 10 ARW, 5 NEF, 10 CR2 and 2 JPEG files.
- Thus, the second directory contains 61 RAW-format files in addition to the two JPEGs.

The two non-image files in `input/benchmark/` are:
- `AI_PHOTOGRAPHY_STUDIO_PROJECT_CHARTER.md` — 29,617 bytes.
- `AI_SESSION_INSTRUCTIONS.md` — 13,761 bytes.

## 4. Cloud-placeholder checks

Copilot checked Windows file attributes before Pillow reads and rechecked attributes before opening each image. All 91 entries reported `Archive`; counts were zero for `Offline`, `RecallOnOpen`, `RecallOnDataAccess` and `ReparsePoint`. No files were skipped and no cloud hydration was requested.

OneDrive sync being ON remains owner-provided context; it was not independently tested by this inspection.

## 5. Image verification method and interpretation

For each non-placeholder image, the script used the project venv and Pillow `Image.open()` to read format and dimensions, followed by `Image.verify()`. It did not call `Image.load()`, apply EXIF transforms, display or save images.

All 26 JPEGs in `input/benchmark/` passed. The two JPEGs in `input/benchmark 2/` also passed:
- `IMG_0997.jpg` — JPEG, 3456×5184, 5,730,190 bytes.
- `IMG_1003.jpg` — JPEG, 3456×5184, 5,901,652 bytes.

The other 51 files in the second directory were RAW-format files that Pillow identified as TIFF and verified. Many reported very small dimensions (for example 171×256, 120×160 or 256×171). This does not establish full-resolution RAW decoding; these may be embedded previews. Pillow's `verify()` is not a camera-RAW decoder and does not prove successful full-resolution development.

### Ten failed ARW files

Pillow raised `UnidentifiedImageError` for each of the following files:

| Relative path | Bytes |
|---|---:|
| `benchmark 2\- credit_signatureedits.com - DSC04191.ARW` | 24,969,216 |
| `benchmark 2\- credit_signatureedits.com - DSC08348.ARW` | 36,474,880 |
| `benchmark 2\tag @wutkaicheung_DSC03358.ARW` | 20,903,424 |
| `benchmark 2\Tag @ryanbreitkreutz - Free files from @signatureeditsco DSC01943.ARW` | 15,962,350 |
| `benchmark 2\Tag @ryanbreitkreutz - Free files from @signatureeditsco DSC02200.ARW` | 17,084,654 |
| `benchmark 2\Tag @ryanbreitkreutz - Free files from @signatureeditsco DSC04325.ARW` | 37,880,046 |
| `benchmark 2\Tag @ryanbreitkreutz - Free files from @signatureeditsco DSC05627.ARW` | 16,408,814 |
| `benchmark 2\Tag @ryanbreitkreutz - Free files from @signatureeditsco DSC07126.ARW` | 37,109,998 |
| `benchmark 2\Tag @ryanbreitkreutz - Free files from @signatureeditsco.ARW` | 38,379,758 |
| `benchmark 2\Tag @ryanbreitkreutz.ARW` | 49,157,882 |

The failure establishes only that Pillow could not identify these files. It does not establish that they are corrupt.

## 6. Verdict and reconciliation

**Verification verdict: FAIL — the declared 26 + 2 POC dataset count is not confirmed by the directory contents.**

- `input/benchmark/` contains the expected 26 JPEGs and all passed Pillow verification.
- `input/benchmark 2/` contains 63 image files, not 2. It contains the two expected JPEGs plus 61 RAW-format files.
- Across both directories, 89 image files were found: 79 passed the stated Pillow check and 10 ARW files failed it.
- The two JPEGs in `input/benchmark 2/` are `IMG_0997.jpg` and `IMG_1003.jpg`. Their presence matches the previously declared two-photo scope, but the inspection does not itself establish that they are the owner's intended two POC images. The existing owner scope remains 26 + 2; the extra 61 RAW files remain outside that scope unless the owner explicitly changes it.

No files should be deleted, moved, renamed, converted, repaired or processed as a consequence of this inventory. Do not broaden the POC dataset implicitly.

## 7. Governance disposition

- Gate 0: **CLOSED** under DEC-2026-010.
- COUNCIL-2026-005: **ACTIVE**.
- Gate A: **NOT READY / NOT APPROVED**.
- Implementation, model selection, model download, package change, inference, annotation, benchmark and training: **NOT AUTHORIZED**.
- The owner's friend-source/full-consent statement remains an owner-confirmed assertion, not independently reviewed per-image legal clearance.
- The next bounded documentation task is to complete the rights/provenance register for the 28 owner-scoped photographs only. This does not authorize processing them.
- No new DECISION_LOG entry is required: this is read-only evidence and reconciliation, not a new architecture, model-selection or implementation decision.



---

## Owner correction — full second-folder inclusion (2026-12-20)

The owner has clarified that **all 63 image files in `input/benchmark 2/` are intended for the Facial Intelligence POC**, not only its two JPEG files. This supersedes the earlier 28-photo scope recorded in the original verification report and its initial reconciliation.

The current owner-defined POC dataset boundary is therefore:
- `input/benchmark/` — all 26 JPEG photographs.
- `input/benchmark 2/` — all 63 image files: 36 DNG, 10 ARW, 5 NEF, 10 CR2 and 2 JPEG.
- **Total: 89 image files.**
- `downloads/` and all other paths remain excluded unless the owner explicitly changes scope.

The earlier verification outcomes remain historical evidence: 79 files passed the stated Pillow check and 10 ARW files raised `UnidentifiedImageError`. Those ten files remain in scope and must be recorded as unresolved format/readability cases, not excluded, declared corrupt, or marked permission-cleared. Pillow verification of the other RAW files does not prove full-resolution RAW decoding.

The rights/provenance register must cover all 89 in-scope files. Keep it and any permission evidence restricted locally; do not upload photographs or subject-identifying details to GitHub or external services. No image pixels need to be inspected for this metadata-register task. This correction does not authorize image processing, inference, annotation, benchmarking, training, model downloads, dependency changes or implementation.

Gate 0 remains **CLOSED** under DEC-2026-010. Gate A remains **NOT READY / NOT APPROVED**. No new DECISION_LOG entry is required: this is an owner clarification of dataset scope, not a model or architecture decision.
