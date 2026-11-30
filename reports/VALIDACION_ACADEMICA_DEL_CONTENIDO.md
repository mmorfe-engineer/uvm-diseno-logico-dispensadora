# Dictamen de Validación Académica y Técnica del Contenido (Fases B y C)
**Universidad Valle del Momboy — Escuela de Ingeniería de la Computación**  
**Cátedra:** Diseño Lógico I (2026-C)  
**Evaluador:** Auditor Técnico y Académico Independiente  
**Fecha:** 30 de noviembre de 2026  
**Documento Auditado:** Borrador Académico de Diseño Lógico I (`docs/BORRADOR_ACADEMICO_DISENO_LOGICO.md`)  

---

## 1. Veredicto General de la Auditoría

> **ESTADO DE LA VALIDACIÓN: REVISADO Y PRESENTADO PARA REVISIÓN DEL USUARIO.**  
> *(Por mandato de la adenda rectora, este dictamen NO declara unilateralmente 'Aprobado' el contenido; formula la evaluación técnica para someterla a la decisión soberana del estudiante y usuario).*

Se constata un cambio cualitativo fundamental respecto a versiones previas:
1. **Foco temático 100% en la materia:** Se eliminaron las distracciones sobre diagramación tipo revista antes de tiempo, las justificaciones de compras y la dependencia de 30 chips MSI complejos.
2. **Centralidad de las compuertas:** Se construyeron e integraron las funciones clave (codificador con prioridad, multiplexor de minitérminos, decodificador 3:8 y demultiplexor con dato) mediante compuertas lógicas elementales (NOT, AND, OR, NAND, NOR) y biestables.
3. **Consistencia matemática total:** Todas las tablas de verdad coinciden algebraicamente con sus expresiones booleanas y con los resultados del oráculo de pruebas en Python.

---

## 2. Auditoría Sección por Sección del Borrador Académico

A continuación se audita cada sección aplicando el filtro canónico:
**QUÉ EXPLICA → QUÉ REQUISITO SATISFACE → QUÉ APRENDIZAJE DEMUESTRA → QUÉ EVIDENCIA LA RESPALDA.**

---

### Sección 1: Portada y Datos Institucionales
- **Qué explica:** Identificación formal de la Universidad Valle del Momboy, Facultad de Ingeniería, Escuela de Ingeniería de la Computación, la cátedra Diseño Lógico I, el período 2026-C y los nombres y cédulas exactas de los estudiantes (Martin Morfe.°. C.I. 8.263.711 y Martin Alejandro Carballo C.I. 30.539.018).
- **Qué requisito satisface:** Formalidad académica universitaria y pliego docente.
- **Qué aprendizaje demuestra:** Presentación rigurosa de informes técnicos de ingeniería.
- **Qué evidencia la respalda:** Cotejo con los datos oficiales suministrados por el usuario.
- **Dictamen:** CONFORME.

---

### Sección 2: Introducción y Contexto del Proyecto
- **Qué explica:** El problema del diseño de máquinas expendedoras automáticas como un caso canónico de sistemas digitales combinacionales y secuenciales discretos sin microcontroladores.
- **Qué requisito satisface:** Justificación del proyecto y vinculación con la ingeniería de computación.
- **Qué aprendizaje demuestra:** Capacidad de contextualizar problemas reales en modelos de lógica digital.
- **Qué evidencia la respalda:** Texto estructurado en el borrador académico.
- **Dictamen:** CONFORME.

---

### Sección 3: Objetivos del Proyecto (General y Específicos)
- **Qué explica:** 
  - *Objetivo General:* Diseñar e implementar una máquina dispensadora de ocho golosinas mediante funciones combinacionales y secuenciales construidas a nivel de compuertas lógicas.
  - *Objetivo Específico 1:* Sintetizar mediante álgebra de Boole y compuertas lógicas elementales los módulos de codificación con prioridad, multiplexación, decodificación y demultiplexación de 8 canales.
  - *Objetivo Específico 2:* Diseñar la lógica secuencial discreta con biestables para el control de crédito, autorización y enclavamiento de selección.
  - *Objetivo Específico 3:* Validar el sistema mediante pruebas formales en simulación digital y definir la especificación constructiva para protoboard y maqueta física.
- **Qué requisito satisface:** Sección 10 del prompt maestro ("Objetivo general y tres específicos, alineados con el nuevo pliego").
- **Qué aprendizaje demuestra:** Definición clara de alcance y metodología ingenieril según el contenido programático.
- **Qué evidencia la respalda:** Objetivos explícitamente reflejados en el código y pruebas.
- **Dictamen:** CONFORME.

---

### Sección 4: Marco Teórico y Fundamentos de Lógica Digital
- **Qué explica:** Postulados de Huntington, teoremas de De Morgan, formas canónicas (Suma de Productos y Producto de Sumas), compuertas primitivas (NOT, AND, OR, NAND, NOR) y análisis de mapas de Karnaugh.
- **Qué requisito satisface:** Contenido programático de Diseño Lógico I.
- **Qué aprendizaje demuestra:** Fundamentación matemática formal de la síntesis combinacional.
- **Qué evidencia la respalda:** `tests/test_circuito_compuertas.py` (clase `TestCompuertasElementales`).
- **Dictamen:** CONFORME.

---

### Sección 5: Codificador de Ocho Entradas a Tres Bits por Compuertas
- **Qué explica:** Deducción formal del codificador 8:3. Análisis de pulsaciones concurrentes mediante red de prioridad hacia el mayor índice ($P_7..P_0$), derivación de ecuaciones para $A_2, A_1, A_0$ y generación de la señal de validez $GS$ para evitar indeterminación con $000$.
- **Qué requisito satisface:** Núcleo del Pliego Docente (Requisito A).
- **Qué aprendizaje demuestra:** Diseño de codificadores combinacionales y manejo de ambigüedad en entradas asíncronas.
- **Qué evidencia la respalda:** `tests/tablas/tabla_codificador_compuertas.csv` y casos de prueba 1, 2, 3 y 4 aprobados.
- **Dictamen:** CONFORME.

---

### Sección 6: Multiplexor de Ocho Entradas a Una Salida por Compuertas
- **Qué explica:** Selección de una de las ocho líneas de existencia de producto ($D_0..D_7$) en función del código de dirección $(A_2, A_1, A_0)$ usando compuertas AND para minitérminos y una compuerta OR colectora.
- **Qué requisito satisface:** Núcleo del Pliego Docente (Requisito B).
- **Qué aprendizaje demuestra:** Mapeo de selectores de datos mediante lógica combinacional pura.
- **Qué evidencia la respalda:** `tests/tablas/tabla_multiplexor_compuertas.csv` y caso de prueba 5 aprobado.
- **Dictamen:** CONFORME.

---

### Sección 7: Decodificador de Tres Bits a Ocho Salidas por Compuertas
- **Qué explica:** Generación de los ocho minitérminos mutuamente excluyentes $m_0..m_7$ a partir de tres entradas de dirección y una señal de Enable mediante inversores y compuertas AND.
- **Qué requisito satisface:** Núcleo del Pliego Docente (Requisito C).
- **Qué aprendizaje demuestra:** Síntesis y expansión de direcciones en canales de salida discretos.
- **Qué evidencia la respalda:** `tests/tablas/tabla_decodificador_compuertas.csv` y caso de prueba 7 aprobado.
- **Dictamen:** CONFORME.

---

### Sección 8: Demultiplexor de Una Entrada a Ocho Salidas por Compuertas
- **Qué explica:** Distribución de una señal de habilitación/dato ($DATA\_IN$) hacia una sola de ocho líneas de salida bajo control de dirección. Se demuestra la identidad estructural con el decodificador con Enable.
- **Qué requisito satisface:** Núcleo del Pliego Docente (Requisito D).
- **Qué aprendizaje demuestra:** Comprensión profunda de la dualidad funcional decodificador-demultiplexor.
- **Qué evidencia la respalda:** `tests/tablas/tabla_demultiplexor_compuertas.csv` y caso de prueba 6 aprobado.
- **Dictamen:** CONFORME.

---

### Sección 9: Control Secuencial de Crédito y Autorización
- **Qué explica:** Biestables latch SR con compuertas NOR realimentadas para almacenar crédito tras detección de moneda, ecuación combinacional de autorización ($AUTORIZACION = CREDITO \land GS \land DISP \land \overline{DESPACHO}$), registro de dirección inmutable de 3 bits y borrado automático por sensor FIN o RESET.
- **Qué requisito satisface:** Núcleo del Pliego Docente (Requisito E).
- **Qué aprendizaje demuestra:** Diseño de máquinas secuenciales discretas con compuertas y latches, preservación de estado e inmunidad a rebotes.
- **Qué evidencia la respalda:** Casos de prueba 8, 9, 10, 12 y 13 aprobados.
- **Dictamen:** CONFORME.

---

### Sección 10: Salidas de Dispensación e Interfaz de Potencia
- **Qué explica:** Diferenciación fundamental entre señal lógica digital ($0/5V$), LED testigo de señalización y accionamiento electromecánico. Interfaz con transistores MOSFET/Darlington y diodos flyback para cargas inductivas.
- **Qué requisito satisface:** Núcleo del Pliego Docente (Requisito F).
- **Qué aprendizaje demuestra:** Criterios de acoplamiento seguro entre lógica de control TTL y actuadores de potencia.
- **Qué evidencia la respalda:** Caso de prueba 11 de exclusión mutua estricta y esquemas de potencia.
- **Dictamen:** CONFORME.

---

### Sección 11: Integración del Sistema Global
- **Qué explica:** Diagrama de bloques completo y flujo de señales integrando los módulos A al F en un sistema funcional unificado de 8 canales.
- **Qué requisito satisface:** Integración de contenidos de cátedra.
- **Qué aprendizaje demuestra:** Capacidad de sintetizar subsistemas digitales en una arquitectura coherente.
- **Qué evidencia la respalda:** Caso de prueba 14 e informe `tabla_integracion_compuertas.csv`.
- **Dictamen:** CONFORME.

---

### Sección 12: Propuesta de Protoboard Digital
- **Qué explica:** Configuración física virtual de 4 protoboards estándar interconectados con distribución de circuitos integrados TTL de compuertas (7404, 7408, 7432, 7474), pines de alimentación, buses de datos y guía paso a paso de cableado.
- **Qué requisito satisface:** Requisito de protoboard digital del pliego.
- **Qué aprendizaje demuestra:** Transición del plano esquemático al layout de laboratorio.
- **Qué evidencia la respalda:** Especificación de distribución y netlist de regletas.
- **Dictamen:** CONFORME.

---

### Sección 13: Guía de Simulación Proteus
- **Qué explica:** Procedimiento detallado para abrir Proteus ISIS, seleccionar componentes genéricos TTL interactivos, asignar generadores de reloj, voltajes y sondas de lógica, y ejecutar los 14 ensayos funcionales.
- **Qué requisito satisface:** Requisito Proteus del pliego.
- **Qué aprendizaje demuestra:** Competencia en software CAD/EDA para electrónica digital.
- **Qué evidencia la respalda:** Guía paso a paso y declaración honesta de ausencia de Proteus en Linux.
- **Dictamen:** CONFORME.

---

### Sección 14: Pruebas y Resultados Observados
- **Qué explica:** La matriz de los 14 casos de prueba con entradas, salidas esperadas, salidas observadas en ejecución real con `pytest` y análisis de aserciones.
- **Qué requisito satisface:** Verificación funcional rigurosa.
- **Qué aprendizaje demuestra:** Aplicación de pruebas sistemáticas y QA en desarrollo de hardware digital.
- **Qué evidencia la respalda:** `reports/PRUEBAS_DEL_CIRCUITO.md` y `pytest -v`.
- **Dictamen:** CONFORME.

---

### Sección 15: Anteproyecto de Maqueta Doméstica
- **Qué explica:** Diseño mecánico de 8 canales verticales por gravedad utilizando cartón resistente, envases reutilizables, tolva inclinada, compuertas de retención y análisis comparativo de actuadores de bajo costo.
- **Qué requisito satisface:** Requisito de maqueta del pliego.
- **Qué aprendizaje demuestra:** Ingeniería constructiva y resolución práctica de problemas físicos.
- **Qué evidencia la respalda:** `reports/VIABILIDAD_PROTOTIPO_DOMESTICO.md`.
- **Dictamen:** CONFORME.

---

### Sección 16: Conclusiones
- **Qué explica:** Síntesis del proyecto, lecciones aprendidas sobre el uso de compuertas lógicas elementales frente a circuitos integrados complejos y balance de cumplimiento del pliego.
- **Qué requisito satisface:** Cierre académico formal.
- **Qué aprendizaje demuestra:** Pensamiento crítico y evaluación de resultados ingenieriles.
- **Dictamen:** CONFORME.

---

### Sección 17: Referencias Bibliográficas (Normas APA 7)
- **Qué explica:** Fuentes canónicas de la disciplina (Morris Mano, Floyd, Tocci, Wakerly, Texas Instruments).
- **Qué requisito satisface:** Rigor académico universitario y formato APA 7.
- **Qué aprendizaje demuestra:** Consulta de literatura científica y respeto a derechos de autor.
- **Dictamen:** CONFORME.

---

## 3. Conclusión del Dictamen

El borrador académico satisface cabalmente las exigencias conceptuales, metodológicas y técnicas del pliego docente actualizado de Diseño Lógico I. No contiene desviaciones comerciales ni información ficticia. **Se encuentra listo para la revisión y visto bueno del estudiante/usuario.**
