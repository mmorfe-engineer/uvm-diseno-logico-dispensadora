"""Simulación lógica funcional a nivel de compuertas para la dispensadora de golosinas.

Implementación canónica exigida por el pliego docente de Diseño Lógico I (UVM 2026-C):
A. Codificador de 8 entradas a 3 bits con prioridad y validez (compuertas AND, OR, NOT).
B. Multiplexor de 8 entradas a 1 salida para disponibilidad (compuertas AND, OR, NOT).
C. Decodificador de 3 bits a 8 salidas (inversores y minitérminos).
D. Demultiplexor de 1 entrada a 8 salidas (compuertas AND y bus de dirección).
E. Control de crédito y autorización (biestables con compuertas/latch, enclavamiento y reset).
F. Salidas de dispensación para 8 canales independientes.
"""
from dataclasses import dataclass
from typing import List, Tuple, Optional


# ---------------------------------------------------------
# Compuertas lógicas primitivas
# ---------------------------------------------------------

def gate_not(a: int) -> int:
    """Inversor lógico (NOT)."""
    return 1 if a == 0 else 0


def gate_and(*inputs: int) -> int:
    """Compuerta lógica AND de N entradas."""
    for x in inputs:
        if x == 0:
            return 0
    return 1


def gate_or(*inputs: int) -> int:
    """Compuerta lógica OR de N entradas."""
    for x in inputs:
        if x == 1:
            return 1
    return 0


def gate_nand(*inputs: int) -> int:
    """Compuerta lógica NAND de N entradas."""
    return gate_not(gate_and(*inputs))


def gate_nor(*inputs: int) -> int:
    """Compuerta lógica NOR de N entradas."""
    return gate_not(gate_or(*inputs))


# ---------------------------------------------------------
# A. Codificador de 8 a 3 con prioridad y validez por compuertas
# ---------------------------------------------------------

@dataclass(frozen=True)
class SalidaCodificador:
    a2: int
    a1: int
    a0: int
    gs: int  # Group Select / Validez: 1 si al menos un botón fue presionado
    prioridad_activa: int  # Índice del canal ganador (0..7), o -1 si ninguno

    @property
    def codigo(self) -> int:
        return (self.a2 << 2) | (self.a1 << 1) | self.a0


def codificador_8_a_3_compuertas(s: List[int]) -> SalidaCodificador:
    """Codificador de 8 entradas a 3 bits construido mediante compuertas.
    
    Entradas:
        s: Lista de 8 bits [S0, S1, S2, S3, S4, S5, S6, S7], donde Si=1 indica botón pulsado.
    Lógica de prioridad (S7 tiene la mayor prioridad):
        P7 = S7
        P6 = S6 AND NOT(S7)
        P5 = S5 AND NOT(S6) AND NOT(S7)
        ...
        P0 = S0 AND NOT(S1) AND ... AND NOT(S7)
    Salidas binarias:
        A2 = P4 OR P5 OR P6 OR P7
        A1 = P2 OR P3 OR P6 OR P7
        A0 = P1 OR P3 OR P5 OR P7
    Validez (GS):
        GS = P0 OR P1 OR P2 OR P3 OR P4 OR P5 OR P6 OR P7
    """
    assert len(s) == 8, "El codificador requiere exactamente 8 entradas."

    not_s = [gate_not(x) for x in s]

    # Red de prioridad por compuertas AND
    p7 = s[7]
    p6 = gate_and(s[6], not_s[7])
    p5 = gate_and(s[5], not_s[6], not_s[7])
    p4 = gate_and(s[4], not_s[5], not_s[6], not_s[7])
    p3 = gate_and(s[3], not_s[4], not_s[5], not_s[6], not_s[7])
    p2 = gate_and(s[2], not_s[3], not_s[4], not_s[5], not_s[6], not_s[7])
    p1 = gate_and(s[1], not_s[2], not_s[3], not_s[4], not_s[5], not_s[6], not_s[7])
    p0 = gate_and(s[0], not_s[1], not_s[2], not_s[3], not_s[4], not_s[5], not_s[6], not_s[7])

    prioridades = [p0, p1, p2, p3, p4, p5, p6, p7]

    # Salidas binarias por compuertas OR
    a2 = gate_or(p4, p5, p6, p7)
    a1 = gate_or(p2, p3, p6, p7)
    a0 = gate_or(p1, p3, p5, p7)

    # Señal de validez (GS = Group Select)
    gs = gate_or(*prioridades)

    canal_ganador = -1
    for idx, p in enumerate(prioridades):
        if p == 1:
            canal_ganador = idx

    return SalidaCodificador(a2=a2, a1=a1, a0=a0, gs=gs, prioridad_activa=canal_ganador)


# ---------------------------------------------------------
# B. Multiplexor de 8 entradas a 1 salida por compuertas
# ---------------------------------------------------------

def generador_minterminos_3_bits(a2: int, a1: int, a0: int) -> List[int]:
    """Genera los 8 minitérminos m0..m7 a partir de 3 bits de dirección mediante compuertas."""
    not_a2 = gate_not(a2)
    not_a1 = gate_not(a1)
    not_a0 = gate_not(a0)

    m0 = gate_and(not_a2, not_a1, not_a0)
    m1 = gate_and(not_a2, not_a1, a0)
    m2 = gate_and(not_a2, a1, not_a0)
    m3 = gate_and(not_a2, a1, a0)
    m4 = gate_and(a2, not_a1, not_a0)
    m5 = gate_and(a2, not_a1, a0)
    m6 = gate_and(a2, a1, not_a0)
    m7 = gate_and(a2, a1, a0)

    return [m0, m1, m2, m3, m4, m5, m6, m7]


def multiplexor_8_a_1_compuertas(d: List[int], a2: int, a1: int, a0: int, en: int = 1) -> int:
    """Multiplexor de 8 a 1 construido mediante compuertas AND, OR y NOT.
    
    Selecciona la señal de disponibilidad D_i correspondiente al canal i=(a2,a1,a0).
    Ecuación canónica (Suma de Productos):
        Y = OR_{i=0..7} ( D_i AND m_i AND EN )
    """
    assert len(d) == 8, "El multiplexor requiere 8 entradas de datos."
    minterminos = generador_minterminos_3_bits(a2, a1, a0)

    ramas_and = [gate_and(d[i], minterminos[i], en) for i in range(8)]
    y = gate_or(*ramas_and)
    return y


# ---------------------------------------------------------
# C. Decodificador de 3 bits a 8 salidas por compuertas
# ---------------------------------------------------------

def decodificador_3_a_8_compuertas(a2: int, a1: int, a0: int, en: int = 1) -> List[int]:
    """Decodificador de 3 a 8 construido mediante inversores y compuertas AND.
    
    Cada salida Y_i se activa si EN=1 y la dirección coincide con i:
        Y_i = EN AND m_i(a2, a1, a0)
    """
    minterminos = generador_minterminos_3_bits(a2, a1, a0)
    salidas = [gate_and(en, m) for m in minterminos]
    return salidas


# ---------------------------------------------------------
# D. Demultiplexor de 1 entrada a 8 salidas por compuertas
# ---------------------------------------------------------

def demultiplexor_1_a_8_compuertas(data_in: int, a2: int, a1: int, a0: int, en: int = 1) -> List[int]:
    """Demultiplexor de 1 entrada a 8 salidas construido con compuertas.
    
    Encamina la señal de dato DATA_IN hacia la salida OUT_i seleccionada por (a2,a1,a0):
        OUT_i = DATA_IN AND EN AND m_i(a2, a1, a0)
    Demuestra la relación canónica: un decodificador con Enable es estructuralmente idéntico
    a un demultiplexor donde el dato de entrada excita la línea de habilitación.
    """
    minterminos = generador_minterminos_3_bits(a2, a1, a0)
    salidas = [gate_and(data_in, en, m) for m in minterminos]
    return salidas


# ---------------------------------------------------------
# E. Control de Crédito, Autorización y Memoria Secuencial
# ---------------------------------------------------------

@dataclass
class LatchSR:
    """Pestillo SR implementado con dos compuertas NOR realimentadas."""
    q: int = 0
    q_bar: int = 1

    def actualizar(self, s: int, r: int):
        if s == 1 and r == 1:
            self.q = 0
            self.q_bar = 1
        elif s == 1 and r == 0:
            self.q = 1
            self.q_bar = 0
        elif s == 0 and r == 1:
            self.q = 0
            self.q_bar = 1


@dataclass
class Registro3Bits:
    """Registro de almacenamiento de 3 bits con compuertas/latches D con Enable de carga."""
    r2: int = 0
    r1: int = 0
    r0: int = 0

    def cargar(self, load: int, a2: int, a1: int, a0: int):
        if load == 1:
            self.r2 = a2
            self.r1 = a1
            self.r0 = a0

    def reset(self):
        self.r2 = 0
        self.r1 = 0
        self.r0 = 0


@dataclass
class EstadoDispensadora:
    q_credito: int = 0
    q_despacho: int = 0
    r2: int = 0
    r1: int = 0
    r0: int = 0
    autorizacion: int = 0
    canal_dispensado: int = -1
    salidas_demux: Tuple[int, ...] = (0, 0, 0, 0, 0, 0, 0, 0)


class DispensadoraCompuertas:
    """Máquina dispensadora de 8 canales implementada integralmente mediante compuertas lógicas."""

    def __init__(self):
        self.latch_credito = LatchSR(0, 1)
        self.latch_despacho = LatchSR(0, 1)
        self.registro_direccion = Registro3Bits(0, 0, 0)
        self.moneda_previa = 0

    def reset_general(self):
        """Reinicio asíncrono maestro de todo el circuito."""
        self.latch_credito.actualizar(s=0, r=1)
        self.latch_despacho.actualizar(s=0, r=1)
        self.registro_direccion.reset()
        self.moneda_previa = 0

    def ciclo(self, botones: List[int], stock: List[int], moneda: int, fin: int, reset: int = 0) -> EstadoDispensadora:
        """Ejecuta un ciclo de evaluación de la red de compuertas lógicas.
        
        Entradas:
            botones: [B0..B7], 1=pulsado, 0=suelto
            stock: [D0..D7], 1=disponible, 0=agotado
            moneda: 1=moneda presente, 0=ausente
            fin: 1=sensor fin de carrera activado, 0=reposo
            reset: 1=pulsador reset activado, 0=reposo
        """
        if reset == 1:
            self.reset_general()
            return EstadoDispensadora()

        flanco_moneda = gate_and(moneda, gate_not(self.moneda_previa))
        self.moneda_previa = moneda

        # 1. Módulo A: Codificador con prioridad y validez por compuertas
        cod = codificador_8_a_3_compuertas(botones)

        # 2. Módulo B: Multiplexor 8:1 de disponibilidad por compuertas
        disp = multiplexor_8_a_1_compuertas(stock, cod.a2, cod.a1, cod.a0, en=cod.gs)

        # 3. Módulo E: Lógica de control de crédito y autorización
        s_credito = gate_and(flanco_moneda, gate_not(self.latch_despacho.q))
        r_credito = gate_or(fin, reset)
        self.latch_credito.actualizar(s=s_credito, r=r_credito)

        # Condición de autorización de despacho:
        autorizacion = gate_and(
            self.latch_credito.q,
            cod.gs,
            disp,
            gate_not(self.latch_despacho.q),
            gate_not(fin)
        )

        if autorizacion == 1:
            self.registro_direccion.cargar(load=1, a2=cod.a2, a1=cod.a1, a0=cod.a0)
            self.latch_despacho.actualizar(s=1, r=0)

        if fin == 1:
            self.latch_despacho.actualizar(s=0, r=1)
            self.latch_credito.actualizar(s=0, r=1)

        # 4. Módulo D: Demultiplexor 1:8 por compuertas
        salidas_demux = demultiplexor_1_a_8_compuertas(
            data_in=self.latch_despacho.q,
            a2=self.registro_direccion.r2,
            a1=self.registro_direccion.r1,
            a0=self.registro_direccion.r0,
            en=1
        )

        # 5. Módulo C: Decodificador 3:8 por compuertas
        salidas_dec = decodificador_3_a_8_compuertas(
            a2=self.registro_direccion.r2,
            a1=self.registro_direccion.r1,
            a0=self.registro_direccion.r0,
            en=self.latch_despacho.q
        )
        assert salidas_demux == salidas_dec, "Error de congruencia entre DEMUX y DECODER con enable."

        canal_activo = -1
        for idx, val in enumerate(salidas_demux):
            if val == 1:
                canal_activo = idx

        return EstadoDispensadora(
            q_credito=self.latch_credito.q,
            q_despacho=self.latch_despacho.q,
            r2=self.registro_direccion.r2,
            r1=self.registro_direccion.r1,
            r0=self.registro_direccion.r0,
            autorizacion=autorizacion,
            canal_dispensado=canal_activo,
            salidas_demux=tuple(salidas_demux)
        )
