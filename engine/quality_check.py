from PIL import Image, ImageDraw
from pathlib import Path
import sys
import hashlib
from tqdm import tqdm

def checkerboard(size, cell=32):
    """Generates a standard gray/white checkerboard pattern."""
    width, height = size
    image = Image.new("RGB", size, "#FFFFFF")
    draw = ImageDraw.Draw(image)

    for y in range(0, height, cell):
        for x in range(0, width, cell):
            if (x // cell + y // cell) % 2:
                draw.rectangle(
                    (x, y, x + cell, y + cell),
                    fill="#CCCCCC"
                )
    return image

def inspect_single_image(image_path: Path, output_base_dir: Path):
    """Generates quality check reports for a single RGBA image."""
    try:
        with Image.open(image_path) as source:
            rgba = source.convert("RGBA")
    except Exception as e:
        return False, f"Failed to open/read image: {e}"

    backgrounds = {
        "white": Image.new("RGB", rgba.size, "white"),
        "black": Image.new("RGB", rgba.size, "black"),
        "checkerboard": checkerboard(rgba.size)
    }

    # FIX: Truncate folder name to prevent Windows MAX_PATH (260 char) errors.
    # E-commerce filenames are often SEO-stuffed and extremely long.
    # We keep the first 50 chars and add a 6-char hash to guarantee uniqueness.
    safe_stem = image_path.stem[:50]
    unique_hash = hashlib.md5(image_path.name.encode('utf-8')).hexdigest()[:6]
    safe_dir_name = f"{safe_stem}_{unique_hash}"
    
    report_dir = output_base_dir / safe_dir_name
    report_dir.mkdir(parents=True, exist_ok=True)

    for name, background in backgrounds.items():
        result = background.copy()
        # Paste using the alpha channel as the mask
        result.paste(rgba, (0, 0), rgba.getchannel("A"))
        result.save(report_dir / f"{name}.jpg", quality=95)

    return True, f"Reports saved in: {report_dir}"

def main():
    if len(sys.argv) < 2:
        print("Usage: python engine/quality_check.py <path_to_image_or_folder>")
        print("  Example (Single): python engine/quality_check.py output/mil-boots_removed.png")
        print("  Example (Batch):  python engine/quality_check.py output/")
        sys.exit(1)

    input_path = Path(sys.argv[1])
    output_base_dir = Path("quality_reports")
    output_base_dir.mkdir(parents=True, exist_ok=True)

    if not input_path.exists():
        print(f"❌ Error: Path '{input_path}' does not exist.")
        sys.exit(1)

    # 1. Determine if we are processing a single file or a batch folder
    if input_path.is_file():
        if input_path.suffix.lower() not in {".png", ".jpg", ".jpeg", ".webp"}:
            print(f"❌ Error: Unsupported file type '{input_path.suffix}'.")
            sys.exit(1)
        images_to_process = [input_path]
        
    elif input_path.is_dir():
        # 2. Gather all PNGs (since our BG remover outputs .png)
        images_to_process = sorted([
            f for f in input_path.iterdir() 
            if f.is_file() and f.suffix.lower() == ".png"
        ])
        if not images_to_process:
            print(f"⚠️ No .png images found in '{input_path}'.")
            sys.exit(0)
    else:
        print(f"❌ Error: '{input_path}' is neither a file nor a directory.")
        sys.exit(1)

    print(f"🔍 Found {len(images_to_process)} image(s) to inspect.\n")

    success_count = 0
    fail_count = 0

    # 3. Process with a visual progress bar
    for img_path in tqdm(images_to_process, desc="Generating QA Reports", unit="img"):
        success, message = inspect_single_image(img_path, output_base_dir)
        if success:
            success_count += 1
        else:
            fail_count += 1
            # Use tqdm.write so error logs don't break the progress bar UI
            tqdm.write(f"❌ {img_path.name}: {message}")

    # 4. Final Summary
    print("\n" + "="*50)
    print(f"✅ Quality Check Complete!")
    print(f"   🟢 Success: {success_count}")
    print(f"   🔴 Failed:  {fail_count}")
    print(f"   📁 Reports: {output_base_dir.resolve()}")
    print("="*50)

if __name__ == "__main__":
    main()

