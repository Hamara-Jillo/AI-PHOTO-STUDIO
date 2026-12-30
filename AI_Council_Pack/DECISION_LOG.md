### DEC-2026-016: COUNCIL-033 owner-default eligibility and benchmark modification provenance

- **Date proposed:** 2026-12-30
- **Date decided:** 2026-12-30
- **Status:** APPROVED
- **Decision owner:** Project owner
- **Task ID:** COUNCIL-2026-033
- **Context/problem:** The Step 5 audit identified a policy gap in determining when an owner-supplied image record may be eligible under dataset defaults. The Step 5B audit also identified an unexplained modification to `benchmark_openvino.py`.
- **Options considered:** For default eligibility, allow broad record-level purposes or require an explicitly approved owner-supplied default that grants at least one permitted purpose. For the file modification, retain uncertain attribution or record the owner's clarification.
- **AI recommendations:** ChatGPT recommended fail-closed default eligibility and recording the owner's attribution separately from technical verification.
- **Evidence considered:** The owner's explicit 2026-12-29 answer approving the default-eligibility rule; the owner's 2026-12-30 clarification that the `benchmark_openvino.py` modification was made by the owner; Claude's COUNCIL-033 Step 5B audit dated 2026-12-30.
- **Owner's decision:**
  1. An owner-supplied record is eligible only when its applicable dataset default is explicitly approved and grants at least one permitted purpose.
  2. The record's purposes must be a subset of the applicable default's purposes.
  3. Unknown, excluded, synthetic or other non-owner defaults cannot grant owner-supplied eligibility.
  4. Per-image restrictions remain binding and override broader defaults.
  5. The owner made the `benchmark_openvino.py` modification. It must not be attributed to Codex or COUNCIL-033 Step 5B.
- **Reason:** Eligibility must fail closed and remain bounded by explicit owner-approved defaults; provenance records must distinguish owner changes from agent implementation.
- **Consequences / follow-up:**
  - The eligibility rule is an owner policy decision; its implementation and test coverage remain subject to technical verification.
  - The attribution of the `benchmark_openvino.py` modification is resolved. Its exact diff, timing and technical impact remain unverified, and this decision does not technically accept the file.
  - Claude's Step 5B verdict remains PASS WITH CONDITIONS, not owner acceptance. R2 and R3 remain open; R1 remains a documented residual risk.
  - No real inventory, private-photo access, model inference/training, storage remediation, source publication or further correction cycle is authorized by this decision.
  - No private photographs, image-level manifest rows, hashes, annotations, permission evidence or identifying metadata may be published.
- **Supersedes:** None. This decision records the owner's default-eligibility policy and provenance clarification; it does not supersede dataset-specific restrictions or authorize work outside existing boundaries.

---

# AI Photography Studio — Decision Log

This file records decisions explicitly approved by the project owner. AI proposals remain recommendations until approved. Append new records; do not silently rewrite prior decisions.

## Decision entry template

### DEC-[YYYY]-[NNN]: [Short title]
- **Date proposed:** YYYY-MM-DD
- **Date decided:** YYYY-MM-DD
- **Status:** PROPOSED / APPROVED / REJECTED / SUPERSEDED
- **Decision owner:** Project owner
- **Task ID:** PHOTO-YYYY-NNN
- **Context/problem:**
- **Options considered:**
- **AI recommendations:**
  - ChatGPT:
  - Claude:
  - Other relevant roles:
- **Evidence considered:**
- **Owner's decision:**
- **Reason:**
- **Consequences / follow-up:**
- **Supersedes:** None / DEC-...

---

## Initial AI council configuration

### DEC-2026-001: Rotational AI collaboration
- **Date decided:** 2026-12-13
- **Status:** APPROVED
- **Owner's decision:** Use a rotational workflow in which AI roles receive sequential task handovers rather than independently implementing the same task.

### DEC-2026-002: Qwen as primary implementer
- **Date decided:** 2026-12-13
- **Status:** APPROVED
- **Owner's decision:** Qwen handles the majority of approved implementation work.
- **Boundary:** Qwen does not independently approve scope or consequential architecture changes.

### DEC-2026-003: Joint ChatGPT–Claude technical coordination
- **Date decided:** 2026-12-13
- **Status:** APPROVED
- **Owner's decision:** ChatGPT and Claude jointly develop technical recommendations through sequential review and reconciliation.
- **Boundary:** Actual outputs must be relayed between sessions. The owner retains final decision authority.

### DEC-2026-004: Shared handover and decision log
- **Date decided:** 2026-12-13
- **Status:** APPROVED
- **Owner's decision:** Maintain current-state, active-task and owner-approved decision-log documents.

---

## Governance decisions approved 2026-12-14

### DEC-2026-005: Deterministic risk classification and mandatory audit triggers
- **Date proposed:** 2026-12-14
- **Date decided:** 2026-12-14
- **Status:** APPROVED
- **Decision owner:** Project owner
- **Task ID:** COUNCIL-2026-001
- **Context/problem:** The earlier protocol made image-processing functions Medium risk while separately listing image-processing algorithms as a final-audit trigger. The audit requirement was therefore ambiguous.
- **Evidence considered:** Six governance findings from Claude, supplied by the owner, and ChatGPT's reviewed refinements.
- **Owner's decision:** Adopt the fixed Claude final-audit trigger list in `AI_COUNCIL_ORCHESTRATION.md`. ChatGPT assigns initial risk class; any reviewer may raise it; only the owner may lower it, with a recorded rationale.
- **Reason:** Risk classification and mandatory audit triggers are separate. A Medium-risk image-processing change can still require a Claude audit.
- **Consequences / follow-up:** All task briefs must include risk class and trigger check. High-risk tasks require full rotation and both owner gates.
- **Supersedes:** Earlier ambiguous audit wording in the draft orchestration protocol.

### DEC-2026-006: Review transparency and privacy safeguards
- **Date proposed:** 2026-12-14
- **Date decided:** 2026-12-14
- **Status:** APPROVED
- **Decision owner:** Project owner
- **Task ID:** COUNCIL-2026-001
- **Context/problem:** ChatGPT's reconciliation could obscure or soften Claude's findings; operational rules for external use of client photographs were insufficient.
- **Evidence considered:** Claude findings 1 and 2 as supplied by the owner, plus ChatGPT's refinements.
- **Owner's decision:** Gate A packets must include Claude's actual original review verbatim beside ChatGPT's clearly separated reconciliation. If Claude contests a material interpretation, include one rebuttal round and show unresolved issues to the owner. A High finding from Claude or DeepSeek must be presented to the owner in original wording/evidence; only the owner may lower it, with reasons recorded.
- **Privacy decision:** Use only synthetic or owner-owned test photographs for external AI review until provider-specific plan terms are checked and logged. Strip EXIF, GPS, IPTC, XMP and identifying metadata before approved external uploads. Client photographs remain blocked from third-party AI services until current terms for the exact provider/plan are verified and logged, written consent/permission exists and the owner authorizes the specific use. Local use also requires appropriate permission and owner authorization.
- **Reason:** Preserve independent scrutiny and prevent unauthorized or poorly understood disclosure of identifiable photographs.
- **Consequences / follow-up:** Add privacy notes to task packets and provider-term verification records. Do not assume free-tier plans are private or exclude training.
- **Supersedes:** None.

### DEC-2026-007: Git rollback baseline, pre-approval licensing and bounded QA/benchmarking
- **Date proposed:** 2026-12-14
- **Date decided:** 2026-12-14
- **Status:** APPROVED
- **Decision owner:** Project owner
- **Task ID:** COUNCIL-2026-001
- **Context/problem:** The project repository had not been confirmed as Git-controlled; licensing was checked too late; QA correction loops and performance methodology were not bounded or standardized.
- **Evidence considered:** Claude findings 4, 5 and 6 as supplied by the owner, plus ChatGPT's refinements.
- **Owner's decision:** (1) Gate 0 requires repository inspection, restorable backup, reviewed staging, baseline commit and annotated tag, and one dedicated branch per task before code implementation. (2) A four-part licence note—code, weights, dataset provenance/licence, redistribution/commercial use—is mandatory before Gate A approves any new dependency or model download. Unknown status blocks approval. (3) Qwen–DeepSeek correction loops are capped at two rounds; unresolved failures escalate to the owner. (4) Performance claims use a fixed permission-cleared image set, one separately reported cold-start run, three measured warm runs with median, exact hardware/software/model/backend/precision details and peak process RAM.
- **Reason:** Code changes must be reversible, commercial rights must be considered before adoption, QA must terminate in a clear owner decision, and performance claims must be reproducible.
- **Consequences / follow-up:** Task `COUNCIL-2026-002` is the mandatory initial Git baseline task. No feature implementation begins until Gate 0 passes. Update every benchmark report to the standardized method.
- **Supersedes:** Earlier draft procedures that allowed implementation without a verified rollback baseline, delayed licence review or indefinite correction loops.

### DEC-2026-008: Owner approval of the revised AI Council operating framework
- **Date proposed:** 2026-12-14
- **Date decided:** 2026-12-14
- **Status:** APPROVED
- **Decision owner:** Project owner
- **Task ID:** COUNCIL-2026-001
- **Context/problem:** The council's initial operating pack required amendments after Claude's governance review.
- **Owner's decision:** Approve Claude's six findings with ChatGPT's refinements and adopt the revised five-gate operating framework (Gate 0, Gate A, implementation, QA/audit, Gate B) and associated records.
- **Reason:** Establish an auditable and reversible operating process before substantive product implementation.
- **Consequences / follow-up:** The council documentation is adopted as the current operating standard. The immediate next task is `COUNCIL-2026-002` (Git baseline). The Facial Intelligence POC remains queued behind Gate 0 and its own Gate A approval.
- **Supersedes:** Proposed status of the earlier council pack; does not supersede DEC-2026-001 through DEC-2026-004.

---

## Future decisions

Append new decisions below. Do not reuse IDs. Mark older entries `SUPERSEDED` only when a new owner-approved decision explicitly replaces them.


### DEC-2026-009: Close and park BiRefNet hair decontamination experiments; authorize Facial Intelligence baseline assessment
- **Date proposed:** 2026-12-15
- **Date decided:** 2026-12-15
- **Status:** APPROVED
- **Decision owner:** Project owner
- **Task ID:** COUNCIL-2026-004
- **Context/problem:** Two isolated RGB-only foreground-colour decontamination experiments were performed on the same verified original/output pair. The global background estimate produced a blue-fringe artifact. The per-row estimate produced warm/orange speckling and a thin bright apex rim; the edge colour-spread regression guard increased from 52.33 to 73.15. Alpha, dimensions and ICC integrity were preserved in both experiments. The evidence did not support an acceptable decontamination result.
- **Options considered:** (1) Accept the negative result and park the hair-halo work; (2) open a separate edge-colour-extension experiment; (3) continue trying variants of constant-background un-mixing.
- **AI recommendations:** 
  - ChatGPT: accept and park the tested un-mixing approach; defer edge-colour extension and quality-metric changes; return priority to the Facial Intelligence POC.
  - Claude: Not supplied as a separate review in this decision record.
  - Other relevant roles: The consolidated experiment report supplied by the owner records the two failed experiments and their limitations.
- **Evidence considered:** The verified matched pair `input\\benchmark\\joey-zhou-7C7aPOaP8_k-unsplash.jpg` → `output\\joey-zhou-7C7aPOaP8_k-unsplash_removed.png` (6336 × 9504, ICC present); both experiment JSON/results; alpha and dimensions integrity checks; preserved ICC profile; the band-colour-spread regression; and the crown crop coordinate correction. The inspected apex is a normal soft edge, not evidence of a separate segmentation hole. Full-frame visual validation remained incomplete, and LANCZOS ringing was not isolated.
- **Owner's decision:** Accept COUNCIL-2026-004 as complete with a negative experimental result and park the halo/decontamination thread. Do not run another constant-background un-mix variant. Do not open an edge-colour-extension experiment now. Defer changes to `edge_metrics.py`. Authorize preparation of the read-only Facial Intelligence POC baseline assessment documented in `COUNCIL-2026-005_FACIAL_INTELLIGENCE_POC_BASELINE_ASSESSMENT.md`.
- **Reason:** Both tested un-mixing variants failed the no-new-fringing criterion. The project should not spend further effort on an unproven correction to the preserved e-commerce module while the next product milestone is Facial Intelligence.
- **Consequences / follow-up:** No production source, model, dependency or configuration changes are authorized by this decision. Record the two experiments as negative findings. Keep edge-colour extension and RGB-contamination metrics deferred. COUNCIL-2026-002 remains the active Gate 0 prerequisite; code implementation remains blocked until Gate 0 is completed and accepted. Preparation of the read-only Facial Intelligence baseline assessment brief is authorized and complete. Execution of the assessment has not been claimed in this record; the Qwen handoff remains pending. Any implementation or new model/dependency download requires its own Gate A approval and the four-part licence review.
- **Supersedes:** The open diagnostic disposition for the hair-halo thread under COUNCIL-2026-003; it does not alter DEC-2026-001 through DEC-2026-008.


### DEC-2026-010: Accept and close Git safety baseline (Gate 0)
- **Date proposed:** 2026-12-19
- **Date decided:** 2026-12-19
- **Status:** APPROVED
- **Decision owner:** Project owner
- **Task ID:** COUNCIL-2026-002
- **Context/problem:** Gate 0's technical baseline and recovery evidence were complete, and DeepSeek had independently reviewed the supplied evidence with a PASS WITH CONDITIONS verdict. Three residual limitations remained.
- **Options considered:** (1) Accept Gate 0 with the residual risks documented; (2) keep Gate 0 open pending a test restore, broader secret scan and offsite backup.
- **AI recommendations:**
  - ChatGPT: accept Gate 0 subject to explicit acknowledgement of the residual risks; treat test restore as optional hardening, not a blocker.
  - DeepSeek: PASS WITH CONDITIONS; ready for owner acceptance subject to acknowledgement of the no-offsite-backup risk, with a test restore optional.
  - Claude: No review supplied for this decision.
- **Evidence considered:** Baseline commit `7dc9edcaf4ca584c2b76fca73fb681de74582ad3` changing only `.gitignore`; clean task-branch worktree; annotated `baseline-20261219` tag resolving to the baseline commit; complete-history Git bundle verification and recorded SHA-256; previously hash-verified USB backup evidence (49,835 files, zero missing and zero hash mismatches); DeepSeek's complete PASS WITH CONDITIONS verdict.
- **Owner's decision:** The owner explicitly accepted Gate 0 on 2026-12-19. Gate 0 is CLOSED. The owner accepts the following residual risks for this milestone: (1) no verified offsite backup; (2) no comprehensive content-based secret scan; and (3) no test clone/restore of the Git bundle.
- **Reason:** The core rollback baseline requirements are evidenced. The remaining findings are acknowledged residual risks or optional hardening improvements and do not block owner acceptance.
- **Consequences / follow-up:** COUNCIL-2026-002 is closed. Do not repeat the USB verification. A test restore and comprehensive secret scan may be proposed as separate hardening work, but are not retroactive conditions of Gate 0 acceptance. The next authorized activity is COUNCIL-2026-005, limited to a read-only Facial Intelligence POC baseline assessment on the actual Windows checkout. No implementation, application source changes, dependency installation or model downloads are authorized by this decision. A separate owner-approved Gate A, including the four-part licence review, is required before implementation or new dependency/model acquisition. Before further local Git work, fetch and safely fast-forward local `main` to include the documentation-only remote commits; do not reset or force-update refs.
- **Supersedes:** The pending Gate 0 status and outstanding owner-acceptance items in earlier COUNCIL-2026-002 progress snapshots; it does not alter DEC-2026-001 through DEC-2026-009.


### DEC-2026-011: Correct AI agent repository-access assignments
- **Date proposed:** 2026-12-22
- **Date decided:** 2026-12-22
- **Status:** APPROVED
- **Decision owner:** Project owner
- **Task ID:** COUNCIL-2026-006 and ongoing Council operations
- **Context/problem:** Earlier Council role descriptions assigned repository-dependent QA to DeepSeek and described Qwen as no longer the default repository operator. The owner corrected this: Qwen has access to the GitHub repository; DeepSeek does not. The owner also previously designated Copilot for access to the actual local Windows working directory.
- **Options considered:** (1) Continue assigning repository verification to DeepSeek; (2) assign repository work to Qwen, local checkout execution to Copilot, and limit DeepSeek to supplied-artifact desk review.
- **AI recommendations:** ChatGPT recommends option 2 to match the owner's stated access boundaries and prevent unsupported claims of independent verification.
- **Evidence considered:** Explicit owner instruction in this conversation; existing Council operating context designating Copilot for actual local checkout inspection; COUNCIL-2026-006 report states its new files are untracked and no commit/upload exists.
- **Owner's decision:** Qwen is the repository-access agent and primary repository implementation/review operator. Copilot is the local Windows checkout operator for local files, untracked changes, local Git state and authorized command/test execution. DeepSeek has no repository access and must not receive tasks requiring repository inspection or independent local verification. DeepSeek may provide desk-based review only when complete source and evidence are supplied.
- **Reason:** Assignments must reflect actual access, not assumed capability. Untracked local files cannot be reviewed through GitHub until explicitly supplied or made available; they must not be staged or pushed solely to enable a review.
- **Consequences / follow-up:** Update AI_COUNCIL_ROLES.md, AI_COUNCIL_ORCHESTRATION.md, CURRENT_STATE.md and ACTIVE_TASK.md. For COUNCIL-2026-006, Copilot performs the immediate read-only review of the five untracked files and reruns the authorized local tests. Qwen may review repository-visible files or supplied source, but must state exactly what it accessed. DeepSeek is not assigned repository QA. Claude's mandatory final-audit triggers remain unchanged; owner retains Gate B acceptance.
- **Supersedes:** Earlier role assignments that gave DeepSeek repository-dependent independent QA or stated Qwen should not be used for repository access. It does not change the owner's separate Copilot local-checkout assignment or the approved Gate A scope.


---

### DEC-2026-012: COUNCIL-2026-006 model-agnostic foundation acceptance
- **Date proposed:** 2026-12-22
- **Date decided:** 2026-12-22
- **Status:** APPROVED
- **Decision owner:** Project owner
- **Task ID:** COUNCIL-2026-006
- **Context/problem:** The first bounded Facial Intelligence foundation implementation required explicit owner acceptance before treating the work as complete.
- **Options considered:** Accept the model-agnostic foundation as delivered, or request further changes before closure.
- **AI recommendations:** ChatGPT recommended acceptance based on the supplied Copilot final cleanup report, 22 passing focused tests, and the final source-review disposition. DeepSeek's last review was desk-based and preceded the final small API consistency cleanup; it did not independently inspect the final post-cleanup source or execute tests.
- **Evidence considered:** Owner-supplied Copilot report: branch `council/2026-006-facial-intelligence-foundation`; commit `1b5610a9128c18e728c6087120c5c6d7edbbe24a`; message `feat: establish facial analysis foundation`; four authorized modified files only; 22 focused tests passed; clean working tree before push. Owner explicitly stated: “I accept.” Subsequent owner-supplied Copilot push report confirmed remote SHA equals the local commit, ahead/behind 0/0, clean status, and no merge or file modifications.
- **Owner's decision:** ACCEPTED. Gate B is CLOSED / OWNER-ACCEPTED for the model-agnostic facial-analysis foundation only.
- **Reason:** The bounded deliverable and reported acceptance evidence met the agreed foundation scope.
- **Consequences / follow-up:** The commit is published on `council/2026-006-facial-intelligence-foundation`, not merged into `main`. The accepted scope is limited to contracts/provider protocols, input validation, non-destructive orchestration foundations and synthetic test coverage. Model selection/integration, model or weight downloads, dependency/environment changes, private-photo inference/annotation/benchmarking, training/fine-tuning, public deployment, resale and redistribution remain unauthorized. Next proposed task is provenance research only; owner selection and any acquisition/integration authorization must be separate.
- **Supersedes:** Any earlier statement that COUNCIL-2026-006 was awaiting owner Gate B acceptance or that its foundation commit remained uncommitted/unpushed.

---

### DEC-2026-013: COUNCIL-2026-014 synthetic scoring harness acceptance
- **Date proposed:** 2026-12-22
- **Date decided:** 2026-12-22
- **Status:** APPROVED WITH CONDITIONS
- **Decision owner:** Project owner
- **Task ID:** COUNCIL-2026-014
- **Context/problem:** The model-independent synthetic scoring harness and its correction/audit rounds were ready for an explicit owner Gate B decision. COUNCIL-019's independent documentation audit and COUNCIL-020's local evidence fingerprint were complete.
- **Options considered:** (1) Accept the synthetic scoring harness with documented residual findings and strict authorization boundaries; (2) defer acceptance pending additional correction work.
- **AI recommendations:**
  - ChatGPT: accept with conditions; keep M4, M5, C3 and earlier low findings open and restrict acceptance to the synthetic scoring harness.
  - Claude: COUNCIL-019 independent documentation audit verdict PASS WITH CONDITIONS; E1–E4 closed, G1–G4 are low-severity record-keeping errata that can be recorded without another correction round.
  - Copilot: reported 43 focused tests passed in COUNCIL-017 and supplied COUNCIL-020 local evidence fingerprints/status. COUNCIL-020 did not rerun tests.
- **Evidence considered:** COUNCIL-014 through COUNCIL-017 implementation and correction reports; Claude's independent audits, including final COUNCIL-019 documentation audit dated 2026-12-22; COUNCIL-020 local verification report; 43/43 focused tests reported by Copilot for COUNCIL-017 and independently rerun by Claude on supplied copies under Python 3.12.3/Linux. The Windows test execution remains Copilot-reported; Claude did not independently execute the Windows environment.
- **Owner's decision:** The owner explicitly stated: “I formally accept COUNCIL-014 with the conditions listed above.” COUNCIL-014 is ACCEPTED WITH CONDITIONS; Gate B is CLOSED for the synthetic scoring harness only.
- **Reason:** The bounded synthetic scoring deliverable and its documented test/audit evidence met the owner's acceptance decision, while known limitations remain visible and do not justify overstating the harness's capabilities.
- **Consequences / follow-up:**
  - M4 remains OPEN: no multi-face landmark-to-face association or aggregation layer.
  - M5 remains OPEN: missing landmarks may be omitted from NME; NME must not be used alone and must be interpreted with missing-prediction and visible-ground-truth counts.
  - C3 remains OPEN: extreme finite numerical values can overflow during distance aggregation and produce infinite mean displacement/NME.
  - Earlier unresolved low-severity findings remain OPEN.
  - COUNCIL-019 G1–G4 are recorded as historical errata; no additional documentation correction round is required.
  - COUNCIL-020 source/test hashes identify the current local files, but exact byte-for-byte comparison with COUNCIL-017 is unavailable because prior hashes were not recorded.
  - This decision does not authorize private-photo annotation/benchmarking, model selection/integration, training/fine-tuning, dependency/environment changes, public deployment, resale or redistribution. Separate owner authorization and applicable gates are required.
  - The COUNCIL-014 scoring harness and report artifacts remain local/untracked as of COUNCIL-020; this decision does not publish them.
- **Supersedes:** Any earlier status stating COUNCIL-014 Gate B acceptance was pending. It does not supersede DEC-2026-012 or authorize work outside the scope above.


---

## Owner direction recorded 2026-12-23 — COUNCIL-031 pause

- **Task:** COUNCIL-031 — scoring-harness corrections and audit.
- **Status:** PAUSED at current findings by explicit owner direction.
- **Resume phrase:** COUNCIL-031-RESUME.
- **Evidence at pause:** Codex reports Step 6 implementation and 65 focused tests passing. Claude Step 5 re-audit was PASS WITH CONDITIONS but predates Step 6. DeepSeek's Step 6 desk review was consistent with reported corrections but could not verify complete source or rerun tests. Targeted Claude Step 7 delta audit remains pending.
- **Outstanding:** N-1/N-2 are provisionally addressed by reported Step 6 changes but not independently re-audited after those changes. N-3, L-1–L-5 and I-1–I-3 remain documented.
- **Acceptance:** This pause is not Gate B acceptance. COUNCIL-031 remains NOT OWNER ACCEPTED.
- **Restrictions:** No further implementation, audit, staging, commit, push, merge, publication or branch closure is authorized merely by this pause. On resumption, first decide between targeted Claude delta audit and an explicitly owner-approved audit waiver. Gate B acceptance and any later Git publication/closure remain separate owner decisions.

This entry records the owner's workflow direction; it does not create a new technical acceptance or expand any prior authorization.


---

### DEC-2026-014: COUNCIL-032D dataset governance and activity authorization
- **Date proposed:** 2026-12-24
- **Date decided:** 2026-12-24
- **Status:** APPROVED
- **Decision owner:** Project owner
- **Task ID:** COUNCIL-2026-032D
- **Context/problem:** The project needs explicit dataset roles and handling rules before expanding facial-analysis evaluation and model development. Earlier Council records contain blanket restrictions that predate the owner's current authorization.
- **Options considered:** (1) Continue treating every dataset as subject to the same per-image photographer copyright checks; (2) use a dataset-specific policy that recognizes the owner's own photographs while retaining separate subject/privacy, contractual and third-party-content safeguards.
- **AI recommendations:** ChatGPT recommended option 2, with dataset-level provenance for personally taken/owned photographs, explicit review flags for identifiable people and exceptions, and separate restrictions for Unsplash Lite, Unsplash Full, FiveK and the existing POC dataset.
- **Evidence considered:** Owner confirmation that `input/benchmark 3/` contains personally taken photographs; owner confirmation of Unsplash Lite access and supplied licence wording; the owner's explicit agreement to proceed with the recommendations; and the owner's 2026-12-24 authorization of photograph processing, model training, code changes and GitHub documentation publication.
- **Owner's decision:** APPROVED. Dataset roles and governance are as recorded in `COUNCIL-2026-032D_DATASET_GOVERNANCE.md`. Where the owner personally took and owns a photograph, no separate per-image photographer copyright-licence check is required by default. Identifiable people, children, client/contractual restrictions, third-party copyrighted content and uncertain rights remain subject to purpose-specific review. The owner authorizes photograph processing, model training, code changes and publication of project documentation to GitHub, within the dataset-specific boundaries.
- **Reason:** This avoids unnecessary duplicate photographer-licence administration for the owner's own work without conflating copyright ownership with the privacy rights of depicted people or rights in third-party content.
- **Consequences / follow-up:**
  - `input/benchmark 3/` is the primary owner-supplied dataset for local processing, annotation, evaluation and internal model training, subject to the stated flags and review conditions.
  - Unsplash Lite remains secondary and limited to internal ML research/training under its supplied licence; commercial deployment of Lite-trained weights remains unresolved.
  - Unsplash Full remains excluded.
  - MIT–Adobe FiveK remains a separate research-only track while written commercial/product permissions are investigated.
  - Existing COUNCIL-005 approval remains limited to 83 records for local facial analysis and non-publishing annotations; six records remain excluded; no model-training expansion is granted to that POC dataset.
  - No external transfer, public release or redistribution of private photographs/datasets/annotations is authorized.
  - The project directory was previously reported OneDrive-synced; do not claim fully local-only processing until sync status is checked.
  - This decision is not a legal opinion or a commercial model-clearance decision.
- **Supersedes:** Older blanket statements that photograph processing, model training, code changes or documentation publication were categorically unauthorized. It does not supersede dataset-specific licence restrictions, subject/privacy obligations, model/weight licensing, commercial deployment limits, or the COUNCIL-031 pause.



---

## DEC-2026-015: Primary owner-supplied dataset multi-purpose permission representation
- **Date proposed:** 2026-12-29
- **Date decided:** 2026-12-29
- **Status:** APPROVED
- **Decision owner:** Project owner
- **Task ID:** COUNCIL-2026-033
- **Context/problem:** The Step 5 permission schema represented each image with one mutually exclusive permission scope, which could not express an image approved for multiple independent local purposes.
- **Options considered:** (1) retain one scope per record; (2) represent independently granted purposes as a collection on dataset defaults and individual image records.
- **AI recommendations:** ChatGPT recommended option 2, with per-image restrictions taking precedence and unknown purposes rejected.
- **Evidence considered:** COUNCIL-033 Step 5 implementation/re-audit findings and the owner's explicit 2026-12-29 decision permitting the primary owner-supplied dataset for local facial analysis, non-publishing annotations, local model evaluation and local model training.
- **Owner's decision:** APPROVED. Represent permissions as a collection of independently granted purposes, not one mutually exclusive scope. The four approved purposes are `local_facial_analysis`, `nonpublishing_annotations`, `local_model_evaluation` and `local_model_training`.
- **Reason:** A photo may legitimately be authorized for more than one local purpose; the schema must represent that without broadening the permission boundary.
- **Consequences / follow-up:**
  - Dataset defaults and image-level records must use the multi-purpose representation.
  - Stricter image-level restrictions take precedence; unknown purposes and acquisition classes fail closed.
  - This decision does not override subject/privacy review, client/contractual restrictions, third-party-content restrictions or existing POC boundaries.
  - No external transfer, publication or redistribution of private photographs or annotations is authorized.
  - Commercial deployment, redistribution or publication of derived weights requires separate clearance and owner authorization.
  - Unsplash Lite, Unsplash Full and MIT–Adobe FiveK restrictions remain unchanged.
  - Step 5A implementation remains not owner-accepted; Step 5A.1 is separately authorized as a narrow test-portability correction.
- **Supersedes:** The single-purpose schema design only. It does not supersede dataset-specific restrictions or earlier governance decisions.

---


---

### DEC-2026-016: COUNCIL-033 Step 5B.1 owner acceptance (R2/R3)

- **Date proposed:** 2026-12-30
- **Date decided:** 2026-12-30
- **Status:** APPROVED / OWNER ACCEPTED
- **Decision owner:** Project owner
- **Task ID:** COUNCIL-2026-033 Step 5B.1
- **Context/problem:** Step 5B.1 supplied narrowly scoped corrections for the Step 5B audit findings R2 (post-open identity test trigger) and R3 (default acquisition-class guard mutation test). Claude's independent review was required before owner acceptance.
- **Options considered:** (1) Accept Step 5B.1 based on the independent technical PASS; (2) defer acceptance and request further evidence or corrections.
- **AI recommendations:** Claude independently reviewed the supplied archive and returned PASS for R2, PASS for R3 and overall PASS. The review verified the intended production guards are exercised, mutation sensitivity, legitimate owner-default training eligibility, Linux portability, and the test-file baseline comparison. No further evidence was considered necessary for R2/R3.
- **Evidence considered:** Archive COUNCIL-033-STEP5B1-REVIEW-ARCHIVE.zip, SHA-256 3dcd723926037595cf919ea1122fc7c3a0b27b8ef0b37b1bcf9a2b76c2f2ee5c; Claude's independent review dated 2026-12-30; Linux suite executed by Claude as root and non-root, repeated five times (118 run, 113 passed, 0 failed, 5 Windows-only skipped); submitted Windows 11 / CPython 3.14.7 transcript (118/118 passed); verified Step 5B baseline test-file hash and comparison with Step 5B.1 test file.
- **Owner's decision:** The owner explicitly confirmed: “I confirm.” COUNCIL-033 Step 5B.1 is OWNER ACCEPTED. R2 and R3 are closed within the Step 5B.1 scope.
- **Reason:** Independent technical review returned PASS for both findings and established that the correction tests trigger the intended safeguards and detect relevant mutations. The evidence limitations around the malformed diff and reconstructed baseline were resolved for this review using the true Step 5B baseline package.
- **Consequences / follow-up:**
  - R2 and R3 are TECHNICALLY CLOSED / OWNER ACCEPTED.
  - No further Step 5B.1 code correction or evidence collection is required.
  - This decision accepts Step 5B.1 only; it does not constitute blanket acceptance of all Step 5B or close R1.
  - R1 remains a documented low-severity residual traversal race.
  - The benchmark_openvino.py modification remains separately unresolved as to exact diff, timing and technical impact; owner attribution is confirmed.
  - Checkout storage compliance remains unverified; checkout is under OneDrive contrary to the binding storage policy.
  - Real inventory remains blocked pending storage verification and separate owner authorization.
  - No Step 5C, unrelated implementation, source publication, private-photo inventory, private-data processing, model inference/training or storage remediation is authorized by this decision.
- **Supersedes:** The previous status that Step 5B.1 was awaiting owner acceptance and the open R2/R3 status statements. It does not supersede the remaining R1 residual risk, dataset governance restrictions, COUNCIL-031 pause, or other project authorization boundaries.

