"""
services/scraper.py
Dedicated web scraper & catalog downloader for product-bg-remover.
Supports:
- Static pages & Classic pagination
- products.json catalogs (WooCommerce Store API format + legacy format)
  with Smart Naming & Manifest generation
"""
import hashlib
import html
import json
import re
import time
from pathlib import Path
from typing import List, Optional, Set, Tuple, Union, Callable
from urllib.parse import urljoin, urlparse
import requests
from bs4 import BeautifulSoup
from PIL import Image

# ------------------------------------------------------------------
# Constants
# ------------------------------------------------------------------
MIN_WIDTH, MIN_HEIGHT = 400, 400
MIN_FILE_SIZE = 15 * 1024          # 15 KB
MAX_FILENAME_STEM = 50
DEFAULT_TIMEOUT = 20
MAX_PAGES = 40                     # safety limit for pagination
REQUEST_DELAY = 0.6                # polite delay between page requests
USER_AGENT = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
    "AppleWebKit/537.36 (KHTML, like Gecko) "
    "Chrome/120.0.0.0 Safari/537.36"
)
IMAGE_EXTENSIONS = {".jpg", ".jpeg", ".png", ".webp", ".avif"}

# ------------------------------------------------------------------
# Helpers
# ------------------------------------------------------------------
def safe_stem(original: str, max_len: int = MAX_FILENAME_STEM) -> str:
    """Truncate + short hash → Windows path-safe filename."""
    stem = Path(original).stem
    h = hashlib.md5(original.encode("utf-8")).hexdigest()[:6]
    clean = "".join(c if c.isalnum() or c in "-" else " " for c in stem)
    return f"{clean[:max_len]}_{h}"

def quality_gate(path: Path) -> Tuple[bool, str]:
    """Reject tiny / low-resolution / unreadable images."""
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

def download_url(url: str, dest_dir: Path, custom_filename: Optional[str] = None) -> Tuple[Optional[Path], str]:
    """
    Download a single image URL → local path.
    Returns: (path, filename_used) or (None, reason) on failure.
    """
    try:
        resp = requests.get(url.strip(), timeout=DEFAULT_TIMEOUT, stream=True, headers={"User-Agent": USER_AGENT})
        resp.raise_for_status()
        content_type = resp.headers.get("content-type", "")
        ext = ".jpg"
        if "png" in content_type:
            ext = ".png"
        elif "webp" in content_type:
            ext = ".webp"
        elif "avif" in content_type:
            ext = ".avif"
            
        if custom_filename:
            name = custom_filename + ext
        else:
            name = safe_stem(url) + ext
            
        path = dest_dir / name
        with open(path, "wb") as f:
            for chunk in resp.iter_content(8192):
                f.write(chunk)
        return path, name
    except Exception as e:
        return None, str(e)

# ------------------------------------------------------------------
# Internal helpers
# ------------------------------------------------------------------
def _session() -> requests.Session:
    s = requests.Session()
    s.headers.update({"User-Agent": USER_AGENT})
    return s

def _extract_images_from_soup(soup: BeautifulSoup, base_url: str) -> Set[str]:
    urls: Set[str] = set()
    def add(u: str):
        if not u: return
        full = urljoin(base_url, u.strip())
        if full.startswith("http") and any(ext in full.lower() for ext in IMAGE_EXTENSIONS):
            lower = full.lower()
            if any(x in lower for x in ("pixel", "tracker", "1x1", "spacer", "favicon", "logo-small")):
                return
            urls.add(full)
            
    for img in soup.find_all("img"):
        for attr in ("src", "data-src", "data-lazy-src", "data-original", "data-large_image"):
            add(img.get(attr))
        srcset = img.get("srcset") or img.get("data-srcset")
        if srcset:
            candidates = []
            for part in srcset.split(","):
                bits = part.strip().split()
                if not bits: continue
                u, w = bits[0], 0
                if len(bits) > 1 and bits[1].endswith("w"):
                    try: w = int(bits[1][:-1])
                    except ValueError: pass
                candidates.append((w, u))
            if candidates:
                candidates.sort(key=lambda x: x[0], reverse=True)
                add(candidates[0][1])
                
    for source in soup.find_all("source"):
        srcset = source.get("srcset") or source.get("data-srcset")
        if srcset:
            for part in srcset.split(","):
                add(part.strip().split()[0])
    return urls

def _find_next_page_url(soup: BeautifulSoup, current_url: str) -> Optional[str]:
    link = soup.find("link", rel="next")
    if link and link.get("href"): return urljoin(current_url, link["href"])
    a_next = soup.find("a", rel="next")
    if a_next and a_next.get("href"): return urljoin(current_url, a_next["href"])
    
    next_texts = {"next", "load more", "»", "›", "older posts", "next page"}
    for a in soup.find_all("a", href=True):
        text = (a.get_text() or "").strip().lower()
        if text in next_texts or "load more" in text:
            return urljoin(current_url, a["href"])
            
    page_links = set()
    for a in soup.find_all("a", href=True):
        m = re.search(r"/page/(\d+)/?", a["href"])
        if m: page_links.add(int(m.group(1)))
        
    if page_links:
        current_page = 1
        m_cur = re.search(r"/page/(\d+)/?", current_url)
        if m_cur: current_page = int(m_cur.group(1))
        next_num = current_page + 1
        if next_num in page_links or next_num <= max(page_links):
            if m_cur:
                return re.sub(r"/page/\d+/?", f"/page/{next_num}/", current_url)
            else:
                parsed = urlparse(current_url)
                return f"{parsed.scheme}://{parsed.netloc}{parsed.path.rstrip('/')}/page/{next_num}/"
    return None

def _scrape_single_page(session: requests.Session, page_url: str) -> Tuple[Set[str], Optional[str]]:
    resp = session.get(page_url, timeout=DEFAULT_TIMEOUT)
    resp.raise_for_status()
    soup = BeautifulSoup(resp.text, "html.parser")
    return _extract_images_from_soup(soup, page_url), _find_next_page_url(soup, page_url)

def _extract_product_metadata(url: str, session: requests.Session) -> Optional[dict]:
    """Extract full product metadata from a WooCommerce product page."""
    try:
        resp = session.get(url, timeout=DEFAULT_TIMEOUT)
        resp.raise_for_status()
        soup = BeautifulSoup(resp.text, 'html.parser')
        
        product_data = None
        for script in soup.find_all('script', type='application/ld+json'):
            try:
                data = json.loads(script.string)
                if isinstance(data, dict):
                    if data.get('@type') == 'Product':
                        product_data = data
                        break
                    elif data.get('@graph'):
                        for item in data['@graph']:
                            if item.get('@type') in ['Product', 'ProductGroup']:
                                product_data = item
                                break
            except json.JSONDecodeError:
                continue
                
        if not product_data:
            return None
            
        name = html.unescape(product_data.get('name', '')).strip()
        description = html.unescape(product_data.get('description', '')).strip()
        
        category_str = html.unescape(product_data.get('category', ''))
        categories = [c.strip() for c in re.split(r'\s*[>\\/]\s*', category_str) if c.strip()]
        
        images = []
        img_data = product_data.get('image')
        if isinstance(img_data, list):
            images = [img.get('url') if isinstance(img, dict) else img for img in img_data if img]
        elif isinstance(img_data, dict):
            images = [img_data.get('url')] if img_data.get('url') else []
        elif isinstance(img_data, str):
            images = [img_data]
            
        price = 0
        stricken_price = 0
        currency = "KSH"
        is_available = True
        
        has_variant = product_data.get('hasVariant', [])
        if has_variant and isinstance(has_variant, list):
            first_variant = has_variant[0]
            variant_offers = first_variant.get('offers', {})
            if variant_offers:
                price = round(float(variant_offers.get('price', 0)))
                currency = variant_offers.get('priceCurrency', 'KSH').upper()
                if currency == 'KES': currency = 'KSH'
                availability = variant_offers.get('availability', '')
                is_available = 'instock' in availability.lower()
        else:
            offers = product_data.get('offers')
            if offers:
                if isinstance(offers, list): offers = offers[0]
                price = round(float(offers.get('price', 0)))
                currency = offers.get('priceCurrency', 'KSH').upper()
                if currency == 'KES': currency = 'KSH'
                availability = offers.get('availability', '')
                is_available = 'instock' in availability.lower()
            
        sku = str(product_data.get('sku', '')).strip()
        if not sku or sku.upper() == 'N/A':
            sku_meta = soup.find('span', class_='sku')
            if sku_meta:
                sku = sku_meta.get_text(strip=True).replace('SKU:', '').strip()
                
        sizes = []
        colors = []
        
        color_str = product_data.get('color', '')
        if color_str:
            colors = [c.strip().capitalize() for c in re.split(r'[,/]', color_str) if c.strip()]
            
        size_select = soup.find('select', id=lambda x: x and 'size' in x.lower())
        if size_select:
            sizes = [opt.get_text(strip=True) for opt in size_select.find_all('option') if opt.get_text(strip=True).lower() not in ['choose an option', 'clear']]
            
        price_wrapper = soup.find('p', class_='price') or soup.find('div', class_='price')
        if price_wrapper:
            del_tag = price_wrapper.find('del')
            if del_tag:
                price_text = del_tag.get_text(strip=True)
                match = re.search(r'[\d,]+\.?\d*', price_text.replace(',', ''))
                if match:
                    stricken_price = round(float(match.group().replace(',', '')))
                    
        discount_pct = 0
        if stricken_price > 0 and price > 0:
            discount_pct = round(((stricken_price - price) / stricken_price) * 100)
            
        return {
            "id": 0, "name": name, "description": description,
            "current_price": price, "stricken_price": stricken_price,
            "discount_pct": discount_pct, "currency": currency,
            "sizes": sizes, "colors": colors if colors else ["Unknown"],
            "categories": categories, "images": images,
            "sku": sku, "stockLevel": 10 if is_available else 0,
            "isAvailable": is_available, "isFeatured": False,
            "product_url": url
        }
    except Exception as e:
        print(f"[metadata] Error extracting {url}: {e}")
        return None

# ------------------------------------------------------------------
# Public scraping API
# ------------------------------------------------------------------
def scrape_images_from_url(page_url: str) -> List[str]:
    session = _session()
    all_images: Set[str] = set()
    visited: Set[str] = set()
    current = page_url
    pages_fetched = 0
    
    while current and pages_fetched < MAX_PAGES:
        if current in visited: break
        visited.add(current)
        pages_fetched += 1
        try:
            images, next_url = _scrape_single_page(session, current)
            all_images.update(images)
            print(f"[scrape] page {pages_fetched}: {len(images)} images → total unique {len(all_images)}")
        except Exception as e:
            print(f"[scrape] Failed page {current}: {e}")
            break
        if not next_url or next_url in visited: break
        current = next_url
        time.sleep(REQUEST_DELAY)
    return sorted(all_images)

def scrape_woocommerce_catalog(
    category_url: str,
    progress_callback: Optional[Callable[[int, int, str], None]] = None,
) -> List[dict]:
    """
    Scrape a WooCommerce category page (with pagination) and extract 
    full product metadata for each product. Returns a list of product dicts.
    """
    session = _session()
    product_urls: List[str] = []
    visited: Set[str] = set()
    current = category_url
    pages_fetched = 0
    
    while current and pages_fetched < MAX_PAGES:
        if current in visited: break
        visited.add(current)
        pages_fetched += 1
        try:
            resp = session.get(current, timeout=DEFAULT_TIMEOUT)
            resp.raise_for_status()
            soup = BeautifulSoup(resp.text, "html.parser")
            
            for a in soup.find_all('a', href=True):
                parent = a.find_parent(class_=lambda x: x and ('product-title' in str(x).lower() or 'woocommerce-loop-product__title' in str(x).lower()))
                if parent:
                    href = a['href']
                    if href.startswith('http') and href not in product_urls:
                        product_urls.append(href)
            
            msg = f"page {pages_fetched}: found {len(product_urls)} product URLs so far"
            print(f"[catalog] {msg}")
            if progress_callback:
                progress_callback(pages_fetched, 0, f"Scanning page {pages_fetched}… {len(product_urls)} products found")
            
            next_url = _find_next_page_url(soup, current)
            if not next_url or next_url in visited: break
            current = next_url
            time.sleep(REQUEST_DELAY)
        except Exception as e:
            print(f"[catalog] Failed page {current}: {e}")
            if progress_callback:
                progress_callback(pages_fetched, 0, f"Failed page {current}: {e}")
            break
            
    total_products = len(product_urls)
    if progress_callback:
        progress_callback(0, total_products, f"Found {total_products} products. Starting metadata extraction…")
    
    products = []
    for i, url in enumerate(product_urls):
        msg = f"extracting metadata {i+1}/{total_products}: {url}"
        print(f"[catalog] {msg}")
        if progress_callback:
            progress_callback(i + 1, total_products, f"Product {i+1}/{total_products}")
        
        meta = _extract_product_metadata(url, session)
        if meta:
            meta['id'] = i + 1
            products.append(meta)
        time.sleep(REQUEST_DELAY)
        
    if progress_callback:
        progress_callback(total_products, total_products, f"Done. Extracted {len(products)} products.")
        
    return products


def parse_json_catalog(json_path: Path) -> List[dict]:
    """
    Extract image URLs from a products.json file, preserving the link
    to the parent product metadata for smart naming.
    
    Handles BOTH formats:
      1. WooCommerce Store API:  images: [{"id": 1, "src": "https://..."}, ...]
      2. Legacy / custom:        images: ["https://...", "https://..."]
    
    Returns a list of dicts:
      {url, product_id, product_name_full, product_name_safe, image_index, product_url}
    """
    with open(json_path, encoding="utf-8") as f:
        data = json.load(f)
        
    items = []
    seen_urls: Set[str] = set()
    products_list = data if isinstance(data, list) else data.get("products", [])
    
    for product in products_list:
        if not isinstance(product, dict):
            continue
            
        prod_id = product.get("id", "unknown")
        full_name = html.unescape(product.get("name", "Unknown Product")).strip()
        product_url = product.get("permalink") or product.get("product_url") or ""
        
        # Create a safe, short version of the name for filenames (max 25 chars)
        safe_name = "".join(c if c.isalnum() or c in "-" else " " for c in full_name).strip()
        safe_name = safe_name.replace(" ", "_")[:25]
        if not safe_name:
            safe_name = "product"
        
        images_raw = product.get("images", [])
        if not isinstance(images_raw, list):
            images_raw = []
            
        if len(images_raw) > 0:
            for idx, img_entry in enumerate(images_raw):
                img_url = None
                # Format 1: WooCommerce Store API object {"id": ..., "src": "https://..."}
                if isinstance(img_entry, dict):
                    img_url = img_entry.get("src")
                # Format 2: Plain string URL
                elif isinstance(img_entry, str):
                    img_url = img_entry
                    
                if img_url and isinstance(img_url, str) and img_url.strip().startswith("http"):
                    img_url = img_url.strip()
                    # Deduplicate within this product (WooCommerce sometimes repeats images)
                    if img_url not in seen_urls:
                        seen_urls.add(img_url)
                        items.append({
                            "url": img_url,
                            "product_id": prod_id,
                            "product_name_full": full_name,
                            "product_name_safe": safe_name,
                            "image_index": idx,
                            "product_url": product_url,
                        })
        else:
            # Fallback: look for single-image keys
            for key in ("url", "image", "image_url", "src", "photo"):
                val = product.get(key)
                if isinstance(val, str) and val.strip().startswith("http"):
                    val = val.strip()
                    if val not in seen_urls:
                        seen_urls.add(val)
                        items.append({
                            "url": val,
                            "product_id": prod_id,
                            "product_name_full": full_name,
                            "product_name_safe": safe_name,
                            "image_index": 0,
                            "product_url": product_url,
                        })
                    break
    return items


# ------------------------------------------------------------------
# Main Orchestrator
# ------------------------------------------------------------------
def run_download_job(
    source: str,
    output_dir: Path,
    enable_gate: bool = True,
    progress_callback=None,
) -> dict:
    """Run a complete download job from either a URL or JSON file."""
    source_path = Path(source)
    source_type = "Unknown"
    image_items: List[dict] = []
    
    if source_path.is_file() and source_path.suffix.lower() == ".json":
        source_type = "JSON File"
        image_items = parse_json_catalog(source_path)
    elif source.startswith("http"):
        source_type = "Web Scrape (with pagination)"
        if progress_callback:
            progress_callback(0, 1, "Scraping webpage(s) for images…")
        urls = scrape_images_from_url(source)
        image_items = [
            {"url": u, "product_id": "scrape", "product_name_full": "Scraped Image",
             "product_name_safe": "scraped", "image_index": i, "product_url": ""}
            for i, u in enumerate(urls)
        ]
    else:
        raise ValueError(f"Source must be a .json file path or an http(s) URL. Got: {source}")
        
    if not image_items:
        raise ValueError("No valid image URLs found in the provided source.")
        
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)
    
    log_lines = [f"Source: {source_type} | Total unique URLs: {len(image_items)}"]
    downloaded, rejected, failed = 0, 0, 0
    total = len(image_items)
    
    manifest = []
    
    for i, item in enumerate(image_items):
        if progress_callback:
            progress_callback(i, total, f"Downloading {i+1}/{total}")
            
        url = item["url"]
        prod_id = str(item.get("product_id", "unknown")).replace(" ", "_").replace(".", "_")
        safe_name = item.get("product_name_safe", "product")
        img_idx = item.get("image_index", 0)
        full_name = item.get("product_name_full", "Unknown")
        
        h = hashlib.md5(url.encode("utf-8")).hexdigest()[:6]
        custom_filename = f"{prod_id}_{safe_name}_{img_idx}_{h}"
            
        path, filename_or_error = download_url(url, output_dir, custom_filename=custom_filename)
        
        if path is None:
            failed += 1
            log_lines.append(f"FAILED download  {url} → {filename_or_error}")
            continue
            
        if enable_gate:
            ok, reason = quality_gate(path)
            if not ok:
                path.unlink(missing_ok=True)
                rejected += 1
                log_lines.append(f"REJECTED  {filename_or_error} → {reason}")
                continue
                
        downloaded += 1
        log_lines.append(f"OK        {filename_or_error}")
        
        manifest.append({
            "filename": filename_or_error,
            "product_id": prod_id,
            "product_name": full_name,
            "product_url": item.get("product_url", ""),
            "original_url": url,
            "image_index": img_idx,
        })
        
    manifest_path = output_dir / "download_manifest.json"
    with open(manifest_path, "w", encoding="utf-8") as f:
        json.dump(manifest, f, indent=2, ensure_ascii=False)
    log_lines.append(f"[MANIFEST] Saved mapping to {manifest_path.name}")
        
    if progress_callback:
        progress_callback(total, total, "Done")
        
    return {
        "source_type": source_type,
        "downloaded": downloaded,
        "rejected": rejected,
        "failed": failed,
        "folder": str(output_dir),
        "log": "\n".join(log_lines),
    }

# ------------------------------------------------------------------
# CLI Entry Point
# ------------------------------------------------------------------
def main():
    import argparse
    from datetime import datetime
    
    parser = argparse.ArgumentParser(description="Download product images with smart naming and manifest generation.")
    parser.add_argument("source", help="Path to products.json OR an http(s) URL to scrape.")
    parser.add_argument("-o", "--output", default=None, help="Output directory (default: downloads/<timestamp>).")
    parser.add_argument("--mode", choices=["download", "catalog"], default="download", help="Operation mode.")
    parser.add_argument("--no-gate", action="store_true", help="Disable the quality gate.")
    args = parser.parse_args()
    
    if args.output:
        output_dir = Path(args.output)
    else:
        ts = datetime.now().strftime("%Y%m%d_%H%M%S")
        if args.mode == "catalog":
            output_dir = Path("catalog") / f"catalog_{ts}"
        else:
            output_dir = Path("downloads") / f"scraped_{ts}"
            
    print(f"🎯 Source: {args.source}")
    print(f"📁 Output: {output_dir.resolve()}\n")
    
    def progress(current, total, message):
        if total > 0:
            print(f"[{current/total*100:5.1f}%] {message}")
        else:
            print(f"       {message}")

    try:
        if args.mode == "catalog":
            if not args.source.startswith("http"):
                raise ValueError("Catalog mode requires an http(s) URL.")
            print("🚀 Starting catalog metadata extraction...")
            products = scrape_woocommerce_catalog(args.source, progress_callback=progress)
            output_dir.mkdir(parents=True, exist_ok=True)
            json_path = output_dir / "products.json"
            with open(json_path, "w", encoding="utf-8") as f:
                json.dump(products, f, indent=2, ensure_ascii=False)
            print(f"\n✅ Catalog Generation Complete! Products extracted: {len(products)}")
            print(f"📁 Saved to: {json_path.resolve()}")
        else:
            result = run_download_job(
                source=args.source,
                output_dir=output_dir,
                enable_gate=not args.no_gate,
                progress_callback=progress,
            )
            print("\n" + "=" * 60)
            print(f"✅ Download Complete!")
            print(f"   🟢 Downloaded : {result['downloaded']}")
            print(f"   🟡 Rejected   : {result['rejected']}")
            print(f"   🔴 Failed     : {result['failed']}")
            print(f"   📁 Folder     : {result['folder']}")
            print(f"   📜 Manifest   : {result['folder']}/download_manifest.json")
            print("=" * 60)
    except Exception as e:
        print(f"\n❌ Error: {e}")

if __name__ == "__main__":
    main()