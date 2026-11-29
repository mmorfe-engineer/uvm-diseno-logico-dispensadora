#!/usr/bin/env python3
"""Empaqueta el repositorio y entregables en dist/ENTREGA_UVM_2026C_DISPENSADORA.zip."""
import os
import zipfile
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ZIP_OUT = ROOT / "dist/ENTREGA_UVM_2026C_DISPENSADORA.zip"
TEMP_ZIP = Path("/tmp/ENTREGA_UVM_2026C_DISPENSADORA.zip")

EXCLUDE_DIRS = {".git", "__pycache__", ".pytest_cache", ".cache", "node_modules", ".venv", "venv", ".idea", ".vscode"}
EXCLUDE_EXTS = {".zip", ".pyc", ".swp", ".bak", ".tmp"}

def should_exclude(p: Path) -> bool:
    for part in p.parts:
        if part in EXCLUDE_DIRS:
            return True
    if p.suffix.lower() in EXCLUDE_EXTS:
        return True
    return False

def main():
    print(f"Empaquetando entrega en {TEMP_ZIP}...")
    if TEMP_ZIP.exists():
        TEMP_ZIP.unlink()
        
    count = 0
    with zipfile.ZipFile(TEMP_ZIP, "w", zipfile.ZIP_DEFLATED) as zf:
        for root, dirs, files in os.walk(ROOT):
            dirs[:] = [d for d in dirs if d not in EXCLUDE_DIRS]
            for f in files:
                fpath = Path(root) / f
                if not should_exclude(fpath):
                    rel = fpath.relative_to(ROOT)
                    zf.write(fpath, arcname=str(rel))
                    count += 1
                    
    shutil.move(TEMP_ZIP, ZIP_OUT)
    size_mb = ZIP_OUT.stat().st_size / (1024 * 1024)
    print(f"Empaquetado completado con éxito: {count} archivos, {size_mb:.2f} MB en {ZIP_OUT}")

if __name__ == "__main__":
    main()
