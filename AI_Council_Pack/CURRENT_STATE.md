# Current Project State

**Last updated:** 2026-12-15  
**Updated by:** ChatGPT — Council Coordinator  
**Current milestone:** COUNCIL-2026-004 hair decontamination experiments completed with a negative result and parked by owner decision. Facial Intelligence POC baseline assessment brief prepared; Gate 0 remains the prerequisite for implementation.  
**Overall status:** Backend smoke tests are complete. Two isolated RGB-only hair decontamination experiments failed the no-new-fringing criterion; no production changes were made. The owner has authorized preparation of a read-only Facial Intelligence POC baseline assessment. No POC implementation, dependency installation or model download is authorized.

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
