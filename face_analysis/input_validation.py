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
