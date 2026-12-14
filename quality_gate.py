from pathlib import Path
from PIL import Image
import shutil

# Adjust these thresholds as you grow the app!
MIN_WIDTH = 400
MIN_HEIGHT = 400
MIN_SIZE_KB = 15

def check_image_quality(img_path):
    """Returns (is_valid, reason)"""
    # 1. Check file size (catches heavily compressed/broken web images)
    file_size_kb = img_path.stat().st_size / 1024
    if file_size_kb < MIN_SIZE_KB:
        return False, f"Too small ({file_size_kb:.1f} KB < {MIN_SIZE_KB} KB)"
        
    # 2. Check dimensions and validity
    try:
        with Image.open(img_path) as img:
            width, height = img.size
            if width < MIN_WIDTH or height < MIN_HEIGHT:
                return False, f"Low res ({width}x{height} < {MIN_WIDTH}x{MIN_HEIGHT})"
    except Exception as e:
        return False, f"Corrupted/Invalid ({e})"
        
    return True, "OK"

def main():
    input_dir = Path("input/web_downloads")
    rejected_dir = input_dir / "_rejected"
    
    if not input_dir.exists():
        print(f"❌ Error: {input_dir} not found. Run download_images.py first.")
        return
        
    rejected_dir.mkdir(exist_ok=True)
    
    image_extensions = {".jpg", ".jpeg", ".png", ".webp"}
    image_files = [f for f in input_dir.iterdir() if f.suffix.lower() in image_extensions]
    
    if not image_files:
        print("⚠️ No images found to check.")
        return
        
    print(f"🔍 Checking quality of {len(image_files)} images...\n")
    
    passed = 0
    failed = 0
    
    for img_path in image_files:
        is_valid, reason = check_image_quality(img_path)
        
        if is_valid:
            passed += 1
        else:
            failed += 1
            print(f"❌ {img_path.name}: {reason}")
            # Quarantine bad images so the AI doesn't process them
            shutil.move(str(img_path), str(rejected_dir / img_path.name))
            
    print("\n" + "="*50)
    print(f"✅ Quality Check Complete!")
    print(f"   🟢 Passed: {passed}")
    print(f"   🔴 Rejected: {failed} (Moved to {rejected_dir.name}/)")
    print("="*50)

if __name__ == "__main__":
    main()