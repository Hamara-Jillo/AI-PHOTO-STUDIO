# COUNCIL-2026-005 — Dataset Rights and Permission Register

**Status:** Blank working template. No photographs have been inspected, processed or cleared by this document.  
**Purpose:** Record provenance, permission scope and review status for each candidate image before any Facial Intelligence POC use.  
**Owner statement:** The owner states that the professional photographs in `input` and `downloads` were provided by a friend and that the owner has full consent to use them. Record this as an owner-confirmed assertion unless supporting evidence is reviewed.

## Handling rules

- Do not copy photographs, thumbnails, face crops, embeddings or other image-derived data into this register.
- Use a stable image identifier and a relative path or controlled internal reference. Avoid publishing personal names or sensitive subject details in the shared repository.
- Keep permission documents and releases in an access-controlled location; record only a restricted evidence reference here.
- Distinguish **owner assertion**, **evidence reviewed**, **verified**, **unknown** and **not applicable**. Do not silently convert an assertion into verification.
- Do not infer that a friend who supplied a photograph is necessarily its photographer, copyright owner, authorized licensor or agent for every identifiable subject.
- Record the scope of permission, including commercial AI training, facial analysis, annotation, derived datasets and model-weight use. General permission to use or publish a photograph may not cover all these purposes.
- If a field is unknown, mark it `UNKNOWN`; do not assume permission is absent or present.
- A row is not cleared merely because every field has been filled. Clearance requires review of the applicable rights and restrictions and explicit owner approval for the intended POC use.

## Register fields

| Field | What to record |
|---|---|
| image_id | Stable non-identifying ID; do not use a subject's name. |
| relative_path_or_reference | Controlled path/reference; do not expose the image itself. |
| stated_source | For this collection, record the friend as the owner's stated source where applicable. |
| photographer_or_creator | Known creator; otherwise UNKNOWN. |
| rights_holder | Person/entity believed to hold relevant rights; distinguish assertion from evidence. |
| friend_authority_basis | What establishes the friend's authority to provide/license the image; include evidence reference or UNKNOWN. |
| source_licence_or_permission | Licence/permission name and applicable terms, if any. |
| permission_evidence_reference | Restricted document/reference and date reviewed; do not embed private documents. |
| commercial_ai_training | YES / NO / UNKNOWN, with scope and evidence basis. |
| facial_analysis | YES / NO / UNKNOWN, with scope and evidence basis. |
| annotation_and_derived_data | Permission for annotations, landmarks, masks, crops or derived datasets; YES / NO / UNKNOWN. |
| model_training_and_weights | Permission for training, retaining, using and potentially distributing resulting model weights; YES / NO / UNKNOWN. |
| identifiable_people | YES / NO / UNKNOWN; do not record unnecessary identity details. |
| subject_permission_or_release | Status and restricted evidence reference for each applicable subject; YES / NO / UNKNOWN / NOT APPLICABLE. |
| client_or_contract_restrictions | Any client, employer, agency, photographer or platform restrictions; otherwise UNKNOWN. |
| permitted_poc_scope | Exact use allowed by the evidence reviewed. |
| reviewer | Person who reviewed the rights/permission basis. |
| review_date | Date of review (YYYY-MM-DD). |
| clearance_status | NOT REVIEWED / OWNER-ASSERTED / EVIDENCE PENDING / CLEARED FOR SPECIFIC SCOPE / NOT CLEARED. |
| notes | Concise non-sensitive caveats and follow-up. |

## Blank row

Copy this row for each image. Keep the register in an access-controlled working location; do not commit personal data or private releases to the public repository.

| image_id | relative_path_or_reference | stated_source | photographer_or_creator | rights_holder | friend_authority_basis | source_licence_or_permission | permission_evidence_reference | commercial_ai_training | facial_analysis | annotation_and_derived_data | model_training_and_weights | identifiable_people | subject_permission_or_release | client_or_contract_restrictions | permitted_poc_scope | reviewer | review_date | clearance_status | notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|  |  |  |  |  |  |  |  | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN |  |  |  | NOT REVIEWED |  |

## Current collection-level note

The owner confirms OneDrive synchronization is active and that `input` and `downloads` contain professional photographs intended for AI training. The owner further states that the photographs were provided by a friend and that the owner has full consent to use them. These statements are the starting point for the register; the exact rights-holder authority, permission scope, contractual terms and subject permissions have not been independently reviewed.

**Current clearance:** No individual image is yet marked cleared by this Council record.

**Use restriction:** Until the register is reviewed and the owner authorizes a bounded test stage, do not transfer these photographs externally or use them for facial inference, annotation, benchmarking or training. Preserve the source folders unchanged.