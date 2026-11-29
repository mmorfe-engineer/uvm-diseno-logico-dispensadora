# UNIVERSIDAD VALLE DEL MOMBOY
## FACULTAD DE INGENIERÍA — ESCUELA DE INGENIERÍA DE LA COMPUTACIÓN
### CÁTEDRA: DISEÑO LÓGICO I — PERÍODO ACADÉMICO 2026-C
---
# INFORME DE AUDITORÍA DE FONDO PRE-V4
## EVALUACIÓN EXHAUSTIVA DE LA VERSIÓN 3 (V3) Y PLAN DE ACCIÓN PARA LA RECONSTRUCCIÓN EDITORIAL Y TÉCNICA DEFINITIVA (V4)

**Fecha de evaluación:** 28 de noviembre de 2026  
**Autores del proyecto:** Martin Morfe.°. (C.I. 8.263.711) y Martin Alejandro Carballo (C.I. 30.539.018)  
**Objeto auditado:** site/libro_v3/, dist/libro_tecnico_v3.pdf, dist/libro_publico_v3.pdf, scripts/v3/  
**Referencia normativa:** Directriz Única V4, Pliego de Especificaciones de Cátedra UVM 2026-C y Kit Editorial Reforzado V3.

---

## 1. RESUMEN EJECUTIVO DEL ESTADO DE V3

La Versión 3 (V3) representó un avance técnico significativo al resolver las no conformidades técnicas previas (clasificación correcta del diodo 1N4007 como rectificador estándar de silicio para protección flyback, distinción entre 209 componentes físicos y 32 circuitos integrados con 858 contactos de soldadura, y adopción del formato A4 vertical con tipografía Arial).

Sin embargo, una inspección forense minuciosa de los archivos renderizados (dist/libro_tecnico_v3.pdf) frente a la Directriz Única V4 revela no conformidades editoriales y estructurales críticas que exigen una reconstrucción integral bajo la nueva edición V4:

1. Colisión de maquetación en el Índice (Página 02): La lista de 20 capítulos en una sola columna vertical excedió la altura útil de la caja de impresión A4 (255 mm). Como consecuencia directa, los capítulos finales (19: Referencias y 20: Anexos) desbordaron la página, quedando superpuestos con la línea de corte y empujando el folio institucional fuera de su posición canónica.
2. Jerarquía del Título en Portada (Página 01): Aunque se incluyeron los nombres y cédulas requeridos, el lema periodístico "Del bit al despacho" subordinó visualmente al título formal y académico del proyecto (Diseño, implementación y verificación de una dispensadora automática de ocho golosinas mediante circuitos lógicos combinacionales y secuenciales TTL), reduciendo la formalidad exigida por la cátedra.
3. Escala y Legibilidad de Diagramas Técnicos: Diagramas de alta complejidad secuencial, como el autómata FSM de cinco estados (fsm_estados.svg) y la interfaz del driver MOSFET (etapa_potencia.svg), fueron confinados a columnas estrechas de 80 mm en diseño dividido (.split), reduciendo el tamaño de sus etiquetas textuales e impidiendo su lectura a escala de estudio.
4. Colección Insuficiente de Respaldos ASCII: En V3 (Página 23) únicamente se incluyó un esquema ASCII completo (driver de potencia) y fragmentos truncados, omitiendo los diagramas de arquitectura general, flujo de control, autómata FSM y conexionado principal requeridos por la cátedra.
5. Persistencia de Sesgo Comercial en BOM: La cabecera y el pie de la lista de materiales (Página 18) conservaron menciones a "Especificación de compra", apartándose del carácter estrictamente técnico de una publicación de ingeniería digital.
6. Meta-comentarios en Bibliografía (Página 21): Se mantuvieron párrafos introductorios narrativos que comentaban las normas APA 7 en lugar de presentar directamente el aparato crítico de fuentes académicas y hojas de datos.
7. Estructura de la Tabla de Pruebas (Página 19): Aunque rigurosa en su contenido, las columnas de la tabla de verificación no se correspondían con el esquema canónico exigido en V4: Escenario ensayado, Finalidad, Resultado y Evidencia asociada.

---

## 2. MATRIZ DETALLADA DE AUDITORÍA PRE-V4 POR COMPONENTE

| Control | Elemento Auditado | Estado en V3 | Diagnóstico Crítico | Acción Requerida en V4 |
| :---: | :--- | :---: | :--- | :--- |
| **C01** | **Portada (Página 01)** | Parcial | Nombres y C.I. presentes, pero título académico relegado a subtítulo secundario; predominio de lema no formal. | Jerarquizar el título académico completo en tipografía formal visible; mantener autores, C.I., UVM, cátedra, fecha y arte conceptual. |
| **C02** | **Índice General (Página 02)** | No Conforme | Desbordamiento vertical de 20 ítems en una columna; corte de capítulos finales y superposición con el folio. | Reestructurar a maquetación en dos columnas equilibradas (.col2), garantizando holgura de >35 mm respecto al folio. |
| **C03** | **Cuerpo Tipográfico** | Parcial | Estilos base en Arial 12 pt, pero con variaciones locales en interlineados y paddings para forzar encaje de bloques. | Estandarizar estrictamente Arial 12 pt con interlineado 1,15 en todo el cuerpo; variaciones reservadas a tablas, notas y código. |
| **C04** | **Lámina de Arquitectura (Página 11)** | Conforme | Ocupa el ancho útil; alta calidad vectorial; nota técnica adecuada. | Conservar escala amplia a todo lo ancho de página e incorporar nota explicativa rigurosa (~100 palabras). |
| **C05** | **Grafo FSM Moore (Página 14)** | No Conforme | Confinado a media página (80 mm de ancho); etiquetas de transición reducidas y de difícil lectura. | Rediseñar la página para que el diagrama FSM use escala ampliada y ancho completo legible sin compresión. |
| **C06** | **Driver de Potencia (Página 15)** | Parcial | Diagrama esquemático en columna reducida; detalles de compuerta y lazo inductivo compactados. | Ampliar la figura esquemática a escala de estudio con anotaciones de polarización claras (1,2 kΩ, 100 kΩ, 1N4007). |
| **C07** | **Cronograma de Tiempos (Página 16)** | Conforme | Ancho completo; fases T0 a T9 plenamente identificadas. | Mantener a ancho de página completo, verificando sincronización exacta con las 5 fases de la FSM. |
| **C08** | **Respaldos en Arte ASCII** | No Conforme | Solo 1 esquema completo y 2 parciales en una sola página. | Integrar la colección completa de 5 esquemas ASCII (Arquitectura, Flujo, FSM, Potencia e Interconexión) en páginas dedicadas. |
| **C09** | **Contenido Fotográfico** | Conforme | 5 fotografías reales y pertinentes (máquina, frontal, espirales, sensor, integrados) con leyendas técnicas. | Mantener el banco fotográfico auténtico con pies de figura didácticos que expliquen la interacción electromecánica. |
| **C10** | **Resumen de Pruebas (Página 19)** | Parcial | Matriz existente pero con columnas no alineadas al pliego V4. | Adaptar columnas a: Escenario ensayado, Finalidad técnica, Resultado obtenido y Evidencia documental asociada. |
| **C11** | **Transparencia de Estados** | Conforme | Deslinde honesto explícito en Proteus, Maqueta y Video. | Ratificar las etiquetas canónicas: DOCUMENTADO NO EJECUTADO en Proteus, montaje de taller y producción audiovisual. |
| **C12** | **Lista de Materiales (Página 18)** | Parcial | 209 componentes y 32 CIs exactos, pero con rótulos de compra y comparativas accesorias. | Depurar todo sesgo comercial; titular como Lista Técnica Consolidada de Componentes (BOM) con parámetros eléctricos. |
| **C13** | **Aparato Crítico APA 7 (Página 21)** | No Conforme | Presencia de párrafos meta-explicativos comentando la norma antes de las referencias. | Eliminar preámbulos; presentar de inmediato las referencias en sangría francesa rigurosa bajo norma APA 7. |
| **C14** | **Aporte en Computación (Página 05)** | Conforme | Enfoque centrado en arquitectura de información, HTML/CSS, SVG, Git y reproducibilidad. | Reforzar la distinción secuencial: primero diseño lógico y luego ingeniería de documentación, sin narrativa de IA. |
| **C15** | **Paginación y Extensión Total** | Parcial | 24 páginas en V3, con hacinamiento en anexos y desbordamiento en índice. | Expandir a 26 páginas limpias e independientes, permitiendo que cada anexo y esquema técnico respire con holgura. |

---

## 3. ESPECIFICACIÓN DEL PLAN DE RECONSTRUCCIÓN V4

### 3.1. Reestructuración de Páginas (Edición de 26 Páginas)
Para erradicar definitivamente cualquier colisión de maquetación y albergar la colección completa de 5 esquemas ASCII legibles, la edición V4 se estructura en 26 páginas independientes:

1. **Página 01:** Portada Académica Formal (Título canónico destacado, autores con C.I., UVM, cátedra, fecha y arte conceptual).
2. **Página 02:** Índice General de la Obra (Maquetación en 2 columnas, 24 ítems equilibrados, holgura de >35 mm sobre el folio).
3. **Página 03:** Capítulo 01 — Introducción y Planteamiento del Problema (Deslinde metodológico, foto real de dispensadora).
4. **Página 04:** Capítulo 02 — Objetivos de Ingeniería (General y 3 específicos, diagrama conceptual de flujo de señal).
5. **Página 05:** Capítulo 03 — Metodología Integrada y Aporte de Computación (Estructuración, HTML/CSS, SVG, Git, QA).
6. **Página 06:** Capítulo 04 — Marco Teórico I: Lógica Combinacional (Codificador 74LS148, multiplexor 74LS151, decodificador 74LS138, foto de CIs).
7. **Página 07:** Capítulo 05 — Marco Teórico II: Lógica Secuencial (Biestable 74LS74A, cerrojo 74HCT273, temporizador TLC555 y contadores 74LS163A).
8. **Página 08:** Capítulo 06 — Marco Teórico III: Familias Lógicas e Interfaz (LS vs. HCT, márgenes de ruido, MOSFET IRLZ44N y flyback 1N4007).
9. **Página 09:** Capítulo 07 — Desarrollo de Cátedra I: Deducción Booleana (Ecuaciones de dirección, mapas de Karnaugh para A2, A1, A0).
10. **Página 10:** Capítulo 08 — Desarrollo de Cátedra II: Demultiplexado y Stock (Equivalencia con compuertas y evaluación con 74LS151).
11. **Página 11:** Capítulo 09 — Arquitectura General del Sistema (Lámina técnica de 7 bloques a página completa con nota descriptiva de 100 palabras).
12. **Página 12:** Capítulo 10 — Bloques 1, 2 y 3: Entrada, Prioridad y Existencias (Red RC 22 ms, 74LS148 y 74LS151).
13. **Página 13:** Capítulo 11 — Bloques 4 y 5: Crédito Síncrono y Cerrojo de Dirección (74LS74A y 74HCT273/157).
14. **Página 14:** Capítulo 12 — Bloque 6: Control Secuencial FSM y Temporización (Grafo Moore a escala legible, cálculo TLC555 y timeout 2,56 s).
15. **Página 15:** Capítulo 13 — Bloque 7: Etapa de Potencia y Actuadores (Esquema de driver a ancho legible, diodos flyback, foto de espirales).
16. **Página 16:** Capítulo 14 — Cronograma de Tiempos de Transacción (Diagrama temporal integral de 9 fases a página completa).
17. **Página 17:** Capítulo 15 — Diseño Físico y Gabinete Mecánico (Plano isométrico, acoples helicoidales, sensor óptico y foto de panel frontal).
18. **Página 18:** Capítulo 16 — Lista Técnica Consolidada de Materiales (BOM de 209 componentes, 32 CIs y 858 contactos, estrictamente técnica).
19. **Página 19:** Capítulo 17 — Resumen de Pruebas y Validación (Tabla formal con escenarios, finalidad, resultado y evidencia; deslinde honesto).
20. **Página 20:** Capítulo 18 — Análisis Técnico y Conclusiones (Evaluación formativa, robustez del hardware, balance de ingeniería).
21. **Página 21:** Capítulo 19 — Referencias Bibliográficas (Aparato crítico directo bajo norma APA 7ma edición, sin preámbulos).
22. **Página 22:** Anexo A — Distribución de Pines de Circuitos Integrados TTL (Diagramas pinout DIP-16 y DIP-14 con referencias funcionales).
23. **Página 23:** Anexo B.1 — Colección de Esquemas ASCII: Arquitectura General de 7 Bloques y Flujo de Control Decisional.
24. **Página 24:** Anexo B.2 — Colección de Esquemas ASCII: Autómata Secuencial FSM e Interfaz de Potencia por Canal con Flyback.
25. **Página 25:** Anexo B.3 — Colección de Esquemas ASCII: Matriz de Interconexión Principal y Buses de Señal Punto a Punto.
26. **Página 26:** Anexo C — Protocolo de Laboratorio en Banco y Resumen de Vectores de Ensayo (Procedimiento escalonado e instrumentación).

---

## 4. CRITERIOS DE ACEPTACIÓN PARA EL CIERRE DE V4

1. Compilación exitosa del sitio HTML en site/libro_v4/ con hojas de estilo optimizadas.
2. Generación de dist/libro_tecnico_v4.pdf y dist/libro_publico_v4.pdf con tipografía Arial 100% embebida y formato A4 vertical exacto (26 páginas).
3. Anonimización estricta y verificada en libro_publico_v4.pdf.
4. Inspección visual rasterizada (reports/hoja_contacto_libro_v4.png y dist/preview_v4.png) que certifique cero colisiones en índice, títulos y folios.
5. Inclusión íntegra de los 5 esquemas ASCII con formato monoespaciado alineado y legible.
6. Aprobación al 100% de la suite de control de calidad scripts/qa_all.sh cubriendo las tres versiones (V2, V3 y V4).
7. Empaquetado consolidado en dist/ENTREGA_UVM_2026C_DISPENSADORA.zip y actualización del manifiesto dist/ENTREGA_MANIFEST.json.
8. Registro de cambios formal en Git local sobre la rama main sin operaciones de push.

---
*Fin del informe de auditoría previa V4 — Conforme para ejecución inmediata.*
