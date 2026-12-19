**# COUNCIL-2026-005 — Local Read-Only Assessment**



**\*\*Assessment date:\*\*** 2026-12-19  

**\*\*Status:\*\*** Assessment completed; no model inference or benchmark run. No technology selected.



**\*\*Execution operator:\*\*** VS Code Copilot.  

**\*\*Reason for substitution:\*\*** Copilot had access to the actual Windows checkout and local environment.  

**\*\*Qwen status:\*\*** Qwen did not execute this assessment.  

**\*\*Assessment attribution:\*\*** This report is the result of Copilot’s local inspection, not Qwen’s execution.  

**\*\*Independent reviews:\*\*** Claude and DeepSeek reviews are still pending.



**## 1. Executive findings**



\- **\*\*VERIFIED:\*\*** The actual Windows checkout was accessed at \`C:\Users\Administrator\OneDrive\Documents\Hubby's Stuff\Projects\product-bg-remover\`. The checked-out branch is \`council/2026-002-git-baseline\`, at \`7dc9edcaf4ca584c2b76fca73fb681de74582ad3\`; its working tree is clean.

\- **\*\*VERIFIED:\*\*** The project \`.venv\` is Python 3.14.7 64-bit. MediaPipe 1.4.0 and its Tasks vision APIs import in that venv. OpenVINO reports CPU and Intel Iris Xe GPU devices. No model inference was performed.

\- **\*\*VERIFIED:\*\*** The known test folders contain 28 images under \`input\` and 1,305 image paths under \`downloads\`. Permission and facial-content status are **\*\*UNKNOWN\*\***; no permission-cleared facial-analysis dataset was established.

\- **\*\*SOURCE-DOCUMENTED:\*\*** MediaPipe provides distinct face detection and dense landmark tasks, but not semantic facial-part parsing. A separate parsing candidate has an important dataset-use restriction: CelebAMask-HQ is limited to non-commercial research/education.

\- **\*\*BLOCKERS:\*\*** Dataset permission/coverage, model-specific weight and training-data rights, and measured task quality/performance remain unresolved. Numeric model acceptance thresholds should wait for a permission-cleared annotated set and baseline results.

\- **\*\*Gate A:\*\*** Nothing in this assessment authorizes implementation, dependency changes, or model acquisition. Gate A remains a separate owner decision.



**## 2. Scope and sources inspected**



**\*\*VERIFIED:\*\*** The checked-out versions of the following files were read:



\- [CURRENT_STATE.md]\(CURRENT_STATE.md)

\- [ACTIVE_TASK.md]\(ACTIVE_TASK.md)

\- [COUNCIL-2026-005_FACIAL_INTELLIGENCE_POC_BASELINE_ASSESSMENT.md]\(COUNCIL-2026-005_FACIAL_INTELLIGENCE_POC_BASELINE_ASSESSMENT.md)

\- [AI_CONTEXT_QWEN.md]\(AI_CONTEXT_QWEN.md)

\- [requirements.txt]\(../requirements.txt)



Relevant Git refs and the corresponding \`main\` branch council-document status were also inspected without switching branches.



**\*\*VERIFIED:\*\*** Python executables and package imports, hardware and memory, OpenVINO/OpenCV device availability, model-file names, and image headers/EXIF metadata under \`input\` and \`downloads\` were inspected. Photographs were not inspected visually; project processing scripts and face inference were not run.



**## 3. Repository and live environment**



**### Repository/Git**



**\*\*VERIFIED — commands and outputs:\*\***



\`\`\`text

Get-Location

C:\Users\Administrator\OneDrive\Documents\Hubby's Stuff\Projects\product-bg-remover



git status --short --branch

\## council/2026-002-git-baseline



git branch --show-current

council/2026-002-git-baseline



git rev-parse HEAD

7dc9edcaf4ca584c2b76fca73fb681de74582ad3



git rev-parse main origin/main

7fcdda14d5bb56fb14067935fa63c3465ff18eb1

7fcdda14d5bb56fb14067935fa63c3465ff18eb1



git cat-file -p refs/tags/baseline-20261219

object 7dc9edcaf4ca584c2b76fca73fb681de74582ad3

type commit

tag baseline-20261219

\`\`\`



The annotated \`baseline-20261219\` tag points to \`7dc9edcaf4ca584c2b76fca73fb681de74582ad3\`. The task branch and \`main\` are at different commits; \`main\` and \`origin/main\` match. \`git status --porcelain=v1\` returned no entries.



**\*\*Contradiction found:\*\*** The council documents on the checked-out branch still describe Gate 0 as open/pending. Read-only inspection of \`main\` shows the later **\*\*owner-accepted Gate 0 closure\*\***, including DEC-2026-010, and names COUNCIL-2026-005 as the next authorized read-only activity. Thus the active branch’s council documentation is stale relative to \`main\`; no documents were edited or reconciled as part of this assessment.



**### Python and dependencies**



**\*\*VERIFIED:\*\*** \`Get-Command python\` resolves to \`C:\Python314\python.exe\`, and \`$env:VIRTUAL_ENV\` is empty. The project \`.venv\` exists and its \`pyvenv.cfg\` specifies Python 3.14.7, but it was not activated in this PowerShell session. The project venv was queried explicitly.



\| Project venv package | Import/version result |

\|---|---|

\| MediaPipe | \`IMPORT_OK\`, 1.4.0; \`mediapipe.tasks.python.vision\` imports; \`FaceDetector\` and \`FaceLandmarker\` are present |

\| OpenCV (\`cv2\`) | \`IMPORT_OK\`, 5.1.0 |

\| NumPy | \`IMPORT_OK\`, 2.5.5 |

\| Pillow | \`IMPORT_OK\`, 13.0.0 |

\| PyTorch | \`IMPORT_OK\`, 2.15.0+cpu; \`torch.cuda.is_available=False\`; \`torch.version.cuda=None\` |

\| OpenVINO | \`IMPORT_OK\`, 2026.5.0 build |

\| Transformers / timm | 5.25.1 / 1.0.31 |

\| Gradio / Hugging Face Hub | 6.33.0 / 2.5.0 |

\| safetensors / tqdm | 0.8.0 / 4.70.1 |



\`pip check\` in \`.venv\` returned \`No broken requirements found.\` In the **\*\*base\*\*** \`C:\Python314\python.exe\`, MediaPipe and OpenVINO were not installed; this is not the same interpreter environment as the project venv.



**\*\*VERIFIED:\*\*** [requirements.txt]\(../requirements.txt) contains unpinned entries for \`transformers\`, \`timm\`, \`safetensors\`, \`Pillow\`, \`opencv-python\`, \`numpy\`, \`gradio\`, \`tqdm\`, and \`huggingface_hub\`. It does not explicitly list MediaPipe or OpenVINO. Installed venv packages are therefore not fully described by that manifest.



**### Hardware and inference devices**



**\*\*VERIFIED — command outputs:\*\***



\- Windows 11 Pro, 64-bit, version 10.0.26100.

\- Intel Core i5-1145G7, 4 cores / 8 logical processors.

\- Intel Iris Xe Graphics; WMI reports about 2 GiB adapter memory, but it is integrated graphics using shared system memory—not dedicated VRAM.

\- WMI memory at inspection: 16,499,128 KB visible total; 4,508,136 KB free.

\- OpenVINO \`available_devices=['CPU', 'GPU']\`; device names: \`11th Gen Intel Core i5-1145G7\` and \`Intel Iris Xe Graphics (iGPU)\`.

\- OpenCV: \`cv2.ocl.haveOpenCL()=True\`, \`cv2.ocl.useOpenCL()=True\`; DNN available target IDs were \`[1, 2, 0]\` (OpenCL, OpenCL FP16, CPU).

\- CUDA is unavailable in the installed PyTorch build; no NVIDIA controller was reported.



**\*\*VERIFIED — selected read-only commands used:\*\***



\`\`\`powershell

Get-Command python | Select-Object Source

$env:VIRTUAL_ENV

Get-Content .venv\pyvenv.cfg

& .venv\Scripts\python.exe -B -m pip check

Get-CimInstance Win32_OperatingSystem | Select-Object Caption,Version,BuildNumber,OSArchitecture,TotalVisibleMemorySize,FreePhysicalMemory

Get-CimInstance Win32_Processor | Select-Object Name,NumberOfCores,NumberOfLogicalProcessors,MaxClockSpeed

Get-CimInstance Win32_VideoController | Select-Object Name,AdapterRAM,DriverVersion,VideoProcessor

\`\`\`



The package import check was run with \`.venv\Scripts\python.exe -B -c\` against MediaPipe, OpenCV, NumPy, Pillow, PyTorch, OpenVINO, Transformers, timm, Gradio, Hugging Face Hub, safetensors, and tqdm. Device queries used \`cv2.ocl.haveOpenCL()\`, \`cv2.ocl.useOpenCL()\`, \`cv2.dnn.getAvailableTargets(...)\`, and \`openvino.Core().available_devices\` / \`get_property(..., 'FULL_DEVICE_NAME')\`. The \`-B\` flag disabled Python bytecode writes; it did not prevent Matplotlib’s separate font-cache side effect noted in section 10.



**\*\*INFERRED:\*\*** CPU inference is feasible to evaluate on this hardware. OpenVINO confirms the Intel GPU is visible to that runtime, and OpenCV reports OpenCL availability. These facts do **\*\*not\*\*** demonstrate that any candidate model runs correctly or efficiently on either device. No candidate inference, peak-memory measurement, or performance benchmark was run. Large image decoding and simultaneous processing may be material memory costs, especially with only about 4.3 GiB free at inspection.



**## 4. Test-data inventory and permissions**



**\*\*VERIFIED — metadata only:\*\*** Image counts were obtained with \`Get-ChildItem -LiteralPath 'input' -Recurse -File\` and the same query for \`downloads\`, filtered to common image extensions. Dimensions, formats, and EXIF orientation were read with Pillow from image headers; no pixel arrays or visual previews were inspected.



\| Folder | Enumerated candidates | Readable metadata/results |

\|---|---:|---|

\| \`input\` | 28 | 28 JPEGs; 22 unique dimensions; 26 in \`benchmark\`, 2 in \`benchmark 2\`; all reported as portrait/landscape (no square files); EXIF orientation default/1 |

\| \`downloads\` | 1,305 | PowerShell extensions: 1,156 \`.jpg\`, 29 \`.jpeg\`, 120 \`.png\`. Pillow read 1,279; 25 paths returned \`FileNotFoundError\` and 1 returned \`OSError\` during metadata reading. The cause of the discrepancy is **\*\*UNKNOWN\*\***. |



Among the 1,279 readable downloaded images, metadata showed 92 unique dimensions; the most common were 800×800 (678) and 640×640 (354). EXIF orientation was default/1 for all readable files. These counts are a snapshot; the metadata-read failures mean the download inventory is not fully reconciled.



**\*\*UNKNOWN:\*\*** Whether any of these images contain suitable faces, single/group scenes, small or distant faces, profiles, glasses, occlusion, or relevant lighting conditions. Folder names and dimensions cannot establish that safely, and no visual inspection was done.



**\*\*UNKNOWN:\*\*** Whether images are synthetic, owner-owned, licensed, client-provided, or otherwise permission-cleared for facial analysis. No permission-cleared POC subset can be identified from the inspected evidence. The 60–100-image target is **\*\*not established\*\***. Do not use any existing image for face analysis until its permission is verified.



**\*\*VERIFIED:\*\*** The model inventory showed existing BiRefNet assets, including \`models\openvino\birefnet.xml\` and \`.bin\`; no face-specific \`.task\`, \`.tflite\`, or YuNet model asset was identified. No model was downloaded.



**## 5. Candidate technology assessment**



**### Face detection — separate from landmarks and parsing**



1\. **\*\*MediaPipe Face Detector / BlazeFace — candidate, not selected.\*\***  

   **\*\*SOURCE-DOCUMENTED:\*\*** The [official Face Detector documentation]\(https\://developers.google.com/edge/mediapipe/solutions/vision/face_detector) describes still-image, video, and livestream inputs; bounding boxes, confidence scores, and six approximate facial keypoints; and examples with multiple detections. Short-range BlazeFace is optimized for selfie-like/front-camera imagery; full-range is intended for broader-range imagery. The model inputs are 128×128 (short-range) and 192×192 (full-range). The linked [short-range model card]\(https\://huggingface.co/litert-community/MediaPipe-FaceDetector-BlazeFace-Short-Range) and [full-range model card]\(https\://huggingface.co/litert-community/MediaPipe-FaceDetector-BlazeFace-Full-Range) report approximately 230 KB and 1.08 MB model files, respectively. These are model-file sizes, **\*\*not\*\*** runtime memory measurements. Neither pose/occlusion robustness nor small-face performance on this laptop has been measured.



2\. **\*\*OpenCV YuNet (\`FaceDetectorYN\`) — candidate, not selected.\*\***  

   **\*\*SOURCE-DOCUMENTED:\*\*** [OpenCV’s API documentation]\(https\://docs.opencv.org/4.x/df/d20/classcv_1_1FaceDetectorYN.html) describes a DNN-based face detector. The [OpenCV Zoo YuNet README]\(https\://github.com/opencv/opencv_zoo/tree/main/models/face_detection_yunet) reports an approximate 10×10 to 300×300 face-pixel range “due to the training scheme”; this is not a guaranteed minimum/maximum for this dataset. It provides sparse detection keypoints, not a dense facial mesh. The README notes a dynamic-input YuNet file for an OpenCV 5.x ONNX Runtime path; input-shape/backend compatibility must be verified for any exact model/runtime combination. The OpenCV GPU/OpenCL capability query is encouraging but no YuNet inference was run.



**\*\*INFERRED:\*\*** Both are reasonable local detector candidates to compare on a permission-cleared set. Neither can be declared adequate for group photos, tiny faces, profiles, or occlusion without stratified testing.



**### Facial landmarks — separate from detection and parsing**



**\*\*MediaPipe Face Landmarker — candidate, not selected.\*\***  

**\*\*SOURCE-DOCUMENTED:\*\*** The [official Face Landmarker documentation]\(https\://developers.google.com/edge/mediapipe/solutions/vision/face_landmarker) says it returns 478 3D landmarks per detected face, with optional 52 blendshape scores and transformation matrices. \`num_faces\` configures the maximum face count and defaults to 1. Its bundled pipeline includes face detection, landmark, and blendshape models. The linked [model card]\(https\://huggingface.co/litert-community/MediaPipe-FaceLandmarker) reports a 3.76 MB FP16 task bundle; again, that is not runtime memory. The official documentation does **\*\*not\*\*** establish landmark accuracy for this project’s unknown face sizes, poses, or occlusions.



**\*\*Important distinction:\*\*** Face Landmarker is a geometry/landmark task, not semantic face parsing. It does not itself produce labeled skin, eye, eyebrow, lip, or hair masks.



**### Semantic facial-region parsing — separate from detection and landmarks**



**\*\*BiSeNet-based \`face-parsing.PyTorch\` — assessment candidate only; material rights concern.\*\***  

**\*\*SOURCE-DOCUMENTED:\*\*** The [project repository]\(https\://github.com/zllrunning/face-parsing.PyTorch) describes modified BiSeNet face parsing and use of CelebAMask-HQ; the dataset documents 19 classes including skin, facial components, hair, glasses, and accessories. The repository README points to pretrained weights hosted separately. The actual downloaded weight’s terms and runtime behavior are not established here.



**\*\*Limitation:\*\*** No support evidence was found for this project’s group size, small faces, profiles, occlusion, or performance requirements. No parser weights are present/identified in the project inventory.



**\*\*VERIFIED distinction:\*\*** OpenCV is image-processing/DNN infrastructure; it is not, by itself, a complete face detector/landmarker/parser. MediaPipe Face Landmarker is not a semantic parser.



**## 6. Four-part licensing review**



This is a screening assessment, not legal clearance. A code licence must not be assumed to grant rights to separate weights or training data.



\| Candidate | Code licence | Pretrained weights | Training-data provenance/licence | Redistribution/commercial use |

\|---|---|---|---|---|

\| MediaPipe Face Detector / Landmarker | **\*\*SOURCE-DOCUMENTED:\*\*** MediaPipe source repository uses [Apache-2.0]\(https\://github.com/google-ai-edge/mediapipe/blob/master/LICENSE). | **\*\*UNKNOWN:\*\*** Official docs link model assets/cards, but the reviewed sources do not settle the exact weight licence/terms for a chosen asset. | **\*\*UNKNOWN:\*\*** The reviewed documentation does not establish training-data provenance/licence for the selected detector/landmarker bundle. | **\*\*UNKNOWN for model assets.\*\*** Apache-2.0 for source code is not proof of model-weight redistribution or commercial rights. Obtain and review the exact model card/asset terms before acquisition or distribution. |

\| OpenCV YuNet | **\*\*SOURCE-DOCUMENTED:\*\*** OpenCV source uses [Apache-2.0]\(https\://github.com/opencv/opencv/blob/4.x/LICENSE). | **\*\*SOURCE-DOCUMENTED:\*\*** The [YuNet model directory]\(https\://github.com/opencv/opencv_zoo/blob/main/models/face_detection_yunet/LICENSE) says all files in that directory are MIT-licensed. Verify the precise model artifact/version and notice requirements. | **\*\*UNKNOWN:\*\*** The Zoo README reports WIDER Face validation results and links a model source, but that does not establish full training-data provenance or dataset terms. | **\*\*SOURCE-DOCUMENTED, conditional:\*\*** MIT terms permit broad use, including sale, subject to licence conditions; underlying training-data/provenance questions remain unresolved. |

\| BiSeNet \`face-parsing.PyTorch\` | **\*\*SOURCE-DOCUMENTED:\*\*** The [repository code licence]\(https\://github.com/zllrunning/face-parsing.PyTorch/blob/master/LICENSE) is MIT. | **\*\*UNKNOWN:\*\*** The pretrained weights are linked separately; no separate weight licence/redistribution terms were established. | **\*\*SOURCE-DOCUMENTED concern:\*\*** The [CelebAMask-HQ dataset agreement]\(https\://github.com/switchablenorms/CelebAMask-HQ) limits use to non-commercial research/education and restricts commercial exploitation and distribution of dataset/derived data. | **\*\*BLOCKED for commercial assumptions:\*\*** Code MIT does not override the dataset restriction or settle the weights’ terms. Do not use for a commercial POC without separate rights/terms review and owner approval. |



**## 7. Compatibility and hardware feasibility**



\- **\*\*MediaPipe:\*\*** **\*\*VERIFIED\*\*** import succeeds in the project venv, including \`tasks.vision.FaceDetector\` and \`FaceLandmarker\`. **\*\*SOURCE-DOCUMENTED:\*\*** [MediaPipe’s Python setup guide]\(https\://developers.google.com/edge/mediapipe/solutions/setup_python) lists Windows x86_64 and Python 3.9–3.14 support, matching this venv’s Python 3.14.7. The guide documents CPU as the default and GPU delegation on compatible setups; Windows GPU acceleration uses WebGPU/Direct3D 12. **\*\*UNKNOWN:\*\*** Whether this exact installed build, driver, task, and model will run on the Iris Xe GPU; no delegate test was performed.

\- **\*\*OpenVINO:\*\*** **\*\*VERIFIED:\*\*** CPU and Iris Xe GPU devices enumerate. **\*\*SOURCE-DOCUMENTED:\*\*** OpenVINO’s [system requirements]\(https\://docs.openvino.ai/2026/about-openvino/release-notes-openvino/system-requirements.html) list 11th–14th generation Intel Core CPU support and Iris Xe GPU support on 64-bit Windows 10/11, with the appropriate GPU driver required. This supports feasibility, not measured performance for any candidate.

\- **\*\*OpenCV/YuNet:\*\*** **\*\*VERIFIED:\*\*** OpenCV 5.1.0 imports; OpenCL is reported available/enabled and DNN target IDs include CPU/OpenCL/OpenCL FP16. **\*\*UNKNOWN:\*\*** YuNet correctness, throughput, memory use, and GPU benefit on this machine.

\- **\*\*CUDA:\*\*** **\*\*VERIFIED unavailable\*\*** in installed CPU PyTorch; no CUDA inference path is established.

\- **\*\*Memory/performance:\*\*** **\*\*INFERRED:\*\*** Small model-file size does not establish low runtime memory. Full-resolution decode, resizing/crops, model activations, and multiple faces may dominate. Profile peak process memory and latency on the actual device; do not infer performance from phone benchmarks or existing BiRefNet results.



**## 8. Proposed dataset and evaluation**



**\*\*RECOMMENDED:\*\*** First establish image ownership/permission and privacy scope. Target the brief’s approximately 60–100 permission-cleared images, with overlapping coverage for single faces, groups, small/distant faces, profile/pose variation, glasses, occlusion, varied lighting, and no-face negatives. Include enough no-face cases to expose false positives. Annotate face boxes, visible landmarks where appropriate, face-size measurements, pose/occlusion/glasses/lighting tags, and image-level no-face labels. Double-review a portion and adjudicate disagreements. For parsing, build a separately permission-cleared, manually labeled mask subset; detector or landmark outputs are not ground truth.



**\*\*RECOMMENDED metrics:\*\***



\- **\*\*Detection:\*\*** one-to-one ground-truth matching at declared IoU criteria; precision, recall, F1, missed-face rate, false positives per image, and duplicate/unmatched detections. Break results down by face size, pose, occlusion, glasses, lighting, and group size.

\- **\*\*Landmarks:\*\*** visible-point coverage and normalized mean landmark error (NME), normalized by a declared facial scale such as interocular distance; report median and tail error. Only score where independent landmark ground truth exists.

\- **\*\*Parsing:\*\*** per-class IoU/Dice and boundary quality on manually annotated masks; report classes separately, not only an aggregate.

\- **\*\*No-face/low-confidence:\*\*** false-positive rate on no-face images; count and document low-confidence, invalid, and failed outputs.

\- **\*\*Performance/reliability:\*\*** one separately reported cold start, three warm runs and median; exact model/runtime/device/precision; per-image latency, peak process RAM, and failure rate. Keep a fixed dataset and settings.



**\*\*Thresholds:\*\*** The brief says not to invent model acceptance thresholds before dataset coverage and baseline results. Accordingly, this assessment proposes measurable metrics but **\*\*sets no numeric performance pass thresholds\*\***. Owner review should set them in the Gate A packet after the annotated set and candidate baseline exist.



**## 9. Comparison with existing council documentation**



\- **\*\*Repository path:\*\*** still accurate.

\- **\*\*Hardware:\*\*** historical i5-1145G7 / 16 GB / Iris Xe observations remain accurate; current WMI also shows the iGPU and OpenVINO GPU device.

\- **\*\*Python:\*\*** 3.14.7 remains accurate. Correction: the project \`.venv\` exists, but this PowerShell session’s default \`python\` was the base interpreter, not an activated venv.

\- **\*\*Packages:\*\*** the historical versions listed in \`CURRENT_STATE.md\`—OpenCV, NumPy, Pillow, PyTorch, OpenVINO, Transformers, timm, Gradio, and Hugging Face Hub—match the explicitly inspected project venv. CUDA remains unavailable. MediaPipe 1.4.0 is also installed/importable in that venv, but is absent from \`requirements.txt\`.

\- **\*\*Git/Gate 0:\*\*** old \`9bd62a3\` and “Gate 0 incomplete” statements on the checked-out branch are no longer the latest evidence. The current task branch is clean at \`7dc9edc\`; \`main\` and \`origin/main\` match at \`7fcdda1\`, whose council record says Gate 0 was owner-accepted. The checked-out branch’s council files are stale against that record.

\- **\*\*Historical background-removal benchmarks and hair experiments:\*\*** not repeated; they do not establish facial-intelligence capability or performance.

\- **\*\*Facial-analysis dataset/capability:\*\*** still not established.



The checked-out copies of [CURRENT_STATE.md]\(CURRENT_STATE.md) and [ACTIVE_TASK.md]\(ACTIVE_TASK.md) conflict with newer \`main\` evidence. [AI_CONTEXT_QWEN.md]\(AI_CONTEXT_QWEN.md) is also historical: it describes Python 3.11 and a pre-inspection repository state.



**## 10. Unknowns, blockers, recommendation, and state**



**### Unknowns / blockers**



1\. Image permission and content coverage are unknown; there is no verified permission-cleared facial-analysis subset.

2\. The download image inventory has 25 missing-path and one unreadable-file result during metadata inspection; cause unknown.

3\. MediaPipe model-specific weight, training-data, and commercial redistribution terms need resolution.

4\. YuNet training-data provenance needs confirmation even though the Zoo model directory declares MIT.

5\. The face-parser weight terms are unknown, and the cited training dataset is explicitly non-commercial.

6\. No candidate inference, accuracy, memory, or latency measurement has been conducted.

7\. No independent manual landmark or parsing-mask ground truth exists in the inspected evidence.



**### Narrow Gate A recommendation**



**\*\*RECOMMENDED:\*\*** Prepare a narrowly scoped local POC proposal only after the owner confirms a permission-cleared dataset and licensing review resolves the exact model assets. Compare detection, landmarks, and semantic parsing as distinct capabilities; do not treat a detector’s sparse keypoints or a landmark mesh as a parser. Define numerical acceptance thresholds after an annotated pilot baseline. Gate A remains blocked from responsible approval until those evidence and rights gaps are addressed. The owner retains the decision.



**### Required completion statements**



1\. **\*\*Actual Windows checkout accessed:\*\*** Yes.

2\. **\*\*Inspected:\*\*** Required council documents, dependency manifest, Git refs/status, Python base and project venv, package imports, hardware/memory, OpenCV/OpenVINO device discovery, model filenames, and image metadata.

3\. **\*\*Verified:\*\*** Repository/Git state, Python/venv versions, installed package/import status, CPU/GPU/CUDA availability, and bounded image metadata counts as detailed above.

4\. **\*\*Still unknown:\*\*** Dataset permission and facial coverage, exact face-model rights, candidate accuracy/performance, and parser suitability.

5\. **\*\*Incidental environment side effect:\*\*** During the assessment, Matplotlib created \`C:\Users\Administrator\AppData\Local\matplotlib\fontlist-v3.11.0.json\` (143,608 bytes; timestamp 2026-12-19 7:11:27 PM). This was an incidental environment side effect, not an application source-code, project configuration, or dependency change. The assessment was therefore not completely side-effect-free. The cache file was not deleted, and no attempt was made to reverse the side effect.

6\. **\*\*What blocks Gate A approval:\*\*** no permission-cleared/annotated dataset, unresolved model-specific licensing and parser dataset restrictions, and no measured quality/performance baseline or owner-approved numeric thresholds.



**\*\*This report file was created afterward at the user’s request; no report file was created during the assessment itself.\*\***