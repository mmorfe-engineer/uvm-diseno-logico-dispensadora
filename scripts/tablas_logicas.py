"""Genera tablas de diseño y vectores del analizador lógico a partir del oráculo."""
import argparse
import csv
import io
import itertools
from pathlib import Path

from modelo_ttl import Control, Entradas, ls138, ls148, ls151


DESTINO = Path(__file__).resolve().parents[1] / "tests" / "tablas"


def tabla_148():
    yield ("EI_N", "B7..B0", "A2_N..A0_N", "GS_N", "EO_N", "A2..A0", "SEL_VAL")
    for ei, b in itertools.product(range(2), range(256)):
        c = ls148(b, ei)
        yield ei, f"{b:08b}", f"{c.a_n:03b}", int(c.gs_n), int(c.eo_n), f"{c.direccion:03b}", int(not c.gs_n)


def tabla_151():
    yield ("G_N", "CBA", "D7..D0", "Y", "W")
    for g, a, d in itertools.product(range(2), range(8), range(256)):
        y, w = ls151(d, a, g)
        yield g, f"{a:03b}", f"{d:08b}", int(y), int(w)


def tabla_138():
    yield ("G1", "G2A_N", "G2B_N", "CBA", "Y7_N..Y0_N")
    for g1, g2a, g2b, a in itertools.product(range(2), range(2), range(2), range(8)):
        yield g1, g2a, g2b, f"{a:03b}", f"{ls138(a, g1, g2a, g2b):08b}"


def traza():
    yield ("flanco", "evento", "READY", "B7..B0", "D7..D0", "MON", "FIN", "estado_antes",
           "INICIO_antes", "estado_despues", "CRED_despues", "R2..R0_despues", "Y7_N..Y0_N_despues", "cuenta_despues")
    entradas = [
        ("reset liberado; sincronizadores en arranque", Entradas(listo=False)),
        ("liberacion completa", Entradas()),
        ("aceptar moneda", Entradas(moneda=True)),
        ("B5 sin existencia", Entradas(0xdf, 0x04)),
        ("B2 y B1 con producto", Entradas(0xf9, 0x06)),
        ("tecla cambia a B7; primera habilitacion para canal 2", Entradas(0x7f, 0x80)),
        ("moneda durante marcha", Entradas(0x7f, 0, moneda=True)),
        ("FIN muestreado", Entradas(0x7f, 0, fin=True)),
        ("tecla aun pulsada", Entradas(0x7f, 0xff)),
        ("reposo", Entradas()),
        ("sin credito", Entradas(0xfb, 0xff)),
    ]
    c = Control()
    for i, (evento, e) in enumerate(entradas, 1):
        antes = c.fase.value
        inicio = c.flanco(e)
        yield (i, evento, int(e.listo), f"{e.b_n:08b}", f"{e.disponibles:08b}", int(e.moneda), int(e.fin),
               antes, int(inicio), c.fase.value, int(c.credito), f"{c.retenido:03b}", f"{c.y_n:08b}", c.cuenta)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Comprueba las tablas existentes sin reescribirlas")
    args = parser.parse_args()
    for nombre, filas in [("148.csv", tabla_148()), ("151.csv", tabla_151()),
                          ("138.csv", tabla_138()), ("traza_venta.csv", traza())]:
        contenido = io.StringIO(newline="")
        csv.writer(contenido, lineterminator="\n").writerows(filas)
        ruta = DESTINO / nombre
        esperado = contenido.getvalue().encode("utf-8")
        if args.check:
            if not ruta.exists() or ruta.read_bytes() != esperado:
                raise SystemExit(f"Tabla ausente o desactualizada: {ruta}")
        else:
            ruta.parent.mkdir(exist_ok=True, parents=True)
            ruta.write_bytes(esperado)
        print(f"{nombre} · {len(contenido.getvalue().splitlines()) - 1} filas de datos")


if __name__ == "__main__":
    main()
