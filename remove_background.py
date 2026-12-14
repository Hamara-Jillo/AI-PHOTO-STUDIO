import sys
import argparse
from pathlib import Path
import torch
from tqdm import tqdm

from engine.inference import BackgroundRemover

# Supported image extensions for batch scanning
SUPPORTED_EXTENSIONS = {".jpg", ".jpeg", ".png", ".webp"}

def load_engine(backend: str):
    if backend == "pytorch":
        from engine.model import BackgroundRemovalModel
        return BackgroundRemovalModel().get_model()
    elif backend == "openvino-gpu":
        from engine.openvino_inference import OpenVINOBackgroundModel
        return OpenVINOBackgroundModel(device="GPU")
    elif backend == "openvino-cpu":
        from engine.openvino_inference import OpenVINOBackgroundModel
        return OpenVINOBackgroundModel(device="CPU")
    
def main():
    parser = argparse.ArgumentParser(description="Remove backgrounds (Single or Batch).")
    parser.add_argument("input_path", type=str, help="Path to image or folder.")
    parser.add_argument("-o", "--output", type=str, default="output", help="Output directory.")
    parser.add_argument("--backend", type=str, default="openvino-gpu", 
                        choices=["pytorch", "openvino-gpu", "openvino-cpu"],
                        help="AI backend to use (default: openvino-gpu)")
    args = parser.parse_args()

    input_path = Path(args.input_path)
    output_dir = Path(args.output)
    output_dir.mkdir(parents=True, exist_ok=True)

    print(f"🧠 Initializing AI model ({args.backend})...")
    model = load_engine(args.backend)
    remover = BackgroundRemover(model)
    

    if not input_path.exists():
        print(f"❌ Error: Input path '{input_path}' does not exist.")
        sys.exit(1)

    # 2. Determine if we are processing a single file or a batch folder
    if input_path.is_file():
        if input_path.suffix.lower() not in SUPPORTED_EXTENSIONS:
            print(f"❌ Error: Unsupported file type '{input_path.suffix}'.")
            sys.exit(1)
        image_files = [input_path]
    elif input_path.is_dir():
        # Gather and sort all valid images in the folder
        image_files = sorted([
            f
            for f in input_path.iterdir()
            if f.is_file() and f.suffix.lower() in SUPPORTED_EXTENSIONS
        ])
    else:
        print(f"❌ Error: '{input_path}' is neither a file nor a directory.")
        sys.exit(1)

    if not image_files:
        print(f"⚠️ No supported image files found in '{input_path}'.")
        sys.exit(0)

    print(f"📂 Found {len(image_files)} image(s) to process.")
    print("🧠 Initializing AI model (this may take a moment on first run)...")

    # 3. CRITICAL: Load model ONCE outside the loop to avoid massive overhead
    if args.backend == "pytorch":
        from engine.model import BackgroundRemovalModel
        model = BackgroundRemovalModel().get_model()
    elif args.backend.startswith("openvino"):
        from engine.openvino_inference import OpenVINOBackgroundModel
        device = "GPU" if "gpu" in args.backend else "CPU"
        ov_model = OpenVINOBackgroundModel(device=device)

        class OVWrapper(torch.nn.Module):
            def __init__(self, ov):
                super().__init__()
                self.ov = ov

            def forward(self, x):
                return self.ov(x)

            def eval(self):
                return self

        model = OVWrapper(ov_model)
    else:
        raise ValueError(args.backend)

    remover = BackgroundRemover(model)

    print("\n🚀 Starting background removal...\n")

    success_count = 0
    fail_count = 0

    # 4. Process images with a visual progress bar
    for img_path in tqdm(image_files, desc="Processing", unit="img"):
        output_path = output_dir / f"{img_path.stem}_removed.png"

        try:
            remover.remove_background(img_path, output_path)
            success_count += 1
        except Exception as e:
            fail_count += 1
            # Use tqdm.write so error logs don't break the progress bar UI
            tqdm.write(f"❌ ERROR processing {img_path.name}: {e}")

    # 5. Final Summary
    print("\n" + "=" * 50)
    print("✅ Batch Processing Complete!")
    print(f"   🟢 Success: {success_count}")
    print(f"   🔴 Failed:  {fail_count}")
    print(f"   📁 Output:  {output_dir.resolve()}")
    print("=" * 50)


if __name__ == "__main__":
    main()
