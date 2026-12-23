# COUNCIL-2026-027 through COUNCIL-2026-030 — Research and Documentation Reconciliation Summary

**Compiled:** 2026-12-23  
**Status:** Coordinator synthesis from supplied handover and reports; not a verbatim reproduction of original standalone reports. Not owner-accepted as a model decision. No model selected; no commercial clearance established.

## 1. Purpose and evidence boundary

This document provides a concise continuity record for model-provenance research and successive Council Pack compilations. The original COUNCIL-027/028/028A standalone source files were not preserved in the available handover; consolidated documents were reconstructed from supplied records. COUNCIL-029 and COUNCIL-030 reports were relayed from Qwen/Codex workspaces. Local file hashes and sizes below are reported by Codex unless explicitly stated otherwise; they were not independently verified against the user's Windows filesystem during this synchronization.

This summary does not replace original local reports, establish legal advice, establish upstream artifact identity, or authorize model download, integration, inference, training, deployment or commercial use.

## 2. Research conclusions retained from COUNCIL-027/028

- No model was selected and no candidate was commercially cleared.
- MediaPipe Face Landmarker is a landmark/geometry candidate, not a semantic face-segmentation solution. MediaPipe code/API licensing does not by itself establish provenance or commercial rights for every bundled model component or training dataset.
- YuNet source/repository licensing does not by itself prove provenance or commercial terms of a particular checkpoint. The 2023mar checkpoint hash and exact upstream LFS verification remained reported/unverified in the research record; the 2026may artifact identity/revision/hash remained unknown.
- InsightFace code licensing must be distinguished from pretrained model-zoo weights, for which the research record identified non-commercial research restrictions on applicable pretrained weights. Assess each checkpoint separately.
- CelebAMask-HQ terms were identified as non-commercial research; the exact legal relationship between dataset terms and candidate weights requires separate analysis.
- PP-HumanSeg is person segmentation, not a semantic face parser.
- No commercially cleared facial parser was identified in the reviewed candidates; this is a bounded research finding, not a universal claim that none exists.
- Ultralytics AGPL/vendor Enterprise terms must be assessed accurately; do not characterize all use as simply non-commercial.
- MediaPipe component model cards and the Face Landmarker bundle require component-level provenance review. A model card's licence label is not a complete bundle-level clearance.

## 3. Pilot and evaluation findings retained

- COUNCIL-023 used ten owner-approved JPEGs and an evaluation-only MediaPipe asset under the owner's bounded permission. It reported three detections and seven zero-detection outputs in that small pilot.
- COUNCIL-023A/023C visual QA found five misses among eight visually positive samples, with additional no-face cases. The pilot was not representative evidence of general accuracy.
- COUNCIL-024 could not recover the historical runner configuration sufficiently to explain the misses causally.
- COUNCIL-025 proposed a reproducible future evaluation design; proposed thresholds were not owner-approved.
- COUNCIL-026/026A recovered partial historical evidence. Current asset hash matching the recorded digest does not prove that the historical runner loaded those exact bytes. Metadata remains RECORDED, not VERIFIED. No Stage 2 evaluation was authorized.

## 4. Documentation compilation history

- COUNCIL-027 produced a consolidated research matrix and source register. The consolidated material was a reconstruction where original standalone files were unavailable.
- COUNCIL-028/028A/028B refined the matrix, source register, audit history and Halo forensic report. Claude's audit of the consolidated pack was PASS WITH CONDITIONS, with corrections including stale/superseded claims, component-card scope, YuNet artifact separation/hash provenance, issue #320 interpretation, vendor terms, pilot qualification, fixture count, owner-permission citation, URL/date precision and reconstruction provenance.
- COUNCIL-029 reported three documents created in a Qwen workspace; the ZIP was not available to the owner in the reported handover. The owner supplied compilation material, including the Halo report.
- COUNCIL-030/030A/030B corrections were compiled from supplied Markdown by Codex. COUNCIL-030B updated the source register and audit history; the matrix and Halo report were reported unchanged.
- COUNCIL-030C corrected the matrix's scope-note paragraph to mention both COUNCIL-030A and COUNCIL-030B. The supplied revised matrix was content-reconciled by the coordinator, but final local file hash, byte size and Git status were not verified.

## 5. Reported local artifact fingerprints

The following are reported handover values, not independently checked in this repository PR:

| Artifact | Reported SHA-256 |
|---|---|
| COUNCIL-030 Halo report | 1c22a94557461709182157ed9493c76df7dbf5ccaf3f6729a40533560ceca9d8 |
| COUNCIL-030 audit history | 32ede0c8bc80f5fb47810affb2f4a9a4e1c78bf13243c4d42a94554b5cb22988 |
| COUNCIL-030 matrix | b8bbfd0e340ff1099faca468795a6a6c7b1cc019f1fa8680e2d2de1e6b49390f |
| COUNCIL-030B source register | bc20776283f50ce9dee757f123391e42d45ae643f078e648bb98377e6539e3cd |
| COUNCIL-030B completion report | fb799aebcf7e0849ca1769b8290d4fa3d4dd7453cfbd4e481a070e2f0da8222d |

The 030C matrix's final local fingerprint was not supplied/verified. Do not infer it from an earlier version.

## 6. Publication status at synchronization

- GitHub main was verified at 3863ef315a4bc61652bd72c1164603458ccd58f1 before this documentation branch was created.
- The prior Council Pack synchronization PR #1 merged documentation through COUNCIL-020.
- COUNCIL-027 through COUNCIL-030 source artifacts were not present in the published Council Pack at the time of inspection.
- This document is a labelled coordinator summary, not a claim that the complete original 027–030 reports have now been published.
- No photographs, private rights register, permission evidence, credentials or model binaries are included.

## 7. Remaining work

1. If exact original 027–030 artifacts are to be published later, obtain and verify those files from the owner's local archive; preserve reconstruction provenance and original reviewer wording.
2. Continue primary-source model/checkpoint/training-data rights research only under existing Gate A constraints.
3. Do not select, download, integrate or commercially use any unresolved candidate without a separate owner-approved decision and required four-part licence review.

---

**Coordinator note:** This summary exists to improve continuity and repository synchrony. It does not constitute owner acceptance of COUNCIL-027–030 as a whole or a model-selection decision.
