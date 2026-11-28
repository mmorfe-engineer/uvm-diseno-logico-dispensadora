"""Oráculos independientes por compuertas y escenarios de transacción."""
import itertools
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from modelo_ttl import Codificacion, Control, Entradas, Fase, ls138, ls148, ls151


class Combinacional(unittest.TestCase):
    def test_148_512_vectores_por_compuertas(self):
        for b_n, ei_n in itertools.product(range(256), range(2)):
            pulsados = [not ((b_n >> i) & 1) for i in range(8)]
            ganador = [p and not any(pulsados[i+1:]) and not ei_n for i, p in enumerate(pulsados)]
            a = sum((1 << bit) for bit in range(3) if any(ganador[i] for i in range(8) if i & (1 << bit)))
            esperado = Codificacion(7 - a, not any(ganador), bool(ei_n or any(ganador)))
            self.assertEqual(ls148(b_n, ei_n), esperado, (b_n, ei_n))

    def test_151_4096_vectores_por_suma_de_productos(self):
        for datos, direccion, g_n in itertools.product(range(256), range(8), range(2)):
            selectores = [(direccion >> bit) & 1 for bit in range(3)]
            terminos = []
            for i in range(8):
                mintermino = all(s == ((i >> j) & 1) for j, s in enumerate(selectores))
                terminos.append(mintermino and (datos & (1 << i)) and not g_n)
            self.assertEqual(ls151(datos, direccion, g_n), (any(terminos), not any(terminos)))

    def test_138_64_vectores_por_minterminos(self):
        for direccion in range(8):
            for g1, g2a, g2b in itertools.product(range(2), repeat=3):
                y_n = ls138(direccion, g1, g2a, g2b)
                for i in range(8):
                    coincide = all((direccion & (1 << b)) == (i & (1 << b)) for b in range(3))
                    self.assertEqual((y_n >> i) & 1, not (g1 and not g2a and not g2b and coincide))

    def test_autorizacion_65536_pares_botonera_existencias(self):
        for b_n in range(256):
            pulsados = [i for i in range(8) if not b_n & (1 << i)]
            esperado = max(pulsados, default=None)
            for stock in range(256):
                maquina = Control(Fase.CREDITO)
                inicio = maquina.flanco(Entradas(b_n, stock))
                self.assertEqual(inicio, esperado is not None and bool(stock & (1 << esperado)))
                if inicio:
                    self.assertEqual(maquina.retenido, esperado)
                self.assertEqual(maquina.y_n, 255)

    def test_validacion_de_buses(self):
        for invalido in (-1, 256, 1.5, "01010101"):
            with self.assertRaises(ValueError):
                Entradas(b_n=invalido)
        with self.assertRaises(ValueError):
            ls138(8, True)
        with self.assertRaises(ValueError):
            ls151(0, 0, 2)


class Transacciones(unittest.TestCase):
    def credito(self):
        c = Control()
        c.flanco(Entradas())
        c.flanco(Entradas(moneda=True))
        self.assertEqual(c.fase, Fase.CREDITO)
        return c

    def marcha(self, i):
        c = self.credito()
        self.assertTrue(c.flanco(Entradas(255 ^ (1 << i), 255)))
        self.assertEqual(c.fase, Fase.CARGA)
        self.assertEqual(c.y_n, 255)
        c.flanco(Entradas())
        self.assertEqual(c.fase, Fase.DESPACHO)
        self.assertEqual(c.cuenta, 0)
        return c

    def test_arranque_y_liberacion_de_todos_los_contactos(self):
        c = Control()
        for entrada in [Entradas(listo=False), Entradas(b_n=0x7f), Entradas(moneda=True), Entradas(fin=True)]:
            c.flanco(entrada)
            self.assertEqual(c.fase, Fase.LIBERACION)
            self.assertEqual(c.y_n, 255)
        c.flanco(Entradas())
        self.assertEqual(c.fase, Fase.ESPERA)

    def test_una_moneda_una_salida_durante_cambio_de_botonera_y_stock(self):
        for i in range(8):
            c = self.marcha(i)
            y_esperado = 255 - 2**i
            for n in range(64):
                inicio = c.flanco(Entradas((17*n) % 256, 0, moneda=bool(n % 2)))
                self.assertFalse(inicio)
                self.assertTrue(c.credito)
                self.assertEqual((c.retenido, c.y_n), (i, y_esperado))
            c.flanco(Entradas(0xfe, 0, moneda=True, fin=True))
            self.assertEqual((c.fase, c.credito, c.y_n), (Fase.LIBERACION, False, 255))
            for entrada in (Entradas(0xfe, 255), Entradas(moneda=True), Entradas(fin=True)):
                for _ in range(10):
                    self.assertFalse(c.flanco(entrada))
                    self.assertEqual(c.fase, Fase.LIBERACION)
            c.flanco(Entradas())
            for _ in range(5):
                self.assertFalse(c.flanco(Entradas(0, 255)))
            self.assertFalse(c.credito)

    def test_fin_bloqueado_antes_de_captura_y_fin_prematuro(self):
        c = self.credito()
        self.assertFalse(c.flanco(Entradas(0, 255, fin=True)))
        self.assertEqual(c.fase, Fase.CREDITO)
        self.assertTrue(c.flanco(Entradas(0, 255)))
        c.flanco(Entradas(fin=True))
        self.assertEqual((c.fase, c.credito, c.y_n), (Fase.FALLO, False, 255))

    def test_fin_en_cada_edad_y_prioridad_de_timeout_en_el_limite(self):
        for edad in range(256):
            c = self.marcha(5)
            for _ in range(edad):
                c.flanco(Entradas())
            self.assertEqual((c.cuenta, c.fase), (edad, Fase.DESPACHO))
            c.flanco(Entradas(fin=True))
            self.assertEqual(c.fase, Fase.FALLO if edad == 255 else Fase.LIBERACION)
            self.assertFalse(c.credito)
            self.assertEqual(c.y_n, 255)

    def test_ausencia_de_fin_bloquea_hasta_reset(self):
        c = self.marcha(0)
        for _ in range(256):
            c.flanco(Entradas())
        self.assertEqual((c.fase, c.credito, c.y_n), (Fase.FALLO, False, 255))
        for fin, moneda, tecla in itertools.product(range(2), repeat=3):
            self.assertFalse(c.flanco(Entradas(255 - tecla, 255, moneda, fin)))
            self.assertEqual(c.fase, Fase.FALLO)
        c.reset()
        c.flanco(Entradas())
        self.assertEqual(c.fase, Fase.ESPERA)

    def test_segunda_transaccion_necesita_otro_flanco_de_moneda(self):
        c = self.marcha(4)
        c.flanco(Entradas(fin=True, moneda=True))
        for _ in range(12):
            c.flanco(Entradas(moneda=True))
        self.assertEqual(c.fase, Fase.LIBERACION)
        c.flanco(Entradas())
        c.flanco(Entradas(0xfd, 2))
        self.assertEqual(c.fase, Fase.ESPERA)
        c.flanco(Entradas(0xfd, 2, moneda=True))
        self.assertTrue(c.flanco(Entradas(0xfd, 2, moneda=True)))
        c.flanco(Entradas())
        self.assertEqual(c.y_n, 0xfd)

    def test_credito_reintento_y_moneda_sostenida(self):
        c = Control()
        c.flanco(Entradas())
        c.flanco(Entradas(moneda=True, fin=True))
        c.flanco(Entradas(moneda=True))
        self.assertEqual(c.fase, Fase.ESPERA)
        c.flanco(Entradas())
        c.flanco(Entradas(moneda=True))
        self.assertFalse(c.flanco(Entradas(0x7f, 0x7f)))
        self.assertFalse(c.flanco(Entradas(0xff, 255)))
        self.assertTrue(c.credito)
        self.assertTrue(c.flanco(Entradas(0xbf, 0x40)))
        self.assertEqual(c.retenido, 6)

    def test_reset_en_cualquier_fase(self):
        for fase in Fase:
            c = Control(fase, retenido=7, cuenta=255, moneda_anterior=True)
            c.reset()
            self.assertEqual((c, c.y_n), (Control(), 255))


if __name__ == "__main__":
    unittest.main()
