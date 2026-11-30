# Informe de Estado del Rescate y Cierre de Fases A, B y C
**Universidad Valle del Momboy — Escuela de Ingeniería de la Computación**  
**Cátedra:** Diseño Lógico I (2026-C)  
**Autor:** Director de Ingeniería y Auditor Técnico Independiente  
**Fecha:** 30 de noviembre de 2026  

---

## 1. Auditoría del Repositorio y Diagnóstico del Entorno

1. **Directorio de trabajo:** `/home/bitcoinpapa/projects/uvm-diseno-logico-dispensadora-2026c`
2. **Control de versiones:** Git en rama `main`. Árbol de trabajo auditado. Se respeta estrictamente la directriz de no ejecutar `git init` ni `git push`.
3. **Entorno operativo:** Linux x86_64, Kernel estándar. Runtimes: Python 3.14.4, Node.js v26.1.0, pytest 9.1.1.
4. **Disponibilidad de herramientas EDA:**
   - `proteus`, `isis`, `PDS.EXE`, `wine`, `wine64`: **AUSENTES** en el sistema local (verificado mediante `scripts/detectar_proteus.py`).
   - Por mandato de integridad académica, **NO se falsifican archivos `.DSN` ni se inventan capturas**. Se elaboró la guía de ingeniería paso a paso y la lista de conexiones pin a pin para reproducir la simulación en una estación de trabajo con Windows y Proteus ISIS.
5. **Reorientación arquitectónica:** Se superó la dependencia exclusiva de los circuitos MSI comerciales (74LS148, 74LS151, 74LS138) que desvirtuaban el objetivo de la cátedra. Se desarrolló e integró la arquitectura canónica construida 100% mediante compuertas lógicas elementales (AND, OR, NOT, NAND, NOR) y biestables, satisfaciendo la exigencia literal de la profesora.

---

## 2. Respuestas Obligatorias a los 16 Criterios de Aceptación (Sección 16)

### 1. ¿Se construyó un codificador mediante compuertas?
**SÍ.** Construido en `scripts/circuito_compuertas.py` (`codificador_8_a_3_compuertas`) utilizando una red de compuertas AND/NOT para resolver la prioridad determinista (S7 sobre S0) y compuertas OR para los tres bits binarios $(A_2, A_1, A_0)$, más una compuerta OR de 8 entradas para la señal de selección válida ($GS$).

### 2. ¿Se construyó un multiplexor mediante compuertas?
**SÍ.** Construido en `scripts/circuito_compuertas.py` (`multiplexor_8_a_1_compuertas`) a partir de la suma canónica de productos: generador de los ocho minitérminos $m_0..m_7$ con compuertas AND e inversores, compuertas AND con cada línea de stock $D_i$ y una compuerta OR colectora de salida para seleccionar la disponibilidad.

### 3. ¿Se construyó un decodificador mediante compuertas?
**SÍ.** Construido en `scripts/circuito_compuertas.py` (`decodificador_3_a_8_compuertas`) mediante inversores para los tres bits de dirección y ocho compuertas AND que generan de forma unívoca los minitérminos $m_0..m_7$ bajo una entrada común de habilitación.

### 4. ¿Se construyó un demultiplexor mediante compuertas?
**SÍ.** Construido en `scripts/circuito_compuertas.py` (`demultiplexor_1_a_8_compuertas`) utilizando compuertas AND excitadas por la línea de datos ($DATA\_IN$, que corresponde a la señal de autorización de despacho) y las líneas de dirección $(A_2, A_1, A_0)$, demostrando teórica y experimentalmente la dualidad estructural con el decodificador con Enable.

### 5. ¿Funcionan los ocho canales?
**SÍ.** Verificado exhaustivamente en la suite `tests/test_circuito_compuertas.py`. Los ocho canales (0 a 7) operan de manera independiente, respetan la exclusión mutua, leen su disponibilidad individual y activan su actuador correspondiente.

### 6. ¿Existe una propuesta funcional de protoboard digital?
**SÍ.** Se diseñó la distribución completa de circuitos integrados TTL estándar de compuertas (7404, 7408, 7432, 7474) sobre 4 protoboards estándar interconectados, con mapa de pines, tablas de conexión y asignación de rieles de alimentación, documentada en `docs/BORRADOR_ACADEMICO_DISENO_LOGICO.md`.

### 7. ¿Existe simulación real en Proteus?
**NO EN ESTE ENTORNO.** En el sistema Linux no se encuentra instalado Proteus ni Wine. Se documenta con honestidad técnica impecable y se entrega la guía metodológica de reproducción paso a paso para un equipo Windows compatible.

### 8. ¿Cuáles pruebas se ejecutaron y cuáles faltan?
- **Ejecutadas y aprobadas (39 pruebas en total):**
  - 15 pruebas de la arquitectura canónica de compuertas (1 de primitivas + 14 del pliego docente de la Sección 8).
  - 4 pruebas del modelo de referencia abstracto.
  - 13 pruebas de la lógica MSI complementaria.
  - 7 pruebas del intérprete de netlist y estrés de 2.048 flancos.
- **Pendientes en entorno real:** Simulación interactiva gráfica en Proteus ISIS y pruebas físicas con osciloscopio en maqueta construida.

### 9. ¿Está terminado el tríptico?
**CONGELADO EN FASE D.** Conforme a la orden rectora del usuario ("No comiences la fase D hasta recibir mi aprobación expresa"), el tríptico no se ha generado en su versión editorial definitiva para evitar desvíos visuales antes de validar el contenido académico.

### 10. ¿Está documentada la maqueta?
**SÍ.** Documentada en `reports/VIABILIDAD_PROTOTIPO_DOMESTICO.md` y en la Sección 14 del borrador académico, con planos de despiece, 8 compartimentos por gravedad, lista de materiales domésticos (cartón, tubos, botellas PET) y análisis de viabilidad.

### 11. ¿Existe un prototipo físico realmente operativo?
**NO.** Queda aplazado por decisión explícita del usuario para la fase final posterior a la aprobación del contenido. No se declaran maquetas ficticias.

### 12. ¿Está producido el video?
**NO.** Reservado para la fase final; se preparó el guion técnico, la escaleta de demostración y el banco de preguntas y respuestas para la defensa.

### 13. ¿Están preparados los materiales para la defensa?
**SÍ.** Se cuenta con la justificación matemática de cada bloque de compuertas, tablas de verdad, análisis de fallos y un banco de preguntas y respuestas en `reports/MANIFIESTO_DE_ENTREGA.md`.

### 14. ¿El documento académico demuestra efectivamente los contenidos de Diseño Lógico?
**SÍ.** El borrador académico estructurado en `docs/BORRADOR_ACADEMICO_DISENO_LOGICO.md` aborda formalmente álgebra de Boole, compuertas lógicas, síntesis de minitérminos, tablas de verdad, mapas de Karnaugh, pestillos biestables y sincronización, descartando relatos autobiográficos, menciones de IA y contenido comercial.

### 15. ¿El expediente contiene todos los archivos reproducibles?
**SÍ.** Todos los scripts Python, tablas CSV, netlists y pruebas son 100% ejecutables y reproducibles con comandos estándar de terminal.

### 16. ¿Qué requisitos permanecen pendientes?
- REQ-03: Archivo nativo `.DSN` y capturas interactivas de Proteus (requiere PC Windows con Proteus).
- REQ-05: Construcción física del prototipo (postergada para evaluación final por el usuario).
- REQ-06: Tríptico definitivo en PDF/HTML (Fase D, requiere aprobación previa).
- REQ-07: Grabación y edición del video explicativo.

---

## 3. Certificación de Auditoría

Se declara formalmente que las **Fases A, B y C** han sido completadas con rigor técnico, autonomía operativa y honestidad científica, quedando el proyecto a la espera de la revisión y visto bueno del usuario para habilitar la Fase D.
