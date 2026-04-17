# 📊 Data Carousel Generator

> Generator carousel **TikTok & Instagram** untuk jasa analisis data — siap posting dalam hitungan detik.

[![Python](https://img.shields.io/badge/Python-3.10+-blue.svg)](https://python.org)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

---

## 🎯 Apa Ini?

Tool untuk membuat **carousel post** (slide bergambar) untuk promosi jasa analisis data di TikTok dan Instagram. Desain terinspirasi dari poster **EXOTIC Biro Olah Data HIMASTA UGM** — profesional, clean, dengan palet warna beige + mustard/gold.

**5 slides siap pakai:**

| Slide | Konten | Tujuan |
|-------|--------|--------|
| 1. **Hook** | "Pusing olah data skripsi?" | Tarik perhatian, masalah yang relate |
| 2. **Pricelist** | Daftar layanan analisis data | Tunjukkan apa yang ditawarkan |
| 3. **Process** | 4 langkah proses kerja | Jelaskan cara kerja, build trust |
| 4. **Pricing** | Harga per kategori | Transparansi harga |
| 5. **CTA** | Kontak & ajakan | Konversi: hubungi sekarang! |

---

## 🚀 Quick Start

```bash
# 1. Clone repo
git clone https://github.com/YOUR_USERNAME/data-carousel-generator.git
cd data-carousel-generator

# 2. Generate dengan default config
python3 generate.py

# 3. Buka output di browser
ls output/
# slide_hook.html, slide_pricelist.html, slide_process.html, ...
```

### Custom Branding

```bash
# Edit config_sample.json sesuai brand kamu, lalu:
python3 generate.py --config config_sample.json

# Atau convert langsung ke PNG (butuh wkhtmltoimage atau playwright)
python3 generate.py --convert
```

---

## 📁 Struktur Project

```
data-carousel-generator/
├── generate.py              ← Script utama
├── config_sample.json       ← Template konfigurasi
├── templates/
│   ├── slide_hook.html      ← Slide 1: Hook / masalah
│   ├── slide_pricelist.html ← Slide 2: Daftar layanan
│   ├── slide_process.html   ← Slide 3: Proses kerja
│   ├── slide_pricing.html   ← Slide 4: Harga
│   └── slide_cta.html       ← Slide 5: CTA / kontak
├── output/                  ← Hasil generate (HTML)
└── README.md
```

---

## ⚙️ Konfigurasi

Edit `config_sample.json` atau buat file JSON baru:

```json
{
  "brand": {
    "name": "DATA STUDIO",      // Nama brand di header
    "year": "2025",             // Tahun
    "initials": "DS",           // Inisial untuk logo
    "tagline": "Jasa Analisis Data Profesional"
  },
  "contact": {
    "whatsapp": "+62 812-XXXX-XXXX",
    "email": "hello@datastudio.id",
    "instagram": "@datastudio.id",
    "website": "datastudio.id"
  },
  "pricing": {
    "deskriptif": "Rp 50rb–150rb",
    "regresi": "Rp 100rb–350rb",
    "hipotesis": "Rp 80rb–200rb",
    "paket": "Mulai 500rb"
  }
}
```

### Parameter CLI

| Parameter | Default | Deskripsi |
|-----------|---------|-----------|
| `--config` / `-c` | default | File JSON konfigurasi |
| `--output` / `-o` | `./output` | Folder output |
| `--preview` | — | Buka preview di browser |
| `--convert` | — | Convert HTML → PNG |
| `--dry-run` | — | Tampilkan config tanpa generate |

---

## 🎨 Desain

### Style Guide

| Elemen | Nilai |
|--------|-------|
| **Warna utama** | Mustard/Gold `#D4A843` |
| **Background** | Cream `#FAF7F2` |
| **Teks** | Charcoal `#2D2D2D` |
| **Font judul** | Space Grotesk (display) |
| **Font body** | Poppins (body) |
| **Rasio** | 1080 × 1350px (4:5 Instagram) |
| **Border radius** | 28px (content box), 16px (cards) |

### Software Icons

Carousel mendukung ikon software berikut:

| Icon | Warna | Software |
|------|-------|----------|
| XLS | `#217346` | Microsoft Excel |
| R | `#276DC3` | R / RStudio |
| SPSS | `#1F4E79` | IBM SPSS |
| PY | `#3776AB` | Python |
| ST | `#7B2D8E` | Stata |
| MN | `#E2571E` | Minitab |

Warna bisa di-custom lewat `software_colors` di config.

---

## 📸 Convert ke PNG

### Opsi 1: wkhtmltoimage (rekomendasi)
```bash
apt install wkhtmltopdf   # Linux
brew install wkhtmltopdf  # macOS

python3 generate.py --convert
```

### Opsi 2: Playwright
```bash
pip install playwright
playwright install chromium

python3 generate.py --convert
```

### Opsi 3: Screenshot Manual
1. Buka file HTML di browser
2. Set viewport ke 1080×1350 (gunakan DevTools → Toggle Device Toolbar)
3. Screenshot (Ctrl+Shift+P → "Capture screenshot")

---

## 📱 Cara Posting

### Instagram (Carousel)
1. Buka Instagram → Create Post → Select Multiple
2. Upload 5 slide dalam urutan: Hook → Pricelist → Process → Pricing → CTA
3. Tambah caption menarik + hashtag relevan
4. Post!

### TikTok (Carousel / Photo Mode)
1. Buka Tiktok → Create → Photo Mode
2. Upload 5 slide
3. Tambah musik trending
4. Tambah caption + hashtag

### Tips Konten
- **Hook** harus kuat di slide pertama — ini yang bikin orang swipe
- **Harga** transparan = trust builder
- **CTA** jelas — kasih tau orang harus ngapain
- Posting di jam aktif: 12:00-14:00 atau 19:00-21:00

---

## 🛠️ Kustomisasi Lanjutan

### Tambah Slide Baru

1. Buat file HTML baru di `templates/`
2. Gunakan class yang sama dengan slide existing
3. Tambah nama file ke list `slides` di `generate.py`
4. Tambah replacement pattern di `apply_replacements()` jika perlu

### Ubah Warna Tema

Edit CSS variables di setiap template:
```css
:root {
  --mustard: #D4A843;   /* Ubah warna aksen */
  --cream: #FAF7F2;     /* Ubah background */
  --black: #1A1A1A;     /* Ubah warna teks gelap */
}
```

### Tambah Font

Ganti import Google Fonts di `<head>`:
```html
<link href="https://fonts.googleapis.com/css2?family=YOUR_FONT:wght@400;700&display=swap" rel="stylesheet">
```

---

## 📄 License

MIT License

---

## 🙏 Inspirasi

Desain terinspirasi dari poster **EXOTIC Biro Olah Data HIMASTA UGM**

---

<div align="center">

**⭐ Star repo ini jika bermanfaat!**

</div>
