"""Intérprete digital por pines de la NETLIST de la dispensadora.

La fuente de topología es el CSV de conexiones. Los modelos de encapsulado de
este archivo son independientes del generador de ese CSV y del oráculo de alto
nivel. Las entradas RC se fuerzan a 0/1 ya estabilizados y CLK es ideal.
"""
import csv
from collections import defaultdict
from dataclasses import dataclass
from pathlib import Path


NETLIST = Path(__file__).resolve().parents[1] / "circuits" / "NETLIST.csv"


def leer_componentes(ruta=NETLIST):
    tipos, pines = {}, defaultdict(dict)
    with ruta.open(encoding="utf-8", newline="") as archivo:
        for fila in csv.DictReader(archivo):
            ref, part, pin, net = (fila[k] for k in ("ref", "part", "pin", "net"))
            pin = int(pin)
            if pin in pines[ref] or tipos.setdefault(ref, part) != part or not net:
                raise ValueError(f"Pin duplicado, pieza ambigua o red vacía en {ref}.{pin}")
            pines[ref][pin] = net
    return [(ref, part, pines[ref]) for ref, part in tipos.items()]


def valor_bus(bits):
    return sum((int(v) << i) for i, v in enumerate(bits))


def bits_de(valor, ancho):
    return tuple((valor >> i) & 1 for i in range(ancho))


def prioridad(ei_n, *b):
    indices = [i for i, nivel in enumerate(b) if not nivel]
    valido = not ei_n and bool(indices)
    codigo = 7 - max(indices) if valido else 7
    return (*bits_de(codigo, 3), int(not valido), int(bool(ei_n or indices)))


def multiplexor(g_n, a, b, c, *datos):
    y = 0 if g_n else datos[a + 2*b + 4*c]
    return y, 1-y


def decodificador(a, b, c, g2a, g2b, g1):
    direccion = a + 2*b + 4*c
    return tuple(int(not (g1 and not g2a and not g2b and i == direccion)) for i in range(8))


@dataclass
class Puerta:
    entradas: tuple
    salidas: tuple
    funcion: object


@dataclass
class Biestable:
    datos: str
    q: str
    borrar_n: str
    preset_n: str


@dataclass
class Contador:
    datos: tuple
    q: tuple
    borrar_n: str
    carga_n: str
    enp: str
    ent: str


class Placa:
    def __init__(self, ruta=NETLIST):
        self.niveles = {"+5V": 1, "GND": 0, "CLK": 0, "RAW_RESET_N": 0}
        self.contactos()
        self.puertas = []
        self.ff = []
        self.contadores = []
        self.ci = 0
        for ref, part, pines in leer_componentes(ruta):
            if ref.startswith("U") and part not in ("MCP130-475I/SN", "TLC555"):
                self.encapsulado(ref, part, pines)
                self.ci += 1
        self.ordenar()
        self.estabilizar()

    def contactos(self, b_n=255, stock=0, moneda=0, fin=0):
        for i in range(8):
            self.niveles[f"RC_K{i}"] = (b_n >> i) & 1
            self.niveles[f"RC_D{i}"] = 1 ^ ((stock >> i) & 1)
        self.niveles.update(RC_MON=1-int(moneda), RC_FIN=1-int(fin))

    def encapsulado(self, ref, tipo, p):
        def nets(patillas):
            return tuple(p[i] for i in patillas)

        def puerta(entradas, salidas, funcion):
            self.puertas.append(Puerta(nets(entradas), nets(salidas), funcion))

        def biestable(d, q, clr, preset="+5V"):
            self.ff.append(Biestable(p[d], p[q], p[clr], preset))

        encapsulados = {"CD74HCT273": 20, "CD74HCT157": 16, "CD74HCT14": 14,
                        "74HCT08": 14, "74HCT32": 14, "SN74LS74A": 14,
                        "SN74LS163A": 16, "SN74LS151": 16, "SN74LS148": 16, "SN74LS138": 16}
        n = encapsulados[tipo]
        if sorted(p) != list(range(1, n+1)) or p[n] != "+5V" or p[n//2] != "GND":
            raise ValueError(f"{ref} tiene pines incompletos o alimentación incorrecta")
        relojes = {"SN74LS74A": (3, 11), "CD74HCT273": (11,), "SN74LS163A": (2,)}
        if any(p[i] != "CLK" for i in relojes.get(tipo, ())):
            raise ValueError(f"Reloj no común en {ref}")
        if tipo == "CD74HCT273":
            for d, q in ((3,2), (4,5), (7,6), (8,9), (13,12), (14,15), (17,16), (18,19)):
                biestable(d, q, 1)
        elif tipo == "SN74LS74A":
            for d, q, nq, clr, pre in ((2,5,6,1,4), (12,9,8,13,10)):
                biestable(d, q, clr, p[pre])
                puerta((q,), (nq,), lambda a: (1-a,))
        elif tipo == "SN74LS163A":
            q = (14, 13, 12, 11)
            self.contadores.append(Contador(nets((3,4,5,6)), nets(q), p[1], p[9], p[7], p[10]))
            puerta((10, *q), (15,), lambda *v: (int(all(v)),))
        elif tipo == "CD74HCT157":
            for a, b, y in ((2,3,4), (5,6,7), (11,10,9), (14,13,12)):
                puerta((1,15,a,b), (y,), lambda s, g, a, b: (0 if g else (b if s else a),))
        elif tipo == "CD74HCT14":
            for a, y in ((1,2), (3,4), (5,6), (9,8), (11,10), (13,12)):
                puerta((a,), (y,), lambda v: (1-v,))
        elif tipo in ("74HCT08", "74HCT32"):
            operacion = (lambda a,b: (a & b,)) if tipo == "74HCT08" else (lambda a,b: (a | b,))
            for a, b, y in ((1,2,3), (4,5,6), (9,10,8), (12,13,11)):
                puerta((a,b), (y,), operacion)
        elif tipo == "SN74LS148":
            puerta((5,10,11,12,13,1,2,3,4), (9,7,6,14,15), prioridad)
        elif tipo == "SN74LS151":
            puerta((7,11,10,9,4,3,2,1,15,14,13,12), (5,6), multiplexor)
        elif tipo == "SN74LS138":
            puerta((1,2,3,4,5,6), (15,14,13,12,11,10,9,7), decodificador)

    def ordenar(self):
        q = [ff.q for ff in self.ff] + [n for c in self.contadores for n in c.q]
        fuentes = list(self.niveles) + q + [n for g in self.puertas for n in g.salidas]
        if len(fuentes) != len(set(fuentes)):
            raise ValueError("Dos salidas digitales o una alimentación comparten red")
        self.niveles.update(dict.fromkeys(q, 0))
        disponibles = set(self.niveles)
        pendientes = self.puertas
        self.puertas = []
        while pendientes:
            capa = [g for g in pendientes if disponibles.issuperset(g.entradas)]
            if not capa:
                faltan = sorted({n for g in pendientes for n in g.entradas} - disponibles)
                raise ValueError(f"Lazo combinacional o red sin excitación: {faltan}")
            self.puertas.extend(capa)
            disponibles.update(n for g in capa for n in g.salidas)
            pendientes = [g for g in pendientes if g not in capa]

    def estabilizar(self):
        niveles = self.niveles
        for _ in range(4):
            for g in self.puertas:
                valores = g.funcion(*(niveles[n] for n in g.entradas))
                niveles.update(zip(g.salidas, valores, strict=True))
            for ff in self.ff:
                if not niveles[ff.borrar_n] and not niveles[ff.preset_n]:
                    raise ValueError("PRE y CLR simultáneos en " + ff.q)
            directos = {ff.q: int(not niveles[ff.preset_n]) for ff in self.ff
                        if not niveles[ff.preset_n] or not niveles[ff.borrar_n]}
            if all(niveles[q] == v for q, v in directos.items()):
                return
            niveles.update(directos)
        raise ValueError("Los resets asíncronos no se estabilizan")

    def flanco(self):
        self.estabilizar()
        v = self.niveles
        siguiente = {ff.q: v[ff.datos] for ff in self.ff if v[ff.borrar_n] and v[ff.preset_n]}
        for c in self.contadores:
            if not v[c.borrar_n]:
                numero = 0
            elif not v[c.carga_n]:
                numero = valor_bus(v[n] for n in c.datos)
            else:
                numero = valor_bus(v[n] for n in c.q) + (v[c.enp] & v[c.ent])
            siguiente.update(zip(c.q, bits_de(numero, 4)))
        v.update(siguiente)
        self.estabilizar()

    def bus(self, nombre, ancho, sufijo=""):
        return valor_bus(self.niveles[f"{nombre}{i}{sufijo}"] for i in range(ancho))


def traza_vcd():
    """Forma de onda en horario nominal. Los RC se excitan como niveles ideales."""
    # Duración, bus B, bus D, moneda, FIN, RESET bajo.
    secuencia = [(3, 0xff, 0, 0, 0, True), (7, 0xff, 0, 0, 0, False),
                 (5, 0xff, 0, 1, 0, False), (5, 0xfb, 2, 0, 0, False),
                 (5, 0xf9, 6, 0, 0, False), (6, 0x7f, 128, 1, 0, False),
                 (5, 0x7f, 128, 0, 1, False), (8, 0x7f, 128, 0, 0, False),
                 (8, 0xff, 0, 0, 0, False), (5, 0xff, 0, 1, 0, False),
                 (5, 0xdf, 32, 0, 0, False), (260, 0xff, 0, 0, 0, False),
                 (3, 0xff, 0, 0, 0, True), (8, 0xff, 0, 0, 0, False)]
    p = Placa()
    canales = [("CLK", 1), ("RAW_RESET_N", 1), ("RESET_N", 1), ("READY", 1),
               ("B", 8), ("D", 8), ("MON", 1), ("FIN", 1), ("SEL_VAL", 1), ("DISP_SEL", 1),
               ("INICIO", 1), ("CRED", 1), ("R", 3), ("LOAD", 1), ("RUN", 1), ("LOCK", 1),
               ("FAULT", 1), ("T", 8), ("TC", 1), ("Y_N", 8), ("CMD", 8)]
    lineas = ["$version UVM / interprete digital ideal $end", "$timescale 1ms $end",
              "$scope module dispensadora $end"]
    for i, (nombre, ancho) in enumerate(canales):
        lineas.append(f"$var wire {ancho} s{i} {nombre} $end")
    lineas.extend(["$upscope $end", "$enddefinitions $end"])
    anterior = {}

    def muestra(t):
        lineas.append(f"#{t}")
        for i, (nombre, ancho) in enumerate(canales):
            if nombre == "Y_N":
                valor = p.bus("Y", ancho, "_N")
            elif ancho > 1:
                valor = p.bus(nombre, ancho)
            else:
                valor = p.niveles[nombre]
            if anterior.get(nombre) != valor:
                prefijo = str(valor) if ancho == 1 else f"b{valor:0{ancho}b} "
                lineas.append(f"{prefijo}s{i}")
                anterior[nombre] = valor

    tiempo = 0
    for periodos, b_n, stock, moneda, fin, reset in secuencia:
        p.contactos(b_n, stock, moneda, fin)
        p.niveles["RAW_RESET_N"] = int(not reset)
        for _ in range(periodos):
            p.niveles["CLK"] = 0
            p.estabilizar()
            muestra(tiempo)
            p.niveles["CLK"] = 1
            p.flanco()
            muestra(tiempo + 5)
            tiempo += 10
    return "\n".join(lineas) + "\n"


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Comprueba el VCD versionado sin escribirlo")
    parser.add_argument("--salida", type=Path, default=NETLIST.parents[1] / "tests/tablas/netlist.vcd")
    args = parser.parse_args()
    archivo = traza_vcd().encode("ascii")
    if args.check:
        if not args.salida.is_file() or args.salida.read_bytes() != archivo:
            raise SystemExit("La traza binaria no corresponde a la netlist actual")
    else:
        args.salida.write_bytes(archivo)
    print(f"Traza digital VCD: {len(archivo)} bytes, {args.salida.name}")
