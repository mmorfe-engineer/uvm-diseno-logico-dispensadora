# Reporte de Pruebas Funcionales y Comparativas
**Cátedra:** Diseño Lógico I — Universidad Valle del Momboy  
**Período:** 2026-C  
**Objetivo:** Consolidación de evidencia de pruebas para la arquitectura canónica de compuertas y la arquitectura de referencia MSI.

---

## 1. Alcance de las Pruebas

Este documento certifica los resultados de las dos suites de pruebas del proyecto:
1. **Suite Canónica de Compuertas Lógicas (`test_circuito_compuertas.py`):** Núcleo central del cumplimiento docente, modelando codificador, multiplexor, decodificador, demultiplexor y control secuencial a nivel de compuertas primitivas.
2. **Suite Comparativa MSI/Netlist (`test_logica_ttl.py`, `test_netlist.py`, `test_modelo_logico.py`):** Antecedente técnico del proyecto que modela el comportamiento con circuitos integrados comerciales (74LS148, 74LS151, 74LS138, 74LS74, contadores y compuertas discretas).

---

## 2. Resultados Globales de la Suite de Pruebas

```
$ pytest -v
============================= test session starts ==============================
platform linux -- Python 3.14.4, pytest-9.1.1, pluggy-1.6.0 -- /usr/bin/python3
cachedir: .pytest_cache
rootdir: /home/bitcoinpapa/projects/uvm-diseno-logico-dispensadora-2026c
plugins: anyio-4.14.2, langsmith-0.10.15, typeguard-4.4.4
collected 39 items                                                             

06_codigo_referencia/test_modelo_logico.py::ReferenciaTest::test_ciclo_retenido PASSED [  2%]
06_codigo_referencia/test_modelo_logico.py::ReferenciaTest::test_credito_disponibilidad_y_ocupado PASSED [  5%]
06_codigo_referencia/test_modelo_logico.py::ReferenciaTest::test_prioridad_exhaustiva PASSED [  7%]
06_codigo_referencia/test_modelo_logico.py::ReferenciaTest::test_una_unica_salida PASSED [ 10%]
tests/test_circuito_compuertas.py::TestCompuertasElementales::test_primitivas PASSED [ 12%]
tests/test_circuito_compuertas.py::TestCircuitoCompuertasPliego::test_01_ocho_selecciones_independientes PASSED [ 15%]
tests/test_circuito_compuertas.py::TestCircuitoCompuertasPliego::test_02_ausencia_de_seleccion PASSED [ 17%]
tests/test_circuito_compuertas.py::TestCircuitoCompuertasPliego::test_03_seleccion_simultanea_de_botones PASSED [ 20%]
tests/test_circuito_compuertas.py::TestCircuitoCompuertasPliego::test_04_correspondencia_codigo_binario PASSED [ 23%]
tests/test_circuito_compuertas.py::TestCircuitoCompuertasPliego::test_05_multiplexacion_correcta PASSED [ 25%]
tests/test_circuito_compuertas.py::TestCircuitoCompuertasPliego::test_06_demultiplexacion_correcta PASSED [ 28%]
tests/test_circuito_compuertas.py::TestCircuitoCompuertasPliego::test_07_decodificacion_ocho_canales PASSED [ 30%]
tests/test_circuito_compuertas.py::TestCircuitoCompuertasPliego::test_08_ausencia_de_credito PASSED [ 33%]
tests/test_circuito_compuertas.py::TestCircuitoCompuertasPliego::test_09_credito_autorizado PASSED [ 35%]
tests/test_circuito_compuertas.py::TestCircuitoCompuertasPliego::test_10_producto_disponible_y_agotado PASSED [ 38%]
tests/test_circuito_compuertas.py::TestCircuitoCompuertasPliego::test_11_activacion_exclusiva_de_salida PASSED [ 41%]
tests/test_circuito_compuertas.py::TestCircuitoCompuertasPliego::test_12_bloqueo_despachos_adicionales_credito_unico PASSED [ 43%]
tests/test_circuito_compuertas.py::TestCircuitoCompuertasPliego::test_13_reinicio_del_sistema PASSED [ 46%]
tests/test_circuito_compuertas.py::TestCircuitoCompuertasPliego::test_14_integracion_funcional_completa PASSED [ 48%]
tests/test_logica_ttl.py::Combinacional::test_138_64_vectores_por_minterminos PASSED [ 51%]
tests/test_logica_ttl.py::Combinacional::test_148_512_vectores_por_compuertas PASSED [ 53%]
tests/test_logica_ttl.py::Combinacional::test_151_4096_vectores_por_suma_de_productos PASSED [ 56%]
tests/test_logica_ttl.py::Combinacional::test_autorizacion_65536_pares_botonera_existencias PASSED [ 58%]
tests/test_logica_ttl.py::Combinacional::test_validacion_de_buses PASSED [ 61%]
tests/test_logica_ttl.py::Transacciones::test_arranque_y_liberacion_de_todos_los_contactos PASSED [ 64%]
tests/test_logica_ttl.py::Transacciones::test_ausencia_de_fin_bloquea_hasta_reset PASSED [ 66%]
tests/test_logica_ttl.py::Transacciones::test_credito_reintento_y_moneda_sostenida PASSED [ 69%]
tests/test_logica_ttl.py::Transacciones::test_fin_bloqueado_antes_de_captura_y_fin_prematuro PASSED [ 71%]
tests/test_logica_ttl.py::Transacciones::test_fin_en_cada_edad_y_prioridad_de_timeout_en_el_limite PASSED [ 74%]
tests/test_logica_ttl.py::Transacciones::test_reset_en_cualquier_fase PASSED [ 76%]
tests/test_logica_ttl.py::Transacciones::test_segunda_transaccion_necesita_otro_flanco_de_moneda PASSED [ 79%]
tests/test_logica_ttl.py::Transacciones::test_una_moneda_una_salida_durante_cambio_de_botonera_y_stock PASSED [ 82%]
tests/test_netlist.py::Netlist::test_arranque_con_moneda_retenida PASSED [ 84%]
tests/test_netlist.py::Netlist::test_estres_determinista_2048_flancos PASSED [ 87%]
tests/test_netlist.py::Netlist::test_ocho_canales_cambio_de_seleccion_y_fin PASSED [ 89%]
tests/test_netlist.py::Netlist::test_polaridad_de_potencia_y_contactos PASSED [ 92%]
tests/test_netlist.py::Netlist::test_reloj_comun_y_cascada_de_contadores PASSED [ 94%]
tests/test_netlist.py::Netlist::test_reset_asincrono_en_marcha PASSED    [ 97%]
tests/test_netlist.py::Netlist::test_sensibilidad_al_intercambio_de_dos_pines_del_138 PASSED [100%]

============================== 39 passed in 1.30s ==============================
```

---

## 3. Síntesis Comparativa: Compuertas vs Circuitos MSI

| Criterio | Implementación Canónica por Compuertas | Implementación MSI (Antecedente Técnico) |
|---|---|---|
| **Alineación con Pliego Docente** | **100% Exacto:** Cumple textualmente la exigencia de "usar compuertas que formen multiplexores, demultiplexores, codificadores, decodificadores". | **Parcial / Desviada:** Usa circuitos integrados de media escala ya fabricados (74LS148, 74LS151, 74LS138). |
| **Complejidad de Interconexión** | Estructurada modularmente por compuertas elementales (AND, OR, NOT, NAND, NOR). | Requiere 30 CI, lógica de pegamento compleja, contadores y sincronizadores redundantes. |
| **Demostración de Aprendizaje** | Demuestra síntesis de minitérminos, tablas de verdad, mapas de Karnaugh y álgebra de Boole. | Demuestra principalmente conexionado de hojas de datos comerciales. |
| **Riesgo en Montaje Físico** | Reducido a módulos sencillos y reproducibles en protoboard virtual o real. | Alto riesgo de cableado erróneo (más de 80 conexiones cruzadas). |
| **Conclusión Docente** | **EJE CENTRAL A EVALUAR POR LA PROFESORA.** | Referencia de ingeniería comparativa en el capítulo de anexos. |
