#!/usr/bin/env python3
"""Genera la edición académica o institucional del libro a partir del HTML."""
import argparse
import os
from pathlib import Path
import re
import subprocess
from imprimir_html import imprimir

ROOT = Path(__file__).resolve().parents[1]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--edicion", choices=["privada", "publica"], default="privada")
    parser.add_argument("--fuentes", type=Path, default=os.environ.get("FUENTES_ARIAL"))
    parser.add_argument("--solo-html", action="store_true")
    args = parser.parse_args()
    html = ROOT / "site/index.html"
    pdf = ROOT / "dist/libro_tecnico.pdf"
    if args.edicion == "publica":
        page = html.read_text()
        page, n = re.subn(r'<div class="autoria">.*?</div>', '<div class="autoria"><strong>Ingeniería de la Computación</strong><br>Universidad Valle del Momboy</div>', page, flags=re.S)
        if n != 1 or re.search(r'\bC\.I\.|\bMorfe\b|\bCarballo\b', page):
            raise SystemExit("Revise la autoría de la edición institucional.")
        html = ROOT / "site/libro_publico.html"
        html.write_text(page)
        pdf = ROOT / "dist/libro_publico.pdf"
    if not args.solo_html:
        imprimir(html, pdf, args.fuentes)
        fonts = subprocess.check_output(["pdffonts", str(pdf)], text=True)
        if not re.search(r'\b[A-Z]{6}\+Arial(?:MT|\s)', fonts):
            raise SystemExit("El PDF requiere Arial. Instale Arial o indique --fuentes con copias autorizadas y repita.")
        print(pdf)


if __name__ == "__main__":
    main()
