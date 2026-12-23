# COUNCIL-2026-032D — Dataset Governance and Use Policy

**Status:** OWNER-APPROVED POLICY — DOCUMENTATION SYNCHRONIZATION IN REVIEW  
**Decision date:** 2026-12-24  
**Owner:** Project owner  
**Coordinator:** ChatGPT — AI Council Coordinator and Technical Synthesizer  
**Scope:** Dataset classification, permitted purposes, privacy safeguards, provenance and handling rules for the AI Photography Studio.

## 1. Purpose

This policy defines which datasets may be used for the project's photographic editing research, facial-analysis evaluation and model development, and under what boundaries. It separates copyright/source provenance from the privacy rights of people appearing in photographs and from model-training or downstream-use permissions.

The policy does not establish that every individual photograph is automatically eligible for every purpose. Dataset-level authorization is the default record; image-level exceptions and subject/privacy restrictions take precedence.

## 2. Owner-approved dataset roles

| Dataset | Role | Approved scope and restrictions |
|---|---|---|
| `input/benchmark 3/` | Primary owner-supplied photographs | Owner-authorized local project processing, annotation, evaluation and model training, subject to the safeguards and exceptions in Sections 3–5. |
| Unsplash Lite | Secondary licensed dataset | Internal business ML research/training only, within the supplied Lite licence. Commercial deployment of resulting model weights remains unresolved. No dataset/image redistribution or public dataset-comparison results. |
| Synthetic fixtures | Controlled test dataset | Synthetic known-answer testing, schema validation, scoring tests and controlled robustness cases. No real-person data should be introduced into fixtures. |
| Unsplash Full | Excluded | No project use. |
| MIT–Adobe FiveK | Separate research-only track | Keep separate from the product-development datasets. Preserve the research-only track while investigating written permission for commercial product development. No commercial product use or cross-track mixing is cleared. |
| Existing COUNCIL-005 POC dataset | Existing bounded POC scope | Preserve the earlier specific scope: 83 owner-approved records for local facial analysis and non-publishing annotations; six unresolved records remain excluded. This policy does not expand that approval to model training or other purposes. |

## 3. Primary owner-supplied photographs

The owner states that the photographs in `input/benchmark 3/` were personally taken and are owned by the project owner.

The owner has approved:
- local processing for the AI Photography Studio;
- project annotations and evaluation;
- internal model training using this primary dataset;
- code changes needed for the approved project work; and
- publication of non-private project documentation to the GitHub repository.

Where the owner is the photographer and rights holder, no separate per-image third-party photographer copyright-licence check is required by default. A dataset-level provenance record is sufficient for that photographer-rights basis, unless a specific image has an exception.

This is not a blanket clearance of all rights relating to every depicted person or every object/content within a photograph. Flag and review, as applicable:
- identifiable people, including children;
- client, commissioned-work, event or other contractual restrictions;
- third-party copyrighted works prominently captured in the image;
- images supplied by another person or for which the owner is not the photographer/rightsholder;
- uncertain acquisition history or disputed ownership; and
- any processing that changes from photographic editing into identity recognition, verification, cross-image identity matching, surveillance or profiling.

For this project, facial detection, landmarks and region segmentation are intended to support editing and retouching, not to identify or verify a person's identity. Do not add identity recognition, cross-image face matching, demographic inference, surveillance or profiling under this policy. A change to those purposes requires a separate owner decision and privacy/legal review.

An image with an unresolved subject, client or third-party-rights issue must be marked `REVIEW_REQUIRED` and excluded from that affected processing purpose until resolved. Do not infer consent from the photographer's ownership of the image.

## 4. Unsplash Lite

The owner confirms access to Unsplash Lite and supplied licence wording permitting internal use of Commercial Licensed Data to train ML models/algorithms for internal business purposes, subject to its restrictions.

Permitted project use is limited to internal ML research/training within those terms. The following remain prohibited or unresolved:
- publishing or disclosing dataset contents;
- sublicensing, reselling, relicensing or redistributing the dataset;
- publishing public dataset-comparison results;
- external disclosure beyond the licence; and
- commercial deployment of model weights trained or processed using Lite data, unless clarified in writing by the relevant rights holder.

Treat Lite-trained weights as internal-only until commercial deployment rights are explicitly established. Do not infer downstream commercial rights from permission to conduct internal business training.

## 5. FiveK, Unsplash Full and existing POC data

### MIT–Adobe FiveK
FiveK remains a separate research-only track. Its custom research licences are not OSI MIT software licences. The scope of permitted internal product-oriented research, included renditions/metadata, training, derived weights and commercial use remains unresolved. Do not mix FiveK images, annotations or model artifacts into product-development datasets until the relevant rights are clarified in writing.

### Unsplash Full
Excluded from this project. Do not process, annotate, train on, or include its contents in derived project datasets.

### Existing COUNCIL-005 POC records
The existing 83-record approval is limited to local facial analysis and non-publishing annotations within the previously defined POC. Six unresolved records remain excluded. The 83-record approval does not grant model-training, public deployment, resale, redistribution or commercial model-weight rights.

## 6. Permission and eligibility states

Use explicit states rather than a single ambiguous “approved” flag:

- `APPROVED_FOR_SCOPED_LOCAL_USE`: source/owner basis and purpose-specific authorization are established, and no unresolved subject, contractual or third-party restriction applies to that purpose.
- `REVIEW_REQUIRED`: a material fact or permission is unknown, disputed or awaiting review. Do not process for the affected purpose.
- `RESTRICTED`: processing is allowed only for explicitly recorded purposes or conditions.
- `EXCLUDED`: the dataset or image is outside the approved project scope or expressly excluded.

A dataset-level default may be overridden by a stricter image-level record. Unknown permission is never silently converted to approval. Separate eligibility by purpose where needed (e.g. editing, facial analysis, annotation, evaluation, training, derived weights, external transfer and distribution).

## 7. Provenance and manifest requirements

Maintain a private, local manifest with at least:
- dataset ID and dataset role;
- stable image ID;
- source/acquisition basis;
- photographer/rights-holder basis (where known);
- applicable permission scope by purpose;
- processing eligibility state;
- subject/privacy review state;
- client/contractual and third-party-content flags;
- image format and dimensions, where needed;
- optional SHA-256 content fingerprint for local integrity/deduplication;
- annotation and model provenance references;
- restrictions, exceptions and review notes; and
- record/schema version.

Do not store unnecessary personal metadata. Avoid retaining GPS coordinates, camera serial numbers, names or other identifying metadata unless a documented project need requires it. Prefer stable opaque IDs in annotation records.

## 8. Privacy, security and storage

- Preserve originals; processing and edits must be non-destructive.
- Keep photographs, private manifests, image hashes, annotations, consent/permission evidence and subject-identifying metadata in restricted local storage.
- Do not upload private images, image-level manifests, hashes, annotations or rights evidence to GitHub, public issue trackers, external AI services or Council agents.
- Public GitHub documentation may contain policy, schema definitions and aggregate non-identifying status only. It must not contain image filenames, image paths beyond generic dataset folder references, hashes, thumbnails, metadata exports or private rights-register rows.
- Apply least-privilege access, appropriate local storage protection, purpose limitation and retention/deletion rules.
- No external transfer, cloud inference or third-party processing is authorized by this document.
- The project directory was previously reported as OneDrive-synced. Therefore, do not describe the current source folder as fully local-only until its sync state and scope are checked. This documentation does not change sync settings. Keep new private manifests, annotations and generated outputs outside synced project folders unless a separate storage decision is made.

## 9. Kenya privacy compliance note

Photographs of identifiable people are personal data. The Office of the Data Protection Commissioner (ODPC) FAQ also identifies photographs/audio/video and biometrics as personal data, and classifies biometric data as sensitive personal data. The ODPC's 2025 Guidance Note on Biometric Data discusses additional safeguards, lawful basis, transparency, data-subject control and privacy by design.

This project policy is not a legal opinion or a finding that a particular image-processing operation legally constitutes biometric processing. Before any deployment involving identification/verification, biometric recognition, or processing of sensitive personal data beyond the editing purpose described here, obtain a purpose-specific privacy/legal assessment. Do not assume photographer copyright ownership substitutes for the depicted person's privacy rights or other applicable permissions.

Primary references:
- ODPC FAQ: https://www.odpc.go.ke/faqs/
- ODPC Guidance Note on Biometric Data (2025): https://www.odpc.go.ke/wp-content/uploads/2025/11/ODPC-%E2%80%93-Guidance-Note-on-Biometric-Data.pdf
- ODPC data-subject rights: https://odpc.go.ke/rights-of-a-data-subject/

## 10. Owner authorization and remaining boundaries

On 2026-12-24, the owner explicitly authorized the broad activity categories of photograph processing, model training, code changes and publication of project documentation to GitHub. This authorization supersedes older blanket statements that those activity categories were not authorized.

It does not erase dataset-specific restrictions in this policy. In particular:
- Unsplash Full remains excluded.
- Unsplash Lite-trained weights remain internal-only pending commercial-use clarification.
- FiveK remains a separate research-only track pending written permission.
- the existing 83/6 POC boundary remains unchanged;
- external transfer, public release or redistribution of private photographs/datasets/annotations is not authorized; and
- commercial deployment of any model remains subject to the exact code, weight, training-data and downstream-use rights applicable to that model.

The owner retains final authority over scope changes and acceptance. Technical implementation tasks must still be bounded, documented and tested.

## 11. Implementation status

This is an owner-approved governance policy. Publishing this document does not mean the private manifest has been created, the primary photographs have been inventoried, any image has been processed, or a model has been trained. Those are separate technical actions with their own evidence and execution reports.
