# Auditoría reproducible de versiones y alcance

**Resultado:** RECHAZAR v2 como entrega final; reutilizar únicamente material debidamente revisado. La entrega no está certificada en Proteus ni físicamente.

## Evidencia directa de fuentes

- El DOCX original (7 páginas en PDF) tiene descripción de siete bloques y conexiones por canal, pero reconoce que no aporta simulación ni maqueta operativa. Conservar como baseline conceptual, no como circuito final.
- El DOCX original escribe `Martin Morfe.*.`; el identificador correcto suministrado por el usuario es `Martin Morfe.°.`; exigir corrección explícita en toda portada, créditos y metadatos.
- La v2 presenta 30 páginas PDF horizontales A4; el usuario exige A4 vertical, cuerpo Arial 12, interlineado 1.15 y diseño editorial no rígido.
- CSS de v2 usa de forma predominante `Liberation Serif` y numerosos tamaños entre 6 y 12 puntos. No cumple Arial 12 como tipografía de cuerpo.
- Fuente v2 contiene 7 figuras (SVG) y 9 ocurrencias de imágenes: la misma fotografía de montaje conceptual se referencia dos veces.
- Figura 2 (prioridad/codificación) y figura 3 (autorización) de v2 muestran solapamientos de texto en capturas; fuente Graphviz necesita reflujo y QA visual por página.
- En fig03_autorizacion.dot, `REG` (memoria de selección) se representa solo como una caja, sin esquema secuencial real o detalle de hardware; no demuestra implementación.
- En fig01_arquitectura.dot, las conexiones nominales entre bloques no prueban polaridades, tiempos, habilitaciones ni control pin-a-pin.
- La figura de potencia usa `ULN2803C` como etapa candidata, no dimensionada para actuadores reales.
- En v2 NO constan archivo nativo de Proteus (.DSN/.PDSPRJ), mediciones de prototipo, evidencia física real ni video de ejecución: no presentar resultados positivos.
- El HTML suelto `uvm diseño logico-dispensador.html` es una exportación de la conversación ChatGPT, no código fuente de la revista. El HTML editorial del proyecto está dentro del ZIP v2.

## Problemas técnicos heredados a comprobar, no 'corregir' sin evidencia

1. Pulsadores de ocho líneas activas en bajo y prioridad de 74LS148; comprobar tabla incluyendo 'ninguna pulsación'.
2. Salidas activas en bajo del 74LS148: transformar con un inversor por bit; GS puede proporcionar selección válida con adaptación.
3. El anteproyecto asigna D0..D7 a ocho sensores de disponibilidad, pero no aporta circuitos físicos ni sensores definidos: decidir interruptores/sensores realmente disponibles.
4. El anteproyecto usa HAB=SEL_VAL AND CRED AND DISP_SEL, suficiente como condición combinacional, insuficiente como prueba de un ciclo de despacho único. Debe existir selección retenida, control de duración, bloqueo y RESET.
5. El crédito por moneda debe cumplir antirrebote; FIN es una confirmación física y requiere control de polaridad y fallo.
6. El 74LS138 decodifica una salida a bajo; nunca alimentar un motor directamente desde una salida TTL.
7. Si la consigna 'compuertas que formen multiplexores, demultiplexores, codificadores y decodificadores' se interpreta literalmente, añadir realizaciones equivalentes de puertas y verificar tablas, además de usar los chips nombrados.

## Pliego separado del libro

- El libro presenta teoría, análisis, circuito y pruebas reales; no contiene avisos del asistente, notas internas, porcentajes de evaluación, incongruencias de Moodle, checklists administrativos ni el estado de tareas como páginas editoriales.
- La consigna fecha apertura/cierre 30/11/2026 08:00-23:00, con mención contradictoria de defensa 11/04/2026. Guardar la discrepancia solo en `02_pliego/` o gestión del equipo, fuera del libro y sin inventar fecha de defensa.
- No se incluyen compras ni presupuesto como capítulos; una lista de materiales técnicos es un anexo opcional si sustenta reproducibilidad, con referencias y límites, sin fingir ser una orden de compra.
