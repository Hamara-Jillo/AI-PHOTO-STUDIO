"""
convert_to_openvino.py
Converts ZhengPeng7/BiRefNet (PyTorch FP32) → OpenVINO IR (.xml + .bin)
"""
from pathlib import Path
import torch
import openvino as ov
from transformers import AutoModelForImageSegmentation

MODEL_ID = "ZhengPeng7/BiRefNet"
CACHE_DIR = Path("models/huggingface")
OV_DIR = Path("models/openvino")
OV_DIR.mkdir(parents=True, exist_ok=True)

INPUT_SIZE = 1024
EXAMPLE_INPUT = torch.randn(1, 3, INPUT_SIZE, INPUT_SIZE, dtype=torch.float32)

def main():
    print("Loading PyTorch BiRefNet (FP32)...")
    model = AutoModelForImageSegmentation.from_pretrained(
        MODEL_ID,
        trust_remote_code=True,
        cache_dir=str(CACHE_DIR),
    )
    model = model.to(dtype=torch.float32).eval()
    model.cpu()

    print("Converting to OpenVINO IR (this can take 1–3 minutes)...")
    # Fixed static shape for maximum performance on 1024×1024 letterboxed input
    ov_model = ov.convert_model(
        model,
        example_input=EXAMPLE_INPUT,
        input=[1, 3, INPUT_SIZE, INPUT_SIZE],
    )
    
    xml_path = OV_DIR / "birefnet.xml"
    ov.save_model(ov_model, str(xml_path))
    print(f"Saved: {xml_path}")
    print(f"       {OV_DIR / 'birefnet.bin'}")

    # Quick sanity check of IO
    core = ov.Core()
    compiled = core.compile_model(ov_model, "CPU")
    print("\nInput(s):")
    for inp in compiled.inputs:
        print(f"  {inp.any_name}: {inp.partial_shape}  {inp.element_type}")
    print("Output(s):")
    for idx, out in enumerate(ov_model.outputs):
        names = ", ".join(sorted(out.names)) if out.names else f"output_{idx}"
        print(f"  {names}: {out.partial_shape}  {out.element_type}")

    print("\nConversion finished successfully.")

if __name__ == "__main__":
    main()