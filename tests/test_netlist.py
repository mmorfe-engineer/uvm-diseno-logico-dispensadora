"""Compara el CSV de pines con el oráculo de transacciones a cada flanco."""
import csv
import random
import sys
import tempfile
import unittest
from dataclasses import replace
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from modelo_ttl import Control, Entradas, Fase
from simular_netlist import NETLIST, Placa, leer_componentes


class Banco:
    def __init__(self, caso, ruta=NETLIST):
        self.comparar = caso.assertEqual
        self.placa = Placa(ruta)
        self.oraculo = Control()
        self.reset_pipe = 0
        self.calentamiento = 0
        self.etapas = [Entradas(), Entradas()]
        self.ciclo = 0

    def paso(self, contactos=Entradas(), reset=False):
        self.ciclo += 1
        p, c = self.placa, self.oraculo
        p.contactos(contactos.b_n, contactos.disponibles, contactos.moneda, contactos.fin)
        p.niveles["RAW_RESET_N"] = int(not reset)
        p.estabilizar()
        if reset:
            self.reset_pipe = 0
        if self.reset_pipe < 2:
            c.reset()
            self.calentamiento = 0
            self.etapas = [Entradas(), Entradas()]
            inicio = False
        else:
            e = replace(self.etapas[-1], listo=self.calentamiento >= 3)
            inicio = c.flanco(e)
            self.calentamiento += 1
            self.etapas = [contactos, self.etapas[0]]
        self.comparar(p.niveles["INICIO"], inicio, f"INICIO antes de ↑{self.ciclo}")
        p.flanco()
        if not reset:
            self.reset_pipe += 1
        observaciones = {
            "RESET_N": self.reset_pipe >= 2,
            "READY": self.calentamiento >= 3,
            "CRED": c.credito, "LOCK": c.fase is Fase.LIBERACION,
            "FAULT": c.fase is Fase.FALLO, "LOAD": c.fase is Fase.CARGA,
            "RUN": c.fase is Fase.DESPACHO,
            "OCUPADO": c.fase in (Fase.CARGA, Fase.DESPACHO),
            "MON": self.etapas[-1].moneda, "FIN": self.etapas[-1].fin,
        }
        for nombre, valor in observaciones.items():
            self.comparar(p.niveles[nombre], valor, f"{nombre} después de ↑{self.ciclo}")
        for nombre, ancho, sufijo, valor in (
            ("B", 8, "", self.etapas[-1].b_n), ("D", 8, "", self.etapas[-1].disponibles),
            ("R", 3, "", c.retenido), ("T", 8, "", c.cuenta),
            ("Y", 8, "_N", c.y_n), ("CMD", 8, "", c.y_n ^ 255),
        ):
            self.comparar(p.bus(nombre, ancho, sufijo), valor, f"{nombre} después de ↑{self.ciclo}")

    def mantener(self, ciclos, entradas=Entradas()):
        for _ in range(ciclos):
            self.paso(entradas)

    def iniciar(self, canal):
        self.paso(reset=True)
        self.mantener(7)
        self.mantener(4, Entradas(moneda=True))
        self.mantener(4, Entradas(255 ^ (1 << canal), 1 << canal))
        self.comparar(self.placa.niveles["RUN"], 1)


class Netlist(unittest.TestCase):
    def test_ocho_canales_cambio_de_seleccion_y_fin(self):
        for canal in range(8):
            banco = Banco(self)
            banco.iniciar(canal)
            banco.mantener(7, Entradas(0, 255, moneda=True))
            self.assertEqual(banco.placa.bus("CMD", 8), 1 << canal)
            banco.mantener(4, Entradas(fin=True))
            self.assertEqual(banco.oraculo.fase, Fase.LIBERACION)
            banco.mantener(6)
            self.assertEqual(banco.oraculo.fase, Fase.ESPERA)

    def test_arranque_con_moneda_retenida(self):
        b = Banco(self)
        b.paso(reset=True)
        b.mantener(20, Entradas(moneda=True))
        self.assertEqual(b.oraculo.fase, Fase.LIBERACION)
        b.mantener(8)
        self.assertEqual(b.oraculo.fase, Fase.ESPERA)
        b.mantener(8, Entradas(moneda=True))
        self.assertEqual(b.oraculo.fase, Fase.CREDITO)

    def test_reloj_comun_y_cascada_de_contadores(self):
        b = Banco(self)
        b.iniciar(6)
        b.mantener(255)
        self.assertEqual((b.placa.bus("T", 8), b.placa.niveles["TC"]), (255, 1))
        b.paso()
        self.assertEqual(b.oraculo.fase, Fase.FALLO)
        b.mantener(30, Entradas(239, 255, moneda=True, fin=True))
        b.paso(reset=True)
        self.assertEqual((b.placa.niveles["FAULT"], b.placa.niveles["LOCK"]), (0, 1))

    def test_reset_asincrono_en_marcha(self):
        b = Banco(self)
        b.iniciar(3)
        b.mantener(35)
        b.placa.niveles["RAW_RESET_N"] = 0
        b.placa.estabilizar()
        self.assertEqual(b.placa.bus("CMD", 8), 0)
        self.assertEqual(b.placa.niveles["LOCK"], 1)
        # El 163 sólo borra su cuenta en el siguiente flanco.
        self.assertEqual(b.placa.bus("T", 8), 35)
        b.paso(reset=True)

    def test_estres_determinista_2048_flancos(self):
        b = Banco(self)
        azar = random.Random(2026)
        fases = set()
        for i in range(2048):
            # Intercalar descansos permite alcanzar LOCK y volver a aceptar moneda.
            e = Entradas() if i % 32 < 8 else Entradas(
                azar.randrange(256), azar.randrange(256), azar.randrange(2), azar.random() < .07)
            b.paso(e, reset=i % 113 == 0)
            fases.add(b.oraculo.fase)
        self.assertEqual(fases, set(Fase))

    def test_polaridad_de_potencia_y_contactos(self):
        pines = {r: p for r, _, p in leer_componentes()}
        for i in range(8):
            gate, drenador, mas = f"GATE{i}", f"DRAIN{i}", f"MPLUS{i}"
            self.assertEqual(pines[f"RG{i}"], {1:f"CMD{i}", 2:gate})
            self.assertEqual(pines[f"RGS{i}"], {1:gate, 2:"GND"})
            self.assertEqual(pines[f"Q{i}"], {1:gate, 2:"GND", 3:drenador})
            self.assertEqual(pines[f"DF{i}"], {1:drenador, 2:mas})
            self.assertEqual(pines[f"M{i}"], {1:mas, 2:drenador})
            self.assertEqual(pines[f"SL{i}"], {1:"VM", 2:mas})
        for canal in [f"{bus}{i}" for bus in "KD" for i in range(8)] + ["MON", "FIN"]:
            sw, rc = f"SW_{canal}", f"RC_{canal}"
            self.assertEqual(pines[f"S{canal}"], {1:sw, 2:"GND"})
            self.assertEqual(pines[f"RP{canal}"], {1:"+5V", 2:sw})
            self.assertEqual(pines[f"RS{canal}"], {1:sw, 2:rc})
            self.assertEqual(pines[f"C{canal}"], {1:rc, 2:"GND"})

    def test_sensibilidad_al_intercambio_de_dos_pines_del_138(self):
        with NETLIST.open(newline="") as origen, tempfile.TemporaryDirectory() as temp:
            lector = csv.DictReader(origen)
            ruta = Path(temp) / "mutacion.csv"
            with ruta.open("w", newline="") as salida:
                escritor = csv.DictWriter(salida, lector.fieldnames)
                escritor.writeheader()
                for fila in lector:
                    if fila["part"] == "SN74LS138" and fila["pin"] in ("1","2"):
                        fila["net"] = "R1" if fila["pin"] == "1" else "R0"
                    escritor.writerow(fila)
            # La copia modificada debe romper la comparación del bus de salida.
            with self.assertRaisesRegex(AssertionError, "Y después"):
                Banco(self, ruta).iniciar(1)
