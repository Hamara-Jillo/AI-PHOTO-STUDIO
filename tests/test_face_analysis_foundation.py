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

    def test_contract_rejects_invalid_confidence(self):
        with self.assertRaises(ValueError):
            FaceDetection(
                face_id="face-1",
                box=BoundingBox(0, 0, 10, 10),
                confidence=1.5,
            )


if __name__ == "__main__":
    unittest.main()
