# Metodología de integración de competencias de Ingeniería de la Computación

**Texto canónico para el libro técnico.** Al incorporarlo al HTML editorial se omite esta nota de edición. Las referencias a productos que aún se estén construyendo se mantienen como metodología de trabajo, no como resultados experimentales ya comprobados.

## Metodología de trabajo: del conocimiento universitario al desarrollo de una solución integral

Este proyecto se plantea desde una metodología de investigación aplicada, diseño tecnológico y desarrollo interdisciplinario, propia de la formación en **Ingeniería de la Computación de la Universidad Valle del Momboy**. Su propósito trasciende la resolución aislada de un ejercicio de Diseño Lógico: busca convertir conocimientos adquiridos durante la carrera en un producto académico integral, técnicamente fundamentado, organizado, comunicable y susceptible de evaluación y reproducción. La dispensadora automática de golosinas constituye el caso de estudio alrededor del cual convergen la lógica digital, el análisis de sistemas, el modelado de procesos, la representación gráfica y el desarrollo de soluciones digitales de documentación.

### 1. Análisis sistémico y descomposición funcional

El estudio parte de la definición del problema, de sus restricciones y de la relación entre subsistemas. La dispensadora se descompone en etapas de selección, codificación, crédito, multiplexado, autorización, decodificación y accionamiento. Cada etapa se describe mediante entradas, salidas, tablas de verdad, ecuaciones, estados y condiciones de operación. Este método de descomposición, habitual en el análisis y diseño de sistemas computacionales, facilita integrar el conocimiento de electrónica digital en una arquitectura coherente y verificable.

### 2. Modelado formal y desarrollo computacional de apoyo

El comportamiento previsto se expresa a través de álgebra booleana, diagramas de flujo, tablas de transición y máquinas de estados. Los recursos de programación se emplean como apoyo para organizar combinaciones de prueba, contrastar condiciones lógicas y mantener consistencia entre las distintas representaciones. Las comprobaciones automatizadas de un modelo abstracto se diferencian de la simulación electrónica en Proteus ISIS: sirven para revisar propiedades formales, pero no sustituyen el comportamiento eléctrico de los integrados y actuadores reales.

### 3. Ingeniería de la información y publicación digital

La presentación del conocimiento se concibe como parte del trabajo profesional. Por ello, el documento central se estructura en **HTML y CSS**, con diseño editorial de revista tecnológica y salida PDF, en lugar de limitar la comunicación técnica a un procesador de textos. La arquitectura de información contempla navegación por capítulos, jerarquía de contenidos, figuras numeradas, tablas legibles, fuentes citadas bajo normas APA y estilos consistentes para pantalla e impresión. Los diagramas se producen desde representaciones editables —por ejemplo, SVG, Mermaid u otros formatos vectoriales apropiados— y se acompañan de notas explicativas y respaldos textuales o ASCII cuando faciliten la comprensión del sistema.

### 4. Integración de recursos visuales y comunicación tecnológica

Las ilustraciones de componentes, las vistas de la máquina, los esquemas electrónicos y los diagramas de procesos cumplen una función didáctica y no meramente ornamental. Cada recurso visual se selecciona o construye para explicar una función, una relación entre señales, una etapa de montaje o una decisión de diseño. La identidad gráfica se mantiene coherente entre el libro, el tríptico informativo y el material audiovisual, de modo que la comunicación del proyecto responda a criterios de legibilidad, pertinencia técnica y organización de la información.

### 5. Organización de proyecto, reproducibilidad y control de versiones

La documentación y los artefactos se distribuyen en una estructura de archivos que distingue fuentes, modelos, diagramas, código de apoyo, simulación, resultados y material editorial. Se contempla la utilización de **Git y GitHub** para registrar versiones, conservar fuentes modificables y facilitar la continuidad de trabajo entre los integrantes. Los scripts de comprobación de enlaces, figuras, referencias y exportación documental permiten reducir tareas repetitivas y fortalecer la reproducibilidad de la entrega. El uso de estas herramientas se documentará de acuerdo con lo efectivamente ejecutado y verificable en el repositorio.

### 6. Articulación entre el diseño lógico y la evidencia de funcionamiento

La formación en Ingeniería de la Computación permite vincular un modelo abstracto con sus posibles implementaciones. En este proyecto esa articulación se organiza desde la formulación lógica hasta el esquema del circuito, su simulación en Proteus y la integración del prototipo físico. Cada ámbito posee criterios de verificación propios: el modelo computacional contrasta funciones; la simulación comprueba interacciones de circuitos; y el ensayo material examina el despacho y el comportamiento de los actuadores. La documentación conserva esa diferenciación para presentar resultados con precisión académica.

En conjunto, la metodología refleja **la aplicación transversal de competencias de la carrera**. Los estudiantes no solo estudian los circuitos que hacen posible una dispensadora; también diseñan la estructura de información, organizan los recursos de trabajo, utilizan herramientas de desarrollo, formalizan pruebas y construyen una publicación técnica capaz de explicar el sistema. De esta manera, la asignatura de Diseño Lógico se convierte en un espacio de integración entre fundamentos electrónicos y prácticas profesionales contemporáneas de Ingeniería de la Computación.

---

## Instrucciones internas para la edición — no se publican en el libro

- El relato metodológico se centra en **competencias profesionales y producción interdisciplinaria**, no en errores de versiones anteriores, correcciones fallidas ni «lecciones aprendidas».
- Evitar presentar el trabajo como «producto creado por IA». Las herramientas digitales de apoyo no sustituyen la autoría, el criterio ni la responsabilidad de los estudiantes.
- No usar un inventario de software como sustituto de la metodología; explicar para qué sirve cada familia de herramientas dentro del proceso.
- Mantener evidencia y tiempos verbales: diferenciar prácticas ya ejecutadas de Git/GitHub, Proteus, ensayos físicos y video si todavía están pendientes.
- Reservar incidencias de ingeniería y resultados de QA para bitácoras y documentos internos o para las secciones de resultados pertinentes; no transformarlos en la narrativa de este capítulo.
- Mantener la sección de metodología independiente del marco teórico de tres capítulos y del desarrollo de cátedra.
