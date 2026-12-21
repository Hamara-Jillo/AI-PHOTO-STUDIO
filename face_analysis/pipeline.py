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
