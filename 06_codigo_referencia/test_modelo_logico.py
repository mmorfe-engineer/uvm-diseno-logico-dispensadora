"""Pruebas lógicas de referencia: NO avalan Proteus ni maqueta."""
import unittest
from modelo_logico import producto_prioritario,habilitacion,salidas_activas_bajas,VentaAbstracta

class ReferenciaTest(unittest.TestCase):
    def test_prioridad_exhaustiva(self):
        for mask in range(256):
            p=[bool((mask>>i)&1) for i in range(8)]
            expected=max((i for i in range(8) if p[i]),default=None)
            self.assertEqual(producto_prioritario(p),expected)
    def test_credito_disponibilidad_y_ocupado(self):
        for i in range(8):
            p=[j==i for j in range(8)]
            for credito in (False,True):
                for disponible in (False,True):
                    for ocupado in (False,True):
                        d=[True]*8;d[i]=disponible
                        self.assertEqual(habilitacion(p,credito,d,ocupado),credito and disponible and not ocupado)
    def test_una_unica_salida(self):
        for i in range(8):
            out=salidas_activas_bajas(i,True)
            self.assertEqual(out.count(0),1)
            self.assertEqual(out[i],0)
        self.assertEqual(salidas_activas_bajas(None,False),(1,)*8)
    def test_ciclo_retenido(self):
        v=VentaAbstracta();p=[False]*8;p[2]=True;d=[True]*8
        self.assertFalse(v.iniciar(p,d))
        v.moneda();self.assertTrue(v.iniciar(p,d));self.assertEqual(v.codigo_retenido,2)
        p=[False]*8;p[7]=True
        self.assertFalse(v.iniciar(p,d));self.assertEqual(v.codigo_retenido,2)
        self.assertEqual(v.salida().count(0),1)
        v.finalizar();self.assertFalse(v.credito);self.assertFalse(v.ocupado)
        self.assertEqual(v.salida(),(1,)*8)
        self.assertFalse(v.iniciar(p,d))
if __name__=='__main__':unittest.main()
