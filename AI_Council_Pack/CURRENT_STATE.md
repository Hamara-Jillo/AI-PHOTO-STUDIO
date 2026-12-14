# Current Project State

Last updated: 2026-12-13  
Updated by: Initial AI Council pack preparation  
Current milestone: Photographer-focused pivot — Facial Intelligence Proof of Concept is the proposed next technical milestone.  
Overall status: Awaiting owner review of the AI Council operating pack; repository state has not been re-inspected as part of this document preparation.

## Verified repository state

- Repository path/branch/commit: Not inspected in this task.
- Current source tree: Not re-verified. Use the original project handover/charter as historical context only.
- Python/environment version: Python 3.11 was recorded in the original handover; active environment not re-verified.
- Relevant installed dependency versions: Not re-verified.
- Active inference backend: Original handover reports OpenVINO GPU as the default for BiRefNet; current backend not re-verified.
- UI entry point: Original handover reports `app.py` using Gradio; current entry point not re-verified.

## Completed and verified

- Original e-commerce background-removal MVP was reported complete in the project handover.
- BiRefNet-to-OpenVINO conversion and a reported Intel Iris Xe benchmark were recorded in the original handover.
- Photographer-focused product direction and mixed-photography target were discussed and selected as the current direction.
- Owner selected a rotational AI collaboration model, Qwen as primary implementer, joint ChatGPT–Claude technical recommendations, and shared handover/decision-log documentation.
- AI council role, orchestration, prompt and log documents have been prepared for owner approval.

## Implemented but not fully verified

- The AI Council pack is drafted; its detailed role definitions, gate mechanics and templates remain subject to owner approval.
- The existing application and its current functionality have not been re-inspected in this council-setup task.

## Current work

- Task ID: COUNCIL-2026-001
- Task title: Review and approve the AI Engineering Council operating pack
- Assigned AI: ChatGPT — Council Coordinator
- Status: Awaiting owner review

## Known issues / technical debt

- Actual repository state must be inspected before assigning the first implementation task.
- Photographer sample images, batch sizes, RAW formats and highest-value editing tasks still need to be gathered and documented.
- New face detection, landmarking, face parsing and retouching models have not been selected or benchmarked in the project repository.

## Hardware / performance observations

- Recorded development target: Windows 10/11, Intel Core i5-1145G7, 16 GB RAM, Intel Iris Xe integrated graphics, no dedicated NVIDIA GPU.
- Historical BiRefNet benchmark reported in original handover: approximately 11 seconds/image using OpenVINO GPU. This is not a benchmark for new facial models or the end-to-end photographer workflow.
- No new performance tests were run during council document preparation.

## Approved decisions that affect current work

- Owner-selected collaboration mode: rotational.
- Owner-selected primary implementer: Qwen.
- Owner-selected technical coordination: joint ChatGPT–Claude recommendations, relayed sequentially.
- Owner-selected shared documentation: current-state handover and decision log.
- The owner and primary ChatGPT collaboration form the final review partnership; the owner retains ultimate approval. Claude contributes technical review, not approval.

See `DECISION_LOG.md` for the initial decision records.

## Next proposed step

After the owner approves or amends the AI Council pack, assign the first task: inspect the actual repository and reconcile its state with the charter before beginning the Facial Intelligence Proof of Concept.

## Not yet verified

- Current repository structure and Git state.
- Installed package/model versions and OpenVINO device availability.
- Current Gradio UI and bulk pipeline behaviour.
- Whether the historical benchmark remains reproducible.
- Which photography genres and editing tasks dominate the photographers' real workloads.
