import json
import requests
import re
from pathlib import Path
from tqdm import tqdm
from urllib.parse import urlparse, unquote

def slugify(text):
    """Converts product names into safe, short filenames."""
    text = text.lower().strip()
    text = re.sub(r'[^\w\s-]', '', text)
    text = re.sub(r'[\s_-]+', '_', text)
    return text[:40] # Limit length to avoid Windows path limits

def get_unique_images(json_path):
    with open(json_path, 'r', encoding='utf-8') as f:
        products = json.load(f)
    
    unique_images = []
    seen_urls = set()
    
    for product in products:
        name = product.get("name", "unknown_product")
        slug = slugify(name)
        
        for url in product.get("images", []):
            # 1. Clean up trailing spaces from the JSON
            clean_url = url.strip()
            if not clean_url:
                continue
                
            # 2. Deduplicate globally
            if clean_url not in seen_urls:
                seen_urls.add(clean_url)
                
                # Extract original filename from URL
                parsed = urlparse(clean_url)
                filename = unquote(Path(parsed.path).name)
                if not filename:
                    filename = "image.jpg" 
                
                unique_images.append({
                    "url": clean_url,
                    # Prefix with product name to avoid overwriting different images with the same filename
                    "save_name": f"{slug}_{filename}" 
                })
                
    return unique_images

def main():
    json_path = Path("products.json")
    output_dir = Path("input/web_downloads")
    output_dir.mkdir(parents=True, exist_ok=True)
    
    if not json_path.exists():
        print(f"❌ Error: {json_path} not found in project root.")
        return
        
    print("📖 Parsing products.json...")
    images_to_download = get_unique_images(json_path)
    print(f"🔗 Found {len(images_to_download)} unique image URLs to download.")
    
    print("\n🚀 Starting downloads...\n")
    success = 0
    failed = 0
    
    for item in tqdm(images_to_download, desc="Downloading"):
        save_path = output_dir / item["save_name"]
        if save_path.exists():
            success += 1
            continue # Skip if already downloaded
            
        try:
            # Timeout after 10 seconds, stream to save RAM
            response = requests.get(item["url"], timeout=10, stream=True)
            response.raise_for_status()
            
            with open(save_path, 'wb') as f:
                for chunk in response.iter_content(chunk_size=8192):
                    f.write(chunk)
            success += 1
        except Exception as e:
            failed += 1
            tqdm.write(f"❌ Failed: {item['url']} ({e})")
            
    print("\n" + "="*50)
    print(f"✅ Download Complete!")
    print(f"   🟢 Success: {success}")
    print(f"   🔴 Failed:  {failed}")
    print(f"   📁 Saved to: {output_dir.resolve()}")
    print("="*50)

if __name__ == "__main__":
    main()