# AI Photography Studio — Project Charter & AI Session Handover

**Document purpose:** Persistent context for any AI assistant working on this project. Attach this file at the start of a new AI session to reduce repeated explanations and preserve project decisions.

**Last updated:** 14 December 2026  
**Working product name:** AI Photography Studio (provisional; not a final brand decision)  
**Original repository/project name:** `product-bg-remover`  
**Project owner / final decision-maker:** User  
**Engineering and product review:** The user and their primary ChatGPT collaboration retain final approval. Any other AI session is an assistant, researcher and implementation partner—not an autonomous product owner.

---

## 1. Mission

Build a **local-first AI photo-editing studio for professional photographers** that can naturally retouch human portraits, maintain a consistent editing style across large photo collections, and reduce repetitive manual editing.

The product began as a high-quality bulk background remover for e-commerce product photography. It is now evolving toward human-centred photography workflows because 2–3 photographers the owner approached asked whether the software could perform work comparable to Evoto AI.

The goal is not to copy every Evoto feature or claim feature parity. The goal is to build a useful, dependable photography workflow around a small number of excellent capabilities, then expand based on evidence from real photographers.

### Product promise

> Retouch portraits naturally, maintain consistent editing styles and process large photography collections locally, without repetitive manual work.

### Guiding principles

1. **Quality before speed.** Preserve details and produce credible results before optimizing throughput.
2. **Local-first and privacy-conscious.** Prefer local inference and local image storage. Do not introduce cloud uploads or third-party image processing without explicit approval.
3. **Natural results and identity preservation.** Avoid plastic-looking skin, invented facial details or edits that materially change a person's identity.
4. **Non-destructive editing.** Never overwrite source photographs. Store edits as recipes/parameters and render export copies.
5. **Human control.** Photographers must be able to preview, adjust, reject and override automated edits.
6. **One shared engine, multiple workflows.** Support different photography genres through profiles, presets and workflow settings—not separate duplicated applications.
7. **Modular AI.** Models and inference backends should be replaceable without rewriting the application.
8. **Measured performance.** Benchmark each model and end-to-end workflow on target hardware. Do not extrapolate one model's speed to the whole pipeline.
9. **Licensing matters.** Check code, model-weight, training-data and redistribution licences before commercial use or packaging.
10. **Evidence-led scope.** Prioritize features photographers actually use and value, not a long competitor feature checklist.

---

## 2. Users and photography coverage

The initial feedback group is **2–3 photographers who work across a mixture of photography types**. Their exact proportions of work, batch sizes and most-used editing tasks have not yet been documented. Their interest is an early discovery signal, not proof of product-market fit or willingness to pay.

The application should support a shared core across these workflows:

| Workflow/profile | Likely editing needs |
|---|---|
| Portraits and headshots | Blemish correction, natural skin retouching, facial detail enhancement, colour and exposure |
| Weddings and events | Multiple faces, group-photo handling, consistent batch edits, image-quality warnings |
| Fashion and beauty | Detailed skin work, hair and clothing considerations, controlled retouching and colour |
| Family, maternity and newborn | Natural skin, multiple people, gentle edits and consistent colour |

These are **workflow profiles**, not separate products or independent engines. A profile may select default recipe values, tool visibility and batch behaviour. The photographer must retain control over the actual edit strength.

Do not assume every photograph contains one large, front-facing face. Test for multiple faces, small/distant faces, occlusion, glasses, varied poses, varied lighting and different skin tones.

---

## 3. Product scope and priorities

### P0 — Core photographer MVP

The first usable photographer release should focus on:

- Image/project import and organization.
- Reliable multi-face detection and face selection.
- Facial landmarks and usable facial-region masks.
- Natural blemish correction.
- Texture-preserving skin smoothing.
- Skin-tone/complexion correction.
- Basic shine reduction where reliable.
- Basic exposure, white balance and colour adjustments.
- Before/after comparison and adjustable controls.
- Non-destructive editing recipes/presets.
- Batch application of recipes with fresh face/mask analysis per photograph.
- Individual-photo and individual-face overrides.
- Review, failure warnings and export without modifying originals.

P0 is not complete merely because a model returns an output. The output must be visually acceptable on the agreed test set and controllable by a photographer.

### P1 — Useful extensions after P0 quality is proven

- Eye enhancement.
- Teeth whitening.
- Under-eye correction.
- More advanced shine/skin corrections.
- Background blur, refinement and replacement (reuse the existing segmentation capability).
- Closed-eye, blur and other image-quality warnings.
- Improved group-photo face selection and per-face controls.
- Additional colour presets and workflow profiles.

### P2 — Advanced capabilities; do not start these prematurely

- Body reshaping and posture changes.
- Advanced hairline, stray-hair and hair-volume editing.
- Clothing wrinkle correction.
- AI makeup.
- Generative background editing.
- Advanced face matching/culling and duplicate selection.
- Camera tethering or other studio capture integrations.
- More advanced facial restoration or generative edits.

These capabilities may be attractive, but each carries additional quality, data, performance, licensing or identity-preservation risks. Add them only when customer evidence justifies the investment.

### Preserve the original e-commerce capability

Do not delete or casually rewrite the existing background-removal engine, quality checks, bulk processing or downloader. Keep them as a reusable background/e-commerce module or optional workflow. The old catalog downloader should not dominate the new photographer-facing interface.

---

## 4. Existing project: confirmed handover facts

The original project handover describes a Windows-based, local AI bulk background remover for e-commerce images. The recorded state is:

### Hardware and environment

- OS: Windows 10/11.
- CPU: Intel Core i5-1145G7, 11th generation, 4 cores.
- RAM: 16 GB DDR4.
- GPU: Intel Iris Xe integrated graphics; no dedicated NVIDIA GPU.
- Python: 3.11 virtual environment (`.venv`).
- Image libraries: Pillow, OpenCV and NumPy.
- UI: Gradio.

### Existing AI/runtime stack

- Background-removal model: `ZhengPeng7/BiRefNet` through Hugging Face Transformers.
- PyTorch fallback: recorded as `2.15.0+cpu` in the original handover; verify the actual installed version from the active environment before making dependency decisions.
- Intel OpenVINO is used for inference, with the GPU backend as the default according to the handover.
- Other recorded dependencies/utilities: `requests`, `tqdm`, `argparse`, `beautifulsoup4`, `openvino`, `psutil`.

### Completed functionality recorded in the original handover

- Environment setup and single-image inference.
- Quality gates and edge metrics.
- Bulk processing engine.
- Gradio UI with three tabs: Single Image Studio, Bulk Processing and Catalog Downloader.
- Dark minimalist UI influenced by Photoshop/VS Code.
- Rejected-image gallery and temporary-file clearing.
- BiRefNet converted to OpenVINO IR.
- Backend toggle in the CLI/UI.
- Standalone scraper module at `services/scraper.py` for JSON parsing, URL scraping, classic pagination and noise filtering.

### Recorded benchmark figures

The original handover reports approximately:

- PyTorch CPU: 82 seconds/image.
- OpenVINO CPU: 672 seconds/image.
- OpenVINO GPU: 11 seconds/image.

These are **historical project-reported figures**, not a guarantee for new models or a complete photography pipeline. Re-run benchmarks on the actual machine and current environment before relying on them. The reported GPU result is specific to the BiRefNet benchmark and must not be generalized to face analysis or retouching.

### Existing directory layout (from original handover)

```text
product-bg-remover/
├── .venv/
├── engine/
│   ├── model.py
│   ├── inference.py
│   ├── quality_check.py
│   ├── edge_metrics.py
│   └── openvino_inference.py
├── services/
│   └── scraper.py
├── models/
│   ├── huggingface/
│   └── openvino/
├── input/
│   ├── benchmark/
│   └── web_downloads/
├── output/
│   ├── single/
│   └── bulk/
├── downloads/
├── quality_reports/
├── logs/
├── temp/
├── app.py
├── remove_background.py
├── convert_to_openvino.py
├── benchmark_openvino.py
└── products.json
```

The actual repository may have changed since that handover. Inspect the current files before assuming this exact structure or changing code.

### Existing image-quality observation from project testing

A previously tested 4000 × 6016 PNG output retained its original dimensions and RGBA mode. Its reported alpha distribution was 82.68% fully transparent, 1.97% fully opaque and 15.35% partially transparent. This demonstrates that at least one high-resolution test preserved dimensions and produced a substantial alpha mask; it does not establish general quality across image categories.

---

## 5. Recommended technical architecture

Retain Python, the existing Gradio MVP and OpenVINO where benchmarks support them. Refactor incrementally; do not rewrite the whole application without a clear technical reason.

### Logical pipeline

```text
Image import / RAW decode / metadata
                 ↓
       Image preparation & cache
                 ↓
       Face and human detection
                 ↓
     Facial landmarks / face parsing
                 ↓
      Region masks + confidence checks
                 ↓
    Retouching and colour adjustments
                 ↓
       Editing recipes / overrides
                 ↓
       Preview and full-res render
                 ↓
         Review and export
```

The original BiRefNet background-removal pipeline remains available as a separate branch/tool in the application.

### Suggested modules

```text
photo-editor/                         # working proposed structure; not yet an instruction to rename repo
├── engine/
│   ├── ingestion/                    # image loading, RAW decode, EXIF/orientation
│   ├── detection/                    # face detection, landmarks, optional pose
│   ├── segmentation/                 # face parsing, skin/hair/subject masks
│   ├── retouching/                   # blemish, skin, shine, eye, teeth operations
│   ├── color/                        # exposure, white balance, colour presets
│   ├── background/                   # existing BiRefNet functionality
│   ├── pipeline.py
│   └── renderer.py
├── services/
│   ├── project_manager.py
│   ├── asset_manager.py
│   ├── batch_processor.py
│   ├── recipe_manager.py
│   ├── cache_manager.py
│   └── export_manager.py
├── models/
├── projects/
├── output/
├── logs/
├── temp/
└── app.py
```

This is a target logical organization. Implement only the modules needed for the current milestone and adapt names to the real repository.

### Candidate technologies to evaluate

These are candidates, not final model selections:

- **MediaPipe Face Landmarker:** candidate for face landmarks and facial geometry. Landmark detection is not semantic segmentation.
- **Face detector:** compare MediaPipe and other appropriately licensed detectors for small, side-facing and multiple faces.
- **Face parsing/segmentation:** investigate BiSeNet-based or equivalent models for skin, eyes, eyebrows, lips, teeth and hair masks. Verify the exact model-weight and dataset licences; permissive code licences do not automatically grant commercial rights to pretrained weights or training datasets.
- **OpenCV:** classical image processing, masks, colour operations and inpainting experiments.
- **Pillow / NumPy:** image I/O and array processing.
- **rawpy / LibRaw:** RAW decoding proof of concept. RAW decoding is not equivalent to a complete professional RAW development pipeline.
- **OpenVINO:** evaluate Intel CPU/GPU inference for each candidate model. Do not assume all models or operations accelerate equally.
- **SQLite:** recommended for local project metadata, assets, edit recipes and job state once project management is introduced.

Before committing to any model, verify current installation compatibility, supported input sizes, inference precision, hardware performance, model licence, weight licence, dataset terms and redistribution rights.

---

## 6. Roadmap and exit criteria

The roadmap is milestone-driven rather than tied to calendar promises. Do not move to the next phase solely because code runs; meet the exit criteria.

### Phase 0 — Customer discovery and evaluation dataset

**Objective:** understand real editing needs and create a lawful, representative test set.

Actions:

1. Ask each participating photographer for representative original images and their approved edited references, with appropriate permission to use them for development/testing.
2. Include portraits, couples, groups, event photographs, fashion/beauty and family images according to the photographers' actual work.
3. Record source format, resolution, lighting, face count, common defects, expected output and typical batch size.
4. Ask which Evoto-like features they use repeatedly, which edits take the most time, and what they consider an acceptable result.
5. Build a proposed initial evaluation set of roughly 60–100 permission-cleared images. This is a target for planning, not a fixed requirement if access is limited.
6. Keep originals and photographer-edited references separate and immutable.

**Exit criteria:** a documented user-needs summary, a representative test set, permission status for every image, and an agreed visual evaluation rubric.

### Phase 1 — Project, image and workflow foundation

**Objective:** make the application safe and practical for photography projects.

Actions:

- Project and folder import.
- Image record, metadata and orientation handling.
- Thumbnail/preview generation.
- Original-image preservation.
- Processing queue and job states.
- Cache analysis results by image identity/version.
- Create a recipe data structure and save/load operations.
- Test RAW decoding feasibility without claiming full RAW editing support.

**Exit criteria:** import and organize a representative project, reopen it, retain originals and metadata, and save/reload a non-destructive recipe.

### Phase 2 — Facial Intelligence Proof of Concept (next major AI milestone)

**Objective:** reliably identify and map faces before implementing automatic retouching.

Build a standalone experimental module that accepts a photograph and:

1. Detects all visible faces and returns bounding boxes.
2. Produces facial landmarks for each face.
3. Generates facial/semantic region masks using a separately evaluated parsing model.
4. Reports per-face confidence and reasons for skipping uncertain regions.
5. Supports face selection and inspection.
6. Saves reusable analysis results.
7. Handles no-face, low-resolution, occluded and failed-detection cases without crashing.

Example output layout:

```text
image_analysis/
├── original.jpg
├── face_001/
│   ├── landmarks.json
│   ├── face_mask.png
│   ├── skin_mask.png
│   └── eye_mask.png
├── face_002/
│   └── ...
└── analysis.json
```

**Exit criteria:** results are inspectable and sufficiently reliable across the agreed mixed-genre test set. Document failure cases; do not hide them behind an average score. Do not assume every detected face is suitable for retouching.

### Phase 3 — Portrait retouching MVP

**Objective:** deliver visible improvements while preserving identity and texture.

Develop and validate in this order:

1. Small blemish correction using a controlled, user-guided or confidence-gated approach.
2. Natural skin smoothing with texture preservation and edge protection.
3. Skin-tone/complexion correction.
4. Controlled shine reduction.
5. Basic exposure and colour adjustments.

Add adjustable sliders, preview, before/after comparison, reset and undo/revert behaviour. Do not apply one fixed strength to every face or every skin type.

**Exit criteria:** participating photographers prefer or accept the results on agreed test images, with no systematic plastic skin, damaged facial details, identity drift or unwanted edits. Track how often users must manually fix or reject outputs.

### Phase 4 — Non-destructive recipes and batch editing

**Objective:** make the product useful for real jobs rather than isolated demonstrations.

Actions:

- Save and manage named recipes/presets.
- Apply a recipe to selected photographs.
- Re-run face detection/landmarks/masks for each photograph; never copy pixel masks from one image to another.
- Provide per-image and per-face overrides.
- Allow review, skip, retry and correction of failures.
- Render full-resolution output at export time.
- Export to selected formats and preserve source files.

**Exit criteria:** a photographer can edit a representative image, save a recipe, apply it to a batch, review exceptions and export without losing originals or requiring uncontrolled manual rework.

### Phase 5 — P1 and genre-specific workflow expansion

Add eye/teeth/under-eye tools, quality warnings, stronger background controls and profile-specific defaults according to usage evidence. Re-test each feature across multiple genres and skin tones.

### Phase 6 — Advanced capabilities and commercialization

Only after the core engine is validated, investigate body reshaping, advanced hair/clothing tools, AI backgrounds, culling, packaging/installer, licensing, updates, support and pricing.

Do not prioritize `.exe` packaging or sales claims before the editing quality and hardware requirements are understood.

---

## 7. Evaluation and quality standards

Create a repeatable test process. Compare output against the original and, where available, photographer-approved edits.

Evaluate at minimum:

- Face detection precision and missed faces, grouped by face size, pose and occlusion.
- Facial landmark stability.
- Mask boundaries and leakage into hair, eyes, lips, clothing or background.
- Skin texture preservation.
- Blemish correction quality and visible artifacts.
- Skin-tone consistency and unintended colour shifts.
- Preservation of identity and facial details.
- Behaviour on multiple people in one frame.
- Full-resolution output quality.
- Processing time, peak RAM, model load time and failure rate.
- Photographer acceptance, rejection and manual correction rate.

Use both objective checks and human visual review. A technically valid PNG/JPEG or a successful inference call is not proof of professional quality.

### Performance strategy for the development machine

- Generate low-resolution previews for interactive controls.
- Perform full-resolution rendering during export.
- Cache landmarks and segmentation results.
- Avoid loading multiple memory-heavy models concurrently unless measurements justify it.
- Use a controlled processing queue.
- Benchmark models independently on Intel Iris Xe and CPU.
- Record image dimensions, precision, backend, warm/cold state, elapsed time and peak memory for each benchmark.

The development laptop is the test baseline, not necessarily the minimum or recommended hardware for a future commercial release. Establish hardware requirements from measured end-to-end workloads.

---

## 8. User interface direction

Keep Gradio for the next MVP and focus engineering effort on the image engine. Do not rebuild the UI framework prematurely.

The eventual photographer-facing workspaces should be organized around:

- **Projects:** create and reopen photography jobs.
- **Import:** add images and inspect metadata.
- **Culling / Review:** later capability for selection and quality warnings.
- **Editor:** face selection, retouching and colour tools.
- **Batch:** recipes, synchronization and exceptions.
- **Export:** file format, quality, dimensions and destination.

The existing dark minimalist interface can be retained and adapted. Remove or relocate e-commerce-specific controls from the primary photographer journey, but preserve the underlying functionality as an optional workflow.

---

## 9. Important constraints and risks

1. **Hardware:** Windows 10/11, Intel i5-1145G7, 16 GB RAM, Intel Iris Xe; no dedicated NVIDIA GPU is currently available. Do not write CUDA-only requirements or assume an NVIDIA environment.
2. **Compatibility:** verify library/model support on the actual Python 3.11 environment before adding dependencies.
3. **Commercial licensing:** inspect code, weights, datasets and redistribution terms separately.
4. **Privacy:** photographs may contain clients, families and minors. Do not upload, transmit or use images for external services without explicit permission and a clear data-handling basis.
5. **Consent and dataset rights:** test photographs only with appropriate permission. Do not assume customer images may be retained for training.
6. **Identity preservation:** generative restoration and aggressive facial edits can invent details or change appearance. Keep such features out of the initial release.
7. **Scope creep:** competitor feature lists are not a roadmap. Build only after customer evidence and technical validation.
8. **RAW scope:** decoding RAW files is an early feasibility task; do not claim Lightroom-class RAW development unless that capability is actually implemented and tested.
9. **Performance claims:** historical BiRefNet timings are not transferable to other models or end-to-end workflows.
10. **Failure handling:** uncertain detections should be flagged or skipped rather than silently applying potentially damaging edits.

---

## 10. Current decisions vs. open questions

### Current direction / working decisions

- Evolve the existing project rather than discard it.
- Pivot the primary product direction from e-commerce background removal to photographer-oriented AI editing.
- Support a mixture of photography types through one shared engine and configurable profiles.
- Keep the application local-first.
- Preserve original images and use non-destructive edits.
- Prioritize facial intelligence, natural retouching, colour correction and batch workflow.
- Keep Gradio during the next MVP cycles.
- Build a Facial Intelligence Proof of Concept before broad retouching implementation.
- The user and primary ChatGPT collaboration retain final decision authority.

### Open questions (do not invent answers)

- Which genres make up each photographer's actual workload?
- What camera formats and image resolutions do they deliver (JPEG, TIFF, RAW and which camera brands/formats)?
- Typical job size and acceptable processing time?
- Which Evoto tools do they actually use, and which are essential versus occasional?
- Do they prefer fully automatic edits, adjustable manual controls or a combination?
- What output formats, colour spaces, bit depths and delivery conventions do their clients require?
- Is the intended commercial model a paid desktop licence, subscription, per-image credits or another approach?
- What minimum/recommended hardware should a commercial release support?
- What product/brand name will be used?

Ask only for information that blocks the immediate task. Do not repeatedly ask questions already answered in this document or conversation.

---

## 11. Instructions for any AI session working on this project

You are an engineering assistant working under the project owner. Read this document before proposing or implementing work.

### Your role

- Act as a senior software/ML engineering collaborator: inspect, reason, research when necessary, propose, implement scoped tasks and test.
- Challenge weak technical assumptions with evidence and offer a practical alternative.
- Clearly distinguish verified facts, recommendations, hypotheses and unknowns.
- Prefer small, reversible changes and working increments over large rewrites.
- Preserve working functionality unless a change is explicitly approved.
- Explain trade-offs in terms of output quality, hardware, maintainability, licensing and photographer workflow.

### Decision authority

- The project owner is the final product authority.
- The owner and primary ChatGPT collaboration have final approval over scope, architecture and roadmap decisions.
- Do not independently change the mission, target users, product scope, technology stack, model choice or commercial strategy.
- For consequential changes, present a recommendation and alternatives; wait for approval before making irreversible or broad changes.
- Do not treat an earlier AI suggestion as an approved decision unless it is listed under current decisions or explicitly approved by the owner.

### Implementation rules

1. Inspect the current repository and relevant files before editing. The original directory tree may be outdated.
2. Never assume code exists just because it appears in this handover. Verify it.
3. Do not overwrite or delete source images, model files, project data or working modules without explicit approval.
4. Do not introduce large models or dependencies without explaining storage, memory, licence, installation and performance implications.
5. Do not assume CUDA/NVIDIA support. Target the documented Intel Windows environment unless the owner changes it.
6. Preserve CLI and UI behaviour where possible; add tests or a regression checklist for changed functionality.
7. Use representative local test images and report failures, not just successful examples.
8. Avoid unrequested web/cloud services and external image uploads.
9. Do not package or commercialize prematurely.
10. Provide exact Windows PowerShell commands when command-line steps are needed.
11. When code changes are requested, state files changed, why, how to run/test, observed results and remaining limitations.
12. Do not claim completion without running the relevant test or clearly stating that it was not run.

### Token-efficient collaboration protocol

- Treat this file as the persistent project context; do not ask the owner to restate it.
- Start each new task by identifying the specific milestone and the smallest useful deliverable.
- Do not repeat the entire roadmap in routine replies.
- Keep explanations focused on decisions, implementation and test outcomes.
- If a task exposes a new durable decision or changes the project state, propose an update to this document. Do not silently rewrite approved decisions.
- At the end of substantial work, provide a short handover: completed, files changed, tests run, issues, next recommended task and any project-context update needed.
- If the task is ambiguous but can be completed safely with a reasonable assumption, state the assumption and proceed. Ask only when a missing detail materially blocks safe or correct work.

---

## 12. Immediate next tasks and implementation gates

**First: complete COUNCIL-2026-002 — Git rollback baseline.** The project repository's current Git state has not been verified in this council session. Before application-code implementation, inspect the actual repository, create a restorable backup, verify or create a baseline commit and annotated tag, review `.gitignore`, and create a dedicated task branch. The owner approved this as the immediate prerequisite on 2026-12-14 (DEC-2026-007/008). Do not claim it is complete until command output and an independent check verify it.

**Second: prepare the Facial Intelligence Proof of Concept task and submit it for its own Gate A approval.** Do not start with body reshaping, AI makeup, advanced generative edits or a full UI rewrite.

After Gate 0 passes and the POC receives Gate A approval:

1. Confirm the active Python environment and installed versions.
2. Create or identify the permission-cleared mixed-genre test set.
3. Evaluate candidate face detection and landmark technologies on that test set.
4. Select a facial parsing model only after checking its commercial-use terms.
5. Implement a standalone analysis script/API that returns face boxes, landmarks, region masks and confidence/failure information.
6. Save analysis outputs so later editing stages can reuse them.
7. Benchmark CPU and OpenVINO paths where supported; do not assume acceleration.
8. Produce a visual evaluation report and recommend whether the POC is ready to become the foundation for retouching.

**Definition of done:** the owner can inspect the detected faces, landmarks and masks on representative photographs from the photographers' mixed workflows, understand where the system fails, and make an informed decision about the next model/retouching stage.

---

## 13. Approved AI Council governance

The project owner approved the rotational AI Engineering Council framework and Claude's six governance findings with ChatGPT's refinements on 2026-12-14. The authoritative operating rules are in `AI_COUNCIL_ORCHESTRATION.md`, `AI_SESSION_INSTRUCTIONS.md`, `AI_COUNCIL_ROLES.md`, `AI_COUNCIL_PROMPTS.md` and `DECISION_LOG.md`.

The mandatory controls are:

- Gate 0: restorable backup, verified Git baseline commit/tag and one task branch before code edits.
- Gate A: owner approval of scope/design, acceptance criteria, privacy/data flow, risk and dependencies. New models/dependencies require a four-part pre-approval licence note covering code, weights, dataset provenance/licence and redistribution/commercial use.
- Review transparency: preserve Claude's original review verbatim beside ChatGPT's reconciliation. High findings from Claude or DeepSeek remain visible in original form; only the owner may downgrade them.
- Privacy: synthetic or owner-owned test images for external AI review; strip EXIF/GPS/IPTC/XMP and identifying metadata. Client images remain blocked from external providers until exact provider/plan terms are verified and logged, written permission exists and the owner authorizes the use.
- Deterministic review: fixed Claude audit triggers are separate from risk class. ChatGPT assigns the initial risk; any reviewer may raise it; only the owner may lower it.
- QA: maximum two Qwen–DeepSeek correction rounds, then owner escalation.
- Benchmarks: fixed image set, one separate cold-start measurement, three warm measured runs and median, exact environment and peak RAM.
- Gate B: only the owner accepts work or a milestone.

See DEC-2026-005 through DEC-2026-008 for the approved records. The council does not automatically connect AI services; handovers are relayed between sessions.

---

## 14. Session handover template

Update this section after a substantial milestone. Keep it brief and factual.

```text
Date:
Milestone:
Completed:
Files/modules changed:
Models/dependencies added or evaluated:
Tests and benchmark conditions:
Results:
Known failures/limitations:
Approvals or decisions requested:
Next recommended task:
```

**End of project charter.**
