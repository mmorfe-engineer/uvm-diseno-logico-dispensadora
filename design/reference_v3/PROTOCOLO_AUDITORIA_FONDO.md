# Protocolo de auditoría profunda de fondo — antes de la maquetación V3

Este protocolo es un **mandato de revisión**, NO un resultado ni un certificado. Ninguna casilla se considera aprobada sin evidencia directa. El archivo de visto bueno histórico y sus porcentajes no constituyen validación independiente.

## Fuentes obligatorias

- Pliego académico completo y anteproyecto (DOCX/PDF con figuras).
- Contrato funcional, ecuaciones, tablas, netlist, BOM y diagramas SVG.
- Hojas de datos **del fabricante y referencia exacta** de cada CI y componente de potencia.
- Modelos, código y pruebas ejecutables; capturas o mediciones auténticas si existen.
- Libro y tríptico publicados y sus fuentes de generación.

## Matriz de controles de fondo

| Código | Control obligatorio | Evidencia mínima |
|---|---|---|
| F01 | Requisitos docentes cubiertos y diferencias entre diseño/documentación y ejecución física | Pliego → artefacto → estado |
| F02 | Alineación de objetivos, explicación, ecuaciones, tablas de verdad y esquemas | Trazabilidad función por función |
| F03 | 74LS148: entradas activas bajas, prioridad, EI, EO/GS, inversores y selección nula | Datasheet + tabla exhaustiva |
| F04 | 74LS151: polaridad de salida, inhibición, correspondencia D0–D7 y selector | Datasheet + pruebas por producto |
| F05 | 74LS138: G1, G2A, G2B, salidas activas en bajo y su inversión/driver real antes del MOSFET | Datasheet + netlist + activación exclusiva |
| F06 | 74LS74: secuencia de crédito, PRE/CLR asincrónicos y su uso efectivo, MON y FIN | Esquema + cronograma de flancos |
| F07 | 74HCT273/157: captura, retención, sincronización, rebotes, metastabilidad y reset | Tiempos + conexiones + esquema |
| F08 | FSM completa: estados, transición, RUN, bloqueo, rearme, fallo seguro | Diagrama de estados + tabla de transición |
| F09 | Clock TLC555 y timeout 74LS163A: frecuencia calculada, conexión de contadores, duración y tolerancias | Cálculos y netlist reproducibles |
| F10 | Alimentación, corrientes, margen lógico LS↔HCT y desacoplos | Datasheets + cálculos |
| F11 | MOSFET IRLZ44N: tensión de compuerta, resistencias, tiempos, disipación, protección y cargas | Datasheets + cálculo eléctrico |
| F12 | Diodos flyback: polaridad, clasificación real del 1N4007, rango de corriente y adecuación a la conmutación | Datasheet + esquema; no llamarlo 'recuperación rápida' sin respaldo |
| F13 | Sensores y motores: características confirmadas versus supuestas | Inventario y lista de hipótesis |
| F14 | Netlist 209 elementos / 858 contactos: consistencia interna, componentes realmente integrados, sin terminales flotantes indebidos ni conexiones contradictorias | Conteo programático + muestreo pin-a-pin |
| F15 | Pruebas de comportamiento: sin crédito, stock agotado, pulsación múltiple/prolongada, timeout, FIN, doble despacho, cambio en marcha | Scripts ejecutados + logs y vectores |
| F16 | Requisitos exteriores: Proteus nativo ejecutado, maqueta físicamente funcional, video grabado y defensa realizada | Solo artefactos auténticos; en otro caso PENDIENTE |
| F17 | Coherencia del texto, citas APA 7, atribución fotográfica y origen de imágenes | Verificación bibliográfica y licencias |
| F18 | Consistencia de todo el expediente: libro, tríptico, manual, guion, prueba y Git | Muestreo cruzado, manifest y hashes |

## Dictamen obligatorio

Por cada control publicar: hallazgo, gravedad (crítica/mayor/menor), referencia exacta (archivo/línea/página/componente), evidencia ejecutada, corrección aplicada y resultado de reensayo. Estados permitidos: **VERIFICADO**, **DOCUMENTADO NO EJECUTADO**, **PENDIENTE**, **NO EVALUABLE**. No usar «CONFORME» cuando no existe ejecución verificable.

### Punto de control editorial

Antes de maquetar V3 generar `reports/AUDITORIA_FONDO_PRE_V3.md` y registrar todas las observaciones críticas y mayores. Corregir las resolubles. Si queda un problema no resuelto, reflejarlo sin ocultarlo: se puede continuar el trabajo editorial **sin declarar aprobado el fondo**. Al final reejecutar pruebas e informar cambios y pendientes en `reports/AUDITORIA_FONDO_POST_V3.md`.

### Informe comparativo académico

El reporte V2→V3 debe separar mejoras de presentación y mejoras verificadas de contenido. No atribuir resultados de hardware a pruebas Python y no afirmar que PDF/HTML corrige un defecto de circuito.
