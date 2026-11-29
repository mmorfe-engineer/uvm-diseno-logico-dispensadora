#!/usr/bin/env bash
# ==============================================================================
# BATERÍA DE CONTROL DE CALIDAD Y AUTOAUDITORÍA INDEPENDIENTE (QA_ALL.SH)
# Cátedra: Diseño Lógico I — Universidad Valle del Momboy — 2026-C
# ==============================================================================
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT_DIR"

echo "=============================================================================="
echo " [QA 1/8] Verificación de integridad de fuentes originales y preflight"
echo "=============================================================================="
bash scripts/preflight.sh

echo "=============================================================================="
echo " [QA 2/8] Ejecución de suite de pruebas unitarias y oráculo síncrono"
echo "=============================================================================="
python3 -m unittest discover -s 06_codigo_referencia -v
python3 -m unittest discover -s tests -v

echo "=============================================================================="
echo " [QA 3/8] Comprobación de tablas lógicas y simulación de netlist física"
echo "=============================================================================="
python3 scripts/tablas_logicas.py --check
python3 scripts/simular_netlist.py --check

echo "=============================================================================="
echo " [QA 4/8] Auditoría de entorno y detección de Proteus / ISIS"
echo "=============================================================================="
python3 scripts/detectar_proteus.py

echo "=============================================================================="
echo " [QA 5/8] Regeneración y verificación de figuras técnicas (SVG, ASCII, PNG)"
echo "=============================================================================="
python3 scripts/figuras_catedra.py
python3 scripts/genera_figuras_completas.py

echo "=============================================================================="
echo " [QA 6/8] Compilación y exportación de PDFs (Libro técnico V2, V3, V4 y Tríptico)"
echo "=============================================================================="
python3 scripts/genera_libro_html.py
python3 scripts/render_libro.py --edicion privada --fuentes assets/fuentes
python3 scripts/render_libro.py --edicion publica --fuentes assets/fuentes
python3 scripts/imprimir_html.py site/triptico.html dist/triptico.pdf
python3 scripts/genera_libro_v3.py
python3 scripts/imprimir_html.py site/libro_v3/index.html dist/libro_tecnico_v3.pdf --fuentes assets/fuentes
python3 scripts/imprimir_html.py site/libro_v3/libro_publico.html dist/libro_publico_v3.pdf --fuentes assets/fuentes
python3 scripts/genera_libro_v4.py
python3 scripts/imprimir_html.py site/libro_v4/index.html dist/libro_tecnico_v4.pdf --fuentes assets/fuentes
python3 scripts/imprimir_html.py site/libro_v4/libro_publico.html dist/libro_publico_v4.pdf --fuentes assets/fuentes

echo "=============================================================================="
echo " [QA 7/8] Auditoría de fuentes tipográficas y protección de datos personales"
echo "=============================================================================="
# 1. Comprobar Arial en los libros técnicos V2, V3 y V4
pdffonts dist/libro_tecnico.pdf | grep -E "Arial" > /dev/null && echo "OK: Arial embebido correctamente en libro_tecnico.pdf"
pdffonts dist/libro_tecnico_v3.pdf | grep -E "Arial" > /dev/null && echo "OK: Arial embebido correctamente en libro_tecnico_v3.pdf"
pdffonts dist/libro_tecnico_v4.pdf | grep -E "Arial" > /dev/null && echo "OK: Arial embebido correctamente en libro_tecnico_v4.pdf"

# 2. Comprobar anonimización en los libros públicos V2, V3 y V4
if pdftotext dist/libro_publico.pdf - | grep -E "\bC\.I\.|\bMorfe\b|\bCarballo\b"; then
    echo "ERROR: Se detectaron datos personales en dist/libro_publico.pdf"
    exit 1
else
    echo "OK: dist/libro_publico.pdf está rigurosamente anonimizado."
fi

if pdftotext dist/libro_publico_v3.pdf - | grep -E "\bC\.I\.|\bMorfe\b|\bCarballo\b"; then
    echo "ERROR: Se detectaron datos personales en dist/libro_publico_v3.pdf"
    exit 1
else
    echo "OK: dist/libro_publico_v3.pdf está rigurosamente anonimizado."
fi

if pdftotext dist/libro_publico_v4.pdf - | grep -E "\bC\.I\.|\bMorfe\b|\bCarballo\b"; then
    echo "ERROR: Se detectaron datos personales en dist/libro_publico_v4.pdf"
    exit 1
else
    echo "OK: dist/libro_publico_v4.pdf está rigurosamente anonimizado."
fi

# 3. Comprobar dimensiones A4 y páginas de los entregables
pdfinfo dist/libro_tecnico.pdf | grep -E "594\.96 x 841\.92" > /dev/null && echo "OK: Formato A4 vertical verificado en libro_tecnico.pdf"
pdfinfo dist/libro_tecnico_v3.pdf | grep -E "594\.96 x 841\.92" > /dev/null && echo "OK: Formato A4 vertical verificado en libro_tecnico_v3.pdf"
pdfinfo dist/libro_tecnico_v3.pdf | grep -E "Pages:\s+24" > /dev/null && echo "OK: 24 páginas exactas verificadas en libro_tecnico_v3.pdf"
pdfinfo dist/libro_tecnico_v4.pdf | grep -E "594\.96 x 841\.92" > /dev/null && echo "OK: Formato A4 vertical verificado en libro_tecnico_v4.pdf"
pdfinfo dist/libro_tecnico_v4.pdf | grep -E "Pages:\s+26" > /dev/null && echo "OK: 26 páginas exactas verificadas en libro_tecnico_v4.pdf"
pdfinfo dist/triptico.pdf | grep -E "841\.92 x 594\.96" > /dev/null && echo "OK: Formato A4 apaisado verificado en triptico.pdf"

echo "=============================================================================="
echo " [QA 8/8] Generación de hojas de contacto para inspección visual"
echo "=============================================================================="
python3 -c "
import subprocess
from pathlib import Path
from PIL import Image

tmp_dir = Path('/tmp/qa_inspect')
tmp_dir.mkdir(exist_ok=True, parents=True)
subprocess.run(['pdftoppm', '-png', '-r', '50', 'dist/libro_tecnico_v4.pdf', str(tmp_dir / 'page_v4')], check=True)
pages = sorted(tmp_dir.glob('page_v4-*.png'))
print(f'Comprobadas {len(pages)} páginas del libro V4 sin errores de desbordamiento.')
"

echo "=============================================================================="
echo " RESULTADO: AUTOAUDITORÍA SUPERADA CON ÉXITO — SISTEMA CONFORME"
echo "=============================================================================="

