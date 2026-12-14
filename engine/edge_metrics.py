"""
Lightweight edge/mask quality metrics for benchmarking.
No heavy dependencies — just numpy + PIL.
"""
import numpy as np
from PIL import Image
from pathlib import Path


def evaluate_one(image_path: Path) -> dict:
    """
    Compute simple but useful mask-quality metrics for a single RGBA PNG.
    
    Returns a dict with:
      - source: filename
      - width, height: image dimensions
      - opaque_pct: % of pixels with alpha == 255 (solid product interior)
      - transparent_pct: % of pixels with alpha == 0 (clean background)
      - partial_pct: % of pixels with 0 < alpha < 255 (edge anti-aliasing)
      - product_coverage_pct: % of image covered by product (alpha > 128)
      - edge_band_width_px: approximate thickness of the partial-alpha edge band
      - mean_product_alpha: average alpha inside the product (higher = less ghosting)
      - halo_risk_score: 0-100 estimate of halo/ghosting risk
    """
    with Image.open(image_path) as img:
        rgba = img.convert("RGBA")
    
    w, h = rgba.size
    total_pixels = w * h
    alpha = np.array(rgba.getchannel("A"), dtype=np.uint8)
    
    # Basic alpha distribution
    opaque_mask = alpha == 255
    transparent_mask = alpha == 0
    partial_mask = ~(opaque_mask | transparent_mask)
    
    opaque_pct = (opaque_mask.sum() / total_pixels) * 100
    transparent_pct = (transparent_mask.sum() / total_pixels) * 100
    partial_pct = (partial_mask.sum() / total_pixels) * 100
    
    # Product coverage (anything with alpha > 128 is "product")
    product_mask = alpha > 128
    product_coverage_pct = (product_mask.sum() / total_pixels) * 100
    
    # Mean alpha inside the product — low values indicate ghosting/semi-transparency
    product_pixels = alpha[product_mask]
    mean_product_alpha = float(product_pixels.mean()) if product_pixels.size > 0 else 0.0
    
    # Edge band width estimate:
    # Find the bounding box of partial-alpha pixels and measure its "thickness"
    # by looking at the ratio of partial pixels to the product perimeter.
    partial_count = int(partial_mask.sum())
    product_count = int(product_mask.sum())
    
    # Rough edge thickness: partial pixels / approximate perimeter
    # Perimeter ≈ sqrt(product_count) * 4 (very rough square approximation)
    if product_count > 0 and partial_count > 0:
        approx_perimeter = (product_count ** 0.5) * 4
        edge_band_width_px = partial_count / max(approx_perimeter, 1)
    else:
        edge_band_width_px = 0.0
    
    # Halo/ghosting risk score (0 = clean, 100 = problematic)
    # High partial_pct + low mean_product_alpha = suspicious
    risk_score = 0.0
    if partial_pct > 20:  # Unusually thick edge band
        risk_score += 30
    if mean_product_alpha < 240:  # Product interior isn't fully opaque
        risk_score += 40
    if product_coverage_pct < 5:  # Barely any product detected
        risk_score += 30
    if product_coverage_pct > 95:  # Model failed to remove background
        risk_score += 50
    
    return {
        "source": image_path.name,
        "width": w,
        "height": h,
        "opaque_pct": round(opaque_pct, 2),
        "transparent_pct": round(transparent_pct, 2),
        "partial_pct": round(partial_pct, 2),
        "product_coverage_pct": round(product_coverage_pct, 2),
        "edge_band_width_px": round(edge_band_width_px, 2),
        "mean_product_alpha": round(mean_product_alpha, 2),
        "halo_risk_score": round(risk_score, 1),
    }