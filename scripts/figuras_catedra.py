#!/usr/bin/python3
"""Produce SVG editables, su lectura ASCII y un PNG rasterizado con librsvg."""
from html import escape
from pathlib import Path
import subprocess
import shutil
from imprimir_html import chromium

OUT = Path(__file__).resolve().parents[1] / "figures" / "catedra"
INK = "#142e35"
TEAL = "#036f6d"
ORANGE = "#b54f28"
PALE = "#dcecea"
FILL = "#f3f5ef"


class Plate:
    def __init__(self, title, height):
        self.title = title
        self.height = height
        self.items = []

    def box(self, x, y, w, h, fill=FILL, stroke="none", radius=0):
        self.items.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{radius}" fill="{fill}" stroke="{stroke}" stroke-width="3"/>')

    def path(self, points, color=INK, thickness=3):
        self.items.append(f'<polyline points="{points}" fill="none" stroke="{color}" stroke-width="{thickness}" stroke-linejoin="round"/>')

    def label(self, x, y, s, size=25, color=INK, bold=False, align="start"):
        self.items.append(f'<text x="{x}" y="{y}" font-family="Arial, Liberation Sans, sans-serif" font-size="{size}" font-weight="{700 if bold else 400}" text-anchor="{align}" fill="{color}">{escape(s)}</text>')

    def save(self, stem, ascii_text):
        svg = f'<svg xmlns="http://www.w3.org/2000/svg" width="960" height="{self.height}" viewBox="0 0 960 {self.height}" role="img"><title>{escape(self.title)}</title>' + ''.join(self.items) + '</svg>\n'
        p = OUT / stem
        svg_file = p.with_suffix(".svg")
        png_file = p.with_suffix(".png")
        svg_file.write_text(svg)
        p.with_suffix(".txt").write_text(ascii_text.strip() + "\n")
        try:
            cmd = chromium()
            subprocess.run([
                cmd, "--headless", "--no-sandbox", "--disable-gpu",
                f"--screenshot={png_file}",
                f"--window-size=960,{self.height}",
                svg_file.as_uri()
            ], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        except Exception as e:
            print(f"Advertencia: no se pudo rasterizar {png_file.name}: {e}")


def priority():
    p = Plate("Prioridad con B5 y B2 pulsados", 296)
    p.box(0, 0, 960, 296)
    p.label(24, 42, "Dos solicitudes simultáneas", 28, bold=True)
    p.label(24, 87, "Entrada", 23)
    p.label(24, 144, "Nivel Bk", 23)
    p.label(24, 202, "Ganador Gk", 23)
    lines = []
    for j, k in enumerate(range(7, -1, -1)):
        x = 220 + j * 91
        b = int(k not in (5, 2))
        g = int(k == 5)
        p.label(x, 87, f"B{k}", 24, align="middle", bold=True)
        p.box(x - 32, 105, 64, 52, TEAL if b == 0 else "#ffffff", radius=5)
        p.label(x, 141, str(b), 28, "#ffffff" if b == 0 else INK, bold=True, align="middle")
        p.label(x, 201, str(g), 26, ORANGE if g else INK, bold=bool(g), align="middle")
        lines.append((str(k), str(b), str(g)))
    p.box(0, 225, 960, 71, INK)
    p.label(26, 270, "/GS = 0", 27, "#ffffff")
    p.label(264, 270, "SEL_VAL = 1", 27, "#ffffff")
    p.label(586, 270, "A2 A1 A0 = 1 0 1", 27, "#ffffff")
    ascii_rows = [' '.join(line[i] for line in lines) for i in range(3)]
    p.save("prioridad", "k       " + ascii_rows[0] + "\nBk      " + ascii_rows[1] + "\nGk      " + ascii_rows[2] + "\n/GS=0 -> SEL_VAL=1; A2 A1 A0 = 1 0 1")


def karnaugh():
    p = Plate("Mapa de Karnaugh de un selector 2 a 1", 316)
    p.box(0, 0, 960, 316)
    p.label(32, 45, "Y = (¬S · D0) + (S · D1)", 29, bold=True)
    p.label(32, 96, "S \\ D1D0", 24)
    cols = ["00", "01", "11", "10"]
    values = [[int(code[1 if s == 0 else 0]) for code in cols] for s in range(2)]
    for c, code in enumerate(cols):
        x = 225 + 165 * c
        p.label(x + 78, 96, code, 26, bold=True, align="middle")
        for s in range(2):
            y = 114 + 68 * s
            value = values[s][c]
            p.box(x, y, 156, 61, (TEAL if s == 0 else ORANGE) if value else "#ffffff", radius=4)
            p.label(x + 78, y + 42, str(value), 32, "#ffffff" if value else INK, align="middle")
    p.label(78, 153, "0", 30)
    p.label(78, 221, "1", 30)
    p.label(33, 292, "Fila 0: D0 decide.", 24, TEAL, True)
    p.label(495, 292, "Fila 1: D1 decide.", 24, ORANGE, True)
    p.save("karnaugh", "S / D1D0 | " + " ".join(cols) + "\n" + "\n".join(f"{s}        |  " + "  ".join(map(str, row)) for s, row in enumerate(values)) + "\nFila 0: D0. Fila 1: D1. Y=(~S & D0) | (S & D1).")


def demux():
    p = Plate("Distribución del permiso para una dirección retenida 101", 290)
    p.box(0, 0, 960, 290)
    p.label(25, 43, "Dirección retenida R2 R1 R0 = 1 0 1", 28, bold=True)
    p.label(25, 91, "HAB", 23, bold=True)
    p.label(25, 149, "0", 28)
    p.label(25, 212, "1", 28)
    rows = []
    for h in (0, 1):
        rows.append([int(not(h and k == 5)) for k in range(8)])
    for k in range(8):
        x = 171 + 97 * k
        p.label(x, 91, f"/Y{k}", 24, align="middle")
        for h in (0, 1):
            y = 110 + h * 63
            val = rows[h][k]
            p.box(x - 32, y, 64, 51, "#ffffff" if val else TEAL, radius=4)
            p.label(x, y + 36, str(val), 26, INK if val else "#ffffff", bold=not val, align="middle")
    p.label(26, 268, "El único nivel bajo se convierte en una orden positiva para el driver 5.", 23)
    p.save("demultiplexado", "R2 R1 R0 = 1 0 1\nHAB | /Y0 /Y1 /Y2 /Y3 /Y4 /Y5 /Y6 /Y7\n" + "\n".join(f" {h}  |   " + "   ".join(map(str, row)) for h, row in enumerate(rows)) + "\n/Y5 bajo -> orden positiva para el driver 5.")


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True, parents=True)
    priority()
    karnaugh()
    demux()
