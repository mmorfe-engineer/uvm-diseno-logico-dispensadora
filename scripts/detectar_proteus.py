"""Inventario local acotado de ejecutables y documentos nativos de Proteus."""
import os
import platform
import shutil
from pathlib import Path


def main():
    repo = Path(__file__).resolve().parents[1]
    home = Path.home()
    comandos = ("proteus", "isis", "ISIS", "PDS.EXE", "ISIS.EXE", "wine", "wine64")
    print(f"Sistema: {platform.system()} / {platform.machine()}")
    for comando in comandos:
        print(f"PATH · {comando} · {shutil.which(comando) or 'ausente'}")
    lugares = [Path("/opt"), Path("/usr/local"), home / ".wine",
               home / ".local/share/applications", repo]
    wineprefix = os.environ.get("WINEPREFIX")
    if wineprefix and Path(wineprefix) not in lugares:
        lugares.append(Path(wineprefix))
    errores = []
    for base in lugares:
        encontrados = []
        if base.is_dir():
            for carpeta, subcarpetas, archivos in os.walk(base, onerror=lambda e: errores.append(str(e))):
                subcarpetas[:] = [n for n in subcarpetas if n not in (".git", ".cache", "__pycache__")]
                for archivo in archivos:
                    n = archivo.lower()
                    if (n in ("pds.exe", "isis.exe") or (n.endswith(".desktop") and "proteus" in n)
                            or (base == repo and n.endswith((".dsn", ".pdsprj")))):
                        encontrados.append(Path(carpeta) / archivo)
        etiqueta = base if base not in (home / ".wine", home / ".local/share/applications", repo) else (
            "repositorio" if base == repo else "~/" + str(base.relative_to(home)))
        resumen = ", ".join(str(p) for p in sorted(encontrados)) if encontrados else (
            "sin coincidencias" if base.is_dir() else "directorio ausente")
        print(f"{etiqueta} · {resumen}")
    for error in errores:
        print(f"Lectura parcial · {error}")


if __name__ == "__main__":
    main()
