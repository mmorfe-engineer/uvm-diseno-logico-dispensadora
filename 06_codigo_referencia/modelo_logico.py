"""Modelo booleano abstracto para auditoría, NO simulador Proteus ni circuito eléctrico."""
from dataclasses import dataclass


def producto_prioritario(pulsados):
    """Devuelve el mayor índice entre 0..7 (activo bajo al pulsar), o None."""
    assert len(pulsados)==8
    return max((i for i,p in enumerate(pulsados) if p),default=None)


def habilitacion(pulsados,credito,disponibilidad,ocupado=False):
    """Habilitación combinacional de INICIO; no representa por sí sola un ciclo."""
    assert len(disponibilidad)==8
    k=producto_prioritario(pulsados)
    return k is not None and bool(credito) and bool(disponibilidad[k]) and not ocupado


def salidas_activas_bajas(codigo,hab):
    if codigo is None or not hab:return tuple([1]*8)
    assert 0<=codigo<8
    return tuple(0 if j==codigo else 1 for j in range(8))


@dataclass
class VentaAbstracta:
    """Oráculo de estados, no prueba física: crédito, retención y fin."""
    credito:bool=False
    ocupado:bool=False
    codigo_retenido:int|None=None
    def moneda(self):
        if not self.ocupado:self.credito=True
    def iniciar(self,pulsados,disponibilidad):
        if habilitacion(pulsados,self.credito,disponibilidad,self.ocupado):
            self.codigo_retenido=producto_prioritario(pulsados)
            self.ocupado=True
            return True
        return False
    def salida(self):
        return salidas_activas_bajas(self.codigo_retenido,self.ocupado)
    def finalizar(self):
        if self.ocupado:
            self.credito=False
            self.ocupado=False
            self.codigo_retenido=None
