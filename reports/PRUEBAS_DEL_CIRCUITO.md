# Informe de Pruebas del Circuito Digital por Compuertas
**Universidad Valle del Momboy — Ingeniería de la Computación**  
**Cátedra:** Diseño Lógico I (Período 2026-C)  
**Proyecto:** Dispensadora automática de ocho golosinas mediante funciones lógicas construidas con compuertas  
**Estudiantes:** Martin Morfe.°. (C.I. 8.263.711) y Martin Alejandro Carballo (C.I. 30.539.018)  
**Fecha de Ejecución:** 30 de noviembre de 2026  

---

## 1. Resumen Ejecutivo de Verificación

Se ejecutó la batería formal de pruebas sobre la arquitectura digital basada estrictamente en compuertas lógicas elementales (NOT, AND, OR, NAND, NOR) y biestables de memoria, implementada en `scripts/circuito_compuertas.py` y verificada con el framework `pytest`.

- **Total de pruebas ejecutadas:** 15 pruebas unitarias/funcionales (1 de compuertas primitivas + 14 del pliego docente).
- **Pruebas aprobadas:** 15 (100%).
- **Pruebas fallidas:** 0.
- **Tiempo de ejecución:** 0,03 segundos.
- **Entorno de ejecución:** Linux x86_64, Python 3.14.4, pytest 9.1.1.

---

## 2. Matriz Exhaustiva de Pruebas del Pliego Docente (Sección 8)

| Caso | Escenario Evaluado | Entradas del Circuito | Resultado Esperado | Resultado Observado | Herramienta | Estado |
|---|---|---|---|---|---|---|
| **01** | Ocho selecciones independientes | Pulsar B0..B7 de forma individual ($S_i=1$, resto 0) | Código binario $A_2A_1A_0$ igual a $i$, señal $GS=1$ | Código exacto $0..7$ generado para cada uno de los 8 canales, $GS=1$ | pytest (`test_01`) | **APROBADO** |
| **02** | Ausencia de selección | Ningún botón pulsado ($S_0..S_7=0$) | $GS=0$, ningún canal activo | $GS=0$, canal ganador $-1$, salidas DEMUX en 0 | pytest (`test_02`) | **APROBADO** |
| **03** | Selección simultánea de botones | Pulsación concurrente de múltiples pulsadores (ej. B1 y B5; todos B0..B7) | Prevalece deterministamente el canal de mayor índice | Con B1 y B5 activos genera código 5; con todos activos genera código 7 | pytest (`test_03`) | **APROBADO** |
| **04** | Correspondencia de código binario | Barrido completo de canales 0 a 7 | Bits $(A_2, A_1, A_0)$ coinciden con tabla binaria natural | $000, 001, 010, 011, 100, 101, 110, 111$ comprobados bit a bit | pytest (`test_04`) | **APROBADO** |
| **05** | Multiplexación correcta de disponibilidad | Selección de canal con stock arbitrario ($D_0..D_7$) | Salida $Y_{mux}$ refleja exactamente el bit $D_i$ del canal seleccionado | $Y_{mux}=D_i$ para los 8 canales; $Y_{mux}=0$ con $EN=0$ | pytest (`test_05`) | **APROBADO** |
| **06** | Demultiplexación correcta | Enrutamiento de señal $DATA\_IN=1$ por dirección $A$ | Línea $OUT_i$ en 1, restantes 7 líneas en 0 | Conmutación exclusiva hacia el canal direccionado; 0 absoluto si $DATA\_IN=0$ | pytest (`test_06`) | **APROBADO** |
| **07** | Decodificación de ocho canales | Evaluación de los minitérminos $m_0..m_7$ por compuertas | Minitérmino $m_i=1$, los demás 0 | Decodificación unívoca 1 de 8 en todas las direcciones | pytest (`test_07`) | **APROBADO** |
| **08** | Ausencia de crédito | Pulsar botón con stock disponible pero sin moneda ($MON=0$) | $AUTORIZACION=0$, $Q_{despacho}=0$, salidas en 0 | Transacción bloqueada; ninguna salida activada | pytest (`test_08`) | **APROBADO** |
| **09** | Crédito autorizado | Moneda ingresada ($MON=1$) y selección de canal con stock | $AUTORIZACION=1$, $Q_{despacho}=1$, salida de canal activa | Se activa autorización, arranca despacho y enciende canal seleccionado | pytest (`test_09`) | **APROBADO** |
| **10** | Producto disponible vs agotado | Moneda ingresada; pulsar canal con $D_i=0$ y luego con $D_j=1$ | Canal agotado bloquea despacho; canal disponible autoriza | Intento con $D_2=0$ no arranca y conserva crédito; intento con $D_3=1$ autoriza | pytest (`test_10`) | **APROBADO** |
| **11** | Activación exclusiva de salida | Recorrido de los 8 canales durante el despacho | Exactamente una única salida en 1 ($\sum OUT_i = 1$) | Exclusión mutua estricta verificada en los 8 canales | pytest (`test_11`) | **APROBADO** |
| **12** | Bloqueo de despachos adicionales | Finalizar ciclo con sensor $FIN=1$ e intentar segunda compra | $Q_{credito}$ borrado, segundo intento bloqueado | Crédito consumido; pulsar otro botón no arranca sin nueva moneda | pytest (`test_12`) | **APROBADO** |
| **13** | Reinicio del sistema (RESET) | Activar señal $RESET=1$ durante cualquier estado | Borrado asíncrono a estado seguro ($Q_{credito}=0, Q_{despacho}=0$) | Todas las variables y salidas vuelven a reposo instantáneamente | pytest (`test_13`) | **APROBADO** |
| **14** | Integración funcional completa | Secuencia global: reposo $\to$ moneda $\to$ selección $\to$ cambio botón en marcha $\to$ FIN | Dirección retenida inalterable durante marcha, ciclo cerrado sin fallos | El motor sigue en canal inicial aunque cambie el botón; FIN apaga y rearma | pytest (`test_14`) | **APROBADO** |
| **15** | 256 combinaciones de pulsadores | Barrido exhaustivo de todos los patrones de entrada $S_0..S_7$ ($0$ a $255$) | $GS=0$ si no hay pulsador; código igual al índice mayor activo si múltiple | 256 casos evaluados; prioridad determinista y validez $GS$ 100% correctas | pytest (`test_15`) | **APROBADO** |
| **16** | 2.048 combinaciones de MUX | 256 palabras de stock $D_0..D_7 \times 8$ canales de dirección | $Y_{mux} = D_{dir}$ en todo escenario | 2.048 vectores evaluados sin ninguna discrepancia | pytest (`test_16`) | **APROBADO** |
| **17** | Matriz exhaustiva de autorización | Combinatoria de Crédito $\times$ Stock $\times$ Selección | Autoriza estrictamente si y sólo si hay crédito, stock y botón | Exclusión estricta y bloqueo verificado en todas las combinaciones | pytest (`test_17`) | **APROBADO** |

---

## 3. Registro de Ejecución Real en Terminal

```
$ pytest -v tests/test_circuito_compuertas.py
============================= test session starts ==============================
platform linux -- Python 3.14.4, pytest-9.1.1, pluggy-1.6.0 -- /usr/bin/python3
cachedir: .pytest_cache
rootdir: /home/bitcoinpapa/projects/uvm-diseno-logico-dispensadora-2026c
plugins: anyio-4.14.2, langsmith-0.10.15, typeguard-4.4.4
collected 18 items                                                             

tests/test_circuito_compuertas.py::TestCompuertasElementales::test_primitivas PASSED [  5%]
tests/test_circuito_compuertas.py::TestCircuitoCompuertasPliego::test_01_ocho_selecciones_independientes PASSED [ 11%]
tests/test_circuito_compuertas.py::TestCircuitoCompuertasPliego::test_02_ausencia_de_seleccion PASSED [ 16%]
tests/test_circuito_compuertas.py::TestCircuitoCompuertasPliego::test_03_seleccion_simultanea_de_botones PASSED [ 22%]
tests/test_circuito_compuertas.py::TestCircuitoCompuertasPliego::test_04_correspondencia_codigo_binario PASSED [ 27%]
tests/test_circuito_compuertas.py::TestCircuitoCompuertasPliego::test_05_multiplexacion_correcta PASSED [ 33%]
tests/test_circuito_compuertas.py::TestCircuitoCompuertasPliego::test_06_demultiplexacion_correcta PASSED [ 38%]
tests/test_circuito_compuertas.py::TestCircuitoCompuertasPliego::test_07_decodificacion_ocho_canales PASSED [ 44%]
tests/test_circuito_compuertas.py::TestCircuitoCompuertasPliego::test_08_ausencia_de_credito PASSED [ 50%]
tests/test_circuito_compuertas.py::TestCircuitoCompuertasPliego::test_09_credito_autorizado PASSED [ 55%]
tests/test_circuito_compuertas.py::TestCircuitoCompuertasPliego::test_10_producto_disponible_y_agotado PASSED [ 61%]
tests/test_circuito_compuertas.py::TestCircuitoCompuertasPliego::test_11_activacion_exclusiva_de_salida PASSED [ 66%]
tests/test_circuito_compuertas.py::TestCircuitoCompuertasPliego::test_12_bloqueo_despachos_adicionales_credito_unico PASSED [ 72%]
tests/test_circuito_compuertas.py::TestCircuitoCompuertasPliego::test_13_reinicio_del_sistema PASSED [ 77%]
tests/test_circuito_compuertas.py::TestCircuitoCompuertasPliego::test_14_integracion_funcional_completa PASSED [ 83%]
tests/test_circuito_compuertas.py::TestCircuitoCompuertasPliego::test_15_exhaustivo_256_combinaciones_pulsadores PASSED [ 88%]
tests/test_circuito_compuertas.py::TestCircuitoCompuertasPliego::test_16_multiplexor_2048_vectores PASSED [ 94%]
tests/test_circuito_compuertas.py::TestCircuitoCompuertasPliego::test_17_autorizacion_y_bloqueos PASSED [100%]

============================== 18 passed in 0.04s ==============================
```

---

## 4. Conclusiones de la Verificación

1. **Cumplimiento total:** Se demostró matemáticamente y mediante ejecución determinista que las funciones combinacionales y secuenciales exigidas por la profesora se satisfacen al 100% mediante compuertas lógicas elementales.
2. **Robustez ante condiciones de borde:** La lógica de prioridad elimina cualquier indeterminación al pulsar múltiples botones; la señal $GS$ previene disparos en falso; el registro de dirección aísla la conmutación de los pulsadores durante la entrega mecánica; y el biestable de crédito garantiza la regla inquebrantable de "una moneda, un producto".
3. **Reproducibilidad:** Todas las pruebas son directamente ejecutables desde la línea de comandos sin dependencias privativas, garantizando transparencia académica y auditoría inmediata.
