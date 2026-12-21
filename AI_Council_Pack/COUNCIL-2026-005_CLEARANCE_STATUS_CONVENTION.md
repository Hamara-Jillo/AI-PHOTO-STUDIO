# COUNCIL-2026-005 - Clearance Status Convention (Updated 2026-12-21)

Status labels are metadata conventions, not blanket legal clearance.

- **OWNER-ASSERTED**: The owner states a fact or permission basis. It is not independently verified and does not by itself clear a use.
- **SOURCE IDENTIFIED**: A filename, page, or reference suggests a source. It does not establish authority, releases, or permission.
- **LICENSE-REVIEWED (PENDING SCOPE VERIFICATION)**: A license text was reviewed, but the specific POC scope or unresolved rights remain pending explicit owner/Council approval.
- **UNRESOLVED - EXCLUDE FROM POC**: Rights or provenance remain unresolved; exclude from POC use until verified.
- **CLEARED FOR SPECIFIC SCOPE**: Evidence and owner approval exist for a precisely documented scope. It is valid only for that scope. It does not mean blanket clearance or legal approval.

## Current POC scope convention

The owner-approved dataset scope is 89 image files: 26 in `input/benchmark/` and all 63 in `input/benchmark 2/` (36 DNG, 10 ARW, 5 NEF, 10 CR2 and 2 JPEG). `downloads/` and all other paths are excluded. The ten ARW files with prior Pillow identification failures remain in scope as unresolved readability/format cases.

A `CLEARED FOR SPECIFIC SCOPE` row is approved only for the owner-authorized, local Facial Intelligence POC described in `permitted_poc_scope`. The clearance does not authorize model training or resulting weights, public deployment, resale or redistribution, or a competing photo service. License authenticity and current online terms remain unverified unless separately evidenced.

Owner approval is documented for 83 rows: 26 Unsplash and 57 Signature Edits. The six remaining rows remain `UNRESOLVED - EXCLUDE FROM POC UNTIL VERIFIED`.

Gate A remains NOT READY / NOT APPROVED until the Council completes implementation-readiness review. This status document does not authorize image processing or implementation.
