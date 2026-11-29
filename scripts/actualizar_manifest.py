#!/usr/bin/env python3
"""Actualiza dist/ENTREGA_MANIFEST.json con tamaños y SHA-256 reales."""
import json
import hashlib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MANIFEST_PATH = ROOT / "dist/ENTREGA_MANIFEST.json"

def sha256_file(p: Path) -> str:
    h = hashlib.sha256()
    with open(p, "rb") as f:
        while chunk := f.read(65536):
            h.update(chunk)
    return h.hexdigest()

def main():
    with open(MANIFEST_PATH, "r", encoding="utf-8") as f:
        data = json.load(f)

    # Check if dictamen is in entregables
    has_dictamen = any(item["archivo"] == "reports/DICTAMEN_PERTINENCIA_ACADEMICA_V4.md" for item in data["entregables"])
    if not has_dictamen:
        data["entregables"].append({
            "archivo": "reports/DICTAMEN_PERTINENCIA_ACADEMICA_V4.md",
            "descripcion": "Dictamen de auditoría de pertinencia académica y reorientación de V4",
            "tamano_bytes": 0,
            "sha256": ""
        })

    for item in data["entregables"]:
        p = ROOT / item["archivo"]
        if p.exists():
            item["tamano_bytes"] = p.stat().st_size
            item["sha256"] = sha256_file(p)
        else:
            print(f"ADVERTENCIA: Archivo no encontrado: {p}")

    with open(MANIFEST_PATH, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
        f.write("\n")
    print(f"Manifest actualizado exitosamente: {MANIFEST_PATH}")

if __name__ == "__main__":
    main()
