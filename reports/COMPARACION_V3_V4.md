# UNIVERSIDAD VALLE DEL MOMBOY
## FACULTAD DE INGENIERÍA — ESCUELA DE INGENIERÍA DE LA COMPUTACIÓN
### CÁTEDRA: DISEÑO LÓGICO I — PERÍODO ACADÉMICO 2026-C
---
# INFORME DE COMPARACIÓN TÉCNICA Y EDITORIAL
## CONTRASTE FORENSE DETALLADO ENTRE LA EDICIÓN V3 Y LA NUEVA EDICIÓN V4

**Fecha de emisión:** 28 de noviembre de 2026  
**Autores del proyecto:** Martin Morfe.°. (C.I. 8.263.711) y Martin Alejandro Carballo (C.I. 30.539.018)  
**Objeto del informe:** Comparación sistemática de fondo y forma entre la Versión 3 (`site/libro_v3/`, `dist/libro_tecnico_v3.pdf`) y la Versión 4 (`site/libro_v4/`, `dist/libro_tecnico_v4.pdf`).

---

## 1. TABLA COMPARATIVA SINTÉTICA V3 vs. V4

| Eje de Evaluación | Edición V3 (Previa) | Edición V4 (Definitiva) | Impacto y Mejora Técnica |
| :--- | :--- | :--- | :--- |
| **Jerarquía de Portada** | Lema periodístico *"Del bit al despacho"* subordinaba al título académico formal. | Título académico completo formal (*Diseño, implementación y verificación...*) destacado a 18,5 pt bold. | Máxima dignidad académica y cumplimiento estricto del pliego de cátedra. |
| **Diseño del Índice** | Columna única vertical de 20 ítems; desbordamiento de caja y superposición con el folio 02. | Cuadrícula de 2 columnas (`.toc-grid`) con 24 ítems; margen libre de >40 mm sobre el folio 02. | Erradicación total de desbordamientos, textos montados o cabeceras duplicadas. |
| **Escala de Diagrama FSM** | Confinado a columna dividida de 80 mm; textos reducidos y de difícil lectura. | Diagrama vectorial a todo lo ancho de página (`.diagram-full`, 960×420 px en SVG). | Escala de estudio óptima para análisis de transiciones, condiciones booleanas y flancos. |
| **Respaldos en Arte ASCII** | 1 esquema completo (potencia) y 2 fragmentarios en una sola página. | Colección exhaustiva de 5 esquemas completos en 3 páginas dedicadas (Anexos B.1, B.2 y B.3). | Auditoría terminal directa sin dependencia de motores gráficos o navegadores. |
| **Enfoque de la BOM** | Incluía encabezados de "especificación de compra" y comparativas comerciales. | Estrictamente técnica: 209 componentes, 32 CIs y 858 contactos con nomenclatura circuital. | Supresión de cualquier sesgo mercantil; foco 100% en ingeniería de hardware. |
| **Matriz de Pruebas** | Columnas: Escenario, Vector, Comportamiento, Resultado. | Columnas canónicas: Escenario ensayado, Finalidad técnica, Resultado, Evidencia asociada. | Vinculación explícita con scripts de prueba (`test_oracle.py`, `test_netlist.py`). |
| **Aparato Crítico APA 7** | Párrafos introductorios narrativos comentando la norma antes de las referencias. | Presentación inmediata de referencias en dos columnas limpias con sangría francesa. | Supresión de meta-comentarios; formalidad directa de publicación científica. |
| **Extensión de la Obra** | 24 páginas en A4 vertical (con hacinamiento en índice y anexos). | 26 páginas en A4 vertical (distribución holgada, un tema o anexo por página). | Paginación natural sin compresión forzada, preservando el cuerpo Arial 12 pt. |

---

## 2. DETALLE DE MODIFICACIONES POR ÁREA TÉCNICA

### 2.1. Portada y Presentación Académica (Página 01)
- **En V3:** El encabezado mostraba los datos de cátedra, pero el centro visual estaba dominado por un titular de fantasía (*"Del bit al despacho"*), dejando el verdadero título del proyecto en una fuente secundaria pequeña.
- **En V4:** El título oficial de cátedra ocupa el lugar central y preeminente en letras mayúsculas con tipografía Arial en negrita, seguido del desglose de subsistemas digitales y el distintivo formal: `CUADERNO DE INGENIERÍA · EDICIÓN ACADÉMICA V4 DEFINITIVA`. El bloque de autores incluye obligatoriamente los nombres y números de cédula de identidad de Martin Morfe.°. y Martin Alejandro Carballo, junto con la fecha canónica (Caracas, noviembre de 2026).

### 2.2. Índice General y Espaciado Tipográfico (Página 02)
- **En V3:** Al listar 20 capítulos con espaciado vertical amplio en una sola columna, la altura superó los 255 mm útiles, provocando que la línea de folio `02` se insertara antes del capítulo 18, empujando los capítulos 19 y 20 fuera del área visible.
- **En V4:** La estructura se reorganizó en dos columnas balanceadas de 12 ítems cada una. La altura total de la caja de contenido es de 175 mm, garantizando una separación libre de más de 40 mm respecto al folio inferior. Cada ítem refleja exactamente la página real verificada en el PDF final.

### 2.3. Diagramas Técnicos de Circuito y Temporización
- **En V3:** Aunque los diagramas derivados de SVG tenían alta calidad, el grafo de la máquina de estados Moore (`fsm_estados.svg`) compartía página con dos columnas de texto, reduciendo su ancho a unos 80 mm.
- **En V4:** El grafo de estados FSM Moore se colocó a ancho completo de página útil (Página 14), permitiendo distinguir con total nitidez las condiciones de bifurcación (`SEL_VAL ∧ DISP_SEL`, `FIN=1 ∧ TC=0`, `TC=1`, etc.). Se mantuvieron a ancho completo la lámina de 7 bloques (Página 11) y el cronograma de 9 fases secuenciales (Página 16).

### 2.4. Colección de Respaldos ASCII (Anexos B.1, B.2 y B.3)
- **En V3:** La página 23 contenía únicamente el diagrama del driver de potencia y una versión truncada del acondicionamiento.
- **En V4:** Se crearon tres páginas independientes de anexos dedicadas exclusivamente al arte ASCII estructurado con fuente monoespaciada:
  1. *Esquema 1 (Página 23):* Arquitectura funcional general de los 7 bloques interconectados.
  2. *Esquema 2 (Página 23):* Flujo de control lógico, árbol de decisiones y transiciones.
  3. *Esquema 3 (Página 24):* Autómata secuencial síncrono FSM Moore de 5 estados.
  4. *Esquema 4 (Página 24):* Interfaz de conmutación de potencia MOSFET con supresión flyback.
  5. *Esquema 5 (Página 25):* Matriz de interconexión principal y buses de señal punto a punto.

### 2.5. Lista de Materiales (BOM) y Criterio de Selección
- **En V3:** Se conservaban expresiones orientadas a cotización comercial y sugerencias de compra.
- **En V4:** Se depuró todo contenido mercantil. La tabla (Página 18) es un inventario rigurosamente técnico con grupos funcionales, cantidad, tipo de encapsulado, tolerancias y nomenclatura circuital unívoca (U1 a U32, Q0 a Q7, DF0 a DF7, etc.).

### 2.6. Verificación Experimental y Transparencia de Estados
- **En V3:** La tabla de pruebas combinaba estímulos y resultados teóricos de forma genérica.
- **En V4:** La tabla (Página 19) adopta la cuadrícula canónica de 4 columnas (*Escenario*, *Finalidad*, *Resultado*, *Evidencia asociada*). Además, se reitera con total honestidad intelectual el deslinde metodológico: la simulación en netlist y el oráculo booleano están **VERIFICADOS COMPUTACIONALMENTE**, mientras que la réplica interactiva en Proteus ISIS, los planos de taller para maqueta física y el video explicativo se reportan estrictamente como **DOCUMENTADO NO EJECUTADO**.

### 2.7. Bibliografía APA 7 y Aporte de Computación
- **En V3:** Se incluía una explicación sobre las normas APA 7 antes de presentar los libros.
- **En V4:** Se eliminaron las frases introductorias. Las referencias académicas (Floyd, Mano & Ciletti, Roth & Kinney, Sedra & Smith, Tocci) y las hojas de datos oficiales (Texas Instruments, Intersil, Vishay, Diodes Inc, Pololu) se presentan en formato APA 7 directo. En la sección de metodología (Página 05), se ratificó que el aporte de la Ingeniería de la Computación radica en la arquitectura de información, maquetación HTML/CSS, gráficos SVG, scripts de prueba deterministas y control de versiones con Git, sin alusiones narrativas a inteligencia artificial.

---

## 3. CONCLUSIÓN COMPARATIVA

La Versión 4 (V4) supera las limitaciones de maquetación y jerarquía observadas en V3, consolidando un documento que responde a los más altos estándares de rigor docente y calidad editorial para su presentación formal en la Universidad Valle del Momboy.
