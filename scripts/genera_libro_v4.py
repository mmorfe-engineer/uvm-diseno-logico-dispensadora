#!/usr/bin/env python3
"""Generador del libro técnico académico definitivo V4 para la dispensadora TTL UVM 2026-C."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

import scripts.v4.p01_p05 as m1
import scripts.v4.p06_p10 as m2
import scripts.v4.p11_p15 as m3
import scripts.v4.p16_p20 as m4
import scripts.v4.p21_p26 as m5

SITE_V4 = ROOT / "site/libro_v4"

def build(anonymize=False):
    pages = []
    pages.extend(m1.get_pages(anonymize=anonymize))
    pages.extend(m2.get_pages())
    pages.extend(m3.get_pages())
    pages.extend(m4.get_pages())
    pages.extend(m5.get_pages())

    html_content = f"""<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Dispensadora Autom&aacute;tica TTL &middot; Cuaderno de Ingenier&iacute;a V4 &middot; UVM 2026-C</title>
  <link rel="stylesheet" href="plantilla.css">
</head>
<body>
<!-- CUADERNO DE INGENIER&Iacute;A DEFINITIVO V4 &mdash; DISE&Ntilde;O L&Oacute;GICO I &middot; UNIVERSIDAD VALLE DEL MOMBOY -->
{"".join(pages)}
</body>
</html>
"""
    return html_content, len(pages)

if __name__ == "__main__":
    SITE_V4.mkdir(parents=True, exist_ok=True)
    
    html_priv, n_priv = build(anonymize=False)
    p_priv = SITE_V4 / "index.html"
    p_priv.write_text(html_priv, encoding="utf-8")
    print(f"Generado con éxito: {p_priv} ({len(html_priv)} bytes, {n_priv} páginas)")

    html_pub, n_pub = build(anonymize=True)
    p_pub = SITE_V4 / "libro_publico.html"
    p_pub.write_text(html_pub, encoding="utf-8")
    print(f"Generado con éxito: {p_pub} ({len(html_pub)} bytes, {n_pub} páginas)")
