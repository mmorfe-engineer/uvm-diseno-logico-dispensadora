# Plan técnico de ejecución: línea base canónica

## Objetivo
Construir desde este repositorio un proyecto final de Diseño Lógico I más sólido y profundo que el anteproyecto, sin confundir diseño conceptual, simulación, ensayo y construcción física.

## Etapas y controles de salida

| Etapa | Trabajo | Evidencia necesaria |
| --- | --- | --- |
| 00. Auditoría | Releer 7 páginas, figuras, pliego y datasheets, fijar arquitectura y el orden de bits | `docs/AUDITORIA_TECNICA.md`, matriz de trazabilidad revisada |
| 01. Subsistemas | Codificador, MUX, memoria, FSM, decodificador y potencia, sin depender de gráficos generativos | Tablas, ecuaciones, pinouts, SVG/ASCII, pruebas independientes |
| 02. Integración | Conservar la selección durante despacho, prevención de doble venta, temporización y reset | Circuito revisado por señal y simulación si Proteus está disponible |
| 03. Maqueta | Validar primero un canal físico y luego ocho, con alimentación/seguridad | Fotografías auténticas, mediciones, video y registro de ensayos |
| 04. Libro | Desarrollo de cátedra exhaustivo, 3 capítulos de teoría, bibliografía APA, metodología de la carrera | `site/`, PDF A4 vertical, QA visual de cada página |
| 05. Publicación académica | Tríptico en seis paneles y guion para defensa / video | PDF, fuente editable, enlaces y materiales sustentados |
| 06. Cierre | Conciliar pliego → implementación → evidencia | QA y manifiesto final; commit trazable |

## Reglas inviolables
- El primer commit preserva las fuentes originales y **no representa la entrega final**.
- No declarar diseño listo para fabricar mientras falten especificación de sensores, alimentación, corriente de actuadores, temporización, estado OCUPADO y pinouts completos.
- La consigna menciona funciones formadas por compuertas. Demostrar equivalencias a nivel de AND/OR/NOT además de utilizar circuitos TTL integrados.
- Todo componente gráfico con señales debe comprobarse contra la fuente electrónica; imágenes de referencia no son evidencia de circuito construido.
- El diseño no se considera aprobado sin ensayos funcionales reales y documentación de fallas/éxitos en QA interno.

## Git
`main` inicia con los insumos. Commits siguientes separados por objetivos, cada uno con descripción y prueba pertinente. Repositorio remoto GitHub **ya creado y público** (`mmorfe-engineer/uvm-diseno-logico-dispensadora`); Git local configurado con origin, pendiente de publicación hasta decidir el tratamiento de cédulas visibles en los originales.
