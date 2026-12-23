# COUNCIL-2026-031 — Scoring Harness Corrections: Paused Status

**Status:** PAUSED BY OWNER — IMPLEMENTATION REPORTED COMPLETE — TARGETED INDEPENDENT STEP 6 RE-AUDIT PENDING — NOT OWNER ACCEPTED.  
**Status date:** 2026-12-23  
**Resume phrase:** COUNCIL-031-RESUME

## 1. Approved scope

COUNCIL-031 was limited to synthetic scoring-harness work:

- M4: landmark-to-face association and per-face metrics, without inventing aggregate NME or unmatched-face penalties.
- M5: explicit coverage and missing-prediction accounting while preserving observed-point NME semantics.
- C3: overflow-safe arithmetic for extreme finite displacement values.
- No private photographs, rights register, pilot dataset, model inference/downloads/benchmarking, dependency changes, architecture/application changes, staging, commit, push, merge, rebase or publication.
- Claude independent audit and owner Gate B acceptance were required by the approved task scope.

## 2. Owner-approved policy decisions

### C3 representability contract

The owner approved that perturbation_displacements() raises OverflowError when the mathematically correct displacement cannot be represented as a finite Python float. It must not return infinity or clamp. Normalized NME should use scaled arithmetic when the final normalized result is representable. Existing semantics otherwise remain unchanged.

### M-3 ground-truth annotation contract

Every ground-truth face must have a landmark-set entry, matched or unmatched. Missing entry raises ValueError naming the face ID. An explicit empty sequence is valid and means no landmark annotations; all-invisible points are also valid. Missing prediction entries behave as empty predictions. Validation is independent of prediction data, matching and IoU threshold.

### N-1 ignore-region threshold contract

When ignore regions are supplied to score_face_landmarks(), ignore_iou_threshold must also be explicitly supplied; otherwise raise ValueError. With no ignore regions, preserve the existing default behaviour. Explicit thresholds are forwarded unchanged. This approval is limited to the COUNCIL-031 scoring-harness correction.

## 3. Implementation and test evidence — reported by Codex

Step 6 reportedly changed only:

- tests/scoring_harness.py
- tests/test_scoring_harness.py
- tests/COUNCIL-2026-031_STEP6_CORRECTION_REPORT.md

The existing coordinate test file was reported unchanged. Codex reported 65 focused tests passing, using:

    .\.venv\Scripts\python.exe -B -m unittest -v tests.test_scoring_harness tests.test_scoring_coordinates

Reported environment: Python 3.14.7, NumPy 2.5.5, Pillow 13.0.0, OpenCV 5.1.0. The root suite was not run because importing test_model.py constructs the existing BackgroundRemovalModel and may initialize the existing model.

These are implementation-agent reports. This repository synchronization does not independently execute the tests or verify the live Windows checkout.

## 4. Audit history

- Claude Step 4 audit: PASS WITH CONDITIONS; identified M4/M5/C3 issues.
- Codex Step 5 corrections reportedly addressed M-1 through M-4.
- Claude Step 5 re-audit: PASS WITH CONDITIONS. It verified the supplied package, source/tests and regressions in its own Linux environment, but did not verify the live Windows checkout, branch/HEAD or reported Windows test runs.
- Claude identified N-1: wrapper defaulted ignore threshold to 0.0 even when ignore regions were supplied; N-2 was a related test gap.
- Owner approved requiring explicit threshold when ignore regions are supplied.
- Codex Step 6 reports that the sentinel-based omission check, forwarding behaviour and tests were implemented.
- DeepSeek's Step 6 desk review was consistent with the reported implementation but the supplied source was truncated; it could not verify the full implementation or rerun tests.
- Claude Step 7 targeted Step 6 delta re-audit has not yet been supplied.

## 5. Step 6 audit package — reported by Codex

- ZIP: COUNCIL-031-CLAUDE-AUDIT-STEP6.zip
- Reported size: 67,069 bytes
- Reported SHA-256: 715110f0480089ae46ffcd2ad3291821b1fb91a400d59462a2e59bef55183b09
- Manifest SHA-256: a75cf9fbf9d105155593b9086320b9a282aabb63526a18d1ca5ad9ce7b6fedf1
- Reported archive contents: 17 unique entries matching manifest paths, sizes and hashes.

The archive and manifest remain local and are not included in this public repository. The fingerprints above are recorded from Codex's report and were not independently rechecked during this documentation PR.

## 6. Current findings

- **N-1/N-2:** provisionally addressed by reported Step 6 correction; targeted independent re-audit remains pending.
- **N-3:** Decimal fallback is materially slower for large point sets; documented performance limitation.
- **L-1–L-5:** remaining low-severity numeric precision, context and test-coverage limitations as described in Claude's re-audit.
- **I-1–I-3:** remaining informational limitations, including unmatched-face landmark counts, dataclass serialization of the coverage property, and floating-point averaging precision.

Do not interpret this summary as independently verifying or closing these findings. Preserve the original Claude report and exact wording in the local audit archive.

## 7. Owner pause and resumption

The owner directed on 2026-12-23 that the work be put on hold at the current findings and that a phrase be used to resume. The agreed phrase is:

COUNCIL-031-RESUME

On resumption:

1. Do not repeat completed implementation or the full Step 4/5 audit.
2. Choose between a targeted Claude Step 6 delta audit and an explicit owner-approved audit waiver that records the evidence limitation.
3. Reconcile the final findings and present the exact status for owner Gate B acceptance.
4. Treat any code publication, merge or branch closure as a separate authorization.

**The pause is not Gate B acceptance. COUNCIL-031 remains NOT OWNER ACCEPTED.** This documentation-only PR does not publish or close an implementation branch.

## 8. Privacy and scope boundary

No private photographs, rights-register contents, permission evidence, model binaries, credentials or local dataset artifacts are included here. No new inference, benchmarking, model selection, dependency or environment operation is authorized. All prior Gate A restrictions remain in force.
