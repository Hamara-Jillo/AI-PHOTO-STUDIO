"""
engine/openvino_inference.py
OpenVINO backend for BiRefNet.
Mirrors the forward-pass return contract of the PyTorch model so
engine/inference.py works unchanged.
"""
from pathlib import Path
from typing import Union, List
import numpy as np
import openvino as ov
import torch

OV_MODEL_PATH = (
    Path(__file__).resolve().parent.parent / "models" / "openvino" / "birefnet.xml"
)


class OpenVINOBackgroundModel:
    """Thin wrapper mirroring the PyTorch model's forward-pass interface."""

    def __init__(self, device: str = "CPU"):
        """
        device: "CPU" | "GPU" | "AUTO" | "GPU.0" | "GPU.1" …
        On 11th-gen Iris Xe the OpenVINO GPU plugin usually appears as "GPU".
        """
        if not OV_MODEL_PATH.exists():
            raise FileNotFoundError(
                f"OpenVINO model not found at {OV_MODEL_PATH}. "
                "Run convert_to_openvino.py first."
            )

        self.core = ov.Core()
        available = self.core.available_devices
        print(f"[OpenVINO] Available devices: {available}")

        # Normalise requested device with safe fallbacks
        device = device.upper()
        if device == "GPU" and "GPU" not in available:
            print("[OpenVINO] GPU not available – falling back to CPU")
            device = "CPU"
        if device not in available and device != "AUTO":
            if device.startswith("GPU") and "GPU" in available:
                device = "GPU"
            else:
                print(f"[OpenVINO] Requested device '{device}' not found – using CPU")
                device = "CPU"

        self.device = device
        print(f"[OpenVINO] Compiling model on {self.device} …")
        self.compiled = self.core.compile_model(str(OV_MODEL_PATH), self.device)
        self.input_layer = self.compiled.input(0)
        self.output_layers = list(self.compiled.outputs)
        print(f"[OpenVINO] Ready. Input: {self.input_layer.partial_shape} | "
              f"Outputs: {len(self.output_layers)}")

    def __call__(self, x: Union[torch.Tensor, np.ndarray]) -> Union[torch.Tensor, List[torch.Tensor]]:
        """
        Run inference. Accepts a (B,3,H,W) tensor/array, returns the SAME
        structure the PyTorch BiRefNet forward() returns:
          - a list of tensors if the model has multiple outputs
          - a single tensor if it has one
        """
        x_np = x.detach().cpu().numpy() if isinstance(x, torch.Tensor) else np.asarray(x)
        if x_np.dtype != np.float32:
            x_np = x_np.astype(np.float32)

        res = self.compiled([x_np])
        outs = [torch.from_numpy(np.array(res[o])) for o in self.output_layers]

        return outs[0] if len(outs) == 1 else outs

    def eval(self):
        return self


def create_openvino_model(device: str = "CPU") -> OpenVINOBackgroundModel:
    return OpenVINOBackgroundModel(device=device)