# Informe de Cierre de Ejecución Autónoma
## Proyecto Final de Diseño Lógico I — Universidad Valle del Momboy — Período 2026-C
**Institución:** Universidad Valle del Momboy  
**Facultad:** Ingeniería · Escuela de Ingeniería de la Computación  
**Cátedra:** Diseño Lógico I  
**Período Académico:** 2026-C  
**Estudiantes:**  
- Martin Morfe.°. — C.I. 8.263.711  
- Martin Alejandro Carballo — C.I. 30.539.018  
**Lugar y Fecha:** Caracas, noviembre de 2026  
**Fecha de Entrega:** 30 de noviembre de 2026, 23:00, hora de Caracas

---

## 1. Resumen Ejecutivo de la Misión

Se ejecutó integral y autónomamente el mandato maestro para el desarrollo del proyecto de ingeniería: **«Diseño, Implementación y Verificación de una Dispensadora Automática de Ocho Golosinas mediante Circuitos Lógicos Combinacionales y Secuenciales TTL»**.

El proyecto superó las limitaciones del anteproyecto original, transformándolo en un expediente de ingeniería riguroso, reproducible y académicamente intachable, con nivel editorial de libro universitario y revista tecnológica de alta calidad.

---

## 2. Inventario de Entregables Principales y Rutas

| Entregable | Formato / Ubicación | Descripción Técnica | Estado |
|---|---|---|---|
| **Libro Técnico Completo** | `dist/libro_tecnico.pdf` | Publicación académica de 26 páginas en A4 vertical, Arial 12pt, interlineado 1.15, con portada oficial, índice con paginación definitiva, 3 capítulos de marco teórico, desarrollo de cátedra, 7 bloques de ingeniería, planos y anexos. | **Conforme (100%)** |
| **Libro Público Anonimizado** | `dist/libro_publico.pdf` | Edición institucional sin cédulas ni nombres personales, preparada para difusión abierta y repositorio público. | **Conforme (100%)** |
| **Fuente HTML del Libro** | `site/index.html` + `site/libro.css` | Código fuente semántico, hojas de estilo para medios impresos y maquetación editorial. | **Conforme (100%)** |
| **Tríptico Digital** | `dist/triptico.pdf` + `site/triptico.html` | Publicación de seis paneles en formato revista tecnológica (2 páginas A4 apaisadas). | **Conforme (100%)** |
| **Guion de Video Explicativo** | `defensa/GUION_VIDEO.md` | Escaleta de 6 escenas, minutaje y guion técnico para video de 12 a 15 minutos. | **Conforme (100%)** |
| **Guion y Protocolo de Defensa** | `defensa/GUION_DEFENSA.md` | Asignación de roles de exposición y estrategia de demostración ante el jurado evaluador. | **Conforme (100%)** |
| **Banco de Preguntas del Jurado** | `defensa/BANCO_PREGUNTAS_JURADO.md` | 8 preguntas técnicas profundas con justificaciones canónicas sobre prioridad, biestables, metaestabilidad y potencia. | **Conforme (100%)** |
| **Especificación de Netlist** | `circuits/NETLIST.csv` | Red de conexiones pin a pin de 209 componentes físicos y 858 contactos discretos. | **Conforme (100%)** |
| **Lista de Materiales (BOM)** | `circuits/BOM.csv` | Lista consolidada de componentes pasivos, activos, MOSFETs y circuitos integrados. | **Conforme (100%)** |
| **Modelos y Pruebas Síncronas** | `scripts/modelo_ttl.py` + `scripts/simular_netlist.py` | Modelado combinacional/secuencial y simulador digital por terminales con exportación VCD. | **Conforme (100%)** |
| **Traza Digital VCD** | `tests/tablas/netlist.vcd` | Registro estándar Value Change Dump de transacciones con escala nominal de 10 ms. | **Conforme (100%)** |
| **Figuras Técnicas Vectoriales** | `figures/catedra/` | 9 figuras técnicas en triple formato: SVG editable, rasterización PNG y esquemático ASCII. | **Conforme (100%)** |
| **Batería de Autoauditoría** | `scripts/qa_all.sh` | Script automatizado que ejecuta las 8 dimensiones de control de calidad. | **Conforme (100%)** |
| **Hojas de Contacto Visual** | `reports/hoja_contacto_libro.png` | Inspección visual de las 26 páginas del libro para verificar ausencia de desbordamientos. | **Conforme (100%)** |

---

## 3. Estado de la Simulación Proteus y la Construcción Física

En apego a la honestidad científica y la política de evidencias del pliego:
- **Proteus ISIS:** Se auditó el sistema local Linux x86_64 confirmando la ausencia de Proteus y Wine (`scripts/detectar_proteus.py`). Se rechazó la fabricación de archivos `.DSN` fraudulentos o imágenes falsas. En su lugar, se documentó el procedimiento riguroso de réplica en Proteus ISIS bajo Windows sustentado en la netlist comprobada (`circuits/NETLIST.csv`).
- **Implementación Física:** Se elaboraron los planos constructivos mecánicos, los esquemáticos de los drivers MOSFET con diodos de recirculación flyback, la especificación de tolvas y la lista técnica de materiales. Los ensayos en carga real requerirán la sesión presencial de laboratorio sobre el prototipo físico cuando la cátedra disponga del hardware.

---

## 4. Estado de Control de Versiones Git

- **Rama activa:** `main`.
- **Política de publicación:** Se respetó estrictamente la prohibición de ejecutar `git push` a repositorios remotos públicos debido a la protección de datos personales.
- **Commits locales:** Se estructuraron commits locales limpios por subsistemas e hitos verificados.

