#!/usr/bin/env python3
"""
Data Carousel Generator
Buat carousel TikTok/Instagram untuk jasa analisis data.

Penggunaan:
    python generate.py                          # Generate dengan default
    python generate.py --config config.json     # Generate dengan custom config
    python generate.py --preview                # Buka preview di browser

Output: folder output/ berisi slide HTML siap screenshot atau convert ke PNG.
"""

import argparse
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

TEMPLATE_DIR = Path(__file__).parent / "templates"
OUTPUT_DIR = Path(__file__).parent / "output"

DEFAULT_CONFIG = {
    "brand": {
        "name": "DATA STUDIO",
        "year": "2025",
        "initials": "DS",
        "tagline": "Jasa Analisis Data Profesional"
    },
    "contact": {
        "whatsapp": "+62 812-XXXX-XXXX",
        "email": "datastudio@email.com",
        "instagram": "@datastudio.id",
        "website": "datastudio.id"
    },
    "pricing": {
        "deskriptif": "Rp 50rb–150rb",
        "regresi": "Rp 100rb–350rb",
        "hipotesis": "Rp 80rb–200rb",
        "paket": "Mulai 500rb"
    },
    "software": ["XLS", "R", "SPSS", "PY", "ST", "MN"],
    "software_colors": {
        "XLS": "#217346",
        "R": "#276DC3",
        "SPSS": "#1F4E79",
        "PY": "#3776AB",
        "ST": "#7B2D8E",
        "MN": "#E2571E"
    }
}


def load_config(config_path: Path) -> dict:
    """Load config from JSON file, merge with defaults."""
    with open(config_path) as f:
        user_config = json.load(f)
    
    config = DEFAULT_CONFIG.copy()
    for key in user_config:
        if isinstance(user_config[key], dict) and key in config:
            config[key].update(user_config[key])
        else:
            config[key] = user_config[key]
    return config


def apply_replacements(html: str, config: dict) -> str:
    """Apply config-based replacements to HTML template."""
    brand = config.get("brand", {})
    contact = config.get("contact", {})
    pricing = config.get("pricing", {})
    
    # Brand replacements
    html = html.replace("DATA STUDIO", brand.get("name", "DATA STUDIO"))
    html = html.replace('>2025<', f'>{brand.get("year", "2025")}<')
    html = html.replace('>DS<', f'>{brand.get("initials", "DS")}<')
    
    # Contact replacements
    html = html.replace("+62 812-XXXX-XXXX", contact.get("whatsapp", "+62 812-XXXX-XXXX"))
    html = html.replace("datastudio@email.com", contact.get("email", "datastudio@email.com"))
    html = html.replace("@datastudio.id", contact.get("instagram", "@datastudio.id"))
    html = html.replace("datastudio.id", contact.get("website", "datastudio.id"))
    
    # Pricing replacements
    if pricing:
        html = html.replace("Rp 50rb–150rb", pricing.get("deskriptif", "Rp 50rb–150rb"))
        html = html.replace("Rp 100rb–350rb", pricing.get("regresi", "Rp 100rb–350rb"))
        html = html.replace("Rp 80rb–200rb", pricing.get("hipotesis", "Rp 80rb–200rb"))
        html = html.replace("Mulai 500rb", pricing.get("paket", "Mulai 500rb"))
    
    return html


def generate_carousel(config: dict, output_dir: Path):
    """Generate all carousel slides from templates."""
    output_dir.mkdir(parents=True, exist_ok=True)
    
    slides = [
        "slide_hook.html",
        "slide_pricelist.html",
        "slide_process.html",
        "slide_pricing.html",
        "slide_cta.html"
    ]
    
    print(f"\n🎨 Generating carousel slides...\n")
    
    for i, slide_name in enumerate(slides, 1):
        template_path = TEMPLATE_DIR / slide_name
        if not template_path.exists():
            print(f"  ⚠️  Template not found: {slide_name}")
            continue
        
        html = template_path.read_text(encoding='utf-8')
        html = apply_replacements(html, config)
        
        output_path = output_dir / slide_name
        output_path.write_text(html, encoding='utf-8')
        print(f"  ✅ [{i}/{len(slides)}] {slide_name}")
    
    print(f"\n📁 Output: {output_dir}/")
    print(f"📊 Total: {len(slides)} slides")
    print(f"\n💡 Tips:")
    print(f"   - Buka HTML di browser → screenshot untuk PNG")
    print(f"   - Atau gunakan: python generate.py --convert (perlu Puppeteer)")


def preview(output_dir: Path):
    """Open output directory in browser for preview."""
    index_html = output_dir / "slide_hook.html"
    if not index_html.exists():
        print("❌ Belum ada output. Jalankan generate dulu.")
        return
    
    # Create index page that links all slides
    slides = sorted(output_dir.glob("slide_*.html"))
    index_content = """<!DOCTYPE html>
<html><head><meta charset="UTF-8">
<style>
  body { font-family: system-ui; background: #1a1a1a; color: #fff; padding: 40px; }
  h1 { color: #D4A843; margin-bottom: 24px; }
  a { color: #D4A843; text-decoration: none; display: block; padding: 12px 0; font-size: 18px; }
  a:hover { text-decoration: underline; }
</style></head><body>
<h1>📊 Data Carousel Preview</h1>
"""
    for s in slides:
        index_content += f'<a href="{s.name}">{s.name}</a>\n'
    index_content += "</body></html>"
    
    (output_dir / "index.html").write_text(index_content)
    
    try:
        subprocess.run(["xdg-open", str(output_dir / "index.html")], capture_output=True)
    except FileNotFoundError:
        print(f"📂 Buka manual: {output_dir / 'index.html'}")


def convert_to_png(output_dir: Path):
    """Convert HTML slides to PNG using available tools."""
    slides = sorted(output_dir.glob("slide_*.html"))
    
    # Try wkhtmltoimage first
    if shutil.which("wkhtmltoimage"):
        print("📸 Converting with wkhtmltoimage...")
        for slide in slides:
            png_name = slide.stem + ".png"
            cmd = ["wkhtmltoimage", "--width", "1080", "--height", "1350",
                   "--quality", "95", str(slide), str(output_dir / png_name)]
            subprocess.run(cmd, capture_output=True)
            print(f"  ✅ {png_name}")
        return
    
    # Try python with playwright
    try:
        from playwright.sync_api import sync_playwright
        print("📸 Converting with Playwright...")
        with sync_playwright() as p:
            browser = p.chromium.launch()
            for slide in slides:
                page = browser.new_page(viewport={"width": 1080, "height": 1350})
                page.goto(f"file://{slide.resolve()}")
                page.wait_for_timeout(2000)
                png_name = slide.stem + ".png"
                page.screenshot(path=str(output_dir / png_name), full_page=False)
                print(f"  ✅ {png_name}")
            browser.close()
        return
    except ImportError:
        pass
    
    print("⚠️  Tidak ada converter ditemukan.")
    print("   Install salah satu:")
    print("   - wkhtmltoimage: apt install wkhtmltopdf")
    print("   - playwright: pip install playwright && playwright install chromium")
    print("   - Atau screenshot manual dari browser")


def main():
    parser = argparse.ArgumentParser(
        description='Data Carousel Generator - Buat konten carousel untuk jasa analisis data'
    )
    parser.add_argument('--config', '-c', help='File JSON konfigurasi brand & kontak')
    parser.add_argument('--output', '-o', default=str(OUTPUT_DIR), help='Folder output')
    parser.add_argument('--preview', action='store_true', help='Buka preview di browser')
    parser.add_argument('--convert', action='store_true', help='Convert HTML ke PNG')
    parser.add_argument('--dry-run', action='store_true', help='Tampilkan config tanpa generate')

    args = parser.parse_args()
    output_dir = Path(args.output)

    if args.config:
        config = load_config(Path(args.config))
    else:
        config = DEFAULT_CONFIG

    if args.dry_run:
        print(json.dumps(config, indent=2, ensure_ascii=False))
        return

    generate_carousel(config, output_dir)

    if args.preview:
        preview(output_dir)
    elif args.convert:
        convert_to_png(output_dir)


if __name__ == '__main__':
    main()
