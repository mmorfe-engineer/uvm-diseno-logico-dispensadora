#!/usr/bin/env python3
"""Generador de hoja de contacto y preview para Libro Técnico V4 con fuentes TrueType."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
PAGES_DIR = Path("/tmp/v4_pages")
REPORT_PATH = ROOT / "reports/hoja_contacto_libro_v4.png"
PREVIEW_PATH = ROOT / "dist/preview_v4.png"

FONT_TITLE = ImageFont.truetype(str(ROOT / "assets/fuentes/Arial-Bold.ttf"), 20)
FONT_SUB = ImageFont.truetype(str(ROOT / "assets/fuentes/Arial.ttf"), 14)
FONT_BADGE = ImageFont.truetype(str(ROOT / "assets/fuentes/Arial-Bold.ttf"), 11)

def make_contact_sheet():
    cols = 4
    rows = 7
    thumb_w = 320
    thumb_h = int(thumb_w * 1754 / 1240)
    pad = 24
    margin_x = 36
    margin_top = 80
    margin_bottom = 40
    
    total_w = margin_x * 2 + cols * thumb_w + (cols - 1) * pad
    total_h = margin_top + rows * thumb_h + (rows - 1) * pad + margin_bottom
    
    sheet = Image.new("RGB", (total_w, total_h), (245, 247, 248))
    draw = ImageDraw.Draw(sheet)
    
    # Title
    draw.text((margin_x, 22), "UVM DISEÑO LÓGICO I · LIBRO TÉCNICO V4 DEFINITIVO (26 PÁGINAS A4)", font=FONT_TITLE, fill=(20, 30, 40))
    draw.text((margin_x, 48), "Hoja de contacto de verificación editorial y curricular · Universidad Valle del Momboy 2026-C", font=FONT_SUB, fill=(100, 110, 120))
    
    page_files = sorted(PAGES_DIR.glob("page-*.png"))
    for idx, ppath in enumerate(page_files[:26]):
        c = idx % cols
        r = idx // cols
        x = margin_x + c * (thumb_w + pad)
        y = margin_top + r * (thumb_h + pad)
        
        im = Image.open(ppath)
        im_resized = im.resize((thumb_w, thumb_h), Image.Resampling.LANCZOS)
        sheet.paste(im_resized, (x, y))
        draw.rectangle([x, y, x + thumb_w, y + thumb_h], outline=(200, 205, 210), width=1)
        # Folio badge
        badge_text = f"Pág. {idx+1:02d}"
        draw.rectangle([x + 6, y + 6, x + 60, y + 24], fill=(240, 240, 240), outline=(150, 150, 150))
        draw.text((x + 10, y + 9), badge_text, font=FONT_BADGE, fill=(30, 30, 30))
        
    sheet.save(REPORT_PATH, quality=95)
    print(f"Hoja de contacto generada: {REPORT_PATH} ({sheet.size})")

def make_preview():
    # 4 featured pages: 1 (cover), 2 (TOC), 11 (Architecture), 15 (Power stage)
    featured = [1, 2, 11, 15]
    cols = 2
    rows = 2
    thumb_w = 600
    thumb_h = int(thumb_w * 1754 / 1240)
    pad = 30
    margin_x = 40
    margin_top = 80
    margin_bottom = 40
    
    total_w = margin_x * 2 + cols * thumb_w + (cols - 1) * pad
    total_h = margin_top + rows * thumb_h + (rows - 1) * pad + margin_bottom
    
    sheet = Image.new("RGB", (total_w, total_h), (250, 252, 253))
    draw = ImageDraw.Draw(sheet)
    
    draw.text((margin_x, 22), "UVM · DISPENSADORA AUTOMÁTICA TTL 8 GOLOSINAS · V4 DEFINITIVA", font=FONT_TITLE, fill=(15, 30, 45))
    draw.text((margin_x, 48), "Muestra de páginas clave: Portada, Contenido, Arquitectura de 7 Bloques y Etapa de Potencia", font=FONT_SUB, fill=(90, 105, 115))
    
    for idx, p_num in enumerate(featured):
        c = idx % cols
        r = idx // cols
        x = margin_x + c * (thumb_w + pad)
        y = margin_top + r * (thumb_h + pad)
        
        ppath = PAGES_DIR / f"page-{p_num:02d}.png"
        im = Image.open(ppath)
        im_resized = im.resize((thumb_w, thumb_h), Image.Resampling.LANCZOS)
        sheet.paste(im_resized, (x, y))
        draw.rectangle([x, y, x + thumb_w, y + thumb_h], outline=(180, 190, 200), width=1)
        
    sheet.save(PREVIEW_PATH, quality=95)
    print(f"Preview generado: {PREVIEW_PATH} ({sheet.size})")

if __name__ == "__main__":
    make_contact_sheet()
    make_preview()
