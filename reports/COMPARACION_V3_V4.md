# UNIVERSIDAD VALLE DEL MOMBOY
## FACULTAD DE INGENIERÍA — ESCUELA DE INGENIERÍA DE LA COMPUTACIÓN
### CÁTEDRA: DISEÑO LÓGICO I — PERÍODO ACADÉMICO 2026-C
---
# INFORME DE COMPARACIÓN TÉCNICA Y EDITORIAL
## CONTRASTE FORENSE DETALLADO ENTRE LA EDICIÓN V3 Y LA EDICIÓN V4 REORIENTADA

**Fecha de emisión:** 29 de noviembre de 2026  
**Autores del proyecto:** Martin Morfe.°. (C.I. 8.263.711) y Martin Alejandro Carballo (C.I. 30.539.018)  
**Objeto del informe:** Comparación sistemática de fondo y forma entre la Versión 3 (`dist/libro_tecnico_v3.pdf`) y la Versión 4 Reorientada (`dist/libro_tecnico_v4.pdf`).

---

## 1. TABLA COMPARATIVA SINTÉTICA V3 vs. V4 REORIENTADA

| Eje de Evaluación | Edición V3 (Previa) | Edición V4 Reorientada (Definitiva) | Impacto y Mejora Académica |
| :--- | :--- | :--- | :--- |
| **Enfoque Curricular** | Sesgo electromecánico excesivo; protagonismo desmedido de gabinete y taller. | Centrado 100% en Diseño Lógico I: codificación, multiplexación, memoria y compuertas. | Alineación perfecta con el plan de estudios y el anteproyecto docente. |
| **Objetivos de Cátedra** | Parafraseados y alterados respecto a la fuente canónica. | Restitución literal del Objetivo General y los 3 Específicos del Anteproyecto original. | Máxima fidelidad al documento fundacional de la investigación. |
| **Marco Teórico** | Fragmentario y disperso en temas accesorios. | 3 capítulos explícitos: Lógica Combinacional, Lógica Secuencial y Familias/Interfaz. | Fundamentación teórica robusta en textos de Floyd, Tocci, Mano y Sedra. |
| **Ecuación de Habilitación** | Mencionada sin desarrollo analítico completo. | Tabla de verdad de 3 variables para HAB = SEL_VAL · CRED · DISP_SEL en Pág. 10. | Deducción booleana formal de la condición excluyente de entrega. |
| **Jerarquía de Portada** | Titular de fantasía (*"Del bit al despacho"*) subordinaba al título formal. | Título académico formal destacado con autores (C.I.), fecha, UVM y cátedra. | Rigor institucional universitario. |
| **Diseño del Índice** | Columna única vertical con desbordamiento sobre el folio 02. | Cuadrícula de 2 columnas balanceadas (`.toc-grid`), >40 mm de margen sobre folio 02. | Erradicación total de desbordamientos o textos montados. |
| **Láminas Técnicas** | Diagramas compartidos con fotos de contexto; baja legibilidad en FSM. | Páginas completas exclusivas para: Arquitectura (P11), FSM (P14), Potencia (P15), Cronograma (P16) y Gabinete (P17). | Escala de estudio profesional sin interferencias visuales. |
| **Ubicación de la BOM** | Cuerpo principal con sesgo de cotización y compras. | Reubicada en Anexo A (Pág. 21) como inventario técnico consolidado (209 comp. / 32 CIs). | Foco en hardware circuital y netlist sin sesgo mercantil. |
| **Meta-Discurso** | Recuadros de «Deslinde de honestidad» y «Principio de rigor editorial». | Eliminados íntegramente. Tono estrictamente técnico, directo y científico. | Madurez y sobriedad de publicación de ingeniería. |
| **Aparato Crítico APA 7** | Comentarios preliminares explicando la norma. | Referencias bibliográficas y datasheets directos con sangría francesa (Pág. 20). | Formato estándar de publicación científica. |
| **Extensión y Formato** | 24 páginas A4 vertical (con hacinamiento). | 26 páginas A4 vertical uniformes, tipografía Arial TrueType embebida. | Paginación natural, holgada y legible (1 tema por página). |

---

## 2. DETALLE DE MODIFICACIONES ESTRUCTURALES

### 2.1. Restitución Literal de Objetivos y Centralidad Lógica
La edición V4 Reorientada audita y restituye con total exactitud textual los objetivos formulados en el anteproyecto original de siete páginas (`01_fuentes_originales/Anteproyecto_Dispensadora_Definitivo.pdf`):
- Se preserva como núcleo central de la obra:
  1. La codificación de prioridad de ocho líneas con el circuito integrado **SN74LS148**.
  2. El registro de crédito mediante flip-flop tipo D **SN74LS74A**.
  3. La consulta de disponibilidad de inventario mediante el multiplexor 8:1 **SN74LS151**.
  4. La compuerta AND de habilitación de despacho $\text{HAB} = \text{SEL\_VAL} \cdot \text{CRED} \cdot \text{DISP\_SEL}$.
  5. La decodificación y demultiplexación de canal mediante el integrado **SN74LS138**.
- La construcción física del gabinete y los actuadores electromecánicos se presentan como implementación complementaria que valida la teoría, sin desplazar el contenido lógico medular.

### 2.2. Dedicación Exclusiva de Páginas para Láminas Complejas
Para evitar la compresión de gráficos y la mezcla innecesaria con fotografías de taller:
- **Página 15 (Etapa de Potencia):** Se reservó íntegramente para el esquema del driver MOSFET canal N (IRLZ44N), resistencia de gate (1,2 kΩ), resistencia pull-down (100 kΩ), diodo de protección flyback (1N4007) y corte angular de 360° por leva.
- **Página 17 (Plano de Gabinete):** Se reservó íntegramente para el plano isométrico acotado del gabinete en MDF de 9 mm, ventana de acrílico y distribución de 8 espirales en dos niveles.
- Las fotografías documentales de contexto se restringieron a las páginas de introducción (Pág. 03) y metodología (Pág. 05), donde aportan valor ilustrativo sin restar espacio a los esquemas técnicos.

### 2.3. Depuración de Meta-Lenguaje y Reorganización de Anexos
- Se suprimieron los recuadros metodológicos tipo «Deslinde de honestidad académica» y «Principio de rigor editorial», integrando la honestidad técnica de forma natural en la matriz de pruebas (Página 18), donde se declara con transparencia el estado de *DOCUMENTADO NO EJECUTADO* para Proteus ISIS, maqueta física y video.
- La estructura final de anexos (Páginas 21 a 26) conforma una referencia de ingeniería exhaustiva:
  - **Página 21:** Anexo A · Lista Técnica Consolidada de Materiales (BOM).
  - **Página 22:** Anexo B · Distribución de Pines (Pinouts) DIP de la serie 74LS.
  - **Página 23:** Anexo C.1 · Respaldos ASCII 1 y 2 (Arquitectura general y flujo de control).
  - **Página 24:** Anexo C.2 · Respaldos ASCII 3 y 4 (Autómata FSM Moore y etapa de potencia).
  - **Página 25:** Anexo C.3 · Respaldos ASCII 5 (Matriz de interconexión y ruteo de buses).
  - **Página 26:** Anexo D · Protocolo de Laboratorio en Banco y vectores de ensayo.

---

## 3. CONCLUSIÓN

La Versión 4 Reorientada representa la culminación técnica y académica del proyecto. Logra el equilibrio exacto entre la profundidad matemática del diseño lógico booleano, la reproducibilidad computacional de pruebas y la excelencia editorial universitaria.
