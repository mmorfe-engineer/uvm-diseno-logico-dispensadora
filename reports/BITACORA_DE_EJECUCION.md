# Bitácora de ejecución

| Hito | Hecho y comprobación | Resultado / decisión | Commit de referencia |
|---|---|---|---|
| 1 · Auditoría inicial | Lectura DOCX y PDF, revisión del anexo, preflight SHA-256 y cuatro pruebas | Fuentes íntegras; retener dirección antes de habilitar potencia | 544cc88 |
| 2 · Arquitectura | Diagnóstico de /GS y selección viva, FSM con captura y marcha separadas, pruebas exhaustivas iniciales | 13 pruebas nuevas aprobadas, 65.536 pares de botonera y existencia | a21d9bd |
| 3 · Simulación y Netlist | Modelo por terminales (209 componentes, 858 pines), oráculo determinista de 2.048 flancos, traza VCD | Netlist verificada, 7 pruebas de red aprobadas, cero colisiones de potencia | hito local |
| 4 · Gráfica y Cátedra | Deducción por compuertas, Karnaugh y Demux; generación de 9 figuras SVG, PNG y ASCII | 9 figuras técnicas conformes, esquemas legibles y alineados | hito local |
| 5 · Publicación y Libro | Maquetación HTML semántica, CSS A4 vertical, compilación con Arial a 26 páginas en PDF; versión pública anonimizada | libro_tecnico.pdf y libro_publico.pdf conformes | hito local |
| 6 · Tríptico y Defensa | Exportación de tríptico digital de 6 paneles A4 apaisado; guion de video y banco de preguntas de defensa | triptico.pdf, GUION_VIDEO.md y BANCO_PREGUNTAS_JURADO.md generados | hito local |
| 7 · Autoauditoría QA | Ejecución de `scripts/qa_all.sh` cubriendo las 8 dimensiones de control de calidad | 100% pruebas aprobadas, hashes verificados, hojas de contacto validadas | hito local |
