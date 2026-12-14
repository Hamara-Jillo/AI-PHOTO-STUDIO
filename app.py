"""
Product BG Remover — Local Gradio UI (VS Code Edition)
CPU-first, single-model-load, Windows-path-safe, ICC-preserving
Styled to match Visual Studio Code Dark+ theme
Compatible with Gradio 6.x
"""
import gradio as gr
import hashlib
import json
import shutil
import traceback
import zipfile
from datetime import datetime
from threading import RLock, Thread
from queue import Queue
from pathlib import Path
from time import perf_counter
from typing import List, Optional, Tuple
import requests
from PIL import Image, ImageDraw, ImageOps
from tqdm import tqdm

# Scraper module (extracted for modularity)
from services.scraper import run_download_job, scrape_woocommerce_catalog

# ------------------------------------------------------------------
# Engine (loaded ONCE at startup)
# ------------------------------------------------------------------
from engine.model import BackgroundRemovalModel
from engine.inference import BackgroundRemover

# ------------------------------------------------------------------
# Paths & Constants
# ------------------------------------------------------------------
ROOT = Path(__file__).resolve().parent
OUTPUT_SINGLE = ROOT / "output" / "single"
OUTPUT_BULK   = ROOT / "output" / "bulk"
DOWNLOADS     = ROOT / "downloads"
TEMP_DIR      = ROOT / "temp"

for d in (OUTPUT_SINGLE, OUTPUT_BULK, DOWNLOADS, TEMP_DIR):
    d.mkdir(parents=True, exist_ok=True)

MIN_WIDTH, MIN_HEIGHT = 400, 400
MIN_FILE_SIZE = 15 * 1024
MAX_FILENAME_STEM = 50

# ------------------------------------------------------------------
# VS Code Dark+ Custom CSS
# ------------------------------------------------------------------
VSC_CSS = """
:root {
  color-scheme: dark;
  --app-bg:#111514; --surface:#171e1c; --surface-soft:#202b27;
  --line:#2c3934; --line-strong:#405149; --text:#edf3ef;
  --muted:#91a39a; --accent:#9ac7a8; --accent-strong:#b8dfc4;
  --accent-ink:#102018; --danger:#e2a0a0;
}
* { box-sizing:border-box; }
html, body, .gradio-container { background:var(--app-bg)!important; color:var(--text)!important; }
.gradio-container { max-width:1540px!important; padding:0 30px 24px!important; font-family:Inter, "Segoe UI",sans-serif!important; }
footer { display:none!important; }
#app-header { display:flex; align-items:center; justify-content:space-between; gap:20px; padding:25px 2px 21px; border-bottom:1px solid var(--line); margin-bottom:22px; }
#app-brand { display:flex; align-items:center; gap:14px; }
#app-mark { width:42px; height:42px; border-radius:12px; display:grid; place-items:center; background:linear-gradient(145deg,#29483a,#1c3028); border:1px solid #42634f; color:var(--accent-strong); font-weight:800; font-size:15px; }
#app-header h1 { font-size:19px; font-weight:650; margin:0; letter-spacing:-.35px; color:var(--text); }
#app-header p { color:var(--muted); font-size:12px; margin:5px 0 0; }
#app-meta { display:flex; align-items:center; gap:9px; color:var(--muted); font:10px "Cascadia Code",Consolas,monospace; letter-spacing:.7px; border:1px solid var(--line); background:var(--surface); border-radius:999px; padding:9px 12px; }
#app-meta:before { content:" "; width:7px; height:7px; border-radius:50%; background:#83c99a; box-shadow:0 0 10px rgba(131,201,154,.45); }
.workspace-tabs > .tab-nav { display:flex; justify-content:center; border-bottom:1px solid var(--line)!important; background:transparent!important; gap:7px; }
.workspace-tabs > .tab-nav button { background:transparent!important; border:0!important; border-radius:8px 8px 0 0!important; color:var(--muted)!important; padding:12px 17px!important; font-size:12px!important; }
.workspace-tabs > .tab-nav button.selected { color:var(--text)!important; background:var(--surface)!important; box-shadow:inset 0 -2px var(--accent)!important; }
.panel, .gradio-container .panel { background:var(--surface)!important; border:1px solid var(--line)!important; border-radius:13px!important; padding:17px!important; min-width:0; box-shadow:0 18px 48px rgba(0,0,0,.14); }
.panel-title { color:var(--accent); font-size:10px; font-weight:750; letter-spacing:1.25px; text-transform:uppercase; margin:0 0 14px; }
.panel-note { color:var(--muted); font-size:11px; line-height:1.65; }
.gradio-container .block,.gradio-container .form,.gradio-container .wrap { border-color:var(--line)!important; }
.gradio-container .block { background:transparent!important; box-shadow:none!important; }
.gradio-container input:not([type=checkbox]):not([type=radio]),.gradio-container textarea,.gradio-container select { background:#111815!important; color:var(--text)!important; border:1px solid var(--line-strong)!important; border-radius:8px!important; }
.gradio-container input:focus,.gradio-container textarea:focus { border-color:var(--accent)!important; box-shadow:0 0 0 2px rgba(154,199,168,.12)!important; }
.gradio-container label,.gradio-container .label-wrap span { color:#cbd8d0!important; font-size:11px!important; }
.quality-gate { background:#19251f!important; border:1px solid #385343!important; border-radius:8px!important; padding:10px 12px!important; }
.quality-gate input[type=checkbox],.background-choice input[type=radio] { accent-color:var(--accent)!important; }
.background-choice { background:#131b17!important; border:1px solid var(--line)!important; border-radius:8px!important; padding:10px 12px!important; }
.matrix-terminal textarea,.vsc-log textarea { background:#0d1310!important; color:#b8d7c2!important; border:1px solid #2d4236!important; font:11px/1.6 "Cascadia Code",Consolas,monospace!important; }
.gradio-container .info,.gradio-container .hinted-text { color:var(--muted)!important; font-size:10px!important; }
.gradio-container button { border-radius:8px!important; font-size:11px!important; }
.gradio-container button.primary { background:var(--accent)!important; border:1px solid var(--accent)!important; color:var(--accent-ink)!important; font-weight:750!important; }
.gradio-container button.primary:hover { background:var(--accent-strong)!important; }
.gradio-container button.secondary,.gradio-container button:not(.primary) { background:var(--surface-soft)!important; border:1px solid var(--line-strong)!important; color:var(--text)!important; }
.gradio-container button:not(.primary):hover { border-color:#71877a!important; }
.gradio-container .gallery { background:#111815!important; border:1px solid var(--line)!important; border-radius:9px!important; }
.gradio-container .gallery-item { border-radius:7px!important; }
.gradio-container .tabs { background:transparent!important; }
.gradio-container .progress-bar-wrap { background:#29352f!important; }
.gradio-container .progress-bar { background:var(--accent)!important; }
.gradio-container .file-preview,.gradio-container .image-container { background:#111815!important; }
#clear-button button { color:var(--danger)!important; border-color:#684646!important; background:#2a2020!important; }
#status-strip { display:flex; justify-content:space-between; align-items:center; gap:12px; color:var(--muted); font:10px "Cascadia Code",Consolas,monospace; border-top:1px solid var(--line); margin-top:22px; padding:13px 3px 0; }
#status-strip span:first-child { color:var(--accent); }
@media(max-width:900px) { .gradio-container{padding:0 14px 18px!important} #app-header{align-items:flex-start;flex-direction:column} #status-strip{flex-wrap:wrap} }
@media(max-width:600px) { .gradio-container{padding:0 9px 14px!important} #app-header h1{font-size:17px} .workspace-tabs > .tab-nav button{padding:10px 11px!important} .panel{padding:12px!important} }
"""

# ------------------------------------------------------------------
# Helpers
# ------------------------------------------------------------------
def load_engine(backend: str):
    print(f"🔄 Loading backend: {backend}...")
    if backend == "pytorch":
        from engine.model import BackgroundRemovalModel
        model = BackgroundRemovalModel()
        return model.get_model()
    elif backend == "openvino-gpu":
        from engine.openvino_inference import OpenVINOBackgroundModel
        return OpenVINOBackgroundModel(device="GPU")
    elif backend == "openvino-cpu":
        from engine.openvino_inference import OpenVINOBackgroundModel
        return OpenVINOBackgroundModel(device="CPU")
    else:
        raise ValueError(f"Unknown backend: {backend}")

current_backend = "openvino-gpu"
_model_lock = RLock()
print(f"🧠 Loading default backend: {current_backend}...")
active_model = load_engine(current_backend)
remover = BackgroundRemover(active_model)
print("✅ Model ready.\n")

def ensure_backend(backend: str):
    global current_backend, active_model, remover
    if backend not in {"pytorch", "openvino-gpu", "openvino-cpu"}:
        raise gr.Error(f"Unsupported backend: {backend}")
    with _model_lock:
        if backend != current_backend:
            active_model = load_engine(backend)
            remover = BackgroundRemover(active_model)
            current_backend = backend
    return remover

def safe_stem(original: str, max_len: int = MAX_FILENAME_STEM) -> str:
    stem = Path(original).stem
    h = hashlib.md5(original.encode("utf-8")).hexdigest()[:6]
    clean = "".join(c if c.isalnum() or c in "-" else " " for c in stem)
    return f"{clean[:max_len]}_{h}"

def quality_gate(path: Path) -> Tuple[bool, str]:
    try:
        size = path.stat().st_size
        if size < MIN_FILE_SIZE:
            return False, f"File too small ({size / 1024:.1f} KB)"
        with Image.open(path) as im:
            w, h = im.size
            if w < MIN_WIDTH or h < MIN_HEIGHT:
                return False, f"Resolution too low ({w}×{h})"
        return True, "OK"
    except Exception as e:
        return False, f"Unreadable: {e}"

def format_user_error(exc: Exception, details: str = "") -> str:
    message = f"[ERROR] {type(exc).__name__}: {exc}"
    if isinstance(exc, gr.Error):
        return message
    details = details or "".join(traceback.format_exception(type(exc), exc, exc.__traceback__))
    return f"{message}\n\n{details.rstrip()}"

def format_elapsed(seconds: float) -> str:
    minutes, remaining_seconds = divmod(seconds, 60)
    if minutes:
        return f"{int(minutes)}m {remaining_seconds:05.2f}s"
    return f"{remaining_seconds:.2f}s"

def finish_catalog_progress(log_lines: List[str], event_time: float, state: dict) -> None:
    pending = state.get("pending")
    if pending is not None:
        message, started_at, line_index = pending
        log_lines[line_index] = f"[SCRAPER] {message} — {format_elapsed(event_time - started_at)}"
        state["pending"] = None

def record_catalog_progress(log_lines: List[str], message: str, event_time: float, state: dict) -> None:
    finish_catalog_progress(log_lines, event_time, state)

    log_lines.append(f"[SCRAPER] {message}")
    if message.lower().startswith("done"):
        state["pending"] = None
    else:
        state["pending"] = (message, event_time, len(log_lines) - 1)

def checkerboard(size: Tuple[int, int], cell: int = 32) -> Image.Image:
    w, h = size
    img = Image.new("RGB", size, "#FFFFFF")
    draw = ImageDraw.Draw(img)
    for y in range(0, h, cell):
        for x in range(0, w, cell):
            if (x // cell + y // cell) % 2:
                draw.rectangle([x, y, x + cell, y + cell], fill="#CCCCCC")
    return img

def composite(rgba: Image.Image, bg: str, custom_hex: str = "#FFFFFF") -> Image.Image:
    icc_profile = rgba.info.get("icc_profile")
    if bg == "Transparent (PNG)":
        return rgba
    if bg == "Pure White":
        background = Image.new("RGB", rgba.size, (255, 255, 255))
    else:
        hex_color = custom_hex.lstrip("#")
        try:
            rgb = tuple(int(hex_color[i:i+2], 16) for i in (0, 2, 4))
        except Exception:
            rgb = (255, 255, 255)
        background = Image.new("RGB", rgba.size, rgb)
    background.paste(rgba, mask=rgba.split()[-1])
    if icc_profile:
        background.info["icc_profile"] = icc_profile
    return background

def make_previews(rgba: Image.Image) -> List[Image.Image]:
    white = composite(rgba, "Pure White")
    black = Image.new("RGB", rgba.size, (0, 0, 0))
    if rgba.info.get("icc_profile"):
        black.info["icc_profile"] = rgba.info["icc_profile"]
    black.paste(rgba, mask=rgba.split()[-1])
    check = checkerboard(rgba.size)
    check.paste(rgba, mask=rgba.split()[-1])
    return [white, black, check]

def download_single_url(url: str, dest_dir: Path) -> Optional[Path]:
    try:
        resp = requests.get(url.strip(), timeout=20, stream=True, headers={"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"})
        resp.raise_for_status()
        content_type = resp.headers.get("content-type", "")
        ext = ".jpg"
        if "png" in content_type: ext = ".png"
        elif "webp" in content_type: ext = ".webp"
        name = safe_stem(url) + ext
        path = dest_dir / name
        with open(path, "wb") as f:
            for chunk in resp.iter_content(8192):
                f.write(chunk)
        return path
    except Exception as e:
        print(f"Download failed {url}: {e}")
        return None

# ------------------------------------------------------------------
# Tab 1 — Single Image Studio
# ------------------------------------------------------------------
def _process_single(image: Optional[Image.Image], url: str, bg_choice: str, custom_hex: str, backend: str, progress):
    started_at = perf_counter()
    log_lines = ["[SINGLE / INFERENCE] Session started"]
    yield [], None, "\n".join(log_lines)
    
    global remover
    backend_started = perf_counter()
    with _model_lock:
        active_remover = ensure_backend(backend)
    log_lines.append(f"[ENGINE] Backend ready: {backend} ({format_elapsed(perf_counter() - backend_started)})")
    
    if image is not None:
        src, src_name = image, "upload.png"
        log_lines.append("[SOURCE] Uploaded image received")
    elif url and url.strip():
        log_lines.append("[SOURCE] Downloading image URL")
        yield [], None, "\n".join(log_lines)
        progress(0.1, desc="Downloading…")
        download_started = perf_counter()
        tmp = download_single_url(url.strip(), TEMP_DIR)
        if tmp is None:
            raise gr.Error("Could not download the URL.")
        src, src_name = Image.open(tmp), tmp.name
        log_lines.append(f"[SOURCE] Download complete: {src_name} ({format_elapsed(perf_counter() - download_started)})")
    else:
        raise gr.Error("Please upload an image or provide a URL.")
        
    safe = safe_stem(src_name)
    tmp_in = TEMP_DIR / f"{safe}_src.png"
    prepare_started = perf_counter()
    src = ImageOps.exif_transpose(src) or src
    src.save(tmp_in, format="PNG")
    log_lines.append(f"[PREPARE] Input normalized: {src.size[0]}x{src.size[1]} ({format_elapsed(perf_counter() - prepare_started)})")
    yield [], None, "\n".join(log_lines)
    
    progress(0.3, desc="Removing background…")
    tmp_out = TEMP_DIR / f"{safe}_rgba.png"
    log_lines.append("[INFERENCE] Foreground detection started")
    yield [], None, "\n".join(log_lines)
    
    inference_started = perf_counter()
    active_remover.remove_background(str(tmp_in), str(tmp_out))
    log_lines.append(f"[INFERENCE] Alpha matte generated ({format_elapsed(perf_counter() - inference_started)})")
    yield [], None, "\n".join(log_lines)
    
    export_started = perf_counter()
    with Image.open(tmp_out) as result_image:
        rgba = result_image.convert("RGBA")
        previews = make_previews(rgba)
        progress(0.8, desc="Finalizing…")
        final = composite(rgba, bg_choice, custom_hex)
        final_path = OUTPUT_SINGLE / f"{safe}_final.png"
        final.save(final_path, format="PNG")
        progress(1.0, desc="Done")
        log_lines.extend([
            f"[EXPORT] Saved {final_path.name} ({format_elapsed(perf_counter() - export_started)})",
            f"[TIMING] Overall: {format_elapsed(perf_counter() - started_at)}",
            "[DONE] Export completed",
        ])
        yield previews, str(final_path), "\n".join(log_lines)

def process_single(image: Optional[Image.Image], url: str, bg_choice: str, custom_hex: str, backend: str, progress=gr.Progress(track_tqdm=True)):
    started_at = perf_counter()
    try:
        yield from _process_single(image, url, bg_choice, custom_hex, backend, progress)
    except Exception as exc:
        error_log = format_user_error(exc)
        error_log += f"\n[TIMING] Failed after {format_elapsed(perf_counter() - started_at)}"
        yield [], None, error_log

# ------------------------------------------------------------------
# Tab 2 — Bulk Processing
# ------------------------------------------------------------------
def create_rejected_preview(image_path: Path, reason: str) -> Path:
    preview_dir = TEMP_DIR / "rejected_previews"
    preview_dir.mkdir(parents=True, exist_ok=True)
    preview_path = preview_dir / f"{safe_stem(image_path.name)}_rejected.jpg"
    try:
        with Image.open(image_path) as im:
            preview = ImageOps.exif_transpose(im).convert("RGB")
            preview.thumbnail((480, 360))
    except Exception:
        preview = Image.new("RGB", (480, 240), "#24292a")
        draw = ImageDraw.Draw(preview)
        draw.text((18, 90), "Preview unavailable", fill="#f0b4b4")
        draw.text((18, 125), image_path.name[:55], fill="#d5dddd")
    preview.save(preview_path, format="JPEG", quality=82, optimize=True)
    return preview_path

def _process_bulk(folder_path: str, enable_gate: bool, bg_choice: str, custom_hex: str, backend: str, progress):
    started_at = perf_counter()
    scan_started = perf_counter()
    folder = Path((folder_path or "").strip().strip('"'))
    if not folder.is_dir():
        raise gr.Error(f"Folder does not exist: {folder}")
        
    images = sorted(p for p in folder.iterdir() if p.suffix.lower() in {".jpg", ".jpeg", ".png", ".webp", ".tif", ".tiff"})
    if not images:
        raise gr.Error("No supported images found in the folder.")
        
    log_lines = ["[BATCH / PROCESSING ENGINE] Session started",
                 f"[SCAN] Found {len(images)} supported images",
                 f"[TIMING] Scan: {format_elapsed(perf_counter() - scan_started)}",
                 f"[QUALITY GATE] {'ENABLED' if enable_gate else 'DISABLED'}"]
    success, rejected, failed = 0, 0, 0
    processed_files, rejected_gallery = [], []
    yield "\n".join(log_lines), None, rejected_gallery
    
    backend_started = perf_counter()
    with _model_lock:
        active_remover = ensure_backend(backend)
    log_lines.append(f"[ENGINE] Backend ready: {backend} ({format_elapsed(perf_counter() - backend_started)})")
    
    for index, img_path in enumerate(images, start=1):
        image_started = perf_counter()
        log_lines.append(f"[{index}/{len(images)}] Processing {img_path.name}")
        if enable_gate:
            ok, reason = quality_gate(img_path)
            if not ok:
                rejected += 1
                preview_path = create_rejected_preview(img_path, reason)
                rejected_gallery.append((str(preview_path), f"{img_path.name} — {reason}"))
                log_lines.append(f"REJECTED  {img_path.name}  → {reason} ({format_elapsed(perf_counter() - image_started)})")
                progress(index / len(images), desc=f"Rejected: {img_path.name}")
                yield "\n".join(log_lines), None, rejected_gallery
                continue
        try:
            safe = safe_stem(img_path.name)
            out_rgba = OUTPUT_BULK / f"{safe}_rgba.png"
            active_remover.remove_background(str(img_path), str(out_rgba))
            with Image.open(out_rgba) as result_image:
                final = composite(result_image.convert("RGBA"), bg_choice, custom_hex)
                final_path = OUTPUT_BULK / f"{safe}_final.png"
                final.save(final_path, format="PNG")
            processed_files.append(final_path)
            success += 1
            log_lines.append(f"OK        {img_path.name} → {final_path.name} ({format_elapsed(perf_counter() - image_started)})")
        except Exception as exc:
            failed += 1
            log_lines.append(f"FAILED    {img_path.name}  → {format_user_error(exc)} ({format_elapsed(perf_counter() - image_started)})")
            log_lines.append("".join(traceback.format_exception(type(exc), exc, exc.__traceback__)).rstrip())
        progress(index / len(images), desc=f"Processed {index}/{len(images)}")
        yield "\n".join(log_lines), None, rejected_gallery
        
    progress(0.95, desc="Creating ZIP…")
    log_lines.append("[EXPORT] Packaging successful outputs into ZIP")
    yield "\n".join(log_lines), None, rejected_gallery
    
    zip_started = perf_counter()
    zip_path = OUTPUT_BULK / f"batch_{datetime.now().strftime('%Y%m%d_%H%M%S')}.zip"
    with zipfile.ZipFile(zip_path, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        for file_path in processed_files:
            zf.write(file_path, arcname=file_path.name)
            
    log_lines.append(f"[TIMING] ZIP creation: {format_elapsed(perf_counter() - zip_started)}")
    log_lines.append(f"Finished\n  Total      : {len(images)}\n  Successful : {success}\n  Rejected   : {rejected}\n  Failed     : {failed}\n  ZIP        : {zip_path.name}")
    log_lines.append(f"[TIMING] Overall: {format_elapsed(perf_counter() - started_at)}")
    log_lines.append("[DONE] Batch export completed")
    progress(1.0, desc="Done")
    yield "\n".join(log_lines), str(zip_path), rejected_gallery

def process_bulk(folder_path: str, enable_gate: bool, bg_choice: str, custom_hex: str, backend: str, progress=gr.Progress(track_tqdm=True)):
    started_at = perf_counter()
    try:
        yield from _process_bulk(folder_path, enable_gate, bg_choice, custom_hex, backend, progress)
    except Exception as exc:
        error_log = format_user_error(exc)
        error_log += f"\n[TIMING] Failed after {format_elapsed(perf_counter() - started_at)}"
        yield error_log, None, []

def select_bulk_folder(current_path: str) -> str:
    import tkinter as tk
    from tkinter import filedialog
    initial_dir = Path(current_path.strip().strip('"')) if current_path.strip() else ROOT
    if not initial_dir.is_dir():
        initial_dir = ROOT
    root = None
    try:
        root = tk.Tk()
        root.withdraw()
        root.attributes("-topmost", True)
        selected_folder = filedialog.askdirectory(title="Select folder containing images", initialdir=str(initial_dir))
        return selected_folder or current_path
    except tk.TclError as e:
        raise gr.Error(f"Could not open folder picker: {e}") from e
    finally:
        if root is not None:
            root.destroy()

def clear_temp_files():
    targets = (TEMP_DIR,)
    removed_files = 0
    removed_dirs = 0
    errors = []
    for target in targets:
        try:
            target.mkdir(parents=True, exist_ok=True)
            for child in target.iterdir():
                try:
                    if child.is_dir() and not child.is_symlink():
                        shutil.rmtree(child)
                        removed_dirs += 1
                    else:
                        child.unlink(missing_ok=True)
                        removed_files += 1
                except Exception as exc:
                    errors.append(f"{child.name}: {exc}")
        except Exception as exc:
            errors.append(f"{target.name}: {exc}")
            
    message = f"Temporary cleanup complete — removed {removed_files} files and {removed_dirs} folders. Catalog downloads and exported images were preserved."
    if errors:
        message += "\nSome items could not be removed:\n" + "\n".join(errors[:10])
    return message

# ------------------------------------------------------------------
# Tab 3 — Catalog Downloader
# ------------------------------------------------------------------

# --- Mutual exclusivity helpers ---
def clear_url_when_json_uploaded(json_file):
    """When a JSON file is uploaded, clear the URL field."""
    if json_file is not None:
        return ""
    return gr.update()

def clear_json_when_url_typed(url_text):
    """When the URL field is typed into, clear the JSON file."""
    if url_text and url_text.strip():
        return None  # clears the file upload
    return gr.update()

def _download_catalog(json_file, scrape_url: str, mode: str, enable_gate: bool, custom_folder_name: str):
    """Run scraper in a worker and stream its actual progress callback messages."""
    started_at = perf_counter()

    # --- FOLDER NAMING LOGIC ---
    if custom_folder_name and custom_folder_name.strip():
        invalid_chars = '<>:"/\\|?*'
        safe_name = custom_folder_name.strip()
        for char in invalid_chars:
            safe_name = safe_name.replace(char, "_")
        session_dir = DOWNLOADS / safe_name
    else:
        ts = datetime.now().strftime('%Y%m%d_%H%M%S')
        if mode == "Generate products.json (Metadata)":
            session_dir = DOWNLOADS / f"catalog_{ts}"
        else:
            session_dir = DOWNLOADS / f"scraped_{ts}"
    # ---------------------------
    
    event_queue = Queue()
    
    if mode == "Generate products.json (Metadata)":
        if not scrape_url or not scrape_url.strip().startswith("http"):
            raise gr.Error("Please provide a valid category or product page URL for metadata extraction.")
            
        def worker():
            try:
                def on_progress(current, total, message):
                    event_queue.put(("progress", current, total, str(message), perf_counter()))
                products = scrape_woocommerce_catalog(scrape_url.strip(), progress_callback=on_progress)
                session_dir.mkdir(parents=True, exist_ok=True)
                json_path = session_dir / "products.json"
                with open(json_path, "w", encoding="utf-8") as f:
                    json.dump(products, f, indent=2, ensure_ascii=False)
                event_queue.put(("done", {"folder": str(session_dir), "count": len(products)}, perf_counter()))
            except Exception as exc:
                event_queue.put(("error", exc, traceback.format_exc(), perf_counter()))
                
        log_lines = ["[CATALOG / METADATA ENGINE] Session started",
                     f"[SOURCE] Web URL: {scrape_url.strip()}",
                     f"[OUTPUT] Saving to: {session_dir.name}",
                     "[SCRAPER] Starting metadata extraction job"]
        yield "\n".join(log_lines), ""
        progress_state = {"pending": None}
        
        Thread(target=worker, daemon=True).start()
        while True:
            event = event_queue.get()
            if event[0] == "progress":
                _, current, total, message, event_time = event
                record_catalog_progress(log_lines, message, event_time, progress_state)
                yield "\n".join(log_lines), str(session_dir)
            elif event[0] == "error":
                _, exc, details, event_time = event
                finish_catalog_progress(log_lines, event_time, progress_state)
                log_lines.append(format_user_error(exc, details))
                log_lines.append(f"[TIMING] Failed after {format_elapsed(event_time - started_at)}")
                yield "\n".join(log_lines), ""
                return
            else:
                result = event[1]
                finished_at = event[2]
                finish_catalog_progress(log_lines, finished_at, progress_state)
                break
                
        log_lines.append(f"Process finished\n  Products Extracted : {result['count']}\n  Folder           : {result['folder']}")
        log_lines.append(f"[TIMING] Overall: {format_elapsed(finished_at - started_at)}")
        log_lines.append("[DONE] Catalog metadata extraction completed")
        yield "\n".join(log_lines), result["folder"]
        
    else:
        # Image Download Logic — enforce mutual exclusivity
        if json_file is not None:
            source = str(json_file) if isinstance(json_file, (str, Path)) else json_file.name
            source_label = "JSON file"
        elif scrape_url and scrape_url.strip().startswith("http"):
            source = scrape_url.strip()
            source_label = "Web URL"
        else:
            raise gr.Error("Please upload a products.json OR paste a webpage URL (not both).")
            
        def worker():
            try:
                def on_progress(current, total, message):
                    event_queue.put(("progress", current, total, str(message), perf_counter()))
                result = run_download_job(source=source, output_dir=session_dir,
                                          enable_gate=enable_gate, progress_callback=on_progress)
                event_queue.put(("done", result, perf_counter()))
            except Exception as exc:
                event_queue.put(("error", exc, traceback.format_exc(), perf_counter()))
                
        log_lines = ["[CATALOG / EXTRACTION ENGINE] Session started",
                     f"[SOURCE] {source_label} selected",
                     f"[QUALITY GATE] {'ENABLED' if enable_gate else 'DISABLED'}",
                     f"[OUTPUT] Saving to: {session_dir.name}",
                     "[SCRAPER] Starting extraction job"]
        yield "\n".join(log_lines), ""
        progress_state = {"pending": None}
        
        Thread(target=worker, daemon=True).start()
        while True:
            event = event_queue.get()
            if event[0] == "progress":
                _, current, total, message, event_time = event
                record_catalog_progress(log_lines, message, event_time, progress_state)
                yield "\n".join(log_lines), str(session_dir)
            elif event[0] == "error":
                _, exc, details, event_time = event
                finish_catalog_progress(log_lines, event_time, progress_state)
                log_lines.append(format_user_error(exc, details))
                log_lines.append(f"[TIMING] Failed after {format_elapsed(event_time - started_at)}")
                yield "\n".join(log_lines), ""
                return
            else:
                result = event[1]
                finished_at = event[2]
                finish_catalog_progress(log_lines, finished_at, progress_state)
                break
                
        log_lines.append(f"Process finished\n  Source     : {result['source_type']}\n  Downloaded : {result['downloaded']}\n  Rejected   : {result['rejected']}\n  Failed     : {result['failed']}\n  Folder     : {result['folder']}")
        log_lines.append(f"[TIMING] Overall: {format_elapsed(finished_at - started_at)}")
        log_lines.append("[DONE] Catalog download job completed")
        yield "\n".join(log_lines) + "\n\n" + result["log"], result["folder"]

def download_catalog(json_file, scrape_url: str, mode: str, enable_gate: bool, custom_folder_name: str):
    started_at = perf_counter()
    try:
        yield from _download_catalog(json_file, scrape_url, mode, enable_gate, custom_folder_name)
    except Exception as exc:
        error_log = format_user_error(exc)
        error_log += f"\n[TIMING] Failed after {format_elapsed(perf_counter() - started_at)}"
        yield error_log, ""

# ------------------------------------------------------------------
# Gradio UI — Minimal desktop workspace
# ------------------------------------------------------------------
BACKEND_CHOICES = ["openvino-gpu", "pytorch", "openvino-cpu"]

with gr.Blocks(title="Product BG Remover — Local Studio", css=VSC_CSS, theme=gr.themes.Base()) as demo:
    gr.HTML("""
    <header id="app-header">
      <div id="app-brand">
        <div id="app-mark">BG</div>
        <div>
          <h1>Product BG Remover</h1>
          <p>Product image studio · Local processing · Batch workflows</p>
        </div>
      </div>
      <div id="app-meta">LOCAL WORKSPACE &nbsp; &nbsp; / &nbsp; &nbsp; PRIVATE SESSION</div>
    </header>
    """)
    
    with gr.Row(equal_height=True):
        backend_choice = gr.Dropdown(
            choices=BACKEND_CHOICES,
            value="openvino-gpu",
            label="Inference backend",
            info="Changing this loads the selected engine before the next run.",
            scale=3,
        )
        with gr.Column(scale=5):
            gr.Markdown("<div class='panel-note' style='padding-top:27px'>OpenVINO GPU is selected by default. PyTorch and OpenVINO CPU remain available.</div>")
        with gr.Column(scale=2, elem_id="clear-button"):
            clear_btn = gr.Button("Clear temp files", size="sm", variant="secondary")
            
    clear_status = gr.Markdown("", elem_classes=["panel-note"])
    clear_btn.click(fn=clear_temp_files, inputs=[], outputs=[clear_status])
    
    with gr.Tabs(elem_classes=["workspace-tabs"]):
        # ---------------- Single image ----------------
        with gr.Tab("Single Image", id="single"):
            with gr.Row(equal_height=False):
                with gr.Column(scale=3, min_width=250, elem_classes=["panel"]):
                    gr.HTML('<div class="panel-title">01 / Source & settings</div>')
                    img_in = gr.Image(type="pil", label="Product image", height=230, sources=["upload", "clipboard"])
                    url_in = gr.Textbox(label="Or image URL", placeholder="https://example.com/product.jpg", lines=1)
                    bg_choice = gr.Radio(
                        ["Transparent (PNG)", "Pure White", "Custom Color"],
                        value="Transparent (PNG)", label="Output background", elem_classes=["background-choice"],
                    )
                    custom_hex = gr.ColorPicker(value="#FFFFFF", label="Custom colour")
                    btn_single = gr.Button("Remove background", variant="primary", size="lg")
                    gr.Markdown("<div class='panel-note'>Original dimensions are retained. Preview the alpha edges against white, black and checkerboard backgrounds.</div>")
                with gr.Column(scale=6, min_width=360, elem_classes=["panel"]):
                    gr.HTML('<div class="panel-title">02 / Edge quality preview</div>')
                    gallery = gr.Gallery(
                        label="White · Black · Checkerboard", columns=3, height=500,
                        object_fit="contain", preview=True, buttons=["fullscreen", "download"],
                    )
                with gr.Column(scale=2, min_width=190, elem_classes=["panel"]):
                    gr.HTML('<div class="panel-title">03 / Export</div>')
                    gr.Markdown("<div class='panel-note'>Your processed image is saved locally as a PNG.</div>")
                    file_out = gr.File(label="Result file", file_count="single")
                    log_single = gr.Textbox(label="Inference terminal", lines=12, max_lines=18, elem_classes=["matrix-terminal"], interactive=False)
            btn_single.click(
                fn=process_single,
                inputs=[img_in, url_in, bg_choice, custom_hex, backend_choice],
                outputs=[gallery, file_out, log_single],
                show_progress="hidden",
            )
            
        # ---------------- Bulk processing ----------------
        with gr.Tab("Batch Processing", id="bulk"):
            with gr.Row(equal_height=False):
                with gr.Column(scale=3, min_width=260, elem_classes=["panel"]):
                    gr.HTML('<div class="panel-title">01 / Batch setup</div>')
                    folder_in = gr.Textbox(
                        label="Source folder", placeholder=r"C:\Users\...\product-photos", lines=2,
                        info="Folder containing JPG, PNG, WEBP or TIFF files.",
                    )
                    btn_select_folder = gr.Button("Browse folder", size="sm")
                    gate_bulk = gr.Checkbox(value=True, label="Apply quality gate (≥400 × 400 px and ≥15 KB)", elem_classes=["quality-gate"])
                    bg_bulk = gr.Radio(
                        ["Transparent (PNG)", "Pure White", "Custom Color"],
                        value="Transparent (PNG)", label="Output background", elem_classes=["background-choice"],
                    )
                    hex_bulk = gr.ColorPicker(value="#FFFFFF", label="Custom colour")
                    btn_bulk = gr.Button("Start batch run", variant="primary", size="lg")
                    gr.Markdown("<div class='panel-note'>Rejected source images are retained in the source folder. The gallery uses lightweight previews stored in temp/.</div>")
                with gr.Column(scale=5, min_width=340, elem_classes=["panel"]):
                    gr.HTML('<div class="panel-title">02 / Rejected images</div>')
                    rejected_gallery = gr.Gallery(
                        label="Rejected Images · hover or open a tile to read its caption",
                        columns=3, height=520, object_fit="contain", preview=True,
                        buttons=["fullscreen"],
                    )
                with gr.Column(scale=3, min_width=260, elem_classes=["panel"]):
                    gr.HTML('<div class="panel-title">03 / Run activity & export</div>')
                    log_bulk = gr.Textbox(label="BATCH / PROCESSING ENGINE", lines=20, max_lines=30, elem_classes=["matrix-terminal"], interactive=False)
                    zip_out = gr.File(label="Batch ZIP", file_count="single")
            btn_select_folder.click(fn=select_bulk_folder, inputs=[folder_in], outputs=[folder_in])
            btn_bulk.click(
                fn=process_bulk,
                inputs=[folder_in, gate_bulk, bg_bulk, hex_bulk, backend_choice],
                outputs=[log_bulk, zip_out, rejected_gallery],
                show_progress="hidden",
            )
            
        # ---------------- Catalog downloader ----------------
        with gr.Tab("Catalog Downloader", id="catalog"):
            with gr.Row(equal_height=False):
                with gr.Column(scale=3, min_width=260, elem_classes=["panel"]):
                    gr.HTML('<div class="panel-title">01 / Catalog source</div>')
                    
                    # Extraction Mode Selector
                    mode_cat = gr.Radio(
                        ["Download Images", "Generate products.json (Metadata)"],
                        value="Download Images",
                        label="Extraction Mode",
                        info="Choose whether to download images or extract full product metadata into a JSON file."
                    )
                    
                    json_in = gr.File(label="Products JSON (for image download)", file_types=[".json"], type="filepath")
                    gr.Markdown("<div class='panel-note' style='text-align:center'>— OR —</div>")
                    scrape_url_in = gr.Textbox(
                        label="Product or category page URL",
                        placeholder="https://example.com/category/products/", lines=2,
                    )
                    custom_folder_name = gr.Textbox(
                        label="Output folder name (optional)",
                        placeholder="e.g. scraped_boots (leave blank for timestamp)",
                        lines=1,
                    )
                    gate_cat = gr.Checkbox(value=False, label="Apply image quality gate", elem_classes=["quality-gate"], info="Only applies to 'Download Images' mode.")
                    btn_dl = gr.Button("Start Extraction", variant="primary", size="lg")
                    
                    # --- Mutual exclusivity wiring ---
                    # When JSON is uploaded → clear URL
                    json_in.change(fn=clear_url_when_json_uploaded, inputs=[json_in], outputs=[scrape_url_in])
                    # When URL is typed → clear JSON
                    scrape_url_in.change(fn=clear_json_when_url_typed, inputs=[scrape_url_in], outputs=[json_in])
                    
                with gr.Column(scale=5, min_width=340, elem_classes=["panel"]):
                    gr.HTML('<div class="panel-title">02 / Download activity</div>')
                    log_cat = gr.Textbox(label="CATALOG / EXTRACTION ENGINE", lines=20, max_lines=30, elem_classes=["matrix-terminal"], interactive=False)
                with gr.Column(scale=3, min_width=260, elem_classes=["panel"]):
                    gr.HTML('<div class="panel-title">03 / Output location</div>')
                    folder_out = gr.Textbox(label="Output folder path", lines=3, interactive=False)
                    gr.Markdown("<div class='panel-note'>Copy this folder path into Batch Processing to remove backgrounds from the downloaded product images, or use the generated products.json directly.</div>")
                    
            btn_dl.click(
                fn=download_catalog,
                inputs=[json_in, scrape_url_in, mode_cat, gate_cat, custom_folder_name],
                outputs=[log_cat, folder_out],
            )
            
    gr.HTML("""
    <div id="status-strip">
      <span>● LOCAL · READY</span>
      <span>BiRefNet / OpenVINO + PyTorch</span>
      <span>PRIVATE · 127.0.0.1:7860</span>
    </div>
    """)

if __name__ == "__main__":
    demo.queue().launch(
        server_name="127.0.0.1",
        server_port=7860,
        share=False,
        inbrowser=True,
        show_error=True,
    )