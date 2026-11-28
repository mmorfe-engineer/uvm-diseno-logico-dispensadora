"""Funciones binarias ideales y oráculo por flancos de la dispensadora.

Los buses se escriben bit 7 ... bit 0. El bit i representa el nivel del pin i
del bus, no el número de patilla física. Las entradas de la FSM ya atravesaron
el acondicionamiento. Cero retardo, sin niveles X/Z ni mecánica.
"""
from dataclasses import dataclass
from enum import Enum


def bus(valor, ancho):
    if not isinstance(valor, int) or not 0 <= valor < 2**ancho:
        raise ValueError(f"Se requiere un entero sin signo de {ancho} bits")
    return valor


@dataclass(frozen=True)
class Codificacion:
    a_n: int
    gs_n: bool
    eo_n: bool

    @property
    def direccion(self):
        return self.a_n ^ 0b111


def ls148(b_n, ei_n=False):
    """Salidas físicas /A2..0, /GS, /EO del codificador de prioridad."""
    solicitudes = bus(b_n, 8) ^ 0xff
    habilitado = not bus(ei_n, 1)
    if not habilitado or not solicitudes:
        return Codificacion(7, True, not habilitado)
    indice = solicitudes.bit_length() - 1
    return Codificacion(indice ^ 7, False, True)


def ls151(datos, direccion, g_n=False):
    """Devuelve (Y, W) del 151, en ese orden."""
    nivel = (bus(datos, 8) >> bus(direccion, 3)) & 1
    y = bool(nivel and not g_n)
    bus(g_n, 1)
    return y, not y


def ls138(direccion, g1, g2a_n=False, g2b_n=False):
    """Vector de niveles Y7..Y0, incluida inhibición por cualquiera de los enables."""
    direccion = bus(direccion, 3)
    for habilitacion in (g1, g2a_n, g2b_n):
        bus(habilitacion, 1)
    if g1 and not g2a_n and not g2b_n:
        return 0xff ^ (1 << direccion)
    return 0xff


class Fase(Enum):
    ESPERA = "E0"
    CREDITO = "E1"
    CARGA = "E2_captura"
    DESPACHO = "E2_marcha"
    LIBERACION = "E3"
    FALLO = "E4"


@dataclass(frozen=True)
class Entradas:
    b_n: int = 0xff
    disponibles: int = 0
    moneda: bool = False
    fin: bool = False
    listo: bool = True

    def __post_init__(self):
        bus(self.b_n, 8)
        bus(self.disponibles, 8)
        for nivel in (self.moneda, self.fin, self.listo):
            bus(nivel, 1)


@dataclass
class Control:
    """Estado después del flanco previo, inicializado por RESET."""
    fase: Fase = Fase.LIBERACION
    retenido: int = 0
    cuenta: int = 0
    moneda_anterior: bool = False

    @property
    def credito(self):
        return self.fase in (Fase.CREDITO, Fase.CARGA, Fase.DESPACHO)

    @property
    def y_n(self):
        return ls138(self.retenido, self.fase is Fase.DESPACHO)

    def reset(self):
        self.fase = Fase.LIBERACION
        self.retenido = 0
        self.cuenta = 0
        self.moneda_anterior = False

    def flanco(self, entrada):
        """Muestrea señales antes del flanco. Devuelve INICIO capturado en él."""
        codigo = ls148(entrada.b_n)
        disp, _ = ls151(entrada.disponibles, codigo.direccion)
        inicio = self.fase is Fase.CREDITO and not codigo.gs_n and disp and not entrada.fin
        moneda_nueva = entrada.moneda and not self.moneda_anterior
        self.moneda_anterior = entrada.moneda
        fase = self.fase
        if fase is Fase.LIBERACION:
            if entrada.listo and codigo.gs_n and not entrada.moneda and not entrada.fin:
                self.fase = Fase.ESPERA
        elif fase is Fase.ESPERA:
            if moneda_nueva and not entrada.fin:
                self.fase = Fase.CREDITO
        elif inicio:
            self.retenido = codigo.direccion
            self.fase = Fase.CARGA
        elif fase is Fase.CARGA:
            self.fase = Fase.FALLO if entrada.fin else Fase.DESPACHO
        elif fase is Fase.DESPACHO:
            if self.cuenta == 255:
                self.fase = Fase.FALLO
            elif entrada.fin:
                self.fase = Fase.LIBERACION
        self.cuenta = (self.cuenta + 1) % 256 if fase is Fase.DESPACHO else 0
        return inicio
