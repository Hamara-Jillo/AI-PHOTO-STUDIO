
import numpy as np
import torch

from pathlib import Path
from PIL import Image, ImageOps


class BackgroundRemover:

    def __init__(self, model):

        self.model = model
        self.device = torch.device("cpu")

        self.input_size = 1024

        self.mean = torch.tensor(
            [0.485, 0.456, 0.406]
        ).view(3, 1, 1)

        self.std = torch.tensor(
            [0.229, 0.224, 0.225]
        ).view(3, 1, 1)

    def preprocess(self, image):

        original_width, original_height = image.size

        # Preserve the original aspect ratio.
        scale = min(
            self.input_size / original_width,
            self.input_size / original_height
        )

        resized_width = round(original_width * scale)
        resized_height = round(original_height * scale)

        resized = image.resize(
            (resized_width, resized_height),
            Image.Resampling.LANCZOS
        )

        # Center the resized image on a square canvas.
        # RGB values approximate ImageNet mean.
        canvas = Image.new(
            "RGB",
            (self.input_size, self.input_size),
            (124, 116, 104)
        )

        left = (self.input_size - resized_width) // 2
        top = (self.input_size - resized_height) // 2

        canvas.paste(resized, (left, top))

        array = np.asarray(
            canvas,
            dtype=np.float32
        ) / 255.0

        tensor = torch.from_numpy(array)
        tensor = tensor.permute(2, 0, 1).float()

        tensor = (tensor - self.mean) / self.std

        geometry = {
            "left": left,
            "top": top,
            "width": resized_width,
            "height": resized_height,
            "original_size": image.size
        }

        return tensor.unsqueeze(0), geometry

    @torch.inference_mode()
    def generate_mask(self, image):

        input_tensor, geometry = self.preprocess(image)

        predictions = self.model(input_tensor)

        prediction = predictions[-1].sigmoid()

        mask = prediction[0].squeeze().cpu().numpy()

        mask = np.clip(
            mask * 255,
            0,
            255
        ).astype(np.uint8)

        mask = Image.fromarray(mask, mode="L")

        # Remove the artificial padding.
        left = geometry["left"]
        top = geometry["top"]

        right = left + geometry["width"]
        bottom = top + geometry["height"]

        mask = mask.crop(
            (left, top, right, bottom)
        )

        # Restore mask to original dimensions.
        mask = mask.resize(
            geometry["original_size"],
            Image.Resampling.LANCZOS
        )

        return mask

    def remove_background(self, input_path, output_path):

        input_path = Path(input_path)
        output_path = Path(output_path)

        if not input_path.exists():
            raise FileNotFoundError(input_path)

        output_path.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        with Image.open(input_path) as source:

            image = ImageOps.exif_transpose(
                source
            ).convert("RGB")

            original_size = image.size
            icc_profile = source.info.get("icc_profile")

            print(f"Processing: {input_path.name}")
            print(f"Original dimensions: {original_size}")

            mask = self.generate_mask(image)

            result = image.convert("RGBA")
            result.putalpha(mask)

            save_options = {}

            if icc_profile:
                save_options["icc_profile"] = icc_profile

            result.save(
                output_path,
                format="PNG",
                **save_options
            )

        print(f"Saved: {output_path}")
        print(f"Output dimensions: {result.size}")
        print(f"Output mode: {result.mode}")

        return output_path
