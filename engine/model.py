
from pathlib import Path
import torch
from transformers import AutoModelForImageSegmentation

MODEL_ID = "ZhengPeng7/BiRefNet"

BASE_DIR = Path(__file__).resolve().parent.parent
MODEL_CACHE = BASE_DIR / "models" / "huggingface"


class BackgroundRemovalModel:

    def __init__(self):

        self.device = torch.device("cpu")

        torch.set_num_threads(4)
        torch.set_num_interop_threads(2)

        print(f"Loading model: {MODEL_ID}")
        print(f"Device: {self.device}")

        self.model = AutoModelForImageSegmentation.from_pretrained(
            MODEL_ID,
            trust_remote_code=True,
            cache_dir=str(MODEL_CACHE)
        )

        # Force all model parameters to FP32.
        self.model = self.model.to(
            device=self.device,
            dtype=torch.float32
        )

        self.model.eval()

        print("BiRefNet loaded successfully!")
        print("Model dtype:", next(self.model.parameters()).dtype)
        print("Model device:", next(self.model.parameters()).device)

    def get_model(self):
        return self.model


if __name__ == "__main__":

    model = BackgroundRemovalModel()

    print("Model initialization successful.")
