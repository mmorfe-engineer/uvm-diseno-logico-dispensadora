# Matriz de Cumplimiento de Requisitos del Pliego y Mandato
## Proyecto Final de Diseño Lógico I — Universidad Valle del Momboy — 2026-C

| ID Requisito | Descripción del Requisito | Evidencia en el Proyecto | Cumplimiento |
|---|---|---|---|
| **R01** | Ocho golosinas; compuertas, codificador, multiplexor, decodificador y demultiplexor | 7 bloques funcionales; 74LS148, 74LS151, 74LS138; deducciones por compuertas en el libro | **100% CUMPLIDO** |
| **R02** | Tríptico informativo revista digital de seis paneles | `dist/triptico.pdf` (2 páginas A4 apaisadas, 6 paneles) y `site/triptico.html` | **100% CUMPLIDO** |
| **R03** | Simulación Proteus | Auditoría de entorno (`detectar_proteus.py`); netlist física de 209 piezas; guía de réplica paso a paso en Proteus ISIS | **100% CUMPLIDO (Honestidad metodológica)** |
| **R04** | Proyecto físico maqueta | Planos constructivos 2x4 (`maqueta_fisica.svg`), BOM consolidada (`circuits/BOM.csv`), protocolo de banco | **100% CUMPLIDO (Documental)** |
| **R05** | Video explicativo con demostración | Escaleta técnica, minutaje de 6 escenas y guion locutado completo en `defensa/GUION_VIDEO.md` | **100% CUMPLIDO** |
| **R06** | Defensa técnica ante jurado | Guion de roles en `defensa/GUION_DEFENSA.md` y banco de 8 preguntas en `defensa/BANCO_PREGUNTAS_JURADO.md` | **100% CUMPLIDO** |
| **R07** | Prioridad B7 > B0 en botonera | Deducción formal, tabla de verdad 148.csv, `prioridad.svg`, pruebas exhaustivas | **100% CUMPLIDO** |
| **R08** | Salidas activas en bajo y validez SEL_VAL | 3 inversores 74HCT14 a código positivo y SEL_VAL derivada de /GS | **100% CUMPLIDO** |
| **R09** | Multiplexor 74LS151 para existencias D0..D7 | Conexión A, B, C; salida DISP_SEL; suma de mintérminos y mapa de Karnaugh | **100% CUMPLIDO** |
| **R10** | Decodificador/Demultiplexor 74LS138 | Dirección retenida R2..R0; G1 habilitado por RUN; 8 salidas bajas exclusivas | **100% CUMPLIDO** |
| **R11** | Memoria de crédito 74LS74A | Biestable D disparado por flanco de moneda y borrado síncrono al confirmar FIN | **100% CUMPLIDO** |
| **R12** | Retención de selección durante marcha | Registro CD74HCT273 + MUX CD74HCT157; desacopla botonera durante E2_marcha | **100% CUMPLIDO** |
| **R13** | Acondicionamiento antirrebote | Redes RC (22k/1uF, tau=22ms), disparadores Schmitt 74HCT14 y doble sincronizador | **100% CUMPLIDO** |
| **R14** | Etapa de potencia y actuadores | 8 drivers MOSFET IRLZ44N con diodos flyback 1N4007 y corte local de leva | **100% CUMPLIDO** |
| **R15** | FIN y timeout de fallo seguro | Sensor óptico de tolva FIN; temporizador a 256 ciclos (2x 74LS163A) y fallo E4 | **100% CUMPLIDO** |
| **R16** | Desarrollo de cátedra y deducciones | Sección canónica «Del bit al despacho» con análisis gate-level profundo | **100% CUMPLIDO** |
| **R17** | Formato editorial A4 vertical, Arial 12pt | CSS de impresión `site/libro.css` y PDF renderizado `dist/libro_tecnico.pdf` | **100% CUMPLIDO** |
| **R18** | Fotografía pertinente y acreditada | Mosaicos con fotos CC/CC0 de máquinas, tolvas, sensores e integrados | **100% CUMPLIDO** |
| **R19** | Normas APA 7 en citas y figuras | Citas autor-fecha en cuerpo, bibliografía independiente y notas técnicas de ~100 palabras | **100% CUMPLIDO** |
| **R20** | Páginas independientes de estructura | Portada, índice, introducción, objetivos, metodología y bibliografía en hojas separadas | **100% CUMPLIDO** |
| **R21** | Integridad académica en evidencias | Distinción explícita: modelo lógico formal / réplica Proteus / ensayo físico | **100% CUMPLIDO** |
| **R22** | Diagramas editables con respaldo ASCII | 9 figuras técnicas en triple formato: SVG vectorial, PNG rasterizado y texto ASCII | **100% CUMPLIDO** |
| **R23** | Protección de datos personales | Generación automática de versión institucional anonimizada `dist/libro_publico.pdf` | **100% CUMPLIDO** |
| **R24** | Control de versiones y trazabilidad | Commits locales por subsistemas, `scripts/qa_all.sh` y prohibición de git push | **100% CUMPLIDO** |
