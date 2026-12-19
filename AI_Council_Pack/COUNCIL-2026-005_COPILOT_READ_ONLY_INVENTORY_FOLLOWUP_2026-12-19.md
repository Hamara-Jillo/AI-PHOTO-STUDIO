# COUNCIL-2026-005 — Copilot Read-Only Inventory Follow-up

**Date:** 2026-12-19  
**Execution operator:** VS Code Copilot, using the actual Windows checkout  
**Coordinator:** ChatGPT — Council Coordinator and Technical Synthesis  
**Evidence status:** Owner-supplied Copilot report; not independently inspected by ChatGPT  
**Scope:** Read-only metadata inventory and API-availability check. No image pixels inspected, no inference, no benchmark, no package changes, no model downloads, no project writes, and no Git mutations reported.

## 1. Owner clarification — exact POC photo scope

The owner clarified that the only photographs intended for the Facial Intelligence POC are those located in:

- `input/benchmark/` — 26 photographs
- `input/benchmark 2/` — 2 photographs

**Total intended POC photo set: 28 photographs.**

The broader `input/` inventory is not blanket authorization to use every file under that parent directory: only the two named subfolders are in scope. The `downloads/` collection is **not** part of the intended Facial Intelligence POC dataset. Do not select, annotate, benchmark, train on, or run facial inference against `downloads/` or other `input/` locations under this POC scope.

This is an owner-provided scope clarification, not independent filesystem verification or per-image rights clearance. The owner's earlier statement that the photographs were provided by a friend and that they have full consent remains classified as an owner-confirmed assertion. It is not converted into independently reviewed legal evidence.

## 2. Checkout and interpreter

Copilot reported that the working tree was clean: `git diff --name-only` and `git diff --cached --name-only` returned no paths. No branch switch or fetch was performed. The project interpreter was explicitly invoked as `.venv\Scripts\python.exe` with `-B`.

The follow-up report did not state the exact branch name, HEAD commit, Python version, or exact OpenCV version/output. These are reporting omissions, not inferred values.

## 3. OpenCV API

Copilot confirmed that `cv2.FaceDetectorYN` is available in the project virtual environment. No detector was instantiated.

This establishes API availability only. YuNet model availability, model compatibility, and successful inference remain **NOT VERIFIED**. No model was loaded or downloaded.

## 4. Image metadata inventory

Before metadata reads, Copilot checked file attributes. All enumerated entries reported `Archive`; none had `Offline`, `RecallOnOpen`, `RecallOnDataAccess`, or `ReparsePoint`. Zero files were skipped as cloud placeholders. OneDrive sync being ON is owner-provided context, not independently verified by this scan.

Metadata was read using the project venv Python with `-B`, `os.scandir`/file attributes, and Pillow image headers and EXIF metadata only. No pixels were loaded for inspection and no images were rotated or rewritten.

| Finding | `input/` (recursive inventory) | `downloads/` |
|---|---:|---:|
| Enumerated image-path entries | 28 | 1,305 |
| Accessible and metadata-readable | 28 | 1,280 |
| Unresolvable paths during open | 0 | 25 |
| Cloud/recall/reparse files skipped | 0 | 0 |
| Confirmed unreadable existing files | 0 | 0 |
| Readable formats | 28 JPEG | 1,131 JPG, 29 JPEG, 120 PNG |
| Unique dimensions | 22 | 92 |
| Minimum / median / maximum MP | 5.594107 / 24.000000 / 60.217344 | 0.064512 / 0.640000 / 3.696640 |
| <1 MP | 0 | 1,231 |
| 1–<5 MP | 0 | 49 |
| 5–<10 MP | 3 | 0 |
| 10–<20 MP | 8 | 0 |
| 20–<40 MP | 16 | 0 |
| ≥40 MP | 1 | 0 |
| ≥10 / ≥20 / ≥40 MP | 25 / 17 / 1 | 0 / 0 / 0 |
| EXIF orientation | Tag 1: 2; absent/default 1: 26 | Tag 1: 1,277; absent/default 1: 3 |

The 28 images under `input/` are further scoped by the owner to the 26 files in `input/benchmark/` and 2 files in `input/benchmark 2/`. The download inventory is reported for filesystem diagnosis only and is excluded from the POC dataset.

“Full-resolution photograph” status cannot be established from dimensions alone without source/original-image evidence. Megapixel thresholds are descriptive, not proof of original resolution.

## 5. Current inventory errors

The current scan reproduced 25 `FileNotFoundError` results under `downloads/web_downloads`. Each failed once and failed again on retry. For each reported path, `os.path.exists` was false at the check while its parent directory existed. Directory-enumeration metadata reported `Archive` attributes and a listed size, but those facts do not establish that the path currently resolves. No cloud-placeholder flags were observed.

The exact 25 paths and enumerated sizes were supplied in the Copilot report attached to the conversation on 2026-12-19. They are intentionally not reproduced here because the directory is outside the owner-approved POC photo scope.

The earlier assessment's exact failing paths were not preserved, so the current 25 failures cannot be claimed to be the same historical 25. The earlier single `OSError` was not reproduced; the current scan produced no `OSError`. Causes remain **UNKNOWN**. Path-length, stale enumeration, synchronization timing and other filesystem explanations remain hypotheses only.

## 6. Integrity and governance

Copilot reported that no project files were written, no dependencies changed, no images modified, no model or asset downloaded, no external service accessed, and no Git operation changed state. All Python runs used `-B`.

The final Git status was reported as `main...origin/main [ahead 1, behind 2]` with no changed paths. This indicates branch divergence with a clean working tree; it is not a synchronized branch state. Exact branch HEAD was not included in this follow-up report.

- Gate 0 remains **CLOSED** under DEC-2026-010.
- COUNCIL-2026-005 remains active.
- Gate A remains **NOT READY / NOT APPROVED**.
- No detector, landmark model, parser, dependency, inference, benchmark, annotation, training or implementation is selected or authorized.
- No DeepSeek review is claimed; the owner previously waived DeepSeek local verification because it cannot access the actual checkout.
- Claude's independent review remains completed with **PASS WITH CONDITIONS**, subject to the previously recorded licensing, dataset and benchmark conditions.

## 7. Remaining evidence gaps

1. Exact branch, HEAD SHA, Python version, OpenCV version and command output were omitted from this follow-up report.
2. The 25 current download-path failures remain unexplained; they are outside the POC dataset.
3. The 28 intended POC images have not been visually inspected, annotated or evaluated for face coverage. No inference or benchmark was run.
4. The friend's authority, the exact permission scope for commercial AI training/facial analysis and derived assets, and rights/permissions for identifiable subjects remain to be recorded per image.
5. Exact candidate model/weight/training-data and commercial redistribution terms remain unresolved.
6. No numerical acceptance thresholds have been approved.

## 8. Reconciled disposition

**Read-only inventory follow-up: PASS, with minor reporting omissions.** This accepts the supplied report as useful owner-provided local evidence; ChatGPT has not independently accessed the Windows filesystem.

**POC dataset scope:** exactly the 28 photographs in `input/benchmark/` and `input/benchmark 2/`, and no other folders unless the owner explicitly changes scope.

**Gate A:** **NOT READY / NOT APPROVED.** The scope clarification narrows the dataset; it does not clear the images or authorize processing. Preserve the existing files and OneDrive-synced folders. Do not run facial inference, annotation, benchmarking or training until the per-image rights register and applicable permissions are documented and the owner separately authorizes a bounded test stage.

No new DECISION_LOG entry is required: this update records owner-provided dataset scope and read-only inventory evidence, not a model, architecture or implementation decision.
