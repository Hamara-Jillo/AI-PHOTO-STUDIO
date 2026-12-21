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
