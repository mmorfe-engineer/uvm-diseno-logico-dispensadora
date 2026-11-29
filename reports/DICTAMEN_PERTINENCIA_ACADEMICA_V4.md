# UNIVERSIDAD VALLE DEL MOMBOY
## FACULTAD DE INGENIERÍA — ESCUELA DE INGENIERÍA DE LA COMPUTACIÓN
### CÁTEDRA: DISEÑO LÓGICO I — PERÍODO ACADÉMICO 2026-C
---
# DICTAMEN DE PERTINENCIA ACADÉMICA Y REORIENTACIÓN CURRICULAR DE LA EDICIÓN V4
## RECUPERACIÓN DE LA COHERENCIA ENTRE EL ANTEPROYECTO ORIGINAL, EL PLIEGO DOCENTE Y LA PUBLICACIÓN TÉCNICA

**Fecha de dictamen:** 29 de noviembre de 2026  
**Autores del proyecto:** Martin Morfe.°. (C.I. 8.263.711) y Martin Alejandro Carballo (C.I. 30.539.018)  
**Documento base auditado:** `01_fuentes_originales/Anteproyecto_Dispensadora_Definitivo.pdf` (7 páginas)  
**Objeto de revisión:** `site/libro_v4/`, `dist/libro_tecnico_v4.pdf`, `reports/AUDITORIA_FONDO_POST_V4.md`

---

## 1. FUENTE CANÓNICA: RECUPERACIÓN LITERAL DE OBJETIVOS

A partir de la lectura exhaustiva y directa del anteproyecto docente original de siete páginas (`Anteproyecto_Dispensadora_Definitivo.pdf`), se recupera el texto literal y exacto formulado para la cátedra:

### 1.1. Objetivo General (Literal del Anteproyecto, Sección 2)
> **«Diseñar y evaluar mediante simulación en Proteus ISIS una dispensadora automática de ocho golosinas que codifique la selección, memorice el crédito, compruebe la disponibilidad y habilite un solo canal de despacho mediante circuitos combinacionales y secuenciales, sin microcontrolador.»**

### 1.2. Objetivos Específicos (Literales del Anteproyecto, Sección 3)
> 1. **«Codificar las ocho entradas activas en bajo B0–B7 con el 74LS148 y verificar los ocho códigos binarios de selección, la ausencia de selección y la prioridad ante pulsaciones simultáneas.»**
> 2. **«Implementar el registro de crédito con el 74LS74, consultar D0–D7 con el 74LS151 y comprobar mediante tabla de verdad que HAB solo sea 1 cuando SEL_VAL, CRED y DISP_SEL sean 1.»**
> 3. **«Decodificar la selección con el 74LS138 y verificar en ocho casos autorizados la activación exclusiva de Y0–Y7, la intervención de los controladores de potencia y el borrado del crédito mediante FIN/RESET.»**

### 1.3. Ecuación Lógica Medular de Cátedra (Anteproyecto, Secciones 5 y 7)
$$\text{HAB} = \text{SEL\_VAL} \land \text{CRED} \land \text{DISP\_SEL}$$
*(Condición booleana de habilitación de despacho evaluada mediante compuerta AND de tres entradas).*

---

## 2. AUDITORÍA FORENSE DE LA EDICIÓN V4 PREVIA FRENTE AL CANON

Al contrastar la versión preliminar de V4 con el anteproyecto original y el pliego docente, se constatan desviaciones sustantivas que motivan la presente reorientación:

1. **Alteración injustificada de los objetivos:** En V4 preliminar se reescribieron los objetivos académicos, suprimiendo la referencia a la simulación en Proteus ISIS, renombrando las entradas canónicas $B_0\dots B_7$ por una nomenclatura ajena ($K_0\dots K_7$), y omitiendo la formulación explícita de la ecuación canónica $\text{HAB} = \text{SEL\_VAL} \land \text{CRED} \land \text{DISP\_SEL}$.
2. **Desplazamiento del foco temático de Diseño Lógico:** La publicación adquirió un protagonismo desproporcionado en detalles electromecánicos (carpintería de MDF, acoples helicoidales, tolerancias de taller) y en la lista de materiales (BOM) en el cuerpo principal, relegando el análisis de compuertas, tablas de verdad, mapas de Karnaugh y temporización síncrona.
3. **Invasión de meta-discurso procedimental:** Se introdujeron recuadros titulados *«Deslinde de honestidad académica»* y *«Principio de rigor editorial y trazabilidad»*, así como párrafos grandilocuentes que narraban procesos internos de auditoría en lugar de explicar con rigor científico el funcionamiento del circuito.
4. **Dispersión de los contenidos teóricos:** Los fundamentos de lógica combinacional y secuencial aparecían fragmentados entre consideraciones de taller, careciendo de tres capítulos consolidados y explícitos de Marco Teórico.
5. **Legibilidad reducida por coexistencia de elementos:** Figuras complejas (como el driver de potencia o el plano físico) compartían espacio con fotografías documentales, reduciendo su escala gráfica e impidiendo el estudio analítico de sus terminales.

---

## 3. MATRIZ DE PERTINENCIA ACADÉMICA Y CLASIFICACIÓN DE CONTENIDOS

Se audita la totalidad de los apartados de la obra, clasificándolos en cinco categorías operativas:
- **[E] Exigencia directa del pliego docente.**
- **[F] Fundamento académico necesario para demostrar aprendizaje.**
- **[D] Desarrollo aplicado que justifica la viabilidad técnica.**
- **[A] Material complementario apropiado para anexos técnicos.**
- **[X] Contenido accesorio que debe eliminarse.**

| Apartado Auditado en V4 | Categoría | Evaluación de Pertinencia Docente | Acción Correctiva para la Edición Definitiva |
| :--- | :---: | :--- | :--- |
| **Portada Institucional** | **[E]** | Canónica. Identifica institución, cátedra, autores y título formal. | Mantener formalidad visible, autores con C.I. y fecha oficial. |
| **Recuadros de "Deslinde" y "Rigor"** | **[X]** | Meta-lenguaje accesorio; distrae del contenido docente de la cátedra. | **Eliminar por completo del cuerpo del libro.** |
| **Objetivos de Ingeniería** | **[E]** | Presentaba paráfrasis no autorizadas de los objetivos. | **Restaurar literalmente el objetivo general y los 3 específicos del anteproyecto.** |
| **Marco Teórico I: Combinacional** | **[F]** | Esencial. Explica codificación (148), multiplexado (151) y decodificación (138). | Consolidar como Capítulo explícito y formal de Marco Teórico. |
| **Marco Teórico II: Secuencial** | **[F]** | Esencial. Explica biestable D (74LS74), base de tiempo y contadores. | Consolidar como Capítulo explícito y formal de Marco Teórico. |
| **Marco Teórico III: Familias/Interfaz** | **[F]** | Necesario para justificar compatibilidad 74LS vs 74HCT y MOSFETs. | Consolidar como Capítulo explícito de interfaz eléctrica y márgenes. |
| **Deducción Booleana y Karnaugh** | **[E] / [F]** | Núcleo docente. Deducción matemática de minitérminos y mapas de Karnaugh. | Reforzar el desarrollo analítico y compuertas equivalentes. |
| **Ecuación de Habilitación `HAB`** | **[E] / [F]** | Requisito medular del anteproyecto: $\text{HAB} = \text{SEL\_VAL} \land \text{CRED} \land \text{DISP\_SEL}$. | Desarrollar explícitamente la tabla de verdad y compuerta AND. |
| **Lámina de Arquitectura 7 Bloques** | **[E]** | Lámina funcional completa que integra la totalidad del sistema. | Mantener a ancho de página completo con nota técnica rigurosa. |
| **Bloques 1, 2 y 3 (Entrada/148/151)** | **[F] / [D]** | Ruteo directo de pulsadores $B_0\dots B_7$, prioridad y disponibilidad $D_0\dots D_7$. | Enfocar en la lógica de interconexión y polaridad activa baja. |
| **Bloques 4 y 5 (Crédito/Cerrojo)** | **[F] / [D]** | Flip-flop 74LS74A memorizando moneda y cerrojo de dirección de canal. | Explicar el lazo síncrono de retención frente a perturbaciones. |
| **Bloque 6 (FSM Moore y Timeout)** | **[F] / [D]** | Control de ciclo, cálculo analítico TLC555 y divisor 256 con 74LS163A. | **Diagrama FSM Moore ampliado a página completa** para estudio. |
| **Bloque 7 (Potencia y Flyback)** | **[D]** | Interfaz conmutadora inductiva, diodo flyback 1N4007 y corte por leva. | **Esquema de potencia asignado a página completa exclusiva.** |
| **Cronograma de Tiempos** | **[E] / [F]** | Dinámica temporal de señales $T_0\dots T_8$ y corte de seguridad. | Mantener a página completa exclusiva para análisis de fases. |
| **Plano Mecánico y Gabinete** | **[D]** | Justificación física de la maqueta; cotas y bandejas helicoidales. | **Asignar a página completa exclusiva**, sin compartir con fotos. |
| **Lista de Materiales (BOM)** | **[A]** | Excesivo protagonismo en el cuerpo principal; sesgo mercantil previo. | **Trasladar al Anexo A como inventario técnico consolidado.** |
| **Resumen de Pruebas y Validación** | **[E] / [F]** | Demostración reproducible de funcionamiento según los 3 objetivos. | Mantener en cuerpo principal con matriz canónica de 4 columnas. |
| **Aporte de Computación** | **[D]** | Complemento metodológico (HTML/CSS, SVG, Git, pruebas automatizadas). | Sección breve y sobria (1 pág), subordinada a Diseño Lógico. |
| **Referencias APA 7** | **[E]** | Fuentes bibliográficas y hojas de datos oficiales. | Presentación directa sin preámbulos explicativos de la norma. |
| **Colección de 5 Respaldos ASCII** | **[A]** | Respaldo terminal independiente de navegadores. | Ubicar en Anexos B.1, B.2 y B.3 con formato monoespaciado limpio. |
| **Protocolo de Banco de Pruebas** | **[A]** | Procedimiento escalonado de laboratorio con instrumentos. | Ubicar en Anexo C como guía experimental. |

---

## 4. PROPUESTA DE ESTRUCTURA TEMÁTICA E ÍNDICE DEPURADO

Para cumplir estrictamente con los mandatos de la cátedra, erradicar cualquier lenguaje grandilocuente o corporativo, y ofrecer diagramas a escala completa de estudio, la publicación se organiza en **26 páginas A4 verticales**, distribuidas según la siguiente arquitectura curricular:

```text
PÁG. 01: PORTADA ACADÉMICA OFICIAL (Título formal canónico, autores con C.I., UVM, cátedra y fecha).
PÁG. 02: ÍNDICE GENERAL DE LA OBRA (Estructura curricular depurada en 2 columnas, números reales).
PÁG. 03: CAPÍTULO 1 · INTRODUCCIÓN Y CONTEXTO DEL SISTEMA (Planteamiento del problema y deslinde).
PÁG. 04: CAPÍTULO 2 · OBJETIVOS DE INVESTIGACIÓN (Objetivo general y 3 específicos LITERALES del anteproyecto).
PÁG. 05: CAPÍTULO 3 · METODOLOGÍA INTEGRADA Y APORTE DE COMPUTACIÓN (Soporte complementario).
PÁG. 06: CAPÍTULO 4 · MARCO TEÓRICO I: LÓGICA COMBINACIONAL (74LS148, 74LS151, 74LS138 y puertas).
PÁG. 07: CAPÍTULO 5 · MARCO TEÓRICO II: LÓGICA SECUENCIAL Y MEMORIA (74LS74, TLC555 y 74LS163A).
PÁG. 08: CAPÍTULO 6 · MARCO TEÓRICO III: FAMILIAS LÓGICAS E INTERFAZ (74LS vs 74HCT, MOSFET y flyback).
PÁG. 09: CAPÍTULO 7 · DESARROLLO DE CÁTEDRA I: DEDUCCIÓN BOOLEANA (Tablas de verdad y mapas de Karnaugh).
PÁG. 10: CAPÍTULO 8 · DESARROLLO DE CÁTEDRA II: CONTROL Y HABILITACIÓN (Compuerta AND HAB = SEL_VAL·CRED·DISP_SEL).
PÁG. 11: CAPÍTULO 9 · ARQUITECTURA GENERAL DEL SISTEMA (Lámina técnica de 7 bloques a página completa).
PÁG. 12: CAPÍTULO 10 · BLOQUES 1, 2 Y 3: ENTRADA, PRIORIDAD Y STOCK (Filtros RC, 74LS148 y 74LS151).
PÁG. 13: CAPÍTULO 11 · BLOQUES 4 Y 5: CRÉDITO Y RETENCIÓN (Flip-flop 74LS74A y cerrojo 273/157).
PÁG. 14: CAPÍTULO 12 · BLOQUE 6: CONTROL SECUENCIAL FSM MOORE (Grafo a página completa y cálculo 555/163).
PÁG. 15: CAPÍTULO 13 · BLOQUE 7: ETAPA DE POTENCIA E INTERFAZ INDUCTIVA (Esquema a página completa).
PÁG. 16: CAPÍTULO 14 · CRONOGRAMA TEMPORAL DE TRANSACCIONES (Diagrama de 9 fases a página completa).
PÁG. 17: CAPÍTULO 15 · DISEÑO FÍSICO Y GABINETE ELECTROMECÁNICO (Plano isométrico a página completa).
PÁG. 18: CAPÍTULO 16 · RESUMEN DE PRUEBAS Y VALIDACIÓN EXPERIMENTAL (Matriz canónica de verificación).
PÁG. 19: CAPÍTULO 17 · ANÁLISIS DE RESULTADOS Y CONCLUSIONES (Balance de hardware y proyección formativa).
PÁG. 20: CAPÍTULO 18 · REFERENCIAS BIBLIOGRÁFICAS (Normas APA 7 directas sin preámbulos).
PÁG. 21: ANEXO A · LISTA TÉCNICA CONSOLIDADA DE MATERIALES (BOM de 209 componentes y 32 CIs).
PÁG. 22: ANEXO B · DISTRIBUCIÓN DE PINES (PINOUTS) DE CIRCUITOS INTEGRADOS TTL (DIP-14 y DIP-16).
PÁG. 23: ANEXO C.1 · RESPALDOS ASCII: ARQUITECTURA GENERAL Y FLUJO DE CONTROL LÓGICO.
PÁG. 24: ANEXO C.2 · RESPALDOS ASCII: AUTÓMATA SECUENCIAL FSM Y ETAPA DE POTENCIA CON FLYBACK.
PÁG. 25: ANEXO C.3 · RESPALDOS ASCII: MATRIZ DE INTERCONEXIÓN PRINCIPAL Y RUTEO DE BUSES.
PÁG. 26: ANEXO D · PROTOCOLO DE BANCO DE PRUEBAS Y RESUMEN DE VECTORES DE LABORATORIO.
```

---

## 5. CONCLUSIÓN Y PLAN DE ACCIÓN INMEDIATO

El presente dictamen certifica que la reorientación restituye el equilibrio académico exigido:
1. Se recuperan con fidelidad literal los objetivos y la ecuación de cátedra del anteproyecto.
2. Se asignan páginas completas a los diagramas críticos (FSM, Potencia, Gabinete, Cronograma) garantizando su legibilidad.
3. Se traslada la BOM a la sección de anexos técnicos, depurando cualquier tinte comercial.
4. Se eliminan los recuadros de meta-lenguaje y se unifica la redacción en un tono académico, técnico y demostrativo.

Se procede a la regeneración completa de los módulos HTML y a la recompilación final de los artefactos.
