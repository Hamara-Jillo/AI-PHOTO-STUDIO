# Current Project State

**Last updated:** 2026-12-15  
**Updated by:** ChatGPT — Council Coordinator  
**Current milestone:** Existing background-removal inference paths have completed single-image smoke tests on the development laptop; visual comparison and Git Gate 0 remain outstanding.  
**Overall status:** Background-removal backend smoke tests complete for one large image. No professional-quality or standardized performance conclusion has been accepted. Git baseline task remains the governance prerequisite before further implementation.

## Verified repository state

- GitHub repository: `Hamara-Jillo/AI-PHOTO-STUDIO`.
- Latest GitHub default-branch commit observed: `84f7964022f58e965c36be7d15500bc169a789bf` — “Removed double init of the models” (2026-12-14 20:58:59 UTC).
- Previous GitHub commit: `777ba3fd3a78df68edd81f91204d0aa32eaadcee` — “Updated AI Council”.
- Last locally reported checkout: branch `main`, HEAD `777ba3fd3a78df68edd81f91204d0aa32eaadcee`, clean worktree, one commit ahead of `origin/main`. This local status predates the latest GitHub commit and must be rechecked; do not assume the local checkout includes `84f7964`.
- The latest GitHub commit appears to address duplicate model initialization, but the exact updated source has not yet been verified locally or tested. Do not claim the fix is confirmed.
- Git Gate 0 is **not complete**: a verified restorable backup, baseline tag, dedicated task branch and independent verification have not been evidenced.
- The local `.gitignore` was previously found to contain malformed PowerShell wrapper lines around otherwise valid ignore patterns. This still requires safe correction under COUNCIL-2026-002; do not assume it has been fixed.
- Model weights are local and untracked; do not commit large weights or private images without an explicit decision.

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
- Alpha-channel distributions are very close across the three outputs. Similar alpha percentages do **not** prove pixel-level equivalence, identical edge quality or professional retouching quality.
- The terminal showed model-initialization messages twice during each backend run. The latest GitHub commit is titled “Removed double init of the models”; whether it resolves the observed behavior must be verified using the updated local source and a controlled rerun.
- No visual side-by-side comparison has yet been completed. Hair, fine edges, clothing boundaries, halos and retained subject detail still require inspection.

### Output locations

- OpenVINO GPU: `output/joey-zhou-7C7aPOaP8_k-unsplash_removed.png`
- OpenVINO CPU: `output/backend-tests/openvino-cpu/joey-zhou-7C7aPOaP8_k-unsplash_removed.png`
- PyTorch CPU: `output/backend-tests/pytorch-cpu/joey-zhou-7C7aPOaP8_k-unsplash_removed.png`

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

## Current active task

- **Task ID:** COUNCIL-2026-002
- **Title:** Establish verified Git baseline, backup and task-branch workflow.
- **Assigned implementer:** Qwen.
- **Status:** Owner-approved; Gate 0 execution and independent verification remain outstanding.
- **Constraint:** No new application feature implementation until Gate 0 passes and the owner accepts it.

## Immediate next steps

1. Visually compare the three output PNGs at 100% zoom, using the same crops for hair, clothing boundaries and other fine edges. Record defects and whether any backend differs visibly.
2. Verify the local checkout against the latest GitHub commit `84f7964`; do not overwrite local changes or assume it is safe to pull.
3. Complete COUNCIL-2026-002 Gate 0: inspect repository state, create and verify a restorable backup, repair `.gitignore` safely, review staging, establish baseline commit/tag and task branch, and obtain DeepSeek verification.
4. After Gate 0 owner acceptance, prepare the Facial Intelligence POC task brief for council review and separate Gate A approval.
5. For formal backend performance claims, use the approved protocol: fixed permission-cleared dataset/settings, one separately reported cold-start run, three measured warm runs and median, exact environment/model/backend/precision, per-image and total time, and peak process RAM.

## Not yet established

- Visual equivalence or professional edge quality across backends.
- Standardized comparative throughput, memory usage or batch reliability.
- Whether the latest GitHub duplicate-initialization change resolves the repeated initialization messages.
- A verified local Git baseline, restorable backup, annotated tag and task branch.
- Clean-install reproducibility and dependency compatibility outside the current environment.
- Any Facial Intelligence implementation or validated face-analysis capability.
