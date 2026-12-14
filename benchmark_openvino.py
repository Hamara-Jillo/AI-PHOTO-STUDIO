"""
benchmark_openvino.py
Side-by-side latency & memory comparison:
PyTorch CPU FP32 (current baseline)
OpenVINO CPU
OpenVINO GPU (Iris Xe) – if available
"""
import time
import csv
from pathlib import Path
from typing import List, Dict
import numpy as np
import torch
from PIL import Image

try:
    import psutil
    HAS_PSUTIL = True
except ImportError:
    HAS_PSUTIL = False

from engine.model import BackgroundRemovalModel
from engine.inference import BackgroundRemover
from engine.openvino_inference import OpenVINOBackgroundModel

INPUT_DIR = Path("input/web_downloads")  # Put 5–10 test images here for benchmarking
RESULTS_CSV = Path("logs/openvino_benchmark.csv")
RESULTS_MD  = Path("logs/openvino_benchmark.md")

WARMUP = 2
RUNS   = 5

def get_rss_mb() -> float:
    if not HAS_PSUTIL:
        return -1.0
    return psutil.Process().memory_info().rss / (1024 * 1024)

# MOVED: OVWrapper must be defined here so both CPU and GPU blocks can use it
class OVWrapper(torch.nn.Module):
    def __init__(self, ov_model):
        super().__init__()
        self.ov = ov_model

    def forward(self, x):
        return self.ov(x)

    def eval(self):
        return self

def time_inference(remover, image_paths: List[Path], label: str) -> Dict:
    # Warm-up
    for p in image_paths[:WARMUP]:
        out = Path("temp") / f"warmup_{p.stem}.png"
        out.parent.mkdir(exist_ok=True)
        remover.remove_background(str(p), str(out))

    times = []
    peak_rss = get_rss_mb()
    
    for _ in range(RUNS):
        for p in image_paths:
            t0 = time.perf_counter()
            out = Path("temp") / f"bench_{p.stem}.png"
            remover.remove_background(str(p), str(out))
            t1 = time.perf_counter()
            times.append((t1 - t0) * 1000)  # ms
            peak_rss = max(peak_rss, get_rss_mb())

    times = np.array(times)
    return {
        "backend": label,
        "images": len(image_paths),
        "runs": RUNS,
        "mean_ms": float(times.mean()),
        "std_ms": float(times.std()),
        "min_ms": float(times.min()),
        "max_ms": float(times.max()),
        "peak_rss_mb": peak_rss,
    }

def main():
    images = sorted(
        p for p in INPUT_DIR.iterdir()
        if p.suffix.lower() in {".jpg", ".jpeg", ".png", ".webp"}
    )[:10]

    if not images:
        print(f"No images found in {INPUT_DIR}. Put 5–10 test images there.")
        return

    print(f"Benchmarking on {len(images)} images × {RUNS} runs (after {WARMUP} warm-up)\n")
    results = []

    # 1. PyTorch CPU FP32
    print("=== PyTorch CPU FP32 ===")
    pt_model = BackgroundRemovalModel()
    pt_remover = BackgroundRemover(pt_model.get_model())
    results.append(time_inference(pt_remover, images, "PyTorch-CPU-FP32"))
    del pt_remover, pt_model

    # 2. OpenVINO CPU
    print("\n=== OpenVINO CPU ===")
    try:
        ov_cpu = OpenVINOBackgroundModel(device="CPU")
        ov_wrapper = OVWrapper(ov_cpu)
        ov_remover = BackgroundRemover(ov_wrapper)
        results.append(time_inference(ov_remover, images, "OpenVINO-CPU"))
    except Exception as e:
        print(f"OpenVINO CPU failed: {e}")

    # 3. OpenVINO GPU (Iris Xe)
    print("\n=== OpenVINO GPU (Iris Xe) ===")
    try:
        ov_gpu = OpenVINOBackgroundModel(device="GPU")
        ov_wrapper = OVWrapper(ov_gpu)
        ov_remover = BackgroundRemover(ov_wrapper)
        results.append(time_inference(ov_remover, images, "OpenVINO-GPU"))
    except Exception as e:
        print(f"OpenVINO GPU failed (driver or plugin issue): {e}")

    # Write CSV
    if results:
        RESULTS_CSV.parent.mkdir(parents=True, exist_ok=True)
        with open(RESULTS_CSV, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=results[0].keys())
            writer.writeheader()
            writer.writerows(results)

        # Markdown summary
        lines = [
            "# OpenVINO Benchmark Results",
            "",
            f"Images: {len(images)} | Runs per image: {RUNS} | Warm-up: {WARMUP}",
            "",
            "| Backend | Mean (ms) | Std | Min | Max | Peak RSS (MB) |",
            "|---------|-----------|-----|-----|-----|---------------|",
        ]
        for r in results:
            lines.append(
                f"| {r['backend']} | {r['mean_ms']:.1f} | {r['std_ms']:.1f} | "
                f"{r['min_ms']:.1f} | {r['max_ms']:.1f} | {r['peak_rss_mb']:.0f} |"
            )
        RESULTS_MD.write_text("\n".join(lines), encoding="utf-8")
        print("\n" + "\n".join(lines))
        print(f"\nCSV → {RESULTS_CSV}")
        print(f"MD  → {RESULTS_MD}")

if __name__ == "__main__":
    main()