#!/usr/bin/env python3
"""Generador integral de figuras técnicas vectoriales SVG, equivalentes ASCII y PNGs."""
from html import escape
from pathlib import Path
import subprocess
from imprimir_html import chromium

OUT = Path(__file__).resolve().parents[1] / "figures" / "catedra"
INK = "#142e35"
TEAL = "#036f6d"
ORANGE = "#b54f28"
PALE = "#dcecea"
FILL = "#f3f5ef"
WHITE = "#ffffff"
GREEN = "#2e7d32"
RED = "#c62828"
BORDER = "#a5b7a4"
YELLOW = "#fbc02d"


class DiagramPlate:
    def __init__(self, title, width, height):
        self.title = title
        self.width = width
        self.height = height
        self.items = []

    def rect(self, x, y, w, h, fill=FILL, stroke=BORDER, stroke_w=2, radius=4):
        self.items.append(
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{radius}" '
            f'fill="{fill}" stroke="{stroke}" stroke-width="{stroke_w}"/>'
        )

    def line(self, x1, y1, x2, y2, stroke=INK, stroke_w=2, dash=None):
        dash_attr = f' stroke-dasharray="{dash}"' if dash else ""
        self.items.append(
            f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" '
            f'stroke="{stroke}" stroke-width="{stroke_w}"{dash_attr}/>'
        )

    def polyline(self, points, stroke=INK, stroke_w=2, fill="none"):
        self.items.append(
            f'<polyline points="{points}" stroke="{stroke}" stroke-width="{stroke_w}" '
            f'fill="{fill}" stroke-linejoin="round" stroke-linecap="round"/>'
        )

    def arrow(self, x1, y1, x2, y2, color=INK, stroke_w=2, dash=None):
        self.line(x1, y1, x2, y2, stroke=color, stroke_w=stroke_w, dash=dash)
        import math
        angle = math.atan2(y2 - y1, x2 - x1)
        l = 8
        a1 = angle + math.pi * 5 / 6
        a2 = angle - math.pi * 5 / 6
        x_a1 = x2 + l * math.cos(a1)
        y_a1 = y2 + l * math.sin(a1)
        x_a2 = x2 + l * math.cos(a2)
        y_a2 = y2 + l * math.sin(a2)
        pts = f"{x2},{y2} {x_a1},{y_a1} {x_a2},{y_a2}"
        self.items.append(f'<polygon points="{pts}" fill="{color}"/>')

    def text(self, x, y, s, size=14, color=INK, bold=False, align="start"):
        weight = 700 if bold else 400
        self.items.append(
            f'<text x="{x}" y="{y}" font-family="Arial, Liberation Sans, sans-serif" '
            f'font-size="{size}" font-weight="{weight}" text-anchor="{align}" '
            f'fill="{color}">{escape(s)}</text>'
        )

    def save(self, stem, ascii_text):
        svg = (
            f'<svg xmlns="http://www.w3.org/2000/svg" width="{self.width}" height="{self.height}" '
            f'viewBox="0 0 {self.width} {self.height}" role="img">\n'
            f'<title>{escape(self.title)}</title>\n'
            f'<rect width="{self.width}" height="{self.height}" fill="{WHITE}"/>\n'
            + "\n".join(self.items)
            + "\n</svg>\n"
        )
        p = OUT / stem
        svg_file = p.with_suffix(".svg")
        png_file = p.with_suffix(".png")
        svg_file.write_text(svg, encoding="utf-8")
        p.with_suffix(".txt").write_text(ascii_text.strip() + "\n", encoding="utf-8")
        try:
            cmd = chromium()
            subprocess.run([
                cmd, "--headless", "--no-sandbox", "--disable-gpu",
                f"--screenshot={png_file}",
                f"--window-size={self.width},{self.height}",
                svg_file.as_uri()
            ], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        except Exception as e:
            print(f"Advertencia: no se pudo rasterizar {png_file.name}: {e}")


def make_arquitectura_bloques():
    p = DiagramPlate("Arquitectura funcional canónica de siete bloques", 960, 480)
    p.rect(10, 10, 940, 460, fill="#f9fbfb", stroke=BORDER, stroke_w=2, radius=8)
    p.text(25, 40, "ARQUITECTURA DE CONTROL Y DESPACHO LÓGICO TTL — 7 BLOQUES FUNCIONALES", 18, color=TEAL, bold=True)
    p.text(25, 62, "Dispensadora automática de ocho productos sin microcontrolador (UVM 2026-C)", 13, color=INK)

    p.rect(30, 90, 180, 80, fill=FILL, stroke=TEAL, stroke_w=2)
    p.text(120, 115, "BLOQUE 1", 13, color=TEAL, bold=True, align="middle")
    p.text(120, 135, "Botonera B0..B7", 14, color=INK, bold=True, align="middle")
    p.text(120, 155, "RC + CD74HCT14", 12, color=INK, align="middle")

    p.rect(30, 230, 180, 80, fill=FILL, stroke=TEAL, stroke_w=2)
    p.text(120, 255, "BLOQUE 2", 13, color=TEAL, bold=True, align="middle")
    p.text(120, 275, "Validación Crédito", 14, color=INK, bold=True, align="middle")
    p.text(120, 295, "SN74LS74A (CRED)", 12, color=INK, align="middle")

    p.rect(30, 350, 180, 60, fill="#f0f4f8", stroke=BORDER, stroke_w=1)
    p.text(120, 375, "Sensores Auxiliares", 12, color=INK, bold=True, align="middle")
    p.text(120, 395, "MON (moneda) / D0..D7 (stock)", 11, color=INK, align="middle")

    p.rect(260, 90, 180, 80, fill=FILL, stroke=TEAL, stroke_w=2)
    p.text(350, 115, "BLOQUE 3", 13, color=TEAL, bold=True, align="middle")
    p.text(350, 135, "Codificador Prioridad", 14, color=INK, bold=True, align="middle")
    p.text(350, 155, "74LS148 + Inversores", 12, color=INK, align="middle")

    p.rect(260, 230, 180, 80, fill=FILL, stroke=TEAL, stroke_w=2)
    p.text(350, 255, "BLOQUE 4", 13, color=TEAL, bold=True, align="middle")
    p.text(350, 275, "Multiplexor Stock", 14, color=INK, bold=True, align="middle")
    p.text(350, 295, "SN74LS151 (DISP_SEL)", 12, color=INK, align="middle")

    p.rect(490, 90, 210, 220, fill="#e8f4f3", stroke=ORANGE, stroke_w=3)
    p.text(595, 120, "BLOQUE 5 (NÚCLEO FSM)", 14, color=ORANGE, bold=True, align="middle")
    p.text(595, 145, "Control y Registro Ciclo", 15, color=INK, bold=True, align="middle")
    p.text(595, 175, "• Retención R2..R0 (74HCT273)", 12, color=INK, align="middle")
    p.text(595, 195, "• Multiplexor 74HCT157 (LOAD)", 12, color=INK, align="middle")
    p.text(595, 215, "• Temporizador 2x 74LS163 (TC)", 12, color=INK, align="middle")
    p.text(595, 235, "• FSM: E0, E1, E2, E3, E4", 12, color=INK, align="middle")
    p.text(595, 260, "Señales: INICIO, RUN, LOCK, FAULT", 11, color=TEAL, bold=True, align="middle")
    p.text(595, 285, "Borrado síncrono de crédito", 11, color=INK, align="middle")

    p.rect(740, 90, 190, 80, fill=FILL, stroke=TEAL, stroke_w=2)
    p.text(835, 115, "BLOQUE 6", 13, color=TEAL, bold=True, align="middle")
    p.text(835, 135, "Decodificador Demux", 14, color=INK, bold=True, align="middle")
    p.text(835, 155, "SN74LS138 (Y0_N..Y7_N)", 12, color=INK, align="middle")

    p.rect(740, 230, 190, 140, fill=FILL, stroke=TEAL, stroke_w=2)
    p.text(835, 255, "BLOQUE 7", 13, color=TEAL, bold=True, align="middle")
    p.text(835, 275, "Potencia y Despacho", 14, color=INK, bold=True, align="middle")
    p.text(835, 298, "• 8x MOSFETs Canal N", 11, color=INK, align="middle")
    p.text(835, 318, "• Diodos flyback 1N4007", 11, color=INK, align="middle")
    p.text(835, 338, "• 8 Motores / Solenoides", 11, color=INK, align="middle")
    p.text(835, 358, "• Sensor de paso FIN", 11, color=ORANGE, bold=True, align="middle")

    p.rect(490, 350, 210, 60, fill="#fbf0eb", stroke=ORANGE, stroke_w=1)
    p.text(595, 375, "Base de Tiempo y Reset", 12, color=ORANGE, bold=True, align="middle")
    p.text(595, 395, "TLC555 (100 Hz) / MCP130 (Power-On)", 11, color=INK, align="middle")

    p.arrow(210, 130, 260, 130, color=INK, stroke_w=2)
    p.text(235, 122, "/B0../B7", 10, color=INK, align="middle")

    p.arrow(350, 170, 350, 230, color=INK, stroke_w=2)
    p.text(365, 200, "A2..A0", 10, color=INK)

    p.arrow(440, 130, 490, 130, color=INK, stroke_w=2)
    p.text(465, 122, "A, SEL_VAL", 10, color=INK, align="middle")

    p.arrow(440, 270, 490, 270, color=INK, stroke_w=2)
    p.text(465, 262, "DISP_SEL", 10, color=INK, align="middle")

    p.arrow(210, 380, 240, 380, color=INK, stroke_w=1)
    p.line(240, 380, 240, 280, stroke=INK, stroke_w=1)
    p.arrow(240, 280, 260, 280, color=INK, stroke_w=1)
    p.text(250, 340, "D0..D7", 10, color=INK)

    p.arrow(210, 270, 260, 270, color=INK, stroke_w=2)
    p.line(260, 305, 470, 305, stroke=INK, stroke_w=1)
    p.arrow(470, 305, 490, 250, color=INK, stroke_w=1)
    p.text(450, 318, "CRED", 10, color=INK)

    p.arrow(120, 350, 120, 310, color=INK, stroke_w=1)
    p.text(130, 335, "MON", 10, color=INK)

    p.line(490, 220, 220, 220, stroke=RED, stroke_w=1, dash="4,2")
    p.arrow(220, 220, 210, 250, color=RED, stroke_w=1)
    p.text(240, 212, "Borrado CRED", 9, color=RED)

    p.arrow(700, 130, 740, 130, color=INK, stroke_w=2)
    p.text(720, 120, "R2..R0", 10, color=INK, align="middle")
    p.text(720, 142, "RUN (G1)", 10, color=ORANGE, bold=True, align="middle")

    p.arrow(835, 170, 835, 230, color=INK, stroke_w=2)
    p.text(855, 200, "/Y0../Y7", 10, color=INK)

    p.line(740, 340, 725, 340, stroke=GREEN, stroke_w=2)
    p.line(725, 340, 725, 290, stroke=GREEN, stroke_w=2)
    p.arrow(725, 290, 700, 290, color=GREEN, stroke_w=2)
    p.text(720, 320, "FIN", 11, color=GREEN, bold=True, align="right")

    p.arrow(595, 350, 595, 310, color=INK, stroke_w=1)
    p.text(605, 335, "CLK 100 Hz / RESET_N", 9, color=INK)

    ascii_art = """
===========================================================================================================
                                ARQUITECTURA GENERAL DE LA DISPENSADORA (7 BLOQUES)
===========================================================================================================
 [BLOQUE 1: BOTONERA]                     [BLOQUE 3: 74LS148]                       [BLOQUE 6: 74LS138]
 +------------------+   /B0../B7 (bajo)   +------------------+     R2..R0, RUN      +-----------------+
 | 8 Pulsadores NA  |====================>| Codif. Prioridad |--------------------->| Decodificador   |
 | Pull-up + RC +14 |                     | + Inversores 7414|                      | Demultiplexor   |
 +------------------+                     +------------------+                      +-----------------+
                                                |       |                                    |
                                          A2..A0|       |SEL_VAL                             | /Y0../Y7
                                                v       |                                    v
 [BLOQUE 2: CRÉDITO]                      [BLOQUE 4: 151]   |                       [BLOQUE 7: POTENCIA]
 +------------------+                     +-------------+   |                       +-----------------+
 | Monedero (MON)   |                     | Multiplexor |   |                       | 8x MOSFET IRF540|
 | Flip-Flop 74LS74 |--------CRED-------->| Stock D0..D7|   |                       | Diodos 1N4007   |
 +------------------+                     +-------------+   |                       | 8 Motores / Sol.|
        ^                                        |          |                       | Sensor caída FIN|
        | Borrado síncrono                       |DISP_SEL  |                       +-----------------+
        |                                        v          v                                |
        |                          +-----------------------------------+                     |
        +--------------------------| BLOQUE 5: CONTROL Y REGISTRO FSM  |<-------FIN----------+
                                   | • Latch R2..R0 (74HCT273 + 157)   |
                                   | • Temporizador 256 ciclos (163)   |
                                   | • Señales: INICIO, RUN, LOCK, FAULT|
                                   +-----------------------------------+
                                                     ^
                                                     | CLK 100 Hz / RESET_N
                                           +-------------------+
                                           | TLC555 + MCP130   |
                                           +-------------------+
===========================================================================================================
"""
    p.save("arquitectura_bloques", ascii_art)


def make_fsm_estados():
    p = DiagramPlate("Máquina de Estados Finitos (FSM) de Control de Ciclo", 960, 420)
    p.rect(10, 10, 940, 400, fill="#fbfcfd", stroke=BORDER, stroke_w=2, radius=8)
    p.text(25, 40, "MÁQUINA DE ESTADOS FINITOS (FSM) DE CONTROL DE CICLO", 18, color=TEAL, bold=True)
    p.text(25, 62, "Autómata síncrono para autorización exclusiva, retención y despacho seguro (100 Hz)", 13, color=INK)

    p.rect(40, 140, 120, 80, fill=FILL, stroke=TEAL, stroke_w=2, radius=10)
    p.text(100, 170, "E0", 18, color=TEAL, bold=True, align="middle")
    p.text(100, 195, "ESPERA", 13, color=INK, bold=True, align="middle")
    p.text(100, 212, "CRED=0, RUN=0", 10, color=INK, align="middle")

    p.rect(210, 140, 130, 80, fill=FILL, stroke=TEAL, stroke_w=2, radius=10)
    p.text(275, 170, "E1", 18, color=TEAL, bold=True, align="middle")
    p.text(275, 195, "SELECCIÓN", 13, color=INK, bold=True, align="middle")
    p.text(275, 212, "CRED=1, RUN=0", 10, color=INK, align="middle")

    p.rect(390, 140, 140, 80, fill="#e8f4f3", stroke=ORANGE, stroke_w=2, radius=10)
    p.text(460, 168, "E2 CAPTURA", 15, color=ORANGE, bold=True, align="middle")
    p.text(460, 190, "LOAD R2..R0", 12, color=INK, bold=True, align="middle")
    p.text(460, 208, "Salidas inhibidas (1)", 10, color=INK, align="middle")

    p.rect(580, 140, 140, 80, fill="#fbeee6", stroke=ORANGE, stroke_w=3, radius=10)
    p.text(650, 168, "E2 MARCHA", 15, color=ORANGE, bold=True, align="middle")
    p.text(650, 190, "RUN=1 (HAB)", 13, color=INK, bold=True, align="middle")
    p.text(650, 208, "1 canal activo (0)", 10, color=RED, bold=True, align="middle")

    p.rect(770, 140, 140, 80, fill=FILL, stroke=GREEN, stroke_w=2, radius=10)
    p.text(840, 168, "E3", 18, color=GREEN, bold=True, align="middle")
    p.text(840, 190, "LIBERACIÓN", 13, color=INK, bold=True, align="middle")
    p.text(840, 208, "LOCK, espera reposo", 10, color=INK, align="middle")

    p.rect(485, 290, 140, 80, fill="#fdecea", stroke=RED, stroke_w=2, radius=10)
    p.text(555, 318, "E4", 18, color=RED, bold=True, align="middle")
    p.text(555, 340, "FALLO / TC", 13, color=RED, bold=True, align="middle")
    p.text(555, 358, "Bloqueo hasta Reset", 10, color=INK, align="middle")

    p.arrow(160, 180, 210, 180, color=TEAL, stroke_w=2)
    p.text(185, 170, "MON↑", 11, color=TEAL, bold=True, align="middle")

    p.arrow(340, 180, 390, 180, color=TEAL, stroke_w=2)
    p.text(365, 160, "SEL_VAL", 10, color=TEAL, bold=True, align="middle")
    p.text(365, 172, "∧ DISP_SEL", 10, color=TEAL, bold=True, align="middle")

    p.arrow(530, 180, 580, 180, color=ORANGE, stroke_w=2)
    p.text(555, 170, "FIN=0", 11, color=ORANGE, bold=True, align="middle")

    p.arrow(720, 180, 770, 180, color=GREEN, stroke_w=2)
    p.text(745, 160, "FIN=1 ∧", 10, color=GREEN, bold=True, align="middle")
    p.text(745, 172, "TC=0", 10, color=GREEN, bold=True, align="middle")

    p.line(840, 140, 840, 95, stroke=GREEN, stroke_w=2)
    p.line(840, 95, 100, 95, stroke=GREEN, stroke_w=2)
    p.arrow(100, 95, 100, 140, color=GREEN, stroke_w=2)
    p.text(470, 85, "Teclas libres ∧ ¬MON ∧ ¬FIN ∧ READY", 11, color=GREEN, bold=True, align="middle")

    p.arrow(630, 220, 580, 290, color=RED, stroke_w=2)
    p.text(630, 260, "TC=1 (timeout)", 10, color=RED, bold=True)

    p.arrow(440, 220, 500, 290, color=RED, stroke_w=1, dash="4,2")
    p.text(435, 260, "FIN=1 (anomalía)", 9, color=RED)

    p.line(625, 330, 840, 330, stroke=INK, stroke_w=1, dash="3,3")
    p.arrow(840, 330, 840, 220, color=INK, stroke_w=1)
    p.text(730, 345, "RESET_N=0 (manual)", 10, color=INK, align="middle")

    ascii_art = """
===========================================================================================================
                                MÁQUINA DE ESTADOS FINITOS (FSM) DEL CONTROL
===========================================================================================================
              +-----------------------------------------------------------------------+
              |               Liberación: Teclas libres AND ~MON AND ~FIN             |
              v                                                                       |
       +--------------+     MON flanco      +--------------+    SEL_VAL & DISP_SEL    +--------------+
       |   E0 ESPERA  |-------------------->| E1 SELECCIÓN |------------------------->| E2 CAPTURA   |
       | CRED=0 RUN=0 |                     | CRED=1 RUN=0 |                          | LOAD R (1 ck)|
       +--------------+                     +--------------+                          +--------------+
                                                                                             |
                                                                                        FIN=0| (1 ciclo)
                                                                                             v
       +--------------+      RESET_N=0      +--------------+      FIN=1 AND TC=0      +--------------+
       |   E4 FALLO   |<--------------------| E3 LIBERACIÓN|<-------------------------| E2 MARCHA    |
       | Bloqueo TC   |                     | Rearme LOCK  |                          | RUN=1 (Desp.)|
       +--------------+                     +--------------+                          +--------------+
              ^                                                                              |
              |                                  TC=1 (Timeout 256 ciclos = 2,56 s)          |
              +------------------------------------------------------------------------------+
===========================================================================================================
"""
    p.save("fsm_estados", ascii_art)


def make_cronograma_tiempos():
    p = DiagramPlate("Cronograma de señales de un ciclo de venta exitoso", 960, 460)
    p.rect(10, 10, 940, 440, fill="#fdfefe", stroke=BORDER, stroke_w=2, radius=8)
    p.text(25, 38, "DIAGRAMA TEMPORAL SÍNCRONO — DESPACHO DE CANAL 2 (100 Hz)", 18, color=TEAL, bold=True)
    p.text(25, 58, "Secuencia de captura, excitación exclusiva y rearme seguro libre de rebotes", 13, color=INK)

    signals = [
        ("CLK (100 Hz)", "clk"),
        ("MON (moneda)", "pulse_mon"),
        ("CRED (74LS74)", "level_cred"),
        ("/B2 (pulsador)", "pulse_b2"),
        ("SEL_VAL (74LS148)", "level_sel"),
        ("DISP_SEL (74LS151)", "level_disp"),
        ("LOAD (registro)", "pulse_load"),
        ("R2 R1 R0", "bus_r"),
        ("RUN (habilitación)", "level_run"),
        ("/Y2 (salida 138)", "low_y2"),
        ("FIN (sensor caída)", "pulse_fin"),
        ("ESTADO FSM", "state_fsm"),
    ]

    t_start = 180
    t_width = 740
    n_cycles = 10
    dx = t_width / n_cycles

    for i in range(n_cycles + 1):
        x = t_start + i * dx
        p.line(x, 75, x, 430, stroke="#e0e8e6", stroke_w=1, dash="3,3")
        if i < n_cycles:
            p.text(x + dx / 2, 85, f"T{i}", 11, color="#6b8580", align="middle")

    y_pos = 105
    dy = 27

    for name, kind in signals:
        p.text(25, y_pos + 12, name, 12, color=INK, bold=("RUN" in name or "/Y2" in name or "ESTADO" in name))

        if kind == "clk":
            pts = []
            for i in range(n_cycles):
                x0 = t_start + i * dx
                x_half = x0 + dx / 2
                x1 = x0 + dx
                pts.append(f"{x0},{y_pos+16} {x0},{y_pos+2} {x_half},{y_pos+2} {x_half},{y_pos+16} {x1},{y_pos+16}")
            p.polyline(" ".join(pts), stroke=INK, stroke_w=1.5)

        elif kind == "pulse_mon":
            x0, x1, x2, x3 = t_start, t_start + dx, t_start + 2.5 * dx, t_start + n_cycles * dx
            pts = f"{x0},{y_pos+16} {x1},{y_pos+16} {x1},{y_pos+2} {x2},{y_pos+2} {x2},{y_pos+16} {x3},{y_pos+16}"
            p.polyline(pts, stroke=TEAL, stroke_w=2)

        elif kind == "level_cred":
            x0, x1, x2, x3 = t_start, t_start + 2 * dx, t_start + 7 * dx, t_start + n_cycles * dx
            pts = f"{x0},{y_pos+16} {x1},{y_pos+16} {x1},{y_pos+2} {x2},{y_pos+2} {x2},{y_pos+16} {x3},{y_pos+16}"
            p.polyline(pts, stroke=TEAL, stroke_w=2)

        elif kind == "pulse_b2":
            x0, x1, x2, x3 = t_start, t_start + 2.5 * dx, t_start + 5.5 * dx, t_start + n_cycles * dx
            pts = f"{x0},{y_pos+2} {x1},{y_pos+2} {x1},{y_pos+16} {x2},{y_pos+16} {x2},{y_pos+2} {x3},{y_pos+2}"
            p.polyline(pts, stroke=INK, stroke_w=2)

        elif kind == "level_sel":
            x0, x1, x2, x3 = t_start, t_start + 2.5 * dx, t_start + 5.5 * dx, t_start + n_cycles * dx
            pts = f"{x0},{y_pos+16} {x1},{y_pos+16} {x1},{y_pos+2} {x2},{y_pos+2} {x2},{y_pos+16} {x3},{y_pos+16}"
            p.polyline(pts, stroke=INK, stroke_w=1.5)

        elif kind == "level_disp":
            p.line(t_start, y_pos + 2, t_start + n_cycles * dx, y_pos + 2, stroke=GREEN, stroke_w=1.5)

        elif kind == "pulse_load":
            x0, x1, x2, x3 = t_start, t_start + 3 * dx, t_start + 4 * dx, t_start + n_cycles * dx
            pts = f"{x0},{y_pos+16} {x1},{y_pos+16} {x1},{y_pos+2} {x2},{y_pos+2} {x2},{y_pos+16} {x3},{y_pos+16}"
            p.polyline(pts, stroke=ORANGE, stroke_w=2)

        elif kind == "bus_r":
            x0, x1, x2 = t_start, t_start + 4 * dx, t_start + n_cycles * dx
            p.line(x0, y_pos + 9, x1, y_pos + 9, stroke=BORDER, stroke_w=1.5)
            p.rect(x1, y_pos + 2, x2 - x1, 14, fill="#e8f4f3", stroke=TEAL, stroke_w=1)
            p.text(x1 + 40, y_pos + 13, "010 (Canal 2 retenido)", 10, color=TEAL, bold=True)

        elif kind == "level_run":
            x0, x1, x2, x3 = t_start, t_start + 4 * dx, t_start + 7 * dx, t_start + n_cycles * dx
            pts = f"{x0},{y_pos+16} {x1},{y_pos+16} {x1},{y_pos+2} {x2},{y_pos+2} {x2},{y_pos+16} {x3},{y_pos+16}"
            p.polyline(pts, stroke=ORANGE, stroke_w=2.5)

        elif kind == "low_y2":
            x0, x1, x2, x3 = t_start, t_start + 4 * dx, t_start + 7 * dx, t_start + n_cycles * dx
            pts = f"{x0},{y_pos+2} {x1},{y_pos+2} {x1},{y_pos+16} {x2},{y_pos+16} {x2},{y_pos+2} {x3},{y_pos+2}"
            p.polyline(pts, stroke=RED, stroke_w=2.5)

        elif kind == "pulse_fin":
            x0, x1, x2, x3 = t_start, t_start + 6 * dx, t_start + 6.8 * dx, t_start + n_cycles * dx
            pts = f"{x0},{y_pos+16} {x1},{y_pos+16} {x1},{y_pos+2} {x2},{y_pos+2} {x2},{y_pos+16} {x3},{y_pos+16}"
            p.polyline(pts, stroke=GREEN, stroke_w=2)

        elif kind == "state_fsm":
            states = [
                (0, 2, "E0 ESPERA"),
                (2, 3, "E1"),
                (3, 4, "E2 CAP"),
                (4, 7, "E2 MARCHA (DESPACHO ACTIVO)"),
                (7, 9, "E3 LIB"),
                (9, 10, "E0"),
            ]
            for s_start, s_end, s_name in states:
                x_a = t_start + s_start * dx
                x_b = t_start + s_end * dx
                fill_color = "#fbeee6" if "MARCHA" in s_name else (FILL if "E0" in s_name else "#e8f4f3")
                p.rect(x_a + 1, y_pos, (x_b - x_a) - 2, 18, fill=fill_color, stroke=BORDER, stroke_w=1, radius=2)
                p.text(x_a + (x_b - x_a) / 2, y_pos + 13, s_name, 9, color=INK, bold=True, align="middle")

        y_pos += dy

    ascii_art = """
===========================================================================================================
                                CRONOGRAMA DE SEÑALES (DESPACHO CANAL 2)
===========================================================================================================
Ciclo:       | T0  | T1  | T2  | T3  | T4  | T5  | T6  | T7  | T8  | T9  |
CLK:         |_|~|_|~|_|~|_|~|_|~|_|~|_|~|_|~|_|~|_|~|_|~|_|~|_|~|_|~|_|~|_|~|
MON (moneda):________/~~~~~\\________________________________________________
CRED:        ____________/~~~~~~~~~~~~~~~~~~~~~~~~~~~\\______________________
/B2 (botón): ______________/~~~~~~~~~~~\\____________________________________
SEL_VAL:     ______________/~~~~~~~~~~~\\____________________________________
LOAD:        ____________________/~~~~~\\____________________________________
R2..R0:      --------------------<   010 (retenido)  >----------------------
RUN (HAB):   __________________________/~~~~~~~~~~~~~~~~~\\__________________
/Y2 (salida):~~~~~~~~~~~~~~~~~~~~~~~~~~\\_________________/~~~~~~~~~~~~~~~~~~
FIN (caída): ______________________________________/~~~\\____________________
FSM Estado:  |  E0 ESPERA  | E1 | E2CAP|    E2 MARCHA    |  E3 LIB  |  E0   |
===========================================================================================================
"""
    p.save("cronograma_tiempos", ascii_art)


def make_etapa_potencia():
    p = DiagramPlate("Interfaz de potencia por canal, aislamiento y protección inductiva", 960, 400)
    p.rect(10, 10, 940, 380, fill="#fdfefe", stroke=BORDER, stroke_w=2, radius=8)
    p.text(25, 40, "ETAPA DE POTENCIA INDEPENDIENTE POR CANAL (CANAL k: 0 A 7)", 18, color=TEAL, bold=True)
    p.text(25, 62, "Accionamiento mediante MOSFET de nivel lógico con diodo de recirculación inductiva", 13, color=INK)

    p.rect(30, 110, 150, 90, fill=FILL, stroke=TEAL, stroke_w=2)
    p.text(105, 140, "SN74LS138", 14, color=TEAL, bold=True, align="middle")
    p.text(105, 160, "Salida /Yk", 13, color=INK, align="middle")
    p.text(105, 180, "(Activa en bajo)", 11, color=INK, align="middle")

    p.rect(240, 125, 100, 60, fill=FILL, stroke=BORDER, stroke_w=1.5)
    p.text(290, 150, "1/6 74HCT14", 12, color=INK, bold=True, align="middle")
    p.text(290, 170, "Inversor Schmitt", 10, color=INK, align="middle")

    p.rect(390, 140, 70, 30, fill=WHITE, stroke=INK, stroke_w=1.5)
    p.text(425, 160, "RGk 1.2k", 10, color=INK, align="middle")

    p.rect(480, 210, 30, 60, fill=WHITE, stroke=INK, stroke_w=1.5)
    p.text(495, 245, "100k", 9, color=INK, align="middle")

    p.rect(530, 110, 110, 110, fill="#fbf8f5", stroke=ORANGE, stroke_w=2)
    p.text(585, 135, "Qk (Canal N)", 12, color=ORANGE, bold=True, align="middle")
    p.text(585, 155, "IRLZ44N /", 12, color=INK, bold=True, align="middle")
    p.text(585, 175, "IRF540N", 12, color=INK, bold=True, align="middle")
    p.text(585, 205, "RDS(on) < 0.04 Ω", 10, color="#6b8580", align="middle")

    p.rect(730, 110, 100, 70, fill="#edf4f8", stroke=TEAL, stroke_w=2, radius=35)
    p.text(780, 145, "MOTOR k", 13, color=TEAL, bold=True, align="middle")
    p.text(780, 165, "6V CC / Espiral", 10, color=INK, align="middle")

    p.rect(860, 125, 70, 40, fill=WHITE, stroke=RED, stroke_w=2)
    p.text(895, 145, "Dk", 11, color=RED, bold=True, align="middle")
    p.text(895, 158, "1N4007", 9, color=RED, align="middle")

    p.arrow(180, 155, 240, 155, color=INK, stroke_w=2)
    p.text(210, 145, "/Yk", 11, color=INK, align="middle")

    p.arrow(340, 155, 390, 155, color=INK, stroke_w=2)
    p.text(365, 145, "CMDk", 10, color=GREEN, bold=True, align="middle")

    p.arrow(460, 155, 530, 155, color=INK, stroke_w=2)
    p.line(495, 155, 495, 210, stroke=INK, stroke_w=1.5)
    p.line(495, 270, 495, 310, stroke=INK, stroke_w=1.5)
    p.text(495, 325, "GND (Lógica)", 10, color=INK, align="middle")

    p.line(640, 145, 730, 145, stroke=INK, stroke_w=2)
    p.line(710, 145, 710, 185, stroke=INK, stroke_w=1.5)
    p.line(710, 185, 895, 185, stroke=INK, stroke_w=1.5)
    p.arrow(895, 185, 895, 165, color=RED, stroke_w=1.5)

    p.line(780, 110, 780, 75, stroke=RED, stroke_w=2)
    p.line(780, 75, 895, 75, stroke=RED, stroke_w=2)
    p.line(895, 75, 895, 125, stroke=RED, stroke_w=2)
    p.text(780, 65, "+6V (VM Motor Fused)", 12, color=RED, bold=True, align="middle")

    p.line(585, 220, 585, 310, stroke=INK, stroke_w=2)
    p.text(585, 325, "GND (Potencia común)", 10, color=INK, align="middle")

    p.rect(730, 230, 160, 60, fill=FILL, stroke=BORDER, stroke_w=1.5)
    p.text(810, 255, "Fin de Carrera Leva", 11, color=INK, bold=True, align="middle")
    p.text(810, 275, "Corte local de 360° espiral", 10, color=INK, align="middle")

    p.rect(30, 310, 380, 60, fill="#fff8e1", stroke=YELLOW, stroke_w=1.5)
    p.text(40, 330, "REGLA FUNDAMENTAL DE INGENIERÍA:", 11, color="#b78103", bold=True)
    p.text(40, 350, "Los integrados TTL/HCT jamás conmutan cargas inductivas de forma directa.", 10, color=INK)
    p.text(40, 363, "El diodo 1N4007 suprime transitorios inductivos (V = -L di/dt).", 10, color=INK)

    ascii_art = """
===========================================================================================================
                                CIRCUITO DE POTENCIA POR CANAL (CANAL k: 0..7)
===========================================================================================================
                                                         +6V (Alimentación motor VM)
                                                                    |
                                                  +-----------------+-----------------+
                                                  |                                   |
                                                  |                                 --+-- Cátodo
                                             +----+----+                            | / | Diodo 1N4007
                                             |  MOTOR  |                            |/  | (Flyback)
                                             | ESPIRAL |                            --+-- Ánodo
                                             +----+----+                              |
                                                  |                                   |
                                                  +-----------------+-----------------+
                                                                    | Drenador (D)
   74LS138          74HCT14           RGk 1,2k                    +---+---+
   Salida /Yk       Inversor          Resistencia Gate            | Qk    | MOSFET Canal N
  ------------+    +--------+         +-------+     Compuerta (G) | Canal | (IRLZ44N / IRF540N)
              |--->|  |\    |--CMDk-->|       |------------------>|   N   |
              |    |  | \   |         +-------+                   +---+---+
              |    |  |  \  |             |                         | Fuente (S)
  ------------+    +--------+             |                         |
                                      +-------+                     |
                                      | 100 kΩ| Pull-down           |
                                      +-------+                     |
                                          |                         |
                                         GND                       GND
===========================================================================================================
"""
    p.save("etapa_potencia", ascii_art)


def make_maqueta_fisica():
    p = DiagramPlate("Plano constructivo de la maqueta y distribución de 8 canales", 960, 480)
    p.rect(10, 10, 940, 460, fill="#fdfefe", stroke=BORDER, stroke_w=2, radius=8)
    p.text(25, 40, "DISEÑO FÍSICO Y DISTRIBUCIÓN MECÁNICA DE LA DISPENSADORA", 18, color=TEAL, bold=True)
    p.text(25, 62, "Maqueta didáctica de 8 canales en dos columnas con tolva y bandeja receptora", 13, color=INK)

    p.rect(40, 85, 340, 370, fill="#f4f7f6", stroke=TEAL, stroke_w=3, radius=8)
    p.text(210, 110, "VISTA FRONTAL (450 mm x 650 mm)", 12, color=TEAL, bold=True, align="middle")

    for col in range(2):
        for row in range(4):
            idx = col * 4 + row
            x = 60 + col * 150
            y = 125 + row * 65
            p.rect(x, y, 140, 58, fill=WHITE, stroke=BORDER, stroke_w=1.5, radius=4)
            p.rect(x + 5, y + 5, 45, 48, fill="#edf4f8", stroke="#d0d8dc", stroke_w=1)
            p.text(x + 27, y + 33, "ESP", 12, color="#90a4ae", align="middle", bold=True)
            p.text(x + 58, y + 25, f"Canal {idx}", 11, color=INK, bold=True)
            p.text(x + 58, y + 42, f"Prod. {idx}", 10, color=TEAL)

    p.rect(60, 395, 300, 45, fill="#dce6e5", stroke=TEAL, stroke_w=2, radius=4)
    p.text(210, 422, "BANDEJA DE RECOGIDA (Sensor FIN óptico)", 11, color=TEAL, bold=True, align="middle")

    p.rect(410, 85, 230, 370, fill=FILL, stroke=ORANGE, stroke_w=2, radius=8)
    p.text(525, 110, "PANEL DE CONTROL", 12, color=ORANGE, bold=True, align="middle")

    p.rect(440, 130, 170, 45, fill=WHITE, stroke=BORDER, stroke_w=1.5, radius=4)
    p.rect(460, 145, 130, 12, fill=INK, stroke="none", radius=6)
    p.text(525, 168, "RANURA MONEDAS (MON)", 9, color=INK, align="middle")

    p.rect(440, 185, 170, 45, fill=WHITE, stroke=BORDER, stroke_w=1.5, radius=4)
    p.text(455, 205, "• LISTO (Verde)", 9, color=GREEN, bold=True)
    p.text(455, 220, "• DESPACHO (Ámbar)", 9, color=ORANGE, bold=True)
    p.text(540, 205, "• AGOTADO", 9, color=RED)
    p.text(540, 220, "• FALLO", 9, color=RED, bold=True)

    p.rect(440, 240, 170, 165, fill=WHITE, stroke=BORDER, stroke_w=1.5, radius=4)
    p.text(525, 260, "BOTONERA B0 - B7", 11, color=INK, bold=True, align="middle")
    for r in range(4):
        for c in range(2):
            b_idx = c * 4 + r
            bx = 455 + c * 80
            by = 275 + r * 30
            p.rect(bx, by, 70, 24, fill="#f0f4f4", stroke=TEAL, stroke_w=1, radius=3)
            p.text(bx + 35, by + 16, f"B{b_idx}", 10, color=INK, bold=True, align="middle")

    p.rect(440, 412, 170, 30, fill="#fbe9e7", stroke=RED, stroke_w=1, radius=4)
    p.text(525, 432, "PULSADOR RESET", 10, color=RED, bold=True, align="middle")

    p.rect(670, 85, 260, 370, fill="#f9fbfb", stroke=BORDER, stroke_w=2, radius=8)
    p.text(800, 110, "BASTIDOR ELECTRÓNICO", 12, color=INK, bold=True, align="middle")

    p.rect(690, 130, 220, 60, fill=WHITE, stroke=BORDER, stroke_w=1.5)
    p.text(800, 155, "FUENTE DE ALIMENTACIÓN", 11, color=INK, bold=True, align="middle")
    p.text(800, 175, "Entrada 110/220V CA → +5V / +6V CC", 10, color=TEAL, align="middle")

    p.rect(690, 200, 220, 95, fill="#e8f4f3", stroke=TEAL, stroke_w=1.5)
    p.text(800, 225, "PLACA DE CONTROL LÓGICO", 11, color=TEAL, bold=True, align="middle")
    p.text(800, 245, "74LS148, 74LS151, 74LS138, 74LS74", 10, color=INK, align="middle")
    p.text(800, 265, "CD74HCT273, 74LS163, TLC555, 7414", 10, color=INK, align="middle")
    p.text(800, 285, "Circuito impreso / protoboard", 9, color="#6b8580", align="middle")

    p.rect(690, 305, 220, 80, fill="#fbeee6", stroke=ORANGE, stroke_w=1.5)
    p.text(800, 330, "PLACA DE POTENCIA (8 CH)", 11, color=ORANGE, bold=True, align="middle")
    p.text(800, 350, "8x MOSFETs IRLZ44N + Diodos", 10, color=INK, align="middle")
    p.text(800, 370, "Borneras J1 (+5V) y J2 (+6V)", 10, color=INK, align="middle")

    p.rect(690, 395, 220, 45, fill=WHITE, stroke=BORDER, stroke_w=1.5)
    p.text(800, 415, "Canalización de cables y fusibles", 10, color=INK, align="middle")
    p.text(800, 430, "Fusible T 0.5A + Seccionador S0", 9, color=RED, align="middle")

    ascii_art = """
===========================================================================================================
                                DISEÑO FÍSICO DE LA DISPENSADORA AUTOMÁTICA
===========================================================================================================
 [VISTA FRONTAL COMPARTIMENTOS]           [PANEL DE CONTROL]             [BASTIDOR ELECTRÓNICO POSTERIOR]
 +-----------------------------+          +--------------------+         +------------------------------+
 | Canal 0         Canal 4     |          |  [--RANURA MON--]  |         | +--------------------------+ |
 | [Espiral 0]     [Espiral 4] |          |                    |         | | Fuente +5V (TTL) +6V (VM)| |
 |                             |          |  Luces Estado:     |         | +--------------------------+ |
 | Canal 1         Canal 5     |          |  (V) LISTO         |         |                              |
 | [Espiral 1]     [Espiral 5] |          |  (A) DESPACHO      |         | +--------------------------+ |
 |                             |          |  (R) AGOTADO/FALLO |         | | PLACA LÓGICA DIGITAL:    | |
 | Canal 2         Canal 6     |          |                    |         | | 74148, 151, 138, 74, 273 | |
 | [Espiral 2]     [Espiral 6] |          |  Botonera 8 ch:    |         | | 157, 163, TLC555, 7414   | |
 |                             |          |  [ B0 ]   [ B4 ]   |         | +--------------------------+ |
 | Canal 3         Canal 7     |          |  [ B1 ]   [ B5 ]   |         |                              |
 | [Espiral 3]     [Espiral 7] |          |  [ B2 ]   [ B6 ]   |         | +--------------------------+ |
 |                             |          |  [ B3 ]   [ B7 ]   |         | | PLACA POTENCIA 8 CH:     | |
 +-----------------------------+          |                    |         | | 8x MOSFETs IRLZ44N       | |
 | BANDEJA DE RECOGIDA         |          |  [ RESET GENERAL ] |         | | 8x Diodos 1N4007         | |
 | (Sensor óptico FIN de caída)|          +--------------------+         | +--------------------------+ |
 +-----------------------------+                                         +------------------------------+
===========================================================================================================
"""
    p.save("maqueta_fisica", ascii_art)


def make_acondicionamiento():
    p = DiagramPlate("Acondicionamiento antirrebote RC y sincronizador biestable", 960, 360)
    p.rect(10, 10, 940, 340, fill="#fdfefe", stroke=BORDER, stroke_w=2, radius=8)
    p.text(25, 40, "CIRCUITO DE ACONDICIONAMIENTO DE ENTRADAS Y SINCRONIZACIÓN", 18, color=TEAL, bold=True)
    p.text(25, 62, "Filtro pasabajos antirrebote, disparador Schmitt e inmunidad a metaestabilidad", 13, color=INK)

    p.rect(30, 140, 90, 70, fill=WHITE, stroke=INK, stroke_w=2)
    p.text(75, 170, "Pulsador NA", 11, color=INK, bold=True, align="middle")
    p.text(75, 190, "Bk / Moneda", 10, color=TEAL, align="middle")

    p.rect(170, 80, 35, 50, fill=WHITE, stroke=INK, stroke_w=1.5)
    p.text(187, 110, "10k", 9, color=INK, align="middle")
    p.text(187, 68, "+5V", 11, color=RED, bold=True, align="middle")
    p.line(187, 72, 187, 80, stroke=RED, stroke_w=2)
    p.line(187, 130, 187, 175, stroke=INK, stroke_w=1.5)

    p.rect(235, 160, 50, 30, fill=WHITE, stroke=INK, stroke_w=1.5)
    p.text(260, 180, "22 kΩ", 10, color=INK, align="middle")

    p.rect(320, 215, 30, 50, fill=WHITE, stroke=INK, stroke_w=1.5)
    p.text(335, 245, "1 µF", 10, color=INK, align="middle")
    p.line(335, 175, 335, 215, stroke=INK, stroke_w=1.5)
    p.line(335, 265, 335, 290, stroke=INK, stroke_w=1.5)
    p.text(335, 305, "GND", 10, color=INK, align="middle")

    p.rect(400, 145, 110, 60, fill=FILL, stroke=TEAL, stroke_w=2)
    p.text(455, 172, "1/6 74HCT14", 12, color=TEAL, bold=True, align="middle")
    p.text(455, 190, "Schmitt Inversor", 10, color=INK, align="middle")

    p.rect(570, 120, 130, 110, fill="#e8f4f3", stroke=ORANGE, stroke_w=2)
    p.text(635, 145, "FF 1 (Captura)", 11, color=ORANGE, bold=True, align="middle")
    p.text(635, 170, "D1 → Q1", 12, color=INK, align="middle")
    p.text(635, 205, "CLK (100 Hz)", 10, color=INK, align="middle")

    p.rect(750, 120, 130, 110, fill="#e8f4f3", stroke=ORANGE, stroke_w=2)
    p.text(815, 145, "FF 2 (Sinc)", 11, color=ORANGE, bold=True, align="middle")
    p.text(815, 170, "D2 → Q2", 12, color=INK, align="middle")
    p.text(815, 205, "CLK (100 Hz)", 10, color=INK, align="middle")

    p.line(120, 175, 235, 175, stroke=INK, stroke_w=2)
    p.line(285, 175, 400, 175, stroke=INK, stroke_w=2)
    p.arrow(510, 175, 570, 175, color=INK, stroke_w=2)
    p.arrow(700, 175, 750, 175, color=INK, stroke_w=2)
    p.arrow(880, 175, 930, 175, color=GREEN, stroke_w=2.5)
    p.text(905, 165, "SEÑAL LIMPIA", 10, color=GREEN, bold=True, align="middle")

    p.line(635, 250, 635, 230, stroke=INK, stroke_w=1.5)
    p.line(815, 250, 815, 230, stroke=INK, stroke_w=1.5)
    p.line(600, 250, 850, 250, stroke=INK, stroke_w=1.5)
    p.text(560, 255, "CLK 100 Hz", 10, color=INK)

    p.text(260, 210, "τ = R · C = 22 ms", 10, color="#6b8580", align="middle")
    p.text(260, 225, "(Supera rebote < 15 ms)", 9, color="#6b8580", align="middle")

    ascii_art = """
===========================================================================================================
                     ACONDICIONAMIENTO DE ENTRADAS ANTIRREBOTE Y SINCRONIZACIÓN
===========================================================================================================
                      +5V
                       |
                     [10 kΩ] Pull-up
                       |
  Contacto             +--------[ 22 kΩ ]-------+--------+---------------+        +---------------+
  Pulsador NA          |                        |        | 1/6 74HCT14   |        | FF1 (74HCT273)|        | FF2 (74HCT273)|    Señal
  o Sensor ----+-------+                     [ 1 µF ]    | Inversor      |------->| D1         Q1 |------->| D2         Q2 |--->Sincronizada
               |                             Filtro      | Schmitt       |        |      CLK      |        |      CLK      |    al Bus FSM
              GND                               |        +---------------+        +---------------+        +---------------+
                                               GND                                       ^                        ^
                                                                                         | CLK (100 Hz)           | CLK (100 Hz)
                                                                                         +------------------------+
===========================================================================================================
"""
    p.save("acondicionamiento", ascii_art)


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True, parents=True)
    print("Generando figuras técnicas complementarias...")
    make_arquitectura_bloques()
    make_fsm_estados()
    make_cronograma_tiempos()
    make_etapa_potencia()
    make_maqueta_fisica()
    make_acondicionamiento()
    print("Todas las figuras generadas con éxito.")
