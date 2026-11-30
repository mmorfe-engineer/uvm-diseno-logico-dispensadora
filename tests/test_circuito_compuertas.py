"""Batería de pruebas funcionales para la arquitectura de compuertas lógicas puras.

Cubre exhaustivamente los 14 casos obligatorios del Pliego Docente (Sección 8):
1. Ocho selecciones independientes.
2. Ausencia de selección.
3. Selección simultánea de botones.
4. Correspondencia del código binario.
5. Multiplexación correcta.
6. Demultiplexación correcta.
7. Decodificación de los ocho canales.
8. Ausencia de crédito.
9. Crédito autorizado.
10. Producto disponible y agotado.
11. Activación exclusiva de salida.
12. Bloqueo de despachos adicionales (ciclo de crédito único).
13. Reinicio del sistema (RESET maestro).
14. Integración funcional de todos los módulos en ciclo completo.
"""
import unittest
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from circuito_compuertas import (
    gate_not, gate_and, gate_or, gate_nand, gate_nor,
    codificador_8_a_3_compuertas,
    multiplexor_8_a_1_compuertas,
    decodificador_3_a_8_compuertas,
    demultiplexor_1_a_8_compuertas,
    DispensadoraCompuertas
)


class TestCompuertasElementales(unittest.TestCase):
    def test_primitivas(self):
        self.assertEqual(gate_not(0), 1)
        self.assertEqual(gate_not(1), 0)
        self.assertEqual(gate_and(1, 1, 1), 1)
        self.assertEqual(gate_and(1, 0, 1), 0)
        self.assertEqual(gate_or(0, 0, 0), 0)
        self.assertEqual(gate_or(0, 1, 0), 1)
        self.assertEqual(gate_nand(1, 1), 0)
        self.assertEqual(gate_nand(1, 0), 1)
        self.assertEqual(gate_nor(0, 0), 1)
        self.assertEqual(gate_nor(0, 1), 0)


class TestCircuitoCompuertasPliego(unittest.TestCase):

    def test_01_ocho_selecciones_independientes(self):
        """Caso 1: Cada uno de los 8 botones genera su código binario respectivo de 0 a 7."""
        for canal in range(8):
            botones = [0] * 8
            botones[canal] = 1
            salida = codificador_8_a_3_compuertas(botones)
            self.assertEqual(salida.gs, 1, f"GS debe ser 1 al pulsar canal {canal}")
            self.assertEqual(salida.codigo, canal, f"El código binario debe ser {canal}")
            self.assertEqual(salida.prioridad_activa, canal)

    def test_02_ausencia_de_seleccion(self):
        """Caso 2: Cuando no se pulsa ningún botón, GS=0 y no se activa ninguna salida de prioridad."""
        botones = [0] * 8
        salida = codificador_8_a_3_compuertas(botones)
        self.assertEqual(salida.gs, 0, "GS debe ser 0 en ausencia de selección")
        self.assertEqual(salida.prioridad_activa, -1)

    def test_03_seleccion_simultanea_de_botones(self):
        """Caso 3: Con múltiples botones presionados a la vez, prevalece el de mayor índice con prioridad determinista."""
        # Pulsar B1 y B5 simultáneamente -> debe ganar B5
        botones = [0, 1, 0, 0, 0, 1, 0, 0]
        salida = codificador_8_a_3_compuertas(botones)
        self.assertEqual(salida.gs, 1)
        self.assertEqual(salida.codigo, 5, "Debe priorizar canal 5 sobre canal 1")

        # Pulsar todos los botones simultáneamente -> debe ganar B7
        botones_todos = [1] * 8
        salida_todos = codificador_8_a_3_compuertas(botones_todos)
        self.assertEqual(salida_todos.codigo, 7, "Debe priorizar canal 7 sobre todos")

        # Pulsar B0 y B2 -> debe ganar B2
        botones_0_2 = [1, 0, 1, 0, 0, 0, 0, 0]
        salida_0_2 = codificador_8_a_3_compuertas(botones_0_2)
        self.assertEqual(salida_0_2.codigo, 2)

    def test_04_correspondencia_codigo_binario(self):
        """Caso 4: Verificación bit a bit de (A2, A1, A0) para los 8 canales."""
        tabla_esperada = [
            (0, 0, 0),  # 0
            (0, 0, 1),  # 1
            (0, 1, 0),  # 2
            (0, 1, 1),  # 3
            (1, 0, 0),  # 4
            (1, 0, 1),  # 5
            (1, 1, 0),  # 6
            (1, 1, 1),  # 7
        ]
        for canal, (exp_a2, exp_a1, exp_a0) in enumerate(tabla_esperada):
            botones = [0] * 8
            botones[canal] = 1
            salida = codificador_8_a_3_compuertas(botones)
            self.assertEqual((salida.a2, salida.a1, salida.a0), (exp_a2, exp_a1, exp_a0))

    def test_05_multiplexacion_correcta(self):
        """Caso 5: El multiplexor selecciona exactamente la línea de stock apuntada por (A2,A1,A0)."""
        # Probar con un patrón arbitrario de disponibilidad: ej. 0b10100101 (canales 0, 2, 5, 7 disponibles)
        stock_patron = [1, 0, 1, 0, 0, 1, 0, 1]
        for canal in range(8):
            a2 = (canal >> 2) & 1
            a1 = (canal >> 1) & 1
            a0 = canal & 1
            y = multiplexor_8_a_1_compuertas(stock_patron, a2, a1, a0, en=1)
            self.assertEqual(y, stock_patron[canal], f"Error al multiplexar canal {canal}")

        # Deshabilitado con EN=0 -> siempre 0
        for canal in range(8):
            a2 = (canal >> 2) & 1
            a1 = (canal >> 1) & 1
            a0 = canal & 1
            y = multiplexor_8_a_1_compuertas(stock_patron, a2, a1, a0, en=0)
            self.assertEqual(y, 0)

    def test_06_demultiplexacion_correcta(self):
        """Caso 6: El DEMUX enruta la señal DATA_IN exclusivamente a la salida indicada por la dirección."""
        for canal in range(8):
            a2 = (canal >> 2) & 1
            a1 = (canal >> 1) & 1
            a0 = canal & 1
            salidas = demultiplexor_1_a_8_compuertas(data_in=1, a2=a2, a1=a1, a0=a0, en=1)
            for i, val in enumerate(salidas):
                if i == canal:
                    self.assertEqual(val, 1, f"Salida {i} debe ser 1")
                else:
                    self.assertEqual(val, 0, f"Salida {i} debe ser 0")

            # Con DATA_IN=0, todas las salidas deben ser 0
            salidas_cero = demultiplexor_1_a_8_compuertas(data_in=0, a2=a2, a1=a1, a0=a0, en=1)
            self.assertEqual(salidas_cero, [0] * 8)

    def test_07_decodificacion_ocho_canales(self):
        """Caso 7: El decodificador 3:8 activa exactamente el minitérmino m_i."""
        for canal in range(8):
            a2 = (canal >> 2) & 1
            a1 = (canal >> 1) & 1
            a0 = canal & 1
            salidas = decodificador_3_a_8_compuertas(a2=a2, a1=a1, a0=a0, en=1)
            self.assertEqual(salidas[canal], 1)
            self.assertEqual(sum(salidas), 1, "Debe haber exactamente 1 salida activa")

    def test_08_ausencia_de_credito(self):
        """Caso 8: Pulsar botón con stock disponible pero sin moneda no autoriza ni activa salida."""
        disp = DispensadoraCompuertas()
        disp.reset_general()

        stock_todos = [1] * 8
        botones_canal_3 = [0, 0, 0, 1, 0, 0, 0, 0]

        # Ciclo con botón pulsado pero moneda=0
        estado = disp.ciclo(botones=botones_canal_3, stock=stock_todos, moneda=0, fin=0)
        self.assertEqual(estado.q_credito, 0, "No debe haber crédito")
        self.assertEqual(estado.autorizacion, 0, "No debe haber autorización")
        self.assertEqual(estado.q_despacho, 0, "No debe haber despacho")
        self.assertEqual(estado.canal_dispensado, -1)
        self.assertEqual(estado.salidas_demux, (0, 0, 0, 0, 0, 0, 0, 0))

    def test_09_credito_autorizado(self):
        """Caso 9: Moneda ingresada y botón con stock disponible autoriza e inicia despacho."""
        disp = DispensadoraCompuertas()
        disp.reset_general()

        stock_todos = [1] * 8
        botones_canal_4 = [0, 0, 0, 0, 1, 0, 0, 0]

        # 1. Ingreso de moneda
        e1 = disp.ciclo(botones=[0]*8, stock=stock_todos, moneda=1, fin=0)
        self.assertEqual(e1.q_credito, 1, "Crédito debe estar activo tras moneda")

        # 2. Selección de producto
        e2 = disp.ciclo(botones=botones_canal_4, stock=stock_todos, moneda=0, fin=0)
        self.assertEqual(e2.autorizacion, 1, "Debe autorizar la dispensación")
        self.assertEqual(e2.q_despacho, 1, "Debe estar en fase de despacho")
        self.assertEqual(e2.canal_dispensado, 4, "Debe dispensar el canal 4")
        self.assertEqual(e2.salidas_demux[4], 1)

    def test_10_producto_disponible_y_agotado(self):
        """Caso 10: Producto agotado (D_i=0) bloquea autorización; producto disponible (D_i=1) autoriza."""
        disp = DispensadoraCompuertas()
        disp.reset_general()

        # Canal 2 agotado, canal 3 disponible
        stock = [1, 1, 0, 1, 1, 1, 1, 1]

        # Ingresar moneda
        disp.ciclo(botones=[0]*8, stock=stock, moneda=1, fin=0)

        # Intentar comprar canal 2 (agotado)
        botones_c2 = [0, 0, 1, 0, 0, 0, 0, 0]
        e_agotado = disp.ciclo(botones=botones_c2, stock=stock, moneda=0, fin=0)
        self.assertEqual(e_agotado.autorizacion, 0, "Producto agotado no debe autorizar")
        self.assertEqual(e_agotado.q_despacho, 0)
        self.assertEqual(e_agotado.q_credito, 1, "El crédito debe conservarse si está agotado")

        # Seleccionar canal 3 (disponible)
        botones_c3 = [0, 0, 0, 1, 0, 0, 0, 0]
        e_disp = disp.ciclo(botones=botones_c3, stock=stock, moneda=0, fin=0)
        self.assertEqual(e_disp.autorizacion, 1, "Producto disponible debe autorizar")
        self.assertEqual(e_disp.q_despacho, 1)
        self.assertEqual(e_disp.canal_dispensado, 3)

    def test_11_activacion_exclusiva_de_salida(self):
        """Caso 11: Siempre se activa como máximo una única salida de las ocho (exclusión mutua estricta)."""
        disp = DispensadoraCompuertas()
        disp.reset_general()
        stock = [1] * 8

        # Recorrer los 8 canales y verificar que solo 1 salida está en 1
        for c in range(8):
            disp.reset_general()
            disp.ciclo(botones=[0]*8, stock=stock, moneda=1, fin=0)
            botones = [0]*8
            botones[c] = 1
            e = disp.ciclo(botones=botones, stock=stock, moneda=0, fin=0)
            self.assertEqual(sum(e.salidas_demux), 1, f"Debe haber exactamente una salida activa en canal {c}")
            self.assertEqual(e.salidas_demux[c], 1)

    def test_12_bloqueo_despachos_adicionales_credito_unico(self):
        """Caso 12: Tras finalizar un despacho, el crédito se consume y no se permite segundo despacho sin nueva moneda."""
        disp = DispensadoraCompuertas()
        disp.reset_general()
        stock = [1] * 8

        # 1. Moneda y despacho de canal 1
        disp.ciclo(botones=[0]*8, stock=stock, moneda=1, fin=0)
        botones_1 = [0, 1, 0, 0, 0, 0, 0, 0]
        e_run = disp.ciclo(botones=botones_1, stock=stock, moneda=0, fin=0)
        self.assertEqual(e_run.q_despacho, 1)

        # 2. Llegada de FIN de carrera (golosina entregada)
        e_fin = disp.ciclo(botones=[0]*8, stock=stock, moneda=0, fin=1)
        self.assertEqual(e_fin.q_despacho, 0, "Despacho debe apagarse tras FIN")
        self.assertEqual(e_fin.q_credito, 0, "Crédito debe borrarse tras FIN")
        self.assertEqual(e_fin.canal_dispensado, -1)

        # 3. Intentar pulsar otro botón sin nueva moneda
        botones_6 = [0, 0, 0, 0, 0, 0, 1, 0]
        e_bloqueado = disp.ciclo(botones=botones_6, stock=stock, moneda=0, fin=0)
        self.assertEqual(e_bloqueado.autorizacion, 0, "No debe permitir segundo despacho sin moneda")
        self.assertEqual(e_bloqueado.q_despacho, 0)

    def test_13_reinicio_del_sistema(self):
        """Caso 13: El pulsador de reset maestro aborta cualquier estado inmediatamente."""
        disp = DispensadoraCompuertas()
        disp.reset_general()
        stock = [1] * 8

        # Insertar moneda y poner en marcha
        disp.ciclo(botones=[0]*8, stock=stock, moneda=1, fin=0)
        disp.ciclo(botones=[0, 0, 0, 0, 1, 0, 0, 0], stock=stock, moneda=0, fin=0)
        self.assertEqual(disp.latch_despacho.q, 1)

        # Pulsar RESET
        e_reset = disp.ciclo(botones=[0]*8, stock=stock, moneda=0, fin=0, reset=1)
        self.assertEqual(e_reset.q_credito, 0, "Reset debe limpiar crédito")
        self.assertEqual(e_reset.q_despacho, 0, "Reset debe apagar despacho")
        self.assertEqual(e_reset.r2, 0)
        self.assertEqual(e_reset.r1, 0)
        self.assertEqual(e_reset.r0, 0)
        self.assertEqual(e_reset.salidas_demux, (0, 0, 0, 0, 0, 0, 0, 0))

    def test_14_integracion_funcional_completa(self):
        """Caso 14: Ciclo completo de integración de todos los módulos:
        Reposo -> Moneda sostenida (1 flanco) -> Selección con cambio de botón durante marcha -> FIN -> Rearme.
        """
        disp = DispensadoraCompuertas()
        disp.reset_general()
        stock = [1] * 8

        # Reposo
        e0 = disp.ciclo(botones=[0]*8, stock=stock, moneda=0, fin=0)
        self.assertEqual((e0.q_credito, e0.q_despacho), (0, 0))

        # Moneda ingresada (nivel alto sostenido durante 3 ciclos)
        for _ in range(3):
            e_mon = disp.ciclo(botones=[0]*8, stock=stock, moneda=1, fin=0)
            self.assertEqual(e_mon.q_credito, 1)
            self.assertEqual(e_mon.q_despacho, 0)

        # Selección de canal 6
        botones_6 = [0, 0, 0, 0, 0, 0, 1, 0]
        e_sel = disp.ciclo(botones=botones_6, stock=stock, moneda=1, fin=0)
        self.assertEqual(e_sel.autorizacion, 1)
        self.assertEqual(e_sel.canal_dispensado, 6)
        self.assertEqual((e_sel.r2, e_sel.r1, e_sel.r0), (1, 1, 0))

        # Durante la marcha, el usuario suelta el botón y presiona B0
        # Gracias al registro inmutable de dirección, el canal dispensado SIGUE siendo canal 6
        botones_0 = [1, 0, 0, 0, 0, 0, 0, 0]
        e_marcha = disp.ciclo(botones=botones_0, stock=stock, moneda=0, fin=0)
        self.assertEqual(e_marcha.q_despacho, 1)
        self.assertEqual(e_marcha.canal_dispensado, 6, "La dirección debe permanecer enclavada en canal 6")

        # Fin de carrera activado
        e_fin = disp.ciclo(botones=[0]*8, stock=stock, moneda=0, fin=1)
        self.assertEqual(e_fin.q_despacho, 0)
        self.assertEqual(e_fin.q_credito, 0)

        # Retorno a reposo
        e_rearme = disp.ciclo(botones=[0]*8, stock=stock, moneda=0, fin=0)
        self.assertEqual((e_rearme.q_credito, e_rearme.q_despacho), (0, 0))
        self.assertEqual(e_rearme.salidas_demux, (0, 0, 0, 0, 0, 0, 0, 0))

    def test_15_exhaustivo_256_combinaciones_pulsadores(self):
        """Caso 15: Verificación exhaustiva de las 256 combinaciones de los ocho pulsadores (S0..S7).
        Comprueba que para cada valor de 0 a 255:
        - Si no hay ningún pulsador (valor 0): GS=0, canal=-1.
        - Si hay uno o varios pulsadores: GS=1, y el código (A2,A1,A0) corresponde exactamente al índice mayor activo.
        """
        for val in range(256):
            s = [(val >> i) & 1 for i in range(8)]
            salida = codificador_8_a_3_compuertas(s)
            activos = [i for i in range(8) if s[i] == 1]
            if not activos:
                self.assertEqual(salida.gs, 0, f"Error en val={val}: GS debe ser 0")
                self.assertEqual(salida.prioridad_activa, -1)
            else:
                esperado = max(activos)
                self.assertEqual(salida.gs, 1, f"Error en val={val}: GS debe ser 1")
                self.assertEqual(salida.prioridad_activa, esperado, f"Error en val={val}: prioridad esperada {esperado}")
                self.assertEqual(salida.codigo, esperado, f"Error en val={val}: código esperado {esperado}")
                self.assertEqual(salida.a2, (esperado >> 2) & 1)
                self.assertEqual(salida.a1, (esperado >> 1) & 1)
                self.assertEqual(salida.a0, esperado & 1)

    def test_16_exhaustivo_multiplexor_2048_vectores(self):
        """Caso 16: Verificación exhaustiva del multiplexor para las 256 palabras de stock D7..D0
        a través de las 8 direcciones posibles (256 * 8 = 2.048 combinaciones).
        """
        for stock_val in range(256):
            stock = [(stock_val >> i) & 1 for i in range(8)]
            for dir_val in range(8):
                a2 = (dir_val >> 2) & 1
                a1 = (dir_val >> 1) & 1
                a0 = dir_val & 1
                y = multiplexor_8_a_1_compuertas(stock, a2, a1, a0, en=1)
                esperado = stock[dir_val]
                self.assertEqual(y, esperado, f"Fallo MUX stock={stock_val:08b}, dir={dir_val}")

    def test_17_exhaustivo_autorizacion_y_bloqueos(self):
        """Caso 17: Verificación exhaustiva de la condición booleana de autorización y bloqueos."""
        disp = DispensadoraCompuertas()
        # Probar todas las combinaciones de (credito, stock_disponible, boton_pulsado)
        for tiene_credito in (0, 1):
            for stock_ok in (0, 1):
                for boton_ok in (0, 1):
                    disp.reset_general()
                    stock = [stock_ok] * 8
                    if tiene_credito:
                        disp.ciclo(botones=[0]*8, stock=stock, moneda=1, fin=0)
                    botones = [0]*8
                    if boton_ok:
                        botones[3] = 1  # Canal 3
                    estado = disp.ciclo(botones=botones, stock=stock, moneda=0, fin=0)
                    esperado_auto = int(tiene_credito and stock_ok and boton_ok)
                    self.assertEqual(estado.autorizacion, esperado_auto,
                                     f"Fallo en cred={tiene_credito}, stock={stock_ok}, boton={boton_ok}")


if __name__ == "__main__":
    unittest.main()
