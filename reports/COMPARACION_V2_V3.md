# INFORME COMPARATIVO EDITORIAL Y TÉCNICO: EDICIÓN V2 VERSUS EDICIÓN V3
## Cátedra de Diseño Lógico I — Universidad Valle del Momboy (Período 2026-C)
### Proyecto: Dispensadora Automática de Ocho Golosinas TTL

**Fecha de evaluación:** 28 de noviembre de 2026  
**Autores del informe:** Comisión Técnica y Editorial de Computación  
**Alcance:** Comparación exhaustiva entre la versión previa V2 (`dist/libro_tecnico.pdf`) y la versión definitiva V3 Reforzada (`dist/libro_tecnico_v3.pdf`).

---

## 1. TABLA COMPARATIVA CONSOLIDADA

| Parámetro de Evaluación | Versión V2 (Anterior) | Versión V3 (Definitiva Reforzada) | Justificación del Cambio y Beneficio Técnico |
|---|---|---|---|
| **Sistema editorial** | Hoja CSS monolítica (`site/libro.css`) con saltos automáticos no estandarizados. | Sistema editorial modular (`plantilla.css`) basado en láminas fijas A4 ($210\text{ mm} \times 297\text{ mm}$) con contenedores `.page` y `.inner`. | Elimina saltos de página erráticos o divisiones no deseadas a mitad de tablas y diagramas. |
| **Total de páginas** | 19 páginas continuas. | **24 páginas exactas** (6 pliegos cuádruples estándar de imprenta). | Estructura modular donde cada capítulo, lámina técnica y anexo posee su propia página dedicada. |
| **Paginación y folios** | Pie de página estándar con numeración simple en el flujo del texto. | Folios de alta gama (`.folio`) con línea separadora, código de sección y número de página en posición absoluta (`11 mm`). | Facilita la navegación del lector y la referencia cruzada en la defensa oral. |
| **Tipografía y fuentes** | Arial en párrafos; jerarquía variable de encabezados. | Arial 12 pt estricto con interlineado 1,15 en todos los párrafos de cuerpo; títulos principales en Georgia (`.serif`) y subtítulos en Arial Bold. | Cumplimiento pleno de la normativa docente UVM y estética de revista técnica internacional. |
| **Aporte de computación** | Mención dispersa en la metodología sobre herramientas digitales. | **Capítulo metodológico independiente** en pág. 05: «Optimización de la comunicación técnica: una aplicación adicional de competencias de Ingeniería de la Computación». | Plantea la calidad editorial como una competencia profesional de la carrera, no como un adorno de IA. |
| **Clasificación del diodo flyback** | Errata técnica: calificado en varios párrafos como «diodo de recuperación rápida 1N4007». | **Subsanación rigurosa:** calificado formalmente como «diodo rectificador de silicio estándar 1N4007» (o Schottky 1N5819 en alta conmutación). | Corrección conceptual fundamental: el 1N4007 posee un $t_{rr} > 2\ \mu\text{s}$, no siendo un diodo rápido sino rectificador general apto para DC. |
| **Conteo de componentes de Netlist** | Errata en informe previo: mención equívoca de «209 CI». | **Desglose unívoco:** **209 componentes físicos en total**, de los cuales exactamente **32 son circuitos integrados** y 858 contactos discretos. | Elimina cualquier ambigüedad técnica sobre la complejidad real de la red integrada. |
| **Láminas técnicas** | Diagramas embebidos con tamaño variable y texto circundante comprimido. | Láminas a página completa o media página con recuadros `.diagram` y leyendas técnicas de ~100 palabras. | Máxima legibilidad de buses, polaridades activas en bajo y rotulación de señales. |
| **Aparato crítico (APA 7)** | Lista simple de referencias al final de la obra. | Página independiente (pág. 21) con retícula de dos columnas (`.col2`), separando libros académicos de hojas de datos de fabricante. | Espaciado óptimo, cero desbordamiento inferior y estricto apego al estándar APA 7ma edición. |
| **Estado de requisitos externos** | Calificación histórica de «100% CUMPLIDO» basada en equivalencias documentales. | **Clasificación honesta y transparente:** VERIFICADO (lógica, netlist, tests) vs. DOCUMENTADO NO EJECUTADO (Proteus, maqueta, video). | Protege la integridad científica y académica de los estudiantes ante el jurado calificador. |

---

## 2. ANÁLISIS DE SEIS PÁGINAS REPRESENTATIVAS DE LA EVOLUCIÓN V2 → V3

### Muestra 1: Portada (Página 01)
- **V2:** Portada con fondo blanco y franjas de color institucionales, centrada en títulos textuales densos.
- **V3:** Portada con estética de revista de ingeniería (`.page.cover`), fondo azul profundo (`--deep: #071c29`), ilustración conceptual vectorial en gran formato (`vending-concept.svg`), tipografía serif de gran escala ("Del bit al despacho"), línea dorada de acento (`--gold: #d89a45`) y metadatos de autoría protegidos.

### Muestra 2: Metodología Integrada (Página 05)
- **V2:** Integrada como una sección continua dentro del marco metodológico general.
- **V3:** Página independiente con cabecera editorial (`03 / Metodología integrada`), diagrama de flujo conceptual en tres fases (Análisis $\to$ Representación digital $\to$ Publicación reproducible), tarjetas en rejilla `.col2` para los cuatro pilares (Arquitectura, Implementación, Trazabilidad, QA) y recuadro lateral `.sidebar` que consagra el principio de evidencia.

### Muestra 3: Marco Teórico y Fotografía Documental (Página 06)
- **V2:** Texto corrido con pequeñas imágenes flotantes sin metadatos de integración.
- **V3:** Bloque `.chapter-hero` con título en negativo, diseño `.photo-essay` que acopla la fotografía real de circuitos integrados TTL (`integrados.jpg`) con el análisis matemático de tiempos de propagación, y recuadros `.feature` para codificación y multiplexado.

### Muestra 4: Lámina General de Arquitectura (Página 11)
- **V2:** Diagrama de bloques reducido para compartir espacio con texto de introducción.
- **V3:** Gran lámina técnica vertical exclusiva (`.diagram`), donde el esquema vectorial de los siete bloques (`arquitectura_bloques.svg`) ocupa el 75% del alto útil de la página A4, acompañado de una leyenda técnica de 110 palabras que describe la ruta completa de la señal.

### Muestra 5: Lista Consolidada de Materiales BOM (Página 18)
- **V2:** Tabla dividida arbitrariamente entre dos páginas con anchos de columna desiguales.
- **V3:** Tabla técnica condensada (`.tech-table`) que abarca con precisión milimétrica la totalidad de los 209 componentes físicos agrupados en 15 familias lógicas y discretas, con recuadro final de confirmación de 858 contactos nodo a nodo.

### Muestra 6: Referencias Bibliográficas APA 7 (Página 21)
- **V2:** Lista corrida al final del documento donde las últimas citas se cortaban con el pie de página.
- **V3:** Composición balanceada en dos columnas (`.col2`) que separa los tratados universitarios clásicos (Floyd, Tocci, Mano, etc.) de las fichas técnicas oficiales de semiconductores (Texas Instruments, Vishay, Intersil, etc.), manteniendo una holgura de 15 mm sobre el folio.

---

## 3. TRAZABILIDAD Y REPRODUCIBILIDAD EN COMPUTACIÓN

La evolución de V2 a V3 no constituye un rediseño gráfico manual o cosmético; es un proceso computacional estructurado y totalmente reproducible:
1. **Script de generación determinista:** `scripts/genera_libro_v3.py` construye programáticamente el archivo HTML ensamblando los módulos de `scripts/v3/`.
2. **Motor de renderizado headless:** `scripts/imprimir_html.py` invoca a Chromium headless con inyección de fuentes OpenType/TrueType autorizadas (`assets/fuentes/Arial*.ttf`) y configuración de página A4 con precisión tipográfica.
3. **Control de calidad automatizado:** `scripts/qa_all.sh` valida la sintaxis, corre los 24 tests unitarios de la netlist y verifica los hashes criptográficos SHA256 de los entregables.
4. **Preservación histórica:** Los artefactos V2 se conservan intactos en `dist/libro_tecnico.pdf` y `site/index.html` para permitir la auditoría comparativa por parte de los profesores de la cátedra.

---

## 4. CONCLUSIÓN COMPARATIVA

La edición **V3 Reforzada** supera en todos los aspectos a la versión precedente:
- Resuelve con total rigor técnico las observaciones sobre semiconductores de potencia y diodos flyback.
- Eleva la presentación a los estándares de las publicaciones científicas y cuadernos de ingeniería más prestigiosos.
- Proporciona a los estudiantes Martin Morfe y Martin Alejandro Carballo un expediente académico inexpugnable, honesto y reproducible para su presentación final en la Universidad Valle del Momboy.
