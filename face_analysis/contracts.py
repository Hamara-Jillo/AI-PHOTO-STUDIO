from dataclasses import asdict, dataclass
from enum import Enum
import math
from pathlib import Path
from types import MappingProxyType
from typing import Mapping, Protocol, Sequence


def _finite_number(value: object, field: str, *, minimum: float | None = None) -> None:
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise TypeError(f"{field} must be a number")
    if not math.isfinite(value) or (minimum is not None and value < minimum):
        raise ValueError(f"{field} must be finite and at least {minimum}")


def _freeze(value: object) -> object:
    if isinstance(value, Mapping):
        return MappingProxyType({key: _freeze(item) for key, item in value.items()})
    if isinstance(value, (list, tuple)):
        return tuple(_freeze(item) for item in value)
    if isinstance(value, (set, frozenset)):
        return frozenset(_freeze(item) for item in value)
    return value


@dataclass(frozen=True)
class BoundingBox:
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
        if not self.name:
            raise ValueError("Landmark name is required")
        _finite_number(self.x, "Landmark x")
        _finite_number(self.y, "Landmark y")
        if self.confidence is not None and not 0.0 <= self.confidence <= 1.0:
            raise ValueError("Landmark confidence must be between 0 and 1")


@dataclass(frozen=True)
class FaceDetection:
    face_id: str
    box: BoundingBox
    confidence: float

    def __post_init__(self) -> None:
        if not self.face_id:
            raise ValueError("Face ID is required")
        if not 0.0 <= self.confidence <= 1.0:
            raise ValueError("Detection confidence must be between 0 and 1")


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
        if not self.face_id:
            raise ValueError("Face ID is required")
        if not 0.0 <= self.confidence <= 1.0:
            raise ValueError("Region confidence must be between 0 and 1")


@dataclass(frozen=True)
class FaceAnalysisRequest:
    source_path: Path
    width: int
    height: int
    image_format: str
    metadata: Mapping[str, object]

    def __post_init__(self) -> None:
        for field in ("width", "height"):
            value = getattr(self, field)
            if isinstance(value, bool) or not isinstance(value, int) or value <= 0:
                raise ValueError(f"Image {field} must be a positive integer")
        object.__setattr__(self, "metadata", _freeze(self.metadata))


@dataclass(frozen=True)
class FaceAnalysisResult:
    request: FaceAnalysisRequest
    detections: Sequence[FaceDetection]
    landmarks: Sequence[Sequence[FaceLandmark]]
    regions: Sequence[FacialRegionParse]
    provider_metadata: Mapping[str, str]

    def __post_init__(self) -> None:
        object.__setattr__(self, "detections", tuple(self.detections))
        object.__setattr__(
            self, "landmarks", tuple(tuple(group) for group in self.landmarks)
        )
        object.__setattr__(self, "regions", tuple(self.regions))
        object.__setattr__(
            self, "provider_metadata", _freeze(self.provider_metadata)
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
