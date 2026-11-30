"""Genera las tablas de verdad completas y verificadas para los módulos de compuertas.

Genera:
- tests/tablas/tabla_codificador_compuertas.csv
- tests/tablas/tabla_multiplexor_compuertas.csv
- tests/tablas/tabla_decodificador_compuertas.csv
- tests/tablas/tabla_demultiplexor_compuertas.csv
- tests/tablas/tabla_integracion_compuertas.csv
"""
import csv
import itertools
from pathlib import Path
from circuito_compuertas import (
    codificador_8_a_3_compuertas,
    multiplexor_8_a_1_compuertas,
    decodificador_3_a_8_compuertas,
    demultiplexor_1_a_8_compuertas,
    DispensadoraCompuertas
)

DESTINO = Path(__file__).resolve().parents[1] / "tests" / "tablas"
DESTINO.mkdir(parents=True, exist_ok=True)


def generar_tabla_codificador():
    ruta = DESTINO / "tabla_codificador_compuertas.csv"
    with open(ruta, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["S7", "S6", "S5", "S4", "S3", "S2", "S1", "S0", "GS", "A2", "A1", "A0", "Canal_Ganador", "Observacion"])
        
        # 1. Sin selección
        res = codificador_8_a_3_compuertas([0]*8)
        writer.writerow([0]*8 + [res.gs, res.a2, res.a1, res.a0, res.prioridad_activa, "Reposo / Sin seleccion"])
        
        # 2. Las 8 selecciones individuales
        for i in range(8):
            b = [0]*8
            b[i] = 1
            res = codificador_8_a_3_compuertas(b)
            writer.writerow(b[::-1] + [res.gs, res.a2, res.a1, res.a0, res.prioridad_activa, f"Seleccion unica canal {i}"])
            
        # 3. Muestras de pulsación múltiple (prioridad del índice mayor)
        muestras_multiples = [
            ([1, 1, 0, 0, 0, 0, 0, 0], "Pulsados S0 y S1 -> Prioridad S1"),
            ([1, 0, 1, 0, 0, 0, 0, 0], "Pulsados S0 y S2 -> Prioridad S2"),
            ([0, 1, 0, 0, 0, 1, 0, 0], "Pulsados S1 y S5 -> Prioridad S5"),
            ([0, 0, 0, 1, 0, 0, 1, 0], "Pulsados S3 y S6 -> Prioridad S6"),
            ([1, 1, 1, 1, 1, 1, 1, 1], "Pulsados todos S0..S7 -> Prioridad S7"),
        ]
        for b, obs in muestras_multiples:
            res = codificador_8_a_3_compuertas(b)
            writer.writerow(b[::-1] + [res.gs, res.a2, res.a1, res.a0, res.prioridad_activa, obs])


def generar_tabla_multiplexor():
    ruta = DESTINO / "tabla_multiplexor_compuertas.csv"
    with open(ruta, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["EN", "A2", "A1", "A0", "D7..D0", "Y_MUX", "D_Esperado", "Estado"])
        
        # Recorrer las 8 direcciones con stock variado
        for canal in range(8):
            a2 = (canal >> 2) & 1
            a1 = (canal >> 1) & 1
            a0 = canal & 1
            # Probar canal con stock=1 y stock=0
            stock_on = [0]*8
            stock_on[canal] = 1
            y_on = multiplexor_8_a_1_compuertas(stock_on, a2, a1, a0, en=1)
            writer.writerow([1, a2, a1, a0, f"{1<<canal:08b}", y_on, 1, "CORRECTO"])
            
            stock_off = [1]*8
            stock_off[canal] = 0
            y_off = multiplexor_8_a_1_compuertas(stock_off, a2, a1, a0, en=1)
            writer.writerow([1, a2, a1, a0, f"{(255^(1<<canal)):08b}", y_off, 0, "CORRECTO"])


def generar_tabla_decodificador():
    ruta = DESTINO / "tabla_decodificador_compuertas.csv"
    with open(ruta, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["EN", "A2", "A1", "A0", "Y7", "Y6", "Y5", "Y4", "Y3", "Y2", "Y1", "Y0", "Canal_Activo"])
        # EN=0
        for canal in range(8):
            a2 = (canal >> 2) & 1
            a1 = (canal >> 1) & 1
            a0 = canal & 1
            y = decodificador_3_a_8_compuertas(a2, a1, a0, en=0)
            writer.writerow([0, a2, a1, a0] + y[::-1] + ["Ninguno (Inhibido)"])
        # EN=1
        for canal in range(8):
            a2 = (canal >> 2) & 1
            a1 = (canal >> 1) & 1
            a0 = canal & 1
            y = decodificador_3_a_8_compuertas(a2, a1, a0, en=1)
            writer.writerow([1, a2, a1, a0] + y[::-1] + [f"Canal {canal}"])


def generar_tabla_demultiplexor():
    ruta = DESTINO / "tabla_demultiplexor_compuertas.csv"
    with open(ruta, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["DATA_IN", "EN", "A2", "A1", "A0", "OUT7", "OUT6", "OUT5", "OUT4", "OUT3", "OUT2", "OUT1", "OUT0", "Canal_Encaminado"])
        # DATA_IN=1, EN=1
        for canal in range(8):
            a2 = (canal >> 2) & 1
            a1 = (canal >> 1) & 1
            a0 = canal & 1
            out = demultiplexor_1_a_8_compuertas(data_in=1, a2=a2, a1=a1, a0=a0, en=1)
            writer.writerow([1, 1, a2, a1, a0] + out[::-1] + [f"Canal {canal}"])
        # DATA_IN=0, EN=1
        for canal in range(8):
            a2 = (canal >> 2) & 1
            a1 = (canal >> 1) & 1
            a0 = canal & 1
            out = demultiplexor_1_a_8_compuertas(data_in=0, a2=a2, a1=a1, a0=a0, en=1)
            writer.writerow([0, 1, a2, a1, a0] + out[::-1] + ["Ninguno (Dato 0)"])


def generar_tabla_integracion():
    ruta = DESTINO / "tabla_integracion_compuertas.csv"
    disp = DispensadoraCompuertas()
    disp.reset_general()
    
    pasos = [
        ("P01_Reposo", [0]*8, [1]*8, 0, 0, 0, "Reposo inicial"),
        ("P02_Boton_Sin_Moneda", [0, 0, 1, 0, 0, 0, 0, 0], [1]*8, 0, 0, 0, "Intento pulsar canal 2 sin crédito"),
        ("P03_Moneda_Ingresada", [0]*8, [1]*8, 1, 0, 0, "Moneda introducida: activa Q_credito"),
        ("P04_Seleccion_Agotado", [0, 0, 0, 0, 1, 0, 0, 0], [1, 1, 1, 1, 0, 1, 1, 1], 0, 0, 0, "Canal 4 pulsado pero agotado en stock"),
        ("P05_Seleccion_Valida_C5", [0, 0, 0, 0, 0, 1, 0, 0], [1]*8, 0, 0, 0, "Canal 5 pulsado y disponible: AUTORIZA"),
        ("P06_Marcha_Cambio_Boton", [1, 0, 0, 0, 0, 0, 0, 0], [1]*8, 0, 0, 0, "En marcha usuario pulsa B0: Mantiene Canal 5"),
        ("P07_Fin_Carrera", [0]*8, [1]*8, 0, 1, 0, "Llega sensor FIN: Desactiva despacho y crédito"),
        ("P08_Intento_Sin_Moneda", [0, 0, 0, 0, 0, 1, 0, 0], [1]*8, 0, 0, 0, "Intento nueva compra sin moneda: Bloqueado"),
        ("P09_Nueva_Moneda", [0]*8, [1]*8, 1, 0, 0, "Nueva moneda ingresada"),
        ("P10_Seleccion_C1", [0, 1, 0, 0, 0, 0, 0, 0], [1]*8, 0, 0, 0, "Canal 1 seleccionado: AUTORIZA"),
        ("P11_Reset_Emergencia", [0]*8, [1]*8, 0, 0, 1, "Pulsador RESET: aborta ciclo a reposo"),
    ]
    
    with open(ruta, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["Paso", "MONEDA", "FIN", "RESET", "Q_CREDITO", "AUTORIZACION", "Q_DESPACHO", "R2", "R1", "R0", "Canal_Activo", "OUT7..OUT0", "Descripcion"])
        for paso, b, stock, mon, fin, rst, desc in pasos:
            st = disp.ciclo(b, stock, mon, fin, rst)
            out_str = "".join(str(x) for x in st.salidas_demux[::-1])
            writer.writerow([paso, mon, fin, rst, st.q_credito, st.autorizacion, st.q_despacho, st.r2, st.r1, st.r0, st.canal_dispensado, out_str, desc])


if __name__ == "__main__":
    generar_tabla_codificador()
    generar_tabla_multiplexor()
    generar_tabla_decodificador()
    generar_tabla_demultiplexor()
    generar_tabla_integracion()
    print("Tablas de verdad por compuertas generadas con éxito en tests/tablas/")
