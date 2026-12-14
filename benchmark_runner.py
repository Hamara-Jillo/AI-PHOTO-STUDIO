"""
Benchmark runner for product-bg-remover
- Loads model once
- Processes every image in input/benchmark/
- Generates quality previews + edge metrics
- Writes a clean summary log + CSV
"""
from pathlib import Path
from datetime import datetime
import csv
import sys
import traceback
import hashlib
from tqdm import tqdm

# Ensure project root is on path
ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))

from engine.model import BackgroundRemovalModel
from engine.inference import BackgroundRemover
from engine.edge_metrics import evaluate_one
from engine.quality_check import inspect_single_image

# ---------- Configuration ----------
INPUT_DIR   = Path("output")
OUTPUT_DIR  = Path("output/benchmark")
REPORTS_DIR = Path("quality_reports")
LOG_FILE    = Path("logs/benchmark_log.txt")
CSV_FILE    = Path("logs/benchmark_metrics.csv")

IMAGE_EXTS  = {".jpg", ".jpeg", ".png", ".webp", ".tif", ".tiff"}


# ---------- Helpers ----------
def log(msg: str):
    ts = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    line = f"[{ts}] {msg}"
    print(line)
    with open(LOG_FILE, "a", encoding="utf-8") as f:
        f.write(line + "\n")


def ensure_dirs():
    for d in (INPUT_DIR, OUTPUT_DIR, REPORTS_DIR, LOG_FILE.parent):
        d.mkdir(parents=True, exist_ok=True)


def safe_report_dir_name(image_path: Path) -> str:
    """Truncate + hash to avoid Windows MAX_PATH (260 char) errors."""
    safe_stem = image_path.stem[:50]
    unique_hash = hashlib.md5(image_path.name.encode("utf-8")).hexdigest()[:6]
    return f"{safe_stem}_{unique_hash}"


# ---------- Main ----------
def run_benchmark():
    ensure_dirs()
    if LOG_FILE.exists():
        LOG_FILE.unlink()

    log("=== Starting Benchmark Run ===")

    images = sorted(p for p in INPUT_DIR.iterdir() if p.suffix.lower() in IMAGE_EXTS)
    if not images:
        log(f"⚠️ No images found in {INPUT_DIR}. Add 20-30 representative product photos.")
        return

    log(f"Found {len(images)} images to benchmark.")

    # Load model ONCE
    log("🧠 Loading BiRefNet (FP32 CPU)...")
    model_wrapper = BackgroundRemovalModel()
    remover = BackgroundRemover(model_wrapper.get_model())
    log("✅ Model ready.\n")

    results = []
    success, failed = 0, 0

    for img_path in tqdm(images, desc="Benchmarking", unit="img"):
        try:
            # 1. Inference (correct method name)
            out_path = OUTPUT_DIR / f"{img_path.stem}_removed.png"
            remover.remove_background(img_path, out_path)

            # 2. Edge metrics
            metrics = evaluate_one(out_path)
            results.append(metrics)

            # 3. Visual quality reports (correct API + MAX_PATH safe)
            report_subdir = REPORTS_DIR / safe_report_dir_name(img_path)
            inspect_single_image(out_path, report_subdir.parent)
            # Note: inspect_single_image creates its own subfolder named after the stem,
            # so we pass the parent and let it handle naming. For full control, rename
            # the created folder afterward if needed.

            success += 1
            tqdm.write(
                f"  ✅ {img_path.name[:40]:<40} | "
                f"coverage={metrics['product_coverage_pct']:5.1f}% | "
                f"mean_alpha={metrics['mean_product_alpha']:5.1f} | "
                f"risk={metrics['halo_risk_score']:4.1f}"
            )

        except Exception as e:
            failed += 1
            tqdm.write(f"  ❌ {img_path.name}: {e}")
            log(f"❌ FAILED: {img_path.name}\n{traceback.format_exc()}")

    # Write CSV summary
    if results:
        # Define a sensible column order
        fieldnames = [
            "source", "width", "height",
            "product_coverage_pct", "opaque_pct", "transparent_pct", "partial_pct",
            "edge_band_width_px", "mean_product_alpha", "halo_risk_score",
        ]
        with open(CSV_FILE, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(results)
        log(f"📊 Metrics CSV written → {CSV_FILE}")

    log("\n=== Benchmark Complete ===")
    log(f"🟢 Successful: {success}  |  🔴 Failed: {failed}")
    log(f"📝 Log: {LOG_FILE.resolve()}")
    log(f"📊 CSV: {CSV_FILE.resolve()}")
    log(f"🖼️  Reports: {REPORTS_DIR.resolve()}")

    # Quick summary stats
    if results:
        avg_coverage = sum(r["product_coverage_pct"] for r in results) / len(results)
        avg_alpha = sum(r["mean_product_alpha"] for r in results) / len(results)
        avg_risk = sum(r["halo_risk_score"] for r in results) / len(results)
        high_risk = [r for r in results if r["halo_risk_score"] >= 50]
        log(f"\n📈 Summary Averages:")
        log(f"   Coverage: {avg_coverage:.1f}%  |  Mean product alpha: {avg_alpha:.1f}  |  Avg risk: {avg_risk:.1f}")
        if high_risk:
            log(f"   ⚠️  {len(high_risk)} images flagged HIGH RISK — review these manually:")
            for r in high_risk[:10]:
                log(f"      - {r['source']} (risk={r['halo_risk_score']})")


if __name__ == "__main__":
    run_benchmark()