# COUNCIL-033-STEP1-REVIEW — Consolidated Review Package

**Source archive:** `COUNCIL-033-STEP1-REVIEW.zip`  
**Archive size:** `24,452` bytes  
**Archive SHA-256:** `95a4469daaaddd86c7fa6256b5bef764957c5be1267e3bede513cb4eb6e73600`  
**Files included:** `12` (total uncompressed `83,499` bytes)  
**Scope:** Verbatim consolidation of all files inside `COUNCIL-033-STEP1-REVIEW.zip` into one Markdown document. No source files, code, tests, Git state, or the uploaded archive were modified.

## Contents

1. [`tests/COUNCIL-2026-033_STEP1_IMPLEMENTATION_REPORT.md`](#file-1-tests-council-2026-033-step1-implementation-report-md) (9,113 bytes, 109 lines)
2. [`.gitignore`](#file-2-gitignore) (195 bytes, 16 lines)
3. [`requirements.txt`](#file-3-requirements-txt) (94 bytes, 9 lines)
4. [`face_analysis/__init__.py`](#file-4-face-analysis-init-py) (562 bytes, 24 lines)
5. [`face_analysis/contracts.py`](#file-5-face-analysis-contracts-py) (6,918 bytes, 204 lines)
6. [`face_analysis/input_validation.py`](#file-6-face-analysis-input-validation-py) (2,816 bytes, 97 lines)
7. [`face_analysis/pipeline.py`](#file-7-face-analysis-pipeline-py) (2,055 bytes, 66 lines)
8. [`face_analysis/annotations.py`](#file-8-face-analysis-annotations-py) (12,609 bytes, 286 lines)
9. [`face_analysis/dataset_inventory.py`](#file-9-face-analysis-dataset-inventory-py) (8,825 bytes, 217 lines)
10. [`face_analysis/dataset_manifest.py`](#file-10-face-analysis-dataset-manifest-py) (14,195 bytes, 310 lines)
11. [`tests/test_face_analysis_foundation.py`](#file-11-tests-test-face-analysis-foundation-py) (12,263 bytes, 282 lines)
12. [`tests/test_face_analysis_dataset.py`](#file-12-tests-test-face-analysis-dataset-py) (13,854 bytes, 306 lines)

## File Manifest & SHA-256 Checksums

| # | Archive Path | Size (bytes) | Lines | SHA-256 |
| ---: | --- | ---: | ---: | --- |
| 1 | `tests/COUNCIL-2026-033_STEP1_IMPLEMENTATION_REPORT.md` | 9113 | 109 | `906c34d16cb04b39827ead924ba56a35e25b7b61ed56592331b8c6f26ccb016a` |
| 2 | `.gitignore` | 195 | 16 | `46239c21d3ca4fa3b5f855f5c3f548057d09e5b1e30cdf331d4fde3c9c797973` |
| 3 | `requirements.txt` | 94 | 9 | `25fe4b648f3e2394996de4d76fcea611cb4fbcc30be4be3ff33ec50a31a9a09c` |
| 4 | `face_analysis/__init__.py` | 562 | 24 | `8179d89aa1c9dd4e680e573d5ebcb08afd8a2057133260896cbe643454fd915b` |
| 5 | `face_analysis/contracts.py` | 6918 | 204 | `eb5201d2ffbdcd76001b0a90bc574f5f6d25419d324f90f95030d8fede37c913` |
| 6 | `face_analysis/input_validation.py` | 2816 | 97 | `4581252e0481da4f33252443185b9cb6b1d948dddd94172e74e1f8677cc2b0c2` |
| 7 | `face_analysis/pipeline.py` | 2055 | 66 | `3971b575e4a598689d94f9406e9e115657eb6ff6f1f9a228fe1decd1e783a38c` |
| 8 | `face_analysis/annotations.py` | 12609 | 286 | `3a97a1d82b8fd6a2fef323447864dbd501a7f5f9facf7113f4cf0f751e260914` |
| 9 | `face_analysis/dataset_inventory.py` | 8825 | 217 | `da4c0c4e54664c169d203d3e40e4b862ad67cbed7159511c48e15200e2ba1ee6` |
| 10 | `face_analysis/dataset_manifest.py` | 14195 | 310 | `11e22ff8203cd3577179019f862721f65d951e246756cf439c12a8acf7ecef8b` |
| 11 | `tests/test_face_analysis_foundation.py` | 12263 | 282 | `38a5c57215c66cd64dce95a42513c8b5cd3d616a43baf66c6c8ef745a56bb020` |
| 12 | `tests/test_face_analysis_dataset.py` | 13854 | 306 | `b2a5f2373480bd5e9a6d0dc894354912463d94ace13b348c3449184eb2e3c259` |

---

<a id="file-1-tests-council-2026-033-step1-implementation-report-md"></a>
## File 1: `tests/COUNCIL-2026-033_STEP1_IMPLEMENTATION_REPORT.md`

<!-- BEGIN SOURCE: tests/COUNCIL-2026-033_STEP1_IMPLEMENTATION_REPORT.md | SHA-256: 906c34d16cb04b39827ead924ba56a35e25b7b61ed56592331b8c6f26ccb016a | SIZE: 9113 bytes -->

# COUNCIL-2026-033 Step 1 — Reproducible Facial-Analysis Evaluation Foundation

**Status:** IMPLEMENTED LOCALLY / TESTS REPORTED / REVIEW PENDING / NOT OWNER ACCEPTED  
**Date:** 24 December 2026  
**Scope:** Model-independent manifest and annotation foundation plus an unrun, opt-in local inventory command.

## 1. Read-only reconnaissance

Initial repository path:

`C:\Users\Administrator\OneDrive\Documents\Hubby's Stuff\Projects\product-bg-remover`

- Branch: `council/2026-006-facial-intelligence-foundation`
- HEAD: `1b5610a9128c18e728c6087120c5c6d7edbbe24a`
- The branch and HEAD were inspected before implementation and remain unchanged.
- The worktree was already dirty with numerous untracked Council, license, facial-analysis, and scoring artifacts. Those files were preserved. No tracked file was modified.
- Git emitted the existing warning that `C:\Users\Administrator/.config/git/ignore` could not be accessed.
- `face_analysis/contracts.py`, `input_validation.py`, and `pipeline.py` provide immutable face contracts, Pillow-based read-only validation, and an injected-provider orchestration boundary. `tests/test_face_analysis_foundation.py` uses standard-library `unittest`, `TemporaryDirectory`, and synthetic Pillow images.
- The scoring harness remains separate and model-independent. Its public matching/NME functions and existing COUNCIL-031 files were inspected for boundaries and left unchanged.
- Project `.gitignore` excludes `input/`, `downloads/`, and `output/`. The proposed inventory output is under `%LOCALAPPDATA%`, outside the project tree; it is not dependent on a Git ignore rule.
- No files under `input/benchmark 3/` or any other private image-data location were enumerated or opened.

Reconnaissance commands included:

```powershell
Get-Location; git branch --show-current; git rev-parse HEAD; git status --short --branch
rg --files -g '!input/**' -g '!downloads/**' -g '!output/**'
Get-Content .gitignore
git ls-files face_analysis tests .gitignore
rg -n "Image\.open|ImageOps|imread|rglob|glob\(|input/|downloads/|validate_image_path" --glob '*.py'
```

## 2. Files added

- `face_analysis/dataset_manifest.py` — versioned dataset manifest records, permission/eligibility validation, stable IDs, deterministic JSON serialization, and strict parsing.
- `face_analysis/annotations.py` — versioned image-level annotation documents that reuse `BoundingBox`, `FaceLandmark`, `FacialRegion`, and `FacialRegionParse` contracts.
- `face_analysis/dataset_inventory.py` — a read-only inventory builder and a separate opt-in CLI restricted to the exact project `input/benchmark 3` directory.
- `tests/test_face_analysis_dataset.py` — deterministic synthetic manifest, annotation, inventory, and source-integrity tests.
- `tests/COUNCIL-2026-033_STEP1_IMPLEMENTATION_REPORT.md` — this implementation, verification, and privacy report.

No existing application, model, contract, scoring, or dependency files were changed. COUNCIL-031 files were not changed.

## 3. Manifest schema

Schema version 1 serializes deterministic compact JSON with sorted keys and a final newline.

Dataset-level fields contain `dataset_id`, `role`, and descriptive `defaults` for acquisition class, permission state, scope, and restrictions. The serialized note explicitly states that defaults are not inherited. Every image record independently supplies its acquisition class, permission state, permission scope, restrictions, and processing eligibility.

Each record contains:

- `image_id`: stable SHA-256-derived identifier from dataset ID plus normalized relative POSIX path.
- `relative_path`: dataset-relative path only; no absolute source path.
- `sha256`: 64 hexadecimal characters, normalized lowercase.
- `acquisition_class`: owner-supplied, Unsplash Lite, Unsplash Full, MIT-Adobe FiveK, existing POC, synthetic, other, or unknown.
- `permission`: explicit state (`unknown`, `pending_review`, `approved`, or `excluded`), optional scope, and per-image restrictions.
- `eligibility`: explicit `unknown`, `eligible`, or `ineligible` state.
- Optional image format and paired positive dimensions.
- Optional manually supplied `capture_time_utc`; inventory does not extract EXIF or GPS metadata.

Validation rejects unsupported schema versions, missing or malformed fields, invalid enum states, malformed hashes and relative paths, duplicate IDs or paths, and invalid permission/eligibility combinations. Unknown permission cannot be eligible. Excluded records must be ineligible. Approval requires an explicit scope, and eligibility requires approved permission plus scope. Dataset defaults never approve or classify an individual image.

## 4. Annotation schema

Schema version 1 stores annotation ID, image ID, image dimensions, coordinate-system declaration (`pixel-centre-v1`), provenance, review status, optional reviewer, optional superseded annotation ID, and face instances.

Each face has a stable non-empty face ID, a `BoundingBox`, named landmark annotations, and facial-region annotations. Landmark annotations reuse `FaceLandmark` and add visibility (`visible`, `occluded`, `not_visible`, or `unknown`). Region annotations reuse `FacialRegionParse`. Face IDs and landmark names must be unique within their scopes; region references must match the containing face; face and region boxes and landmark points must lie within the declared image dimensions.

Provenance is `human`, `model_assisted`, or `synthetic`; status is `pending`, `reviewed`, `accepted`, or `rejected`. Reviewed, accepted, and rejected records require a reviewer. A model-assisted output is not silently accepted. Human corrections are separate human-provenance documents that may refer to an annotation they supersede; the original prediction remains a separate record.

## 5. Tests

Command:

```powershell
.\.venv\Scripts\python.exe -B -m unittest -v tests.test_face_analysis_dataset tests.test_face_analysis_foundation
```

Result: **38 tests ran; 38 passed; 0 failed; 0 skipped; exit code 0.** This includes 16 new synthetic dataset tests and 22 existing foundation tests. Fixtures are generated in temporary directories. The inventory source-integrity test verifies the synthetic JPEG SHA-256 is unchanged after inventory.

Environment: Python 3.14.7 (64-bit), NumPy 2.5.5, Pillow 13.0.0, OpenCV 5.1.0. No dependencies were installed or changed.

The root `test_model.py` constructs the existing background-removal model at module execution, so root discovery was not run.

## 6. Opt-in inventory command for owner review

The command has **not** been run. Proposed command:

```powershell
.\.venv\Scripts\python.exe -B -m face_analysis.dataset_inventory --directory "input/benchmark 3" --dataset-id "owner-benchmark-3-local-v1" --role "primary owner-supplied photographic dataset"
```

The CLI requires an explicit directory and rejects any resolved path except this checkout’s exact `input/benchmark 3`. It does not follow symlinked or junction directories. It only walks within that supplied dataset root, validates recognized image files, reads dimensions/format, and computes SHA-256 locally. It runs no facial inference or training and never writes to source images.

If run, it creates a timestamped manifest and aggregate inventory report only beneath `%LOCALAPPDATA%\AI-PHOTO-STUDIO-PRIVATE\COUNCIL-033\`. Output creation is exclusive and will not overwrite existing artifacts. The manifest marks every record’s permission and processing eligibility `unknown`; no folder-level approval is inferred. Unreadable image files, unreadable directory scans, and unrecognized files are listed by relative path in the local report. The console prints aggregate counts only, not filenames or image metadata. The command was not invoked during this task.

## 7. Privacy and remaining decisions

No private photographs, image hashes, filenames, annotations, private rights register, pilot dataset, or model assets were accessed. No real-data inventory or output manifest was generated. The only image processing in tests used generated synthetic fixtures. The potential inventory artifacts contain relative filenames, local hashes, image dimensions, and unreadable/unrecognized relative paths; they remain outside OneDrive under the restricted LOCALAPPDATA location.

Per-image clearance and eligibility remain intentionally unknown until reconciled against the applicable source permissions. No dataset permissions were copied or inferred. Unsplash Lite commercial-weight clearance and the other dataset-specific restrictions remain outside this technical foundation. No public dataset manifest or annotation data was created.

## 8. Final Git state

- Branch: `council/2026-006-facial-intelligence-foundation`
- HEAD: `1b5610a9128c18e728c6087120c5c6d7edbbe24a`
- Existing untracked work remains preserved. The five files listed above are new untracked artifacts. No staging, commit, push, merge, rebase, branch change, or publication occurred.
- The existing Git global-ignore access warning remains.

**Final status:** IMPLEMENTED LOCALLY / TESTS REPORTED / REVIEW PENDING / NOT OWNER ACCEPTED.

<!-- END SOURCE: tests/COUNCIL-2026-033_STEP1_IMPLEMENTATION_REPORT.md -->

---

<a id="file-2-gitignore"></a>
## File 2: `.gitignore`

<!-- BEGIN SOURCE: .gitignore | SHA-256: 46239c21d3ca4fa3b5f855f5c3f548057d09e5b1e30cdf331d4fde3c9c797973 | SIZE: 195 bytes -->

```gitignore
# Python
.venv/
__pycache__/
*.py[cod]

# Project data
downloads/
input/
output/
temp/
logs/
models/
quality_reports/

# Local backups — never commit repository bundles
backup/
```

<!-- END SOURCE: .gitignore -->

---

<a id="file-3-requirements-txt"></a>
## File 3: `requirements.txt`

<!-- BEGIN SOURCE: requirements.txt | SHA-256: 25fe4b648f3e2394996de4d76fcea611cb4fbcc30be4be3ff33ec50a31a9a09c | SIZE: 94 bytes -->

```text
transformers
timm
safetensors
Pillow
opencv-python
numpy
gradio
tqdm
huggingface_hub
```

<!-- END SOURCE: requirements.txt -->

---

<a id="file-4-face-analysis-init-py"></a>
## File 4: `face_analysis/__init__.py`

<!-- BEGIN SOURCE: face_analysis/__init__.py | SHA-256: 8179d89aa1c9dd4e680e573d5ebcb08afd8a2057133260896cbe643454fd915b | SIZE: 562 bytes -->

```python
from .contracts import (
    BoundingBox,
    FaceAnalysisRequest,
    FaceAnalysisResult,
    FaceDetection,
    FaceLandmark,
    FacialRegion,
    FacialRegionParse,
)
from .input_validation import ImageInputMetadata, validate_image_path
from .pipeline import FaceAnalysisPipeline

__all__ = [
    "BoundingBox",
    "FaceAnalysisRequest",
    "FaceAnalysisResult",
    "FaceDetection",
    "FaceLandmark",
    "FacialRegion",
    "FacialRegionParse",
    "ImageInputMetadata",
    "FaceAnalysisPipeline",
    "validate_image_path",
]
```

<!-- END SOURCE: face_analysis/__init__.py -->

---

<a id="file-5-face-analysis-contracts-py"></a>
## File 5: `face_analysis/contracts.py`

<!-- BEGIN SOURCE: face_analysis/contracts.py | SHA-256: eb5201d2ffbdcd76001b0a90bc574f5f6d25419d324f90f95030d8fede37c913 | SIZE: 6918 bytes -->

```python
from dataclasses import asdict, dataclass
from enum import Enum
import math
from pathlib import Path
from types import MappingProxyType
from typing import Mapping, Protocol, Sequence


def _finite_number(value: object, field: str, *, minimum: float | None = None) -> None:
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise TypeError(f"{field} must be a number")
    if not math.isfinite(value):
        raise ValueError(f"{field} must be finite")
    if minimum is not None and value < minimum:
        raise ValueError(f"{field} must be at least {minimum}")


def _confidence(value: object, field: str) -> None:
    _finite_number(value, field)
    if not 0.0 <= value <= 1.0:
        raise ValueError(f"{field} must be between 0 and 1")


def _freeze(value: object) -> object:
    if isinstance(value, Mapping):
        return MappingProxyType({key: _freeze(item) for key, item in value.items()})
    if isinstance(value, (list, tuple)):
        return tuple(_freeze(item) for item in value)
    if isinstance(value, (set, frozenset)):
        return frozenset(_freeze(item) for item in value)
    return value


def freeze_metadata(value: Mapping[str, object]) -> Mapping[str, object]:
    """Return a recursively immutable defensive copy of a metadata mapping."""
    if not isinstance(value, Mapping):
        raise TypeError("Metadata must be a mapping")
    frozen = _freeze(value)
    return frozen


@dataclass(frozen=True)
class BoundingBox:
    """Pixel-space rectangle: x/y are top-left origin; width/height are extents.

    Coordinates and extents must be finite and non-negative. Zero-area boxes
    (zero width or height) are permitted for compatibility with point-like or
    degenerate provider results.
    """
    x: float
    y: float
    width: float
    height: float

    def __post_init__(self) -> None:
        for field in ("x", "y", "width", "height"):
            _finite_number(getattr(self, field), f"Bounding box {field}", minimum=0)

    def as_dict(self) -> dict:
        return asdict(self)


@dataclass(frozen=True)
class FaceLandmark:
    name: str
    x: float
    y: float
    confidence: float | None = None

    def __post_init__(self) -> None:
        if not isinstance(self.name, str):
            raise TypeError("Landmark name must be a string")
        if not self.name:
            raise ValueError("Landmark name must not be empty")
        _finite_number(self.x, "Landmark x")
        _finite_number(self.y, "Landmark y")
        if self.confidence is not None:
            _confidence(self.confidence, "Landmark confidence")


@dataclass(frozen=True)
class FaceDetection:
    face_id: str
    box: BoundingBox
    confidence: float

    def __post_init__(self) -> None:
        if not isinstance(self.face_id, str):
            raise TypeError("Face ID must be a string")
        if not self.face_id:
            raise ValueError("Face ID must not be empty")
        if not isinstance(self.box, BoundingBox):
            raise TypeError("Detection box must be a BoundingBox")
        _confidence(self.confidence, "Detection confidence")


class FacialRegion(str, Enum):
    LEFT_EYE = "left_eye"
    RIGHT_EYE = "right_eye"
    NOSE = "nose"
    MOUTH = "mouth"
    LEFT_CHEEK = "left_cheek"
    RIGHT_CHEEK = "right_cheek"
    FOREHEAD = "forehead"
    JAW = "jaw"


@dataclass(frozen=True)
class FacialRegionParse:
    face_id: str
    region: FacialRegion
    box: BoundingBox
    confidence: float

    def __post_init__(self) -> None:
        if not isinstance(self.face_id, str):
            raise TypeError("Face ID must be a string")
        if not self.face_id:
            raise ValueError("Face ID must not be empty")
        if not isinstance(self.region, FacialRegion):
            raise TypeError("Region must be a FacialRegion")
        if not isinstance(self.box, BoundingBox):
            raise TypeError("Region box must be a BoundingBox")
        _confidence(self.confidence, "Region confidence")


@dataclass(frozen=True)
class FaceAnalysisRequest:
    """Validated source metadata passed to all analysis providers."""

    source_path: Path
    width: int
    height: int
    image_format: str
    metadata: Mapping[str, object]

    def __post_init__(self) -> None:
        if not isinstance(self.source_path, Path):
            raise TypeError("Source path must be a Path")
        if not isinstance(self.image_format, str):
            raise TypeError("Image format must be a string")
        if not self.image_format:
            raise ValueError("Image format must not be empty")
        for field in ("width", "height"):
            value = getattr(self, field)
            if isinstance(value, bool) or not isinstance(value, int) or value <= 0:
                raise ValueError(f"Image {field} must be a positive integer")
        object.__setattr__(self, "metadata", freeze_metadata(self.metadata))


@dataclass(frozen=True)
class FaceAnalysisResult:
    """Provider outputs; providers own cross-output structural consistency.

    Providers must align detections, landmark groups and region references.
    This result contract freezes containers but does not validate cardinality
    or cross-reference consistency.
    """

    request: FaceAnalysisRequest
    detections: Sequence[FaceDetection]
    landmarks: Sequence[Sequence[FaceLandmark]]
    regions: Sequence[FacialRegionParse]
    provider_metadata: Mapping[str, object]

    def __post_init__(self) -> None:
        object.__setattr__(self, "detections", tuple(self.detections))
        object.__setattr__(
            self, "landmarks", tuple(tuple(group) for group in self.landmarks)
        )
        object.__setattr__(self, "regions", tuple(self.regions))
        object.__setattr__(
            self, "provider_metadata", freeze_metadata(self.provider_metadata)
        )


class FaceDetector(Protocol):
    """Provider boundary; implementations may run model inference in ``detect``."""

    def detect(self, request: FaceAnalysisRequest) -> Sequence[FaceDetection]:
        ...


class FaceLandmarkDetector(Protocol):
    """Provider boundary; implementations may run model inference in this method."""

    def detect_landmarks(
        self,
        request: FaceAnalysisRequest,
        detections: Sequence[FaceDetection],
    ) -> Sequence[Sequence[FaceLandmark]]:
        ...


class FacialRegionParser(Protocol):
    """Provider boundary; implementations may run model inference in this method."""

    def parse_regions(
        self,
        request: FaceAnalysisRequest,
        detections: Sequence[FaceDetection],
        landmarks: Sequence[Sequence[FaceLandmark]],
    ) -> Sequence[FacialRegionParse]:
        ...
```

<!-- END SOURCE: face_analysis/contracts.py -->

---

<a id="file-6-face-analysis-input-validation-py"></a>
## File 6: `face_analysis/input_validation.py`

<!-- BEGIN SOURCE: face_analysis/input_validation.py | SHA-256: 4581252e0481da4f33252443185b9cb6b1d948dddd94172e74e1f8677cc2b0c2 | SIZE: 2816 bytes -->

```python
from dataclasses import dataclass
from pathlib import Path
from PIL import Image


SUPPORTED_IMAGE_SUFFIXES = frozenset({
    ".bmp",
    ".jpeg",
    ".jpg",
    ".png",
    ".tif",
    ".tiff",
    ".webp",
})

_FORMAT_SUFFIXES = {
    "BMP": {".bmp"},
    "JPEG": {".jpg", ".jpeg"},
    "PNG": {".png"},
    "TIFF": {".tif", ".tiff"},
    "WEBP": {".webp"},
}


class FaceAnalysisInputError(ValueError):
    pass


@dataclass(frozen=True)
class ImageInputMetadata:
    path: Path
    width: int
    height: int
    image_format: str
    size_bytes: int


def validate_image_path(
    input_path: str | Path,
    *,
    max_width: int = 8192,
    max_height: int = 8192,
    max_file_bytes: int = 50 * 1024 * 1024,
) -> ImageInputMetadata:
    path = Path(input_path)
    try:
        path = path.expanduser()
        if not path.exists():
            raise FaceAnalysisInputError(f"Image does not exist: {path}")
        if not path.is_file():
            raise FaceAnalysisInputError(f"Input is not a regular file: {path}")
        suffix = path.suffix.lower()
        if suffix not in SUPPORTED_IMAGE_SUFFIXES:
            raise FaceAnalysisInputError(
                f"Unsupported image extension: {path.suffix or '(none)'}"
            )

        size_bytes = path.stat().st_size
        if size_bytes <= 0:
            raise FaceAnalysisInputError("Image file is empty")
        if size_bytes > max_file_bytes:
            raise FaceAnalysisInputError(
                f"Image exceeds maximum size of {max_file_bytes} bytes"
            )

        with Image.open(path) as image:
            width, height = image.size
            image_format = image.format or "UNKNOWN"
            image.verify()
        if suffix not in _FORMAT_SUFFIXES.get(image_format.upper(), set()):
            raise FaceAnalysisInputError(
                f"Image format {image_format} does not match extension {suffix}"
            )
    except (OSError, RuntimeError) as exc:
        raise FaceAnalysisInputError(f"Unreadable or invalid image: {exc}") from exc

    if width <= 0 or height <= 0:
        raise FaceAnalysisInputError("Image dimensions must be positive")
    if width > max_width or height > max_height:
        raise FaceAnalysisInputError(
            f"Image dimensions {width}x{height} exceed {max_width}x{max_height}"
        )

    try:
        resolved_path = path.resolve()
    except (OSError, RuntimeError) as exc:
        raise FaceAnalysisInputError(
            f"Unable to resolve image path {path}: {exc}"
        ) from exc

    return ImageInputMetadata(
        path=resolved_path,
        width=width,
        height=height,
        image_format=image_format,
        size_bytes=size_bytes,
    )
```

<!-- END SOURCE: face_analysis/input_validation.py -->

---

<a id="file-7-face-analysis-pipeline-py"></a>
## File 7: `face_analysis/pipeline.py`

<!-- BEGIN SOURCE: face_analysis/pipeline.py | SHA-256: 3971b575e4a598689d94f9406e9e115657eb6ff6f1f9a228fe1decd1e783a38c | SIZE: 2055 bytes -->

```python
from pathlib import Path
from typing import Mapping

from .contracts import (
    FaceAnalysisRequest,
    FaceAnalysisResult,
    FaceDetector,
    FaceLandmarkDetector,
    FacialRegionParser,
    freeze_metadata,
)
from .input_validation import validate_image_path


class FaceAnalysisPipeline:
    """Model-agnostic orchestration for injected analysis providers.

    The pipeline does not load models itself. Provider implementations are an
    execution boundary and may perform model inference when called.
    """

    def __init__(
        self,
        detector: FaceDetector,
        landmark_detector: FaceLandmarkDetector,
        region_parser: FacialRegionParser,
        *,
        provider_metadata: Mapping[str, object] | None = None,
    ) -> None:
        self.detector = detector
        self.landmark_detector = landmark_detector
        self.region_parser = region_parser
        self.provider_metadata: Mapping[str, object] = freeze_metadata(
            provider_metadata or {}
        )

    def analyze(
        self,
        input_path: str | Path,
        *,
        metadata: Mapping[str, object] | None = None,
    ) -> FaceAnalysisResult:
        validated = validate_image_path(input_path)
        request = FaceAnalysisRequest(
            source_path=validated.path,
            width=validated.width,
            height=validated.height,
            image_format=validated.image_format,
            metadata=dict(metadata or {}),
        )

        detections = tuple(self.detector.detect(request))
        landmarks = tuple(
            self.landmark_detector.detect_landmarks(request, detections)
        )
        regions = tuple(
            self.region_parser.parse_regions(request, detections, landmarks)
        )

        return FaceAnalysisResult(
            request=request,
            detections=detections,
            landmarks=landmarks,
            regions=regions,
            provider_metadata=dict(self.provider_metadata),
        )
```

<!-- END SOURCE: face_analysis/pipeline.py -->

---

<a id="file-8-face-analysis-annotations-py"></a>
## File 8: `face_analysis/annotations.py`

<!-- BEGIN SOURCE: face_analysis/annotations.py | SHA-256: 3a97a1d82b8fd6a2fef323447864dbd501a7f5f9facf7113f4cf0f751e260914 | SIZE: 12609 bytes -->

```python
"""Versioned model-independent facial annotations.

Landmark coordinates use the declared pixel-centre coordinate system. Face and
region boxes reuse the foundation BoundingBox contract and are represented as
top-left origins plus pixel extents. A model-assisted annotation is a
prediction unless its status records explicit human review and acceptance.
Human corrections are separate human-provenance documents that may reference
the prediction they supersede; source predictions are not overwritten.
"""

from __future__ import annotations

from dataclasses import dataclass
from enum import Enum
import json
from typing import Any, Mapping, Sequence

from .contracts import BoundingBox, FaceLandmark, FacialRegion, FacialRegionParse


CURRENT_ANNOTATION_SCHEMA_VERSION = 1


class AnnotationError(ValueError):
    """Raised when an annotation document is malformed or inconsistent."""


class AnnotationProvenance(str, Enum):
    HUMAN = "human"
    MODEL_ASSISTED = "model_assisted"
    SYNTHETIC = "synthetic"


class AnnotationStatus(str, Enum):
    PENDING = "pending"
    REVIEWED = "reviewed"
    ACCEPTED = "accepted"
    REJECTED = "rejected"


class LandmarkVisibility(str, Enum):
    VISIBLE = "visible"
    OCCLUDED = "occluded"
    NOT_VISIBLE = "not_visible"
    UNKNOWN = "unknown"


class CoordinateSystem(str, Enum):
    PIXEL_CENTRE_V1 = "pixel-centre-v1"


def _text(value: object, field: str) -> str:
    if not isinstance(value, str):
        raise TypeError(f"{field} must be a string")
    if not value.strip():
        raise AnnotationError(f"{field} must not be empty")
    return value


def _enum(value: object, enum_type: type[Enum], field: str) -> Enum:
    if isinstance(value, enum_type):
        return value
    if not isinstance(value, str):
        raise TypeError(f"{field} must be a string")
    try:
        return enum_type(value)
    except ValueError as exc:
        raise AnnotationError(f"unsupported {field}: {value}") from exc


@dataclass(frozen=True)
class LandmarkAnnotation:
    point: FaceLandmark
    visibility: LandmarkVisibility

    def __post_init__(self) -> None:
        if not isinstance(self.point, FaceLandmark):
            raise TypeError("point must be a FaceLandmark")
        object.__setattr__(self, "visibility", _enum(self.visibility, LandmarkVisibility, "landmark visibility"))

    def to_dict(self) -> dict[str, object]:
        return {
            "name": self.point.name,
            "x": self.point.x,
            "y": self.point.y,
            "confidence": self.point.confidence,
            "visibility": self.visibility.value,
        }


@dataclass(frozen=True)
class FaceInstanceAnnotation:
    face_id: str
    box: BoundingBox
    landmarks: tuple[LandmarkAnnotation, ...] = ()
    regions: tuple[FacialRegionParse, ...] = ()

    def __post_init__(self) -> None:
        object.__setattr__(self, "face_id", _text(self.face_id, "face_id"))
        if not isinstance(self.box, BoundingBox):
            raise TypeError("face box must be a BoundingBox")
        landmarks = tuple(self.landmarks)
        regions = tuple(self.regions)
        if any(not isinstance(item, LandmarkAnnotation) for item in landmarks):
            raise TypeError("landmarks must contain only LandmarkAnnotation values")
        if any(not isinstance(item, FacialRegionParse) for item in regions):
            raise TypeError("regions must contain only FacialRegionParse values")
        landmark_names = [item.point.name for item in landmarks]
        if len(landmark_names) != len(set(landmark_names)):
            raise AnnotationError("duplicate landmark names within a face")
        if any(item.face_id != self.face_id for item in regions):
            raise AnnotationError("facial-region face_id must match its containing face")
        region_names = [item.region.value for item in regions]
        if len(region_names) != len(set(region_names)):
            raise AnnotationError("duplicate facial regions within a face")
        object.__setattr__(self, "landmarks", landmarks)
        object.__setattr__(self, "regions", regions)

    def to_dict(self) -> dict[str, object]:
        return {
            "face_id": self.face_id,
            "box": {"x": self.box.x, "y": self.box.y, "width": self.box.width, "height": self.box.height},
            "landmarks": [item.to_dict() for item in self.landmarks],
            "regions": [
                {
                    "region": item.region.value,
                    "box": {"x": item.box.x, "y": item.box.y, "width": item.box.width, "height": item.box.height},
                    "confidence": item.confidence,
                }
                for item in self.regions
            ],
        }


@dataclass(frozen=True)
class AnnotationDocument:
    annotation_id: str
    image_id: str
    image_width: int
    image_height: int
    faces: tuple[FaceInstanceAnnotation, ...]
    provenance: AnnotationProvenance
    status: AnnotationStatus
    coordinate_system: CoordinateSystem = CoordinateSystem.PIXEL_CENTRE_V1
    supersedes_annotation_id: str | None = None
    reviewed_by: str | None = None
    schema_version: int = CURRENT_ANNOTATION_SCHEMA_VERSION

    def __post_init__(self) -> None:
        object.__setattr__(self, "annotation_id", _text(self.annotation_id, "annotation_id"))
        object.__setattr__(self, "image_id", _text(self.image_id, "image_id"))
        for field, value in (("image_width", self.image_width), ("image_height", self.image_height)):
            if isinstance(value, bool) or not isinstance(value, int) or value <= 0:
                raise AnnotationError(f"{field} must be a positive integer")
        if (isinstance(self.schema_version, bool) or not isinstance(self.schema_version, int)
                or self.schema_version != CURRENT_ANNOTATION_SCHEMA_VERSION):
            raise AnnotationError(f"unsupported annotation schema_version: {self.schema_version}")
        object.__setattr__(self, "provenance", _enum(self.provenance, AnnotationProvenance, "provenance"))
        object.__setattr__(self, "status", _enum(self.status, AnnotationStatus, "annotation status"))
        object.__setattr__(self, "coordinate_system", _enum(self.coordinate_system, CoordinateSystem, "coordinate system"))
        faces = tuple(self.faces)
        if any(not isinstance(face, FaceInstanceAnnotation) for face in faces):
            raise TypeError("faces must contain only FaceInstanceAnnotation values")
        face_ids = [face.face_id for face in faces]
        if len(face_ids) != len(set(face_ids)):
            raise AnnotationError("duplicate face_id values")
        for face in faces:
            _validate_box(face.box, self.image_width, self.image_height, "face box")
            for landmark in face.landmarks:
                point = landmark.point
                if not (0.0 <= point.x < self.image_width and 0.0 <= point.y < self.image_height):
                    raise AnnotationError(f"landmark {point.name} lies outside image dimensions")
            for region in face.regions:
                _validate_box(region.box, self.image_width, self.image_height, "facial-region box")
        object.__setattr__(self, "faces", faces)
        if self.supersedes_annotation_id is not None:
            object.__setattr__(self, "supersedes_annotation_id", _text(self.supersedes_annotation_id, "supersedes_annotation_id"))
            if self.supersedes_annotation_id == self.annotation_id:
                raise AnnotationError("an annotation cannot supersede itself")
            if self.provenance is not AnnotationProvenance.HUMAN:
                raise AnnotationError("a superseding correction must have human provenance")
        if self.status in (AnnotationStatus.REVIEWED, AnnotationStatus.ACCEPTED, AnnotationStatus.REJECTED):
            if self.reviewed_by is None:
                raise AnnotationError("reviewed, accepted, and rejected annotations require reviewed_by")
        if self.reviewed_by is not None:
            object.__setattr__(self, "reviewed_by", _text(self.reviewed_by, "reviewed_by"))

    def to_dict(self) -> dict[str, object]:
        return {
            "schema_version": self.schema_version,
            "annotation_id": self.annotation_id,
            "image_id": self.image_id,
            "image_dimensions": {"width": self.image_width, "height": self.image_height},
            "coordinate_system": self.coordinate_system.value,
            "provenance": self.provenance.value,
            "status": self.status.value,
            "reviewed_by": self.reviewed_by,
            "supersedes_annotation_id": self.supersedes_annotation_id,
            "faces": [face.to_dict() for face in self.faces],
        }

    def to_json(self) -> str:
        return json.dumps(self.to_dict(), ensure_ascii=False, sort_keys=True, separators=(",", ":")) + "\n"

    @classmethod
    def from_json(cls, text: str) -> AnnotationDocument:
        try:
            data = json.loads(text)
        except (TypeError, json.JSONDecodeError) as exc:
            raise AnnotationError("annotation is not valid JSON") from exc
        if not isinstance(data, dict):
            raise AnnotationError("annotation root must be an object")
        version = data.get("schema_version")
        if isinstance(version, bool) or not isinstance(version, int) or version != CURRENT_ANNOTATION_SCHEMA_VERSION:
            raise AnnotationError(f"unsupported annotation schema_version: {version}")
        dimensions = _object(data.get("image_dimensions"), "image_dimensions")
        raw_faces = _array(data.get("faces"), "faces")
        faces = tuple(_face_from_dict(face) for face in raw_faces)
        return cls(
            annotation_id=data.get("annotation_id"),
            image_id=data.get("image_id"),
            image_width=dimensions.get("width"),
            image_height=dimensions.get("height"),
            faces=faces,
            provenance=_enum(data.get("provenance"), AnnotationProvenance, "provenance"),
            status=_enum(data.get("status"), AnnotationStatus, "annotation status"),
            coordinate_system=_enum(data.get("coordinate_system"), CoordinateSystem, "coordinate system"),
            supersedes_annotation_id=data.get("supersedes_annotation_id"),
            reviewed_by=data.get("reviewed_by"),
            schema_version=version,
        )


def _validate_box(box: BoundingBox, width: int, height: int, field: str) -> None:
    if box.x + box.width > width or box.y + box.height > height:
        raise AnnotationError(f"{field} lies outside image dimensions")


def _object(value: object, field: str) -> Mapping[str, Any]:
    if not isinstance(value, Mapping):
        raise AnnotationError(f"{field} must be an object")
    return value


def _array(value: object, field: str) -> Sequence[Any]:
    if not isinstance(value, list):
        raise AnnotationError(f"{field} must be an array")
    return value


def _box_from_dict(value: object) -> BoundingBox:
    box = _object(value, "box")
    try:
        return BoundingBox(box["x"], box["y"], box["width"], box["height"])
    except KeyError as exc:
        raise AnnotationError("box is missing a required coordinate") from exc


def _face_from_dict(value: object) -> FaceInstanceAnnotation:
    face = _object(value, "face")
    raw_landmarks = _array(face.get("landmarks"), "landmarks")
    landmarks = []
    for item in raw_landmarks:
        landmark = _object(item, "landmark")
        try:
            point = FaceLandmark(landmark["name"], landmark["x"], landmark["y"], landmark.get("confidence"))
            landmarks.append(LandmarkAnnotation(point, _enum(landmark.get("visibility"), LandmarkVisibility, "landmark visibility")))
        except KeyError as exc:
            raise AnnotationError("landmark is missing a required field") from exc
    raw_regions = _array(face.get("regions"), "regions")
    regions = []
    for item in raw_regions:
        region = _object(item, "region")
        try:
            regions.append(FacialRegionParse(
                face["face_id"],
                _enum(region.get("region"), FacialRegion, "facial region"),
                _box_from_dict(region.get("box")),
                region.get("confidence"),
            ))
        except KeyError as exc:
            raise AnnotationError("region is missing a required field") from exc
    try:
        return FaceInstanceAnnotation(face["face_id"], _box_from_dict(face.get("box")), tuple(landmarks), tuple(regions))
    except KeyError as exc:
        raise AnnotationError("face is missing a required field") from exc
```

<!-- END SOURCE: face_analysis/annotations.py -->

---

<a id="file-9-face-analysis-dataset-inventory-py"></a>
## File 9: `face_analysis/dataset_inventory.py`

<!-- BEGIN SOURCE: face_analysis/dataset_inventory.py | SHA-256: da4c0c4e54664c169d203d3e40e4b862ad67cbed7159511c48e15200e2ba1ee6 | SIZE: 8825 bytes -->

```python
"""Opt-in local-only inventory for the owner-specified benchmark directory.

Running this module reads only the explicitly supplied ``input/benchmark 3``
tree, computes local file hashes and image dimensions, and writes private JSON
artifacts under LOCALAPPDATA. It does not run facial analysis or alter images.
"""

from __future__ import annotations

import argparse
from dataclasses import dataclass
from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path
import sys
import sys
from typing import Sequence

from .dataset_manifest import (
    AcquisitionClass,
    DatasetDefaults,
    DatasetManifest,
    ImageRecord,
    PermissionState,
    ProcessingEligibility,
    stable_image_id,
)
from .input_validation import FaceAnalysisInputError, SUPPORTED_IMAGE_SUFFIXES, validate_image_path


@dataclass(frozen=True)
class InventoryIssue:
    relative_path: str
    category: str
    error_type: str | None = None

    def to_dict(self) -> dict[str, str | None]:
        return {
            "relative_path": self.relative_path,
            "category": self.category,
            "error_type": self.error_type,
        }


@dataclass(frozen=True)
class InventoryBuild:
    manifest: DatasetManifest
    unreadable: tuple[InventoryIssue, ...]
    unrecognized: tuple[InventoryIssue, ...]


def _sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def build_inventory(
    directory: str | Path,
    *,
    dataset_id: str,
    role: str,
    acquisition_class: AcquisitionClass = AcquisitionClass.OWNER_SUPPLIED,
) -> InventoryBuild:
    """Read the supplied directory tree without writing or modifying inputs."""
    root = Path(directory).expanduser().resolve(strict=True)
    if not root.is_dir():
        raise NotADirectoryError("inventory input must be a directory")
    records: list[ImageRecord] = []
    unreadable: list[InventoryIssue] = []
    unrecognized: list[InventoryIssue] = []
    paths: list[Path] = []

    def record_walk_error(error: OSError) -> None:
        error_path = Path(error.filename) if error.filename else root
        try:
            relative_error_path = error_path.relative_to(root).as_posix()
        except ValueError:
            relative_error_path = "."
        unreadable.append(InventoryIssue(relative_error_path, "unreadable_directory", type(error).__name__))

    for current, directories, filenames in os.walk(root, followlinks=False, onerror=record_walk_error):
        current_path = Path(current)
        blocked_directories = []
        for directory_name in directories:
            child = current_path / directory_name
            is_junction = getattr(child, "is_junction", lambda: False)()
            if child.is_symlink() or is_junction:
                blocked_directories.append(directory_name)
                category = "junction_directory_not_followed" if is_junction else "symlink_directory_not_followed"
                unrecognized.append(InventoryIssue(child.relative_to(root).as_posix(), category))
        directories[:] = [name for name in directories if name not in blocked_directories]
        for filename in filenames:
            path = current_path / filename
            if path.is_symlink():
                unrecognized.append(InventoryIssue(path.relative_to(root).as_posix(), "symlink_file_not_followed"))
            else:
                paths.append(path)
    for path in sorted(paths, key=lambda item: item.relative_to(root).as_posix()):
        relative_path = path.relative_to(root).as_posix()
        if path.suffix.lower() not in SUPPORTED_IMAGE_SUFFIXES:
            unrecognized.append(InventoryIssue(relative_path, "unsupported_filename_suffix"))
            continue
        try:
            before = path.stat()
            metadata = validate_image_path(
                path,
                max_width=sys.maxsize,
                max_height=sys.maxsize,
                max_file_bytes=sys.maxsize,
            )
            digest = _sha256_file(path)
            after = path.stat()
            if (before.st_size, before.st_mtime_ns) != (after.st_size, after.st_mtime_ns):
                unreadable.append(InventoryIssue(relative_path, "changed_during_inventory"))
                continue
            records.append(ImageRecord(
                image_id=stable_image_id(dataset_id, relative_path),
                relative_path=relative_path,
                sha256=digest,
                acquisition_class=acquisition_class,
                permission_state=PermissionState.UNKNOWN,
                permission_scope=None,
                restrictions=(),
                eligibility=ProcessingEligibility.UNKNOWN,
                image_format=metadata.image_format,
                width=metadata.width,
                height=metadata.height,
            ))
        except (OSError, RuntimeError, FaceAnalysisInputError, ValueError) as exc:
            unreadable.append(InventoryIssue(relative_path, "unreadable_or_invalid_image", type(exc).__name__))
    manifest = DatasetManifest(
        dataset_id=dataset_id,
        role=role,
        defaults=DatasetDefaults(
            acquisition_class=acquisition_class,
            permission_state=PermissionState.UNKNOWN,
            permission_scope=None,
            restrictions=(),
        ),
        records=tuple(records),
    )
    return InventoryBuild(manifest, tuple(unreadable), tuple(unrecognized))


def _write_new_file(path: Path, text: str) -> None:
    with path.open("x", encoding="utf-8", newline="\n") as stream:
        stream.write(text)


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Inventory only the explicitly approved input/benchmark 3 directory; no inference is run."
    )
    parser.add_argument("--directory", required=True, help="must resolve exactly to this checkout's input/benchmark 3")
    parser.add_argument("--dataset-id", required=True)
    parser.add_argument("--role", required=True)
    args = parser.parse_args(argv)

    project_root = Path(__file__).resolve().parents[1]
    expected_lexical = project_root / "input" / "benchmark 3"
    for component in (project_root / "input", expected_lexical):
        if component.is_symlink() or getattr(component, "is_junction", lambda: False)():
            parser.error("the approved benchmark directory must not be a symlink or junction")
    expected = expected_lexical.resolve(strict=False)
    supplied = Path(args.directory).expanduser().resolve(strict=True)
    if supplied != expected:
        parser.error("--directory must resolve exactly to input/benchmark 3 in this project")
    local_app_data = os.environ.get("LOCALAPPDATA")
    if not local_app_data:
        parser.error("LOCALAPPDATA is not set; no output was written")
    private_root = Path(local_app_data).resolve()
    output_root = private_root / "AI-PHOTO-STUDIO-PRIVATE" / "COUNCIL-033"
    resolved_output = output_root.resolve(strict=False)
    if not resolved_output.is_relative_to(private_root):
        parser.error("private output directory must remain under LOCALAPPDATA")

    result = build_inventory(
        supplied,
        dataset_id=args.dataset_id,
        role=args.role,
        acquisition_class=AcquisitionClass.OWNER_SUPPLIED,
    )
    output_root.mkdir(parents=True, exist_ok=True)
    run_stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%fZ")
    manifest_path = output_root / f"dataset-manifest-{run_stamp}.json"
    report_path = output_root / f"inventory-report-{run_stamp}.json"
    report = {
        "schema_version": 1,
        "dataset_id": args.dataset_id,
        "inventory_record_count": len(result.manifest.records),
        "unreadable": [item.to_dict() for item in result.unreadable],
        "unrecognized": [item.to_dict() for item in result.unrecognized],
        "note": "permission and eligibility are unknown for every inventoried image; review records individually",
    }
    try:
        _write_new_file(manifest_path, result.manifest.to_json())
        _write_new_file(report_path, json.dumps(report, ensure_ascii=False, sort_keys=True, separators=(",", ":")) + "\n")
    except FileExistsError:
        print("Inventory output name collision; no existing output was overwritten.", file=sys.stderr)
        return 2
    print(
        "Inventory complete: "
        f"records={len(result.manifest.records)} "
        f"unreadable={len(result.unreadable)} "
        f"unrecognized={len(result.unrecognized)}; "
        "outputs are local under the restricted COUNCIL-033 directory."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
```

<!-- END SOURCE: face_analysis/dataset_inventory.py -->

---

<a id="file-10-face-analysis-dataset-manifest-py"></a>
## File 10: `face_analysis/dataset_manifest.py`

<!-- BEGIN SOURCE: face_analysis/dataset_manifest.py | SHA-256: 11e22ff8203cd3577179019f862721f65d951e246756cf439c12a8acf7ecef8b | SIZE: 14195 bytes -->

```python
"""Versioned, model-independent dataset inventory and permission records.

Dataset defaults are descriptive only. They are never inherited by image
records: each image must carry explicit permission and eligibility values.
Unknown permission is not approval, and folder membership conveys no rights.
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timezone
from enum import Enum
import hashlib
import json
import re
from pathlib import PurePosixPath
from typing import Any, Mapping, Sequence


CURRENT_MANIFEST_SCHEMA_VERSION = 1
_SHA256_RE = re.compile(r"^[0-9a-fA-F]{64}$")


class DatasetManifestError(ValueError):
    """Raised when a dataset manifest is malformed or internally inconsistent."""


class AcquisitionClass(str, Enum):
    OWNER_SUPPLIED = "owner_supplied"
    UNSPLASH_LITE = "unsplash_lite"
    UNSPLASH_FULL = "unsplash_full"
    MIT_ADOBE_FIVEK = "mit_adobe_fivek"
    EXISTING_POC = "existing_poc"
    SYNTHETIC = "synthetic"
    OTHER = "other"
    UNKNOWN = "unknown"


class PermissionState(str, Enum):
    UNKNOWN = "unknown"
    PENDING_REVIEW = "pending_review"
    APPROVED = "approved"
    EXCLUDED = "excluded"


class ProcessingEligibility(str, Enum):
    UNKNOWN = "unknown"
    ELIGIBLE = "eligible"
    INELIGIBLE = "ineligible"


def _nonempty(value: object, field: str) -> str:
    if not isinstance(value, str):
        raise TypeError(f"{field} must be a string")
    if not value.strip():
        raise DatasetManifestError(f"{field} must not be empty")
    return value


def _enum(value: object, enum_type: type[Enum], field: str) -> Enum:
    if isinstance(value, enum_type):
        return value
    if not isinstance(value, str):
        raise TypeError(f"{field} must be a string")
    try:
        return enum_type(value)
    except ValueError as exc:
        choices = ", ".join(item.value for item in enum_type)
        raise DatasetManifestError(f"invalid {field}; expected one of: {choices}") from exc


def _relative_path(value: object) -> str:
    path_text = _nonempty(value, "relative_path")
    if "\\" in path_text or path_text.startswith("/") or ":" in path_text:
        raise DatasetManifestError("relative_path must be a relative POSIX path")
    path = PurePosixPath(path_text)
    if not path.parts or any(part in ("", ".", "..") for part in path.parts):
        raise DatasetManifestError("relative_path contains an invalid path segment")
    return path.as_posix()


def stable_image_id(dataset_id: str, relative_path: str) -> str:
    """Return a stable ID derived from dataset identity and normalized relative path."""
    dataset_id = _nonempty(dataset_id, "dataset_id")
    relative_path = _relative_path(relative_path)
    key = f"{dataset_id}\0{relative_path}".encode("utf-8")
    return "img-" + hashlib.sha256(key).hexdigest()


@dataclass(frozen=True)
class DatasetDefaults:
    """Dataset-level descriptive defaults; image records do not inherit them."""

    acquisition_class: AcquisitionClass = AcquisitionClass.UNKNOWN
    permission_state: PermissionState = PermissionState.UNKNOWN
    permission_scope: str | None = None
    restrictions: tuple[str, ...] = ()

    def __post_init__(self) -> None:
        object.__setattr__(self, "acquisition_class", _enum(
            self.acquisition_class, AcquisitionClass, "default acquisition_class"
        ))
        object.__setattr__(self, "permission_state", _enum(
            self.permission_state, PermissionState, "default permission_state"
        ))
        if self.permission_scope is not None:
            object.__setattr__(self, "permission_scope", _nonempty(self.permission_scope, "default permission_scope"))
        object.__setattr__(self, "restrictions", _string_tuple(self.restrictions, "default restrictions"))


@dataclass(frozen=True)
class ImageRecord:
    image_id: str
    relative_path: str
    sha256: str
    acquisition_class: AcquisitionClass
    permission_state: PermissionState
    permission_scope: str | None
    restrictions: tuple[str, ...]
    eligibility: ProcessingEligibility
    image_format: str | None = None
    width: int | None = None
    height: int | None = None
    capture_time_utc: str | None = None

    def __post_init__(self) -> None:
        object.__setattr__(self, "image_id", _nonempty(self.image_id, "image_id"))
        object.__setattr__(self, "relative_path", _relative_path(self.relative_path))
        if not isinstance(self.sha256, str) or not _SHA256_RE.fullmatch(self.sha256):
            raise DatasetManifestError("sha256 must be exactly 64 hexadecimal characters")
        object.__setattr__(self, "sha256", self.sha256.lower())
        object.__setattr__(self, "acquisition_class", _enum(
            self.acquisition_class, AcquisitionClass, "acquisition_class"
        ))
        object.__setattr__(self, "permission_state", _enum(
            self.permission_state, PermissionState, "permission_state"
        ))
        object.__setattr__(self, "eligibility", _enum(
            self.eligibility, ProcessingEligibility, "eligibility"
        ))
        if self.permission_scope is not None:
            object.__setattr__(self, "permission_scope", _nonempty(self.permission_scope, "permission_scope"))
        object.__setattr__(self, "restrictions", _string_tuple(self.restrictions, "restrictions"))
        if (self.width is None) != (self.height is None):
            raise DatasetManifestError("width and height must both be present or both be absent")
        if self.width is not None:
            for field, value in (("width", self.width), ("height", self.height)):
                if isinstance(value, bool) or not isinstance(value, int) or value <= 0:
                    raise DatasetManifestError(f"{field} must be a positive integer")
        if self.image_format is not None:
            object.__setattr__(self, "image_format", _nonempty(self.image_format, "image_format").upper())
        if self.capture_time_utc is not None:
            value = _nonempty(self.capture_time_utc, "capture_time_utc")
            if not value.endswith("Z"):
                raise DatasetManifestError("capture_time_utc must use the UTC Z suffix")
            try:
                parsed_time = datetime.fromisoformat(value[:-1] + "+00:00")
            except ValueError as exc:
                raise DatasetManifestError("capture_time_utc must be an ISO 8601 timestamp") from exc
            if parsed_time.utcoffset() != timezone.utc.utcoffset(parsed_time):
                raise DatasetManifestError("capture_time_utc must be UTC")
        if self.permission_state is PermissionState.APPROVED and self.permission_scope is None:
            raise DatasetManifestError("approved permission requires an explicit permission_scope")
        if self.eligibility is ProcessingEligibility.ELIGIBLE:
            if self.permission_state is not PermissionState.APPROVED or self.permission_scope is None:
                raise DatasetManifestError("eligible records require approved permission and an explicit scope")
        if self.permission_state is PermissionState.EXCLUDED and self.eligibility is not ProcessingEligibility.INELIGIBLE:
            raise DatasetManifestError("excluded records must have ineligible processing status")

    def to_dict(self) -> dict[str, object]:
        return {
            "image_id": self.image_id,
            "relative_path": self.relative_path,
            "sha256": self.sha256,
            "acquisition_class": self.acquisition_class.value,
            "permission": {
                "state": self.permission_state.value,
                "scope": self.permission_scope,
                "restrictions": list(self.restrictions),
            },
            "eligibility": self.eligibility.value,
            "image_format": self.image_format,
            "dimensions": None if self.width is None else {"width": self.width, "height": self.height},
            "capture_time_utc": self.capture_time_utc,
        }


@dataclass(frozen=True)
class DatasetManifest:
    dataset_id: str
    role: str
    defaults: DatasetDefaults
    records: tuple[ImageRecord, ...]
    schema_version: int = CURRENT_MANIFEST_SCHEMA_VERSION

    def __post_init__(self) -> None:
        if (isinstance(self.schema_version, bool) or not isinstance(self.schema_version, int)
                or self.schema_version != CURRENT_MANIFEST_SCHEMA_VERSION):
            raise DatasetManifestError(f"unsupported manifest schema_version: {self.schema_version}")
        object.__setattr__(self, "dataset_id", _nonempty(self.dataset_id, "dataset_id"))
        object.__setattr__(self, "role", _nonempty(self.role, "role"))
        if not isinstance(self.defaults, DatasetDefaults):
            raise TypeError("defaults must be a DatasetDefaults instance")
        records = tuple(self.records)
        if any(not isinstance(record, ImageRecord) for record in records):
            raise TypeError("records must contain only ImageRecord instances")
        ids = [record.image_id for record in records]
        paths = [record.relative_path for record in records]
        if len(ids) != len(set(ids)):
            raise DatasetManifestError("duplicate image_id values")
        if len(paths) != len(set(paths)):
            raise DatasetManifestError("duplicate relative_path values")
        for record in records:
            if record.image_id != stable_image_id(self.dataset_id, record.relative_path):
                raise DatasetManifestError(f"image_id does not match stable ID for relative_path {record.relative_path}")
        object.__setattr__(self, "records", records)

    def to_dict(self) -> dict[str, object]:
        return {
            "schema_version": self.schema_version,
            "dataset": {
                "dataset_id": self.dataset_id,
                "role": self.role,
                "defaults": {
                    "acquisition_class": self.defaults.acquisition_class.value,
                    "permission": {
                        "state": self.defaults.permission_state.value,
                        "scope": self.defaults.permission_scope,
                        "restrictions": list(self.defaults.restrictions),
                    },
                    "note": "descriptive only; defaults are not inherited by image records",
                },
            },
            "records": [record.to_dict() for record in self.records],
        }

    def to_json(self) -> str:
        """Serialize deterministically as UTF-8-compatible compact JSON plus newline."""
        return json.dumps(self.to_dict(), ensure_ascii=False, sort_keys=True, separators=(",", ":")) + "\n"

    @classmethod
    def from_json(cls, text: str) -> DatasetManifest:
        try:
            data = json.loads(text)
        except (TypeError, json.JSONDecodeError) as exc:
            raise DatasetManifestError("manifest is not valid JSON") from exc
        if not isinstance(data, dict):
            raise DatasetManifestError("manifest root must be an object")
        if (isinstance(data.get("schema_version"), bool)
                or not isinstance(data.get("schema_version"), int)
                or data.get("schema_version") != CURRENT_MANIFEST_SCHEMA_VERSION):
            raise DatasetManifestError(f"unsupported manifest schema_version: {data.get('schema_version')}")
        dataset = _mapping(data.get("dataset"), "dataset")
        defaults_data = _mapping(dataset.get("defaults"), "dataset.defaults")
        default_permission = _mapping(defaults_data.get("permission"), "dataset.defaults.permission")
        defaults = DatasetDefaults(
            acquisition_class=_enum(defaults_data.get("acquisition_class"), AcquisitionClass, "default acquisition_class"),
            permission_state=_enum(default_permission.get("state"), PermissionState, "default permission state"),
            permission_scope=default_permission.get("scope"),
            restrictions=_sequence(default_permission.get("restrictions"), "default restrictions"),
        )
        raw_records = _sequence(data.get("records"), "records")
        records = tuple(_record_from_dict(item) for item in raw_records)
        return cls(dataset.get("dataset_id"), dataset.get("role"), defaults, records, data.get("schema_version"))


def _string_tuple(value: object, field: str) -> tuple[str, ...]:
    if not isinstance(value, (list, tuple)):
        raise TypeError(f"{field} must be a sequence of strings")
    items = tuple(_nonempty(item, field) for item in value)
    return items


def _mapping(value: object, field: str) -> Mapping[str, Any]:
    if not isinstance(value, Mapping):
        raise DatasetManifestError(f"{field} must be an object")
    if any(not isinstance(key, str) for key in value):
        raise DatasetManifestError(f"{field} keys must be strings")
    return value


def _sequence(value: object, field: str) -> Sequence[Any]:
    if not isinstance(value, (list, tuple)):
        raise DatasetManifestError(f"{field} must be an array")
    return value


def _record_from_dict(value: object) -> ImageRecord:
    record = _mapping(value, "record")
    permission = _mapping(record.get("permission"), "record.permission")
    dimensions = record.get("dimensions")
    if dimensions is None:
        width = height = None
    else:
        dimensions = _mapping(dimensions, "record.dimensions")
        width, height = dimensions.get("width"), dimensions.get("height")
    return ImageRecord(
        image_id=record.get("image_id"),
        relative_path=record.get("relative_path"),
        sha256=record.get("sha256"),
        acquisition_class=_enum(record.get("acquisition_class"), AcquisitionClass, "acquisition_class"),
        permission_state=_enum(permission.get("state"), PermissionState, "permission state"),
        permission_scope=permission.get("scope"),
        restrictions=_sequence(permission.get("restrictions"), "record restrictions"),
        eligibility=_enum(record.get("eligibility"), ProcessingEligibility, "eligibility"),
        image_format=record.get("image_format"),
        width=width,
        height=height,
        capture_time_utc=record.get("capture_time_utc"),
    )
```

<!-- END SOURCE: face_analysis/dataset_manifest.py -->

---

<a id="file-11-tests-test-face-analysis-foundation-py"></a>
## File 11: `tests/test_face_analysis_foundation.py`

<!-- BEGIN SOURCE: tests/test_face_analysis_foundation.py | SHA-256: 38a5c57215c66cd64dce95a42513c8b5cd3d616a43baf66c6c8ef745a56bb020 | SIZE: 12263 bytes -->

```python
import tempfile
import unittest
from unittest.mock import patch
from pathlib import Path

from PIL import Image

from face_analysis.contracts import (
    BoundingBox,
    FaceDetection,
    FaceAnalysisRequest,
    FaceAnalysisResult,
    FaceLandmark,
    FacialRegion,
    FacialRegionParse,
)
from face_analysis.input_validation import (
    FaceAnalysisInputError,
    validate_image_path,
)
from face_analysis.pipeline import FaceAnalysisPipeline


class FakeDetector:
    def detect(self, request):
        return (
            FaceDetection(
                face_id="face-1",
                box=BoundingBox(10, 10, 100, 100),
                confidence=0.99,
            ),
        )


class FakeLandmarks:
    def detect_landmarks(self, request, detections):
        return ((),)


class FakeRegionParser:
    def parse_regions(self, request, detections, landmarks):
        return ()


class FaceAnalysisFoundationTests(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.root = Path(self.temp_dir.name)

    def tearDown(self):
        self.temp_dir.cleanup()

    def make_synthetic_jpeg(self, name="synthetic.jpg"):
        path = self.root / name
        Image.new("RGB", (640, 480), (73, 109, 137)).save(path, format="JPEG")
        return path

    def test_validates_synthetic_image_without_modifying_it(self):
        path = self.make_synthetic_jpeg()
        before = path.read_bytes()

        metadata = validate_image_path(path)

        self.assertEqual(metadata.width, 640)
        self.assertEqual(metadata.height, 480)
        self.assertEqual(metadata.image_format, "JPEG")
        self.assertEqual(path.read_bytes(), before)

    def test_rejects_missing_file(self):
        with self.assertRaises(FaceAnalysisInputError):
            validate_image_path(self.root / "missing.jpg")

    def test_rejects_empty_file_and_file_above_limit(self):
        empty = self.root / "empty.jpg"
        empty.write_bytes(b"")
        with self.assertRaisesRegex(FaceAnalysisInputError, "empty"):
            validate_image_path(empty)

        path = self.make_synthetic_jpeg()
        with self.assertRaisesRegex(FaceAnalysisInputError, "maximum size"):
            validate_image_path(path, max_file_bytes=1)

    def test_rejects_directory_and_invalid_direct_path_argument(self):
        with self.assertRaisesRegex(FaceAnalysisInputError, "regular file"):
            validate_image_path(self.root)
        with self.assertRaises(TypeError):
            validate_image_path(None)

    def test_rejects_unsupported_extension(self):
        path = self.root / "synthetic.txt"
        path.write_text("synthetic", encoding="utf-8")

        with self.assertRaises(FaceAnalysisInputError):
            validate_image_path(path)

    def test_rejects_invalid_image(self):
        path = self.root / "invalid.jpg"
        path.write_bytes(b"not an image")

        with self.assertRaises(FaceAnalysisInputError):
            validate_image_path(path)

    def test_rejects_mismatched_image_suffix(self):
        path = self.root / "synthetic.jpg"
        Image.new("RGB", (16, 12), (1, 2, 3)).save(path, format="PNG")

        with self.assertRaisesRegex(FaceAnalysisInputError, "does not match"):
            validate_image_path(path)

    def test_wraps_permission_error_from_path_checks(self):
        with patch("pathlib.Path.exists", side_effect=PermissionError("denied")):
            with self.assertRaisesRegex(FaceAnalysisInputError, "denied"):
                validate_image_path(self.root / "synthetic.jpg")

    def test_wraps_filesystem_error_from_file_access(self):
        path = self.make_synthetic_jpeg()
        with patch("face_analysis.input_validation.Image.open", side_effect=OSError("device error")):
            with self.assertRaisesRegex(FaceAnalysisInputError, "device error"):
                validate_image_path(path)

    def test_wraps_filesystem_error_from_stat(self):
        path = self.make_synthetic_jpeg()
        with patch("pathlib.Path.stat", side_effect=OSError("stat failed")):
            with self.assertRaisesRegex(FaceAnalysisInputError, "stat failed"):
                validate_image_path(path)

    def test_normalizes_expanduser_and_resolve_failures(self):
        with patch("pathlib.Path.expanduser", side_effect=RuntimeError("home unavailable")):
            with self.assertRaisesRegex(FaceAnalysisInputError, "home unavailable") as caught:
                validate_image_path("~/synthetic.jpg")
            self.assertIsInstance(caught.exception.__cause__, RuntimeError)

        path = self.make_synthetic_jpeg()
        with patch("pathlib.Path.resolve", side_effect=OSError("resolve failed")):
            with self.assertRaisesRegex(FaceAnalysisInputError, "resolve failed") as caught:
                validate_image_path(path)
            self.assertIsInstance(caught.exception.__cause__, OSError)

    def test_rejects_dimensions_above_limit(self):
        path = self.make_synthetic_jpeg()
        with self.assertRaises(FaceAnalysisInputError):
            validate_image_path(path, max_width=32, max_height=32)

    def test_pipeline_separates_detection_landmarks_and_regions(self):
        path = self.make_synthetic_jpeg()
        pipeline = FaceAnalysisPipeline(
            FakeDetector(),
            FakeLandmarks(),
            FakeRegionParser(),
            provider_metadata={"test": "synthetic"},
        )

        result = pipeline.analyze(path, metadata={"fixture": "synthetic"})

        self.assertEqual(len(result.detections), 1)
        self.assertEqual(result.detections[0].face_id, "face-1")
        self.assertEqual(result.landmarks, ((),))
        self.assertEqual(result.regions, ())
        self.assertEqual(result.provider_metadata["test"], "synthetic")
        self.assertEqual(result.request.metadata["fixture"], "synthetic")

    def test_pipeline_accepts_string_and_path_inputs(self):
        path = self.make_synthetic_jpeg()
        for source in (str(path), path):
            result = FaceAnalysisPipeline(
                FakeDetector(), FakeLandmarks(), FakeRegionParser()
            ).analyze(source)
            self.assertEqual(result.request.source_path, path.resolve())

    def test_contract_rejects_invalid_geometry_and_dimensions(self):
        for values in ((float("nan"), 0, 1, 1), (0, 0, float("inf"), 1), (-1, 0, 1, 1)):
            with self.subTest(values=values), self.assertRaises(ValueError):
                BoundingBox(*values)
        with self.assertRaises(ValueError):
            FaceLandmark("eye", float("nan"), 1)
        with self.assertRaises(ValueError):
            FaceAnalysisRequest(Path("image.jpg"), 0, 10, "JPEG", {})

    def test_zero_area_boxes_are_permitted(self):
        self.assertEqual(BoundingBox(0, 0, 0, 0).width, 0)

    def test_confidence_validation_is_consistent_across_contracts(self):
        factories = (
            lambda value: FaceLandmark("eye", 0, 0, value),
            lambda value: FaceDetection("face", BoundingBox(0, 0, 1, 1), value),
            lambda value: FacialRegionParse(
                "face", FacialRegion.NOSE, BoundingBox(0, 0, 1, 1), value
            ),
        )
        for factory in factories:
            for value in (True, False, "0.5", float("nan"), float("inf"), float("-inf"), -0.01, 1.01):
                with self.subTest(factory=factory, value=value):
                    with self.assertRaises((TypeError, ValueError)):
                        factory(value)
            self.assertEqual(factory(0.0).confidence, 0.0)
            self.assertEqual(factory(1.0).confidence, 1.0)

    def test_contract_rejects_invalid_identifiers_boxes_regions_and_request_types(self):
        for invalid in ("", None, 123):
            with self.subTest(identifier=invalid), self.assertRaises((TypeError, ValueError)):
                FaceLandmark(invalid, 0, 0)
            with self.subTest(face_id=invalid), self.assertRaises((TypeError, ValueError)):
                FaceDetection(invalid, BoundingBox(0, 0, 1, 1), 0.5)
            with self.subTest(region_face_id=invalid), self.assertRaises((TypeError, ValueError)):
                FacialRegionParse(invalid, FacialRegion.NOSE, BoundingBox(0, 0, 1, 1), 0.5)
        with self.assertRaises(TypeError):
            FaceDetection("face", (0, 0, 1, 1), 0.5)
        with self.assertRaises(TypeError):
            FacialRegionParse("face", "nose", BoundingBox(0, 0, 1, 1), 0.5)
        with self.assertRaises(TypeError):
            FacialRegionParse("face", FacialRegion.NOSE, None, 0.5)
        for path, image_format, metadata in (
            ("image.jpg", "JPEG", {}),
            (Path("image.jpg"), None, {}),
            (Path("image.jpg"), "JPEG", []),
        ):
            with self.subTest(path=path, image_format=image_format, metadata=metadata):
                with self.assertRaises((TypeError, ValueError)):
                    FaceAnalysisRequest(path, 10, 10, image_format, metadata)

    def test_public_string_contracts_distinguish_wrong_type_from_empty(self):
        for construct in (
            lambda value: FaceLandmark(value, 0, 0),
            lambda value: FaceDetection(value, BoundingBox(0, 0, 1, 1), 0.5),
            lambda value: FacialRegionParse(value, FacialRegion.NOSE, BoundingBox(0, 0, 1, 1), 0.5),
        ):
            with self.subTest(construct=construct), self.assertRaises(TypeError):
                construct(123)
            with self.subTest(construct=construct), self.assertRaises(ValueError):
                construct("")
        with self.assertRaises(TypeError):
            FaceAnalysisRequest(Path("image.jpg"), 1, 1, None, {})
        with self.assertRaises(ValueError):
            FaceAnalysisRequest(Path("image.jpg"), 1, 1, "", {})

    def test_contract_containers_are_defensively_immutable(self):
        metadata = {"source": "synthetic"}
        request = FaceAnalysisRequest(Path("image.jpg"), 10, 10, "JPEG", metadata)
        metadata["source"] = "changed"
        self.assertEqual(request.metadata["source"], "synthetic")
        with self.assertRaises(TypeError):
            request.metadata["source"] = "changed"
        nested = {"items": ["original"]}
        deep_request = FaceAnalysisRequest(Path("image.jpg"), 10, 10, "JPEG", nested)
        nested["items"].append("changed")
        self.assertEqual(deep_request.metadata["items"], ("original",))

        detections = [FaceDetection("face-1", BoundingBox(0, 0, 1, 1), 1)]
        landmarks = [[FaceLandmark("eye", 0.5, 0.5)]]
        provider_metadata = {"provider": "synthetic"}
        result = FaceAnalysisResult(request, detections, landmarks, [], provider_metadata)
        detections.clear()
        landmarks[0].clear()
        provider_metadata["provider"] = "changed"
        self.assertEqual(len(result.detections), 1)
        self.assertEqual(len(result.landmarks[0]), 1)
        self.assertEqual(result.provider_metadata["provider"], "synthetic")
        with self.assertRaises(TypeError):
            result.provider_metadata["provider"] = "changed"

    def test_pipeline_provider_metadata_is_recursively_immutable(self):
        provider_metadata = {"provider": {"labels": ["synthetic"]}}
        pipeline = FaceAnalysisPipeline(
            FakeDetector(), FakeLandmarks(), FakeRegionParser(),
            provider_metadata=provider_metadata,
        )
        provider_metadata["provider"]["labels"].append("changed")
        self.assertEqual(pipeline.provider_metadata["provider"]["labels"], ("synthetic",))
        with self.assertRaises(TypeError):
            pipeline.provider_metadata["provider"]["name"] = "changed"

    def test_contract_rejects_invalid_confidence(self):
        with self.assertRaises(ValueError):
            FaceDetection(
                face_id="face-1",
                box=BoundingBox(0, 0, 10, 10),
                confidence=1.5,
            )


if __name__ == "__main__":
    unittest.main()
```

<!-- END SOURCE: tests/test_face_analysis_foundation.py -->

---

<a id="file-12-tests-test-face-analysis-dataset-py"></a>
## File 12: `tests/test_face_analysis_dataset.py`

<!-- BEGIN SOURCE: tests/test_face_analysis_dataset.py | SHA-256: b2a5f2373480bd5e9a6d0dc894354912463d94ace13b348c3449184eb2e3c259 | SIZE: 13854 bytes -->

```python
import copy
import hashlib
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from PIL import Image

from face_analysis.annotations import (
    AnnotationDocument,
    AnnotationError,
    AnnotationProvenance,
    AnnotationStatus,
    CoordinateSystem,
    FaceInstanceAnnotation,
    LandmarkAnnotation,
    LandmarkVisibility,
)
from face_analysis.contracts import BoundingBox, FaceLandmark, FacialRegion, FacialRegionParse
from face_analysis.dataset_inventory import build_inventory
from face_analysis.dataset_manifest import (
    AcquisitionClass,
    DatasetDefaults,
    DatasetManifest,
    DatasetManifestError,
    ImageRecord,
    PermissionState,
    ProcessingEligibility,
    stable_image_id,
)


def image_record(
    dataset_id="synthetic-set",
    relative_path="fixture.jpg",
    *,
    permission_state=PermissionState.UNKNOWN,
    permission_scope=None,
    eligibility=ProcessingEligibility.UNKNOWN,
    image_hash="a" * 64,
):
    return ImageRecord(
        image_id=stable_image_id(dataset_id, relative_path),
        relative_path=relative_path,
        sha256=image_hash,
        acquisition_class=AcquisitionClass.SYNTHETIC,
        permission_state=permission_state,
        permission_scope=permission_scope,
        restrictions=(),
        eligibility=eligibility,
        image_format="JPEG",
        width=8,
        height=6,
    )


def valid_annotation(**overrides):
    face = FaceInstanceAnnotation(
        "face-1",
        BoundingBox(0, 0, 8, 6),
        (LandmarkAnnotation(FaceLandmark("nose", 3, 2, 0.9), LandmarkVisibility.VISIBLE),),
        (FacialRegionParse("face-1", FacialRegion.NOSE, BoundingBox(2, 1, 2, 2), 0.8),),
    )
    values = {
        "annotation_id": "annotation-1",
        "image_id": "image-1",
        "image_width": 8,
        "image_height": 6,
        "faces": (face,),
        "provenance": AnnotationProvenance.SYNTHETIC,
        "status": AnnotationStatus.PENDING,
    }
    values.update(overrides)
    return AnnotationDocument(**values)


class DatasetManifestTests(unittest.TestCase):
    def test_stable_image_identifier_and_deterministic_serialization(self):
        first = image_record()
        same = image_record()
        other_path = image_record(relative_path="other.jpg")
        manifest = DatasetManifest(
            "synthetic-set", "synthetic fixtures", DatasetDefaults(), (first,)
        )
        self.assertEqual(first.image_id, same.image_id)
        self.assertNotEqual(first.image_id, other_path.image_id)
        serialized = manifest.to_json()
        self.assertEqual(serialized, manifest.to_json())
        self.assertEqual(DatasetManifest.from_json(serialized), manifest)

    def test_unknown_permission_is_not_eligible_and_excluded_is_ineligible(self):
        unknown = image_record()
        excluded = image_record(
            relative_path="excluded.jpg",
            permission_state=PermissionState.EXCLUDED,
            eligibility=ProcessingEligibility.INELIGIBLE,
        )
        manifest = DatasetManifest(
            "synthetic-set", "test", DatasetDefaults(), (unknown, excluded)
        )
        self.assertEqual(manifest.records[0].eligibility, ProcessingEligibility.UNKNOWN)
        self.assertEqual(manifest.records[1].eligibility, ProcessingEligibility.INELIGIBLE)
        with self.assertRaisesRegex(DatasetManifestError, "approved permission"):
            image_record(eligibility=ProcessingEligibility.ELIGIBLE)
        with self.assertRaisesRegex(DatasetManifestError, "excluded records"):
            image_record(
                permission_state=PermissionState.EXCLUDED,
                eligibility=ProcessingEligibility.UNKNOWN,
            )
        with self.assertRaisesRegex(DatasetManifestError, "invalid permission_state"):
            image_record(permission_state="cleared")

    def test_approved_scope_can_be_explicitly_eligible(self):
        record = image_record(
            permission_state=PermissionState.APPROVED,
            permission_scope="synthetic test only",
            eligibility=ProcessingEligibility.ELIGIBLE,
        )
        self.assertEqual(record.permission_scope, "synthetic test only")

    def test_manifest_rejects_duplicate_ids_and_paths(self):
        first = image_record()
        duplicate_id = ImageRecord(
            image_id=first.image_id,
            relative_path="different.jpg",
            sha256="b" * 64,
            acquisition_class=AcquisitionClass.SYNTHETIC,
            permission_state=PermissionState.UNKNOWN,
            permission_scope=None,
            restrictions=(),
            eligibility=ProcessingEligibility.UNKNOWN,
        )
        with self.assertRaisesRegex(DatasetManifestError, "duplicate image_id"):
            DatasetManifest("synthetic-set", "test", DatasetDefaults(), (first, duplicate_id))
        duplicate_path = ImageRecord(
            image_id="other-id",
            relative_path=first.relative_path,
            sha256="b" * 64,
            acquisition_class=AcquisitionClass.SYNTHETIC,
            permission_state=PermissionState.UNKNOWN,
            permission_scope=None,
            restrictions=(),
            eligibility=ProcessingEligibility.UNKNOWN,
        )
        with self.assertRaisesRegex(DatasetManifestError, "duplicate relative_path"):
            DatasetManifest("synthetic-set", "test", DatasetDefaults(), (first, duplicate_path))

    def test_manifest_rejects_malformed_hash_paths_and_dimensions(self):
        with self.assertRaisesRegex(DatasetManifestError, "64 hexadecimal"):
            image_record(image_hash="not-a-hash")
        with self.assertRaisesRegex(DatasetManifestError, "relative POSIX"):
            image_record(relative_path="..\\outside.jpg")
        with self.assertRaisesRegex(DatasetManifestError, "positive integer"):
            ImageRecord(
                image_id="id", relative_path="x.jpg", sha256="c" * 64,
                acquisition_class=AcquisitionClass.SYNTHETIC,
                permission_state=PermissionState.UNKNOWN, permission_scope=None,
                restrictions=(), eligibility=ProcessingEligibility.UNKNOWN, width=0, height=1,
            )

    def test_manifest_rejects_missing_fields_and_unsupported_versions(self):
        manifest = DatasetManifest("synthetic-set", "test", DatasetDefaults(), (image_record(),))
        data = json.loads(manifest.to_json())
        missing = copy.deepcopy(data)
        del missing["records"][0]["sha256"]
        with self.assertRaises((TypeError, DatasetManifestError)):
            DatasetManifest.from_json(json.dumps(missing))
        unsupported = copy.deepcopy(data)
        unsupported["schema_version"] = 2
        with self.assertRaisesRegex(DatasetManifestError, "unsupported"):
            DatasetManifest.from_json(json.dumps(unsupported))

    def test_manifest_keeps_defaults_distinct_from_per_image_permission(self):
        defaults = DatasetDefaults(
            acquisition_class=AcquisitionClass.OWNER_SUPPLIED,
            permission_state=PermissionState.APPROVED,
            permission_scope="dataset-level note only",
        )
        record = image_record()
        manifest = DatasetManifest("synthetic-set", "test", defaults, (record,))
        restored = DatasetManifest.from_json(manifest.to_json())
        self.assertEqual(restored.defaults.permission_state, PermissionState.APPROVED)
        self.assertEqual(restored.records[0].permission_state, PermissionState.UNKNOWN)
        self.assertIn("not inherited", manifest.to_json())


class AnnotationContractTests(unittest.TestCase):
    def test_valid_annotation_round_trips_with_faces_landmarks_and_regions(self):
        annotation = valid_annotation()
        restored = AnnotationDocument.from_json(annotation.to_json())
        self.assertEqual(restored, annotation)
        self.assertEqual(restored.coordinate_system, CoordinateSystem.PIXEL_CENTRE_V1)
        self.assertEqual(restored.faces[0].landmarks[0].visibility, LandmarkVisibility.VISIBLE)
        self.assertEqual(restored.faces[0].regions[0].region, FacialRegion.NOSE)

    def test_duplicate_and_missing_face_ids_are_rejected(self):
        with self.assertRaisesRegex(AnnotationError, "duplicate face_id"):
            valid_annotation(faces=(
                FaceInstanceAnnotation("same", BoundingBox(0, 0, 1, 1)),
                FaceInstanceAnnotation("same", BoundingBox(1, 1, 1, 1)),
            ))
        with self.assertRaises((AnnotationError, TypeError)):
            FaceInstanceAnnotation("", BoundingBox(0, 0, 1, 1))
        data = json.loads(valid_annotation().to_json())
        del data["faces"][0]["face_id"]
        with self.assertRaises((AnnotationError, TypeError)):
            AnnotationDocument.from_json(json.dumps(data))

    def test_invalid_coordinates_and_malformed_face_references_are_rejected(self):
        with self.assertRaisesRegex(AnnotationError, "outside image"):
            valid_annotation(faces=(FaceInstanceAnnotation(
                "face", BoundingBox(0, 0, 8, 6),
                (LandmarkAnnotation(FaceLandmark("nose", 8, 2), LandmarkVisibility.VISIBLE),),
            ),))
        with self.assertRaisesRegex(AnnotationError, "must match"):
            FaceInstanceAnnotation(
                "face", BoundingBox(0, 0, 8, 6), (),
                (FacialRegionParse("other", FacialRegion.NOSE, BoundingBox(0, 0, 1, 1), 0.5),),
            )

    def test_model_assisted_output_is_not_accepted_without_explicit_review(self):
        with self.assertRaisesRegex(AnnotationError, "require reviewed_by"):
            valid_annotation(provenance=AnnotationProvenance.MODEL_ASSISTED, status=AnnotationStatus.ACCEPTED)
        accepted = valid_annotation(
            provenance=AnnotationProvenance.MODEL_ASSISTED,
            status=AnnotationStatus.ACCEPTED,
            reviewed_by="synthetic-reviewer",
        )
        self.assertEqual(accepted.status, AnnotationStatus.ACCEPTED)

    def test_human_correction_is_a_separate_superseding_document(self):
        correction = valid_annotation(
            annotation_id="correction-1",
            provenance=AnnotationProvenance.HUMAN,
            status=AnnotationStatus.REVIEWED,
            reviewed_by="synthetic-reviewer",
            supersedes_annotation_id="model-prediction-1",
        )
        self.assertEqual(correction.supersedes_annotation_id, "model-prediction-1")
        with self.assertRaisesRegex(AnnotationError, "human provenance"):
            valid_annotation(
                supersedes_annotation_id="prediction-1",
                provenance=AnnotationProvenance.MODEL_ASSISTED,
            )

    def test_annotation_rejects_unsupported_version_and_invalid_review_state(self):
        data = json.loads(valid_annotation().to_json())
        data["schema_version"] = 5
        with self.assertRaisesRegex(AnnotationError, "unsupported"):
            AnnotationDocument.from_json(json.dumps(data))
        with self.assertRaisesRegex(AnnotationError, "reviewed_by"):
            valid_annotation(status=AnnotationStatus.REVIEWED)


class SyntheticInventoryTests(unittest.TestCase):
    def test_inventory_is_synthetic_read_only_and_leaves_permissions_unknown(self):
        with tempfile.TemporaryDirectory(prefix="council033-synthetic-") as directory:
            root = Path(directory)
            image_path = root / "fixture.jpg"
            Image.new("RGB", (12, 9), (4, 5, 6)).save(image_path, format="JPEG")
            before = hashlib.sha256(image_path.read_bytes()).hexdigest()
            built = build_inventory(
                root, dataset_id="synthetic-inventory", role="synthetic test fixture"
            )
            after = hashlib.sha256(image_path.read_bytes()).hexdigest()
            self.assertEqual(before, after)
            self.assertEqual(len(built.manifest.records), 1)
            record = built.manifest.records[0]
            self.assertEqual(record.width, 12)
            self.assertEqual(record.height, 9)
            self.assertEqual(record.permission_state, PermissionState.UNKNOWN)
            self.assertEqual(record.eligibility, ProcessingEligibility.UNKNOWN)
            self.assertEqual(built.unreadable, ())

    def test_inventory_reports_unreadable_and_unrecognized_files(self):
        with tempfile.TemporaryDirectory(prefix="council033-synthetic-issues-") as directory:
            root = Path(directory)
            (root / "broken.jpg").write_bytes(b"not an image")
            (root / "notes.txt").write_text("synthetic", encoding="utf-8")
            built = build_inventory(root, dataset_id="synthetic-issues", role="synthetic test")
            self.assertEqual(len(built.unreadable), 1)
            self.assertEqual(built.unreadable[0].relative_path, "broken.jpg")
            self.assertEqual(len(built.unrecognized), 1)
            self.assertEqual(built.unrecognized[0].relative_path, "notes.txt")
            self.assertEqual(built.manifest.records, ())

    def test_inventory_reports_directory_walk_errors(self):
        with tempfile.TemporaryDirectory(prefix="council033-synthetic-walk-") as directory:
            root = Path(directory)

            def failed_walk(top, *, followlinks, onerror):
                error = PermissionError(13, "synthetic denial", str(Path(top) / "blocked"))
                onerror(error)
                return iter(())

            with patch("face_analysis.dataset_inventory.os.walk", side_effect=failed_walk):
                built = build_inventory(root, dataset_id="synthetic-walk", role="synthetic test")
            self.assertEqual(len(built.unreadable), 1)
            self.assertEqual(built.unreadable[0].relative_path, "blocked")
            self.assertEqual(built.unreadable[0].category, "unreadable_directory")


if __name__ == "__main__":
    unittest.main()
```

<!-- END SOURCE: tests/test_face_analysis_dataset.py -->
