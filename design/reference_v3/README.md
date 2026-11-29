# UVM · Kit de plantilla editorial V3

Este paquete es una **plantilla de diseño previamente realizada**, no un informe académico ni una simulación. Incluye `plantilla.html`, `plantilla.css`, el SVG conceptual editable `assets/vending-concept.svg`, una muestra PDF y una instrucción de integración para Antigravity, una pauta académica de optimización comunicacional y un protocolo de auditoría técnica profunda.

## Sistema editorial
- A4 vertical; texto principal Arial 12 pt, interlineado 1,15; títulos de escala editorial.
- Sistema cromático: azul petróleo, azul verdoso, blanco cálido y acento ámbar.
- Composiciones reutilizables: cubierta ilustrada, índice independiente, apertura de capítulo, página de objetivos, doble columna, figura principal de página, evidencias fotográficas, tablas y referencias.
- Figuras técnicas en SVG editables con su texto ASCII correspondiente; fotos reales/documentadas en paneles con atribución.
- Citas y referencias APA 7; no afirmar que la maqueta editorial equivale al formato de manuscrito APA (pues el interlineado pedido es 1,15).

## Aporte universitario más allá de la maquetación
`METODOLOGIA_APORTE_INGENIERIA.md` explica por qué el rediseño es una iniciativa adicional de Ingeniería de la Computación: arquitectura de información, HTML/CSS, SVG reproducible, Git, automatización y verificación editorial, siempre subordinados al desarrollo lógico verificado. No implica que el trabajo se haya realizado por una IA ni permite atribuir actividades no probadas.

## Auditoría profunda
`PROTOCOLO_AUDITORIA_FONDO.md` define 18 controles desde pinouts y señales hasta potencia, netlists, pruebas y evidencias académicas. La ejecución de esos controles depende de Antigravity y debe documentarse con hallazgos y artefactos: el kit no certifica el proyecto.

## Importante
**Todos los contenidos son de muestra, no pruebas ni resultados.** La ilustración de portada y el diagrama de arquitectura sirven únicamente para demostrar el formato. Antigravity debe sustituir los contenidos por la versión auditada del libro del proyecto, respetando las fichas técnicas y los archivos del repositorio.

## Integración segura
1. Copiar este directorio al repositorio bajo `design/reference_v3/`, sin reemplazar el libro actual.
2. Seguir `ORDEN_ANTIGRAVITY_V3.md`.
3. Generar `site/libro_v3/` y `dist/libro_tecnico_v3.pdf` como archivos **nuevos**, auditarlos y compararlos con V2.
4. No tocar las fuentes originales, no reescribir historial Git y no ejecutar `git push`.

## Vista previa
Abrir `plantilla.html` en Chromium o `plantilla_muestra.pdf` para visualizar las 9 páginas. No completar estos marcadores de posición con resultados inventados.
