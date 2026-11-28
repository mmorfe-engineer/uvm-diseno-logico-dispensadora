#!/usr/bin/env python3
"""Imprime HTML local con Chromium y tamaño de página definido en CSS."""
import argparse
import os
from pathlib import Path
import shutil
import subprocess
from tempfile import TemporaryDirectory
from xml.sax.saxutils import escape


def chromium():
    override = os.environ.get("CHROMIUM") or os.environ.get("E42_CHROMIUM")
    if override:
        return override
    cache = Path.home() / ".cache" / "ms-playwright"
    for pattern in ("chromium_headless_shell-*/*/chrome-headless-shell", "chromium-*/*/chrome"):
        candidates = sorted(cache.glob(pattern))
        if candidates:
            return str(candidates[-1])
    for name in ("chromium", "chromium-browser", "google-chrome"):
        if executable := shutil.which(name):
            return executable
    raise SystemExit("Indique el ejecutable de Chromium mediante CHROMIUM.")


def imprimir(html, pdf, fonts=None):
    html, pdf = Path(html).resolve(strict=True), Path(pdf).resolve()
    pdf.parent.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(prefix="uvm-imprenta-") as tmp:
        env = os.environ.copy()
        if fonts:
            folder = Path(fonts).resolve(strict=True)
            config = Path(tmp) / "fonts.conf"
            config.write_text('<fontconfig><include>/etc/fonts/fonts.conf</include>'
                              f'<dir>{escape(str(folder))}</dir><cachedir>{tmp}/font-cache</cachedir></fontconfig>')
            env["FONTCONFIG_FILE"] = str(config)
        candidate = Path(tmp) / "impresion.pdf"
        subprocess.run([chromium(), "--headless", "--no-sandbox", "--disable-gpu",
                        "--disable-dev-shm-usage", f"--user-data-dir={tmp}/perfil",
                        "--allow-file-access-from-files", "--no-pdf-header-footer",
                        f"--print-to-pdf={candidate}", html.as_uri()], env=env, check=True, timeout=120)
        if not candidate.is_file() or candidate.stat().st_size < 1000:
            raise SystemExit("Chromium no produjo un PDF válido.")
        shutil.copyfile(candidate, pdf)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("html", type=Path)
    parser.add_argument("pdf", type=Path)
    parser.add_argument("--fuentes", type=Path, default=os.environ.get("FUENTES_ARIAL"))
    args = parser.parse_args()
    imprimir(args.html, args.pdf, args.fuentes)
