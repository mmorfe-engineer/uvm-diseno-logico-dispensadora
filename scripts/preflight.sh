#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
echo '[1/5] Origen y directorios canónicos'
for f in '01_fuentes_originales/Anteproyecto_Dispensadora_Definitivo.docx' '01_fuentes_originales/Anteproyecto_Dispensadora_Definitivo.pdf' '02_pliego/MATRIZ_TRAZABILIDAD.csv' '03_arquitectura/CONTRATO_FUNCIONAL.json' '04_qa/METODOLOGIA_APLICADA_CANONICA.md' '05_prompts/PROMPT_MAESTRO_CODEX.md'; do
  test -s "$f" || { echo "FALTA: $f" >&2; exit 1; }
done
printf '\n[2/5] Integridad de fuentes originales\n'
sha256sum -c docs/FUENTES_BASE.sha256
printf '\n[3/5] JSON y CSV de referencia\n'
python3 - <<'PY'
import csv, json
from pathlib import Path
json.loads(Path('03_arquitectura/CONTRATO_FUNCIONAL.json').read_text(encoding='utf-8'))
for p in [Path('02_pliego/MATRIZ_TRAZABILIDAD.csv'), Path('04_qa/BITACORA_EVOLUCION_Y_EVIDENCIAS.csv')]:
    with p.open(newline='', encoding='utf-8-sig') as stream:
        r=csv.reader(stream)
        assert next(r), f'{p}: encabezado vacío'
print('OK: JSON y CSV legibles')
PY
printf '\n[4/5] Pruebas unitarias del modelo abstracto\n'
python3 -m unittest discover -s 06_codigo_referencia -p 'test_*.py' -v
printf '\n[5/5] Estado Git\n'
test -d .git || { echo 'No se encontró .git' >&2; exit 1; }
git status --short
git log -1 --format='%h %s'
printf '\nPASS: estructura, fuentes y referencia lógica comprobadas.\n'
printf 'ATENCIÓN: esto NO verifica Proteus, circuito implementable ni maqueta física.\n'
