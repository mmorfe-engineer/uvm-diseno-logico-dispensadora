# Informe Detallado de Pruebas y Ensayos (TEST_REPORT.md)
## Verificación Formal, Combinacional, Secuencial y de Netlist

| Hecho Verificado | Comportamiento Esperado | Evidencia Acreditada | Estado |
|---|---|---|---|
| **Codificación 8 a 3** | Las 8 combinaciones individuales B0..B7 generan los códigos 000 a 111 con polaridad positiva e invierten /GS como SEL_VAL=1. | `tests/tablas/148.csv` (512 vectores) y `test_148_512_vectores_por_compuertas` | **APROBADO** |
| **Prioridad de selección** | Ante pulsación simultánea de botones múltiples, el índice de mayor peso prevalece siempre (ej. B2 y B5 pulsados selecciona B5). | `figures/catedra/prioridad.svg`, `test_prioridad_exhaustiva` | **APROBADO** |
| **Multiplexado de existencia** | Canal Dk en 0 bloquea DISP_SEL=0 aunque Bk esté pulsado; canal Dk en 1 habilita DISP_SEL=1. | `tests/tablas/151.csv` (4.096 vectores) y `test_151_4096_vectores_por_suma_de_productos` | **APROBADO** |
| **Decodificación de marcha** | Con RUN=0 todas las salidas /Y0../Y7 están en alto (+5V). Con RUN=1 únicamente la salida direccionada por R cae a 0V. | `tests/tablas/138.csv` (64 vectores) y `test_138_64_vectores_por_minterminos` | **APROBADO** |
| **Espacio de estados botón/stock** | Recorrido exhaustivo de 65.536 combinaciones posibles entre botonera (256) y stock (256) con crédito activo. | `test_autorizacion_65536_pares_botonera_existencias` | **APROBADO** |
| **Retención de selección** | Cambiar o soltar pulsadores una vez iniciado el despacho no altera la dirección R2..R0 en el registro CD74HCT273. | `test_una_moneda_una_salida_durante_cambio_de_botonera_y_stock` | **APROBADO** |
| **Prevención de doble despacho** | Mantener presionado el pulsador de moneda o de selección no entrega una segunda golosina sin nuevo crédito. | `test_credito_reintento_y_moneda_sostenida` y `test_segunda_transaccion_necesita_otro_flanco_de_moneda` | **APROBADO** |
| **Cierre normal de venta** | Pulso en sensor FIN durante marcha (RUN=1) desactiva RUN, borra CRED síncronamente y entra en estado de rearme E3. | `test_arranque_y_liberacion_de_todos_los_contactos` y traza `traza_venta.csv` | **APROBADO** |
| **Fallo por timeout (TC=1)** | Si transcurren 256 ciclos sin señal FIN, la cuenta alcanza 255, forzando la transición a E4 (Fallo) y apagando el motor. | `test_fin_en_cada_edad_y_prioridad_de_timeout_en_el_limite` | **APROBADO** |
| **Netlist física (209 piezas)** | Continuidad de 858 terminales, alimentación +5V/+6V, reloj común a 32 CI, unicidad de excitadores y orden acíclico. | `circuits/NETLIST.csv`, `scripts/simular_netlist.py` y `test_netlist.py` | **APROBADO** |
| **Estrés determinista** | Simulación determinista de 2.048 flancos de reloj (semilla 2026) cubriendo las 6 fases de la FSM. | `test_estres_determinista_2048_flancos` y `tests/tablas/netlist.vcd` | **APROBADO** |
| **Sensibilidad de cableado** | Inversión deliberada de patillas de dirección en el 138 detectada inmediatamente por el oráculo. | `test_sensibilidad_al_intercambio_de_dos_pines_del_138` | **APROBADO** |
| **Reset general asíncrono** | Pulso RESET_N=0 en cualquier fase limpia crédito, marcha y contadores, forzando estado E3 seguro. | `test_reset_en_cualquier_fase` y `test_reset_asincrono_en_marcha` | **APROBADO** |
