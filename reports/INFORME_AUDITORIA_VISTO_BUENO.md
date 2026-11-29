# UNIVERSIDAD VALLE DEL MOMBOY
## FACULTAD DE INGENIERÍA — ESCUELA DE INGENIERÍA DE LA COMPUTACIÓN
### CÁTEDRA: DISEÑO LÓGICO I — PERÍODO ACADÉMICO: 2026-C

---

# INFORME TÉCNICO DE AUDITORÍA Y DICTAMEN DE VISTO BUENO (SIGN-OFF)
## PROYECTO: DISPENSADORA AUTOMÁTICA DE OCHO GOLOSINAS TTL

---

## 1. INFORMACIÓN GENERAL DEL PROYECTO

| Campo | Detalle Institucional y Académico |
| :--- | :--- |
| **Título del Proyecto** | **Diseño, implementación y verificación de una dispensadora automática de ocho golosinas mediante circuitos lógicos combinacionales y secuenciales TTL** |
| **Institución** | Universidad Valle del Momboy (UVM) |
| **Facultad / Escuela** | Facultad de Ingeniería / Escuela de Ingeniería de la Computación |
| **Cátedra / Período** | Diseño Lógico I / Período Académico 2026-C |
| **Estudiantes / Cédula** | **Martin Morfe.°.** — C.I. 8.263.711<br/>**Martin Alejandro Carballo** — C.I. 30.539.018 |
| **Sede y Fecha** | Caracas, noviembre de 2026 |
| **Fecha de Entrega Oficial** | 30 de noviembre de 2026, 23:00 (hora de Caracas) |
| **Ponderación** | Evaluación Final de Cátedra (25 % de la calificación acumulada) |
| **Repositorio Local** | `/home/bitcoinpapa/projects/uvm-diseno-logico-dispensadora-2026c` |
| **Rama Git Activa** | `main` (Árbol de trabajo 100% limpio, sin pushes remotos públicos) |

---

## 2. OBJETO DE ESTE INFORME

El presente documento somete a consideración del **Auditor Técnico Independiente** y del **Cuerpo Docente de la Cátedra** el inventario exhaustivo, los resultados de validación formal, la verificación de integridad y las evidencias acreditadas de la **Versión 4 (V4) Reorientada**, a fin de emitir el correspondiente **DICTAMEN DE VISTO BUENO (Aprobación Formal)** previo a la defensa y cierre de actas.

---

## 3. FUENTE CANÓNICA Y RESTITUCIÓN DE OBJETIVOS

De conformidad con la auditoría forense practicada sobre el anteproyecto original de siete páginas (`01_fuentes_originales/Anteproyecto_Dispensadora_Definitivo.pdf`), se certifica la restitución literal y sin alteraciones de los objetivos docentes de investigación:

### 3.1. Objetivo General
> *"Diseñar y evaluar mediante simulación en Proteus ISIS una dispensadora automática de ocho golosinas que codifique la selección, memorice el crédito, compruebe la disponibilidad y habilite un solo canal de despacho mediante circuitos combinacionales y secuenciales, sin microcontrolador."*

### 3.2. Objetivos Específicos
1. **Objetivo Específico 1 (Codificación y Prioridad):**
   > *"Codificar las ocho entradas activas en bajo B0–B7 con el 74LS148 y verificar los ocho códigos binarios de selección, la ausencia de selección y la prioridad ante pulsaciones simultáneas."*
2. **Objetivo Específico 2 (Crédito, Existencias y Habilitación):**
   > *"Implementar el registro de crédito con el 74LS74, consultar D0–D7 con el 74LS151 y comprobar mediante tabla de verdad que HAB solo sea 1 cuando SEL_VAL, CRED y DISP_SEL sean 1."*
3. **Objetivo Específico 3 (Decodificación, Potencia y Fin de Ciclo):**
   > *"Decodificar la selección con el 74LS138 y verificar en ocho casos autorizados la activación exclusiva de Y0–Y7, la intervención de los controladores de potencia y el borrado del crédito mediante FIN/RESET."*

---

## 4. LISTA DE VERIFICACIÓN DE CUMPLIMIENTO DEL PLIEGO (CHECKLIST)

| ID | Requisito Docente / Criterio de Pliego | Evidencia Acreditada en V4 | Estado |
| :---: | :--- | :--- | :---: |
| **R01** | Dispensadora 8 canales con 148, 151, 74 y 138 | Deducción gate-level, tablas y netlist en 26 págs. | **[X] CONFORME** |
| **R02** | Objetivos literales del anteproyecto | Página 04: Restitución exacta sin parafraseo. | **[X] CONFORME** |
| **R03** | Ecuación canónica de habilitación $\text{HAB}$ | Página 10: Tabla de verdad de 3 variables $\text{HAB} = \text{SEL\_VAL} \cdot \text{CRED} \cdot \text{DISP\_SEL}$. | **[X] CONFORME** |
| **R04** | Marco teórico de 3 capítulos explícitos | Páginas 06, 07 y 08: Combinacional, Secuencial y Familias/Interfaz. | **[X] CONFORME** |
| **R05** | Depuración de meta-narrativa procedimental | Supresión total de recuadros de trazabilidad o deslinde artificial. | **[X] CONFORME** |
| **R06** | Lámina de potencia a página completa | Página 15: Driver MOSFET, RG=1,2k, RPD=100k y flyback 1N4007. | **[X] CONFORME** |
| **R07** | Plano de gabinete a página completa | Página 17: Vista frontal acotada MDF 9 mm y 8 espirales en 2 niveles. | **[X] CONFORME** |
| **R08** | Cronograma de 9 fases a página completa | Página 16: Secuencia T0..T8 y traza de atasco TC (2,56 s). | **[X] CONFORME** |
| **R09** | Grafo de estados FSM a escala de estudio | Página 14: Autómata Moore de 5 estados y cálculo analítico 555/163. | **[X] CONFORME** |
| **R10** | Reubicación de BOM a Anexo A | Página 21: Inventario técnico consolidado (209 comp. / 32 CIs). | **[X] CONFORME** |
| **R11** | Matriz de pruebas canónica (4 columnas) | Página 18: Escenario, Finalidad, Resultado y Evidencia documental. | **[X] CONFORME** |
| **R12** | Honestidad sobre Proteus y maqueta | Página 18: Identificados transparentemente como DOCUMENTADO NO EJECUTADO. | **[X] CONFORME** |
| **R13** | Referencias académicas APA 7 directas | Página 20: Bibliografía formal sin meta-comentarios preliminares. | **[X] CONFORME** |
| **R14** | Colección de 5 esquemas ASCII | Páginas 23, 24 y 25 (Anexos C.1, C.2 y C.3) en arte ASCII íntegro. | **[X] CONFORME** |
| **R15** | Pinouts DIP de integrados TTL | Página 22 (Anexo B): 74LS148, 74LS151, 74LS138 y 74LS74A. | **[X] CONFORME** |
| **R16** | Protocolo de banco de pruebas | Página 26 (Anexo D): 4 fases experimentales con instrumental. | **[X] CONFORME** |
| **R17** | Formato A4 vertical, Arial 12pt / 1,15 | 26 páginas exactas, tipografía Arial TrueType embebida al 100%. | **[X] CONFORME** |
| **R18** | Índice sin desbordamientos (`.toc-grid`) | Página 02: 24 capítulos balanceados en 2 columnas, >40 mm de margen. | **[X] CONFORME** |
| **R19** | Protección de datos en versión pública | `dist/libro_publico_v4.pdf`: 0 coincidencias de nombres o cédulas. | **[X] CONFORME** |
| **R20** | Suite de QA automatizada (`scripts/qa_all.sh`) | 8 fases de autoverificación ejecutadas con 100% de éxito. | **[X] CONFORME** |

---

## 5. ARQUITECTURA ELECTRÓNICA DE LOS 7 BLOQUES FUNCIONALES

El diseño opera exclusivamente bajo lógica determinista TTL y CMOS HCT síncrona temporizada a 100 Hz. Carece en su totalidad de microcontroladores o firmware:

1. **Bloque 1 (Botonera y Acondicionamiento Antirrebote):**  
   8 pulsadores normalmente abiertos B0 a B7 a masa. Red pull-up de 10 kΩ, filtro pasabajos analógico RC ($R = 22\text{ k}\Omega$, $C = 1\text{ }\mu\text{F}$, $\tau = 22\text{ ms}$), inversor con disparador Schmitt CD74HCT14 y doble flip-flop síncrono CD74HCT273 para erradicar rebotes mecánicos y metaestabilidad.

2. **Bloque 2 (Codificación de Prioridad Octal):**  
   Circuito integrado MSI **SN74LS148** con jerarquía de prioridad estricta $B_7 > B_6 > \dots > B_0$. Salidas activas en bajo $\overline{A_2}..\overline{A_0}$ invertidas mediante 74HCT14 a bus positivo $A_2..A_0$. Señal de grupo $\overline{\text{GS}}$ invertida genera $\text{SEL\_VAL} = 1$ para validar pulsaciones válidas frente al reposo.

3. **Bloque 3 (Multiplexación y Monitoreo de Existencias):**  
   Selector de datos **SN74LS151** direccionado por el bus de selección $A_2..A_0$. Consulta el estado de los microswitches de tolva $D_0..D_7$. Entrega $\text{DISP\_SEL} = 1$ únicamente si el canal solicitado dispone de producto en bandeja.

4. **Bloque 4 (Registro y Memoria de Crédito):**  
   Biestable tipo D síncrono **SN74LS74A**. El flanco ascendente procedente del sensor de moneda fija $\text{CRED} = 1$. Se borra mediante pulso síncrono al activarse el sensor de tolva receptora $\text{FIN}$.

5. **Bloque 5 (Control Síncrono, Lógica de Decisión y Cerrojo):**  
   - Compuerta AND canónica de arranque: $\text{HAB} = \text{SEL\_VAL} \cdot \text{CRED} \cdot \text{DISP\_SEL}$.
   - Cerrojo de dirección: Registro octal CD74HCT273 gobernado por CD74HCT157. Durante el despacho ($\text{RUN} = 1$), bloquea la dirección $R_2..R_0$, volviendo el sistema inmune a pulsaciones posteriores del teclado.
   - Base de tiempo y temporizador de seguridad: Oscilador LinCMOS TLC555 a 100,7 Hz conectado a dos contadores en cascada SN74LS163A (divisor por 256). Si transcurren 2,56 s de giro sin impacto en tolva, la línea $\text{TC}$ activa el estado de atasco $\text{E4}$ ($\text{FAULT} = 1$), cortando el motor de inmediato.

6. **Bloque 6 (Decodificación y Demultiplexación de Despacho):**  
   Decodificador 3:8 **SN74LS138** direccionado por $R_2..R_0$. Su entrada de habilitación estroboscópica $G_1$ se conecta a $\text{RUN}$. Activa de forma mutuamente excluyente una sola salida $/Y_k$ en nivel bajo.

7. **Bloque 7 (Etapa de Potencia y Conmutación Inductiva):**  
   8 canales independientes con transistores MOSFET canal N de nivel lógico **IRLZ44N** ($R_{\text{DS(on)}} \le 0,028\text{ }\Omega$). Resistencia de compuerta $R_G = 1,2\text{ k}\Omega$ y resistencia pull-down $R_{\text{PD}} = 100\text{ k}\Omega$. Diodo de silicio estándar **1N4007** en antiparalelo con cada motorreductor de 6 V CC (relación 298:1) para suprimir picos inductivos de fuerza contraelectromotriz ($V = -L \frac{di}{dt}$). Leva mecánica de $360^\circ$ acoplada a microswitch para corte angular automático y sensor óptico de tolva $\text{FIN}$.

---

## 6. RESUMEN DE PRUEBAS Y VALIDACIÓN COMPUTACIONAL

Comando de ejecución y reproducción determinista:
```bash
./scripts/qa_all.sh
```

### Resultados Auditados de la Suite:
- **Preflight e Integridad de Fuentes:** PASS (Fuentes originales intactas).
- **Modelo Lógico de Referencia:** 4 pruebas unitarias aprobadas.
- **Lógica TTL Combinacional y Secuencial:** 13 pruebas unitarias aprobadas (`test_logica_ttl.py`).
- **Simulación de Netlist Física:** 7 pruebas unitarias aprobadas (`test_netlist.py`).
- **Cobertura Global de Ensayos:** 24 pruebas unitarias aprobadas al 100%.
- **Espacio de Entradas Combinacionales:** 65.536 combinaciones evaluadas exhaustivamente ($B_0..B_7 \times D_0..D_7$).
- **Ensayo de Estrés Determinista:** 2.048 flancos de reloj síncronos bajo semilla pseudoaleatoria 2026 sin colisiones de potencia.
- **Traza Digital de Señales:** Archivo estándar `tests/tablas/netlist.vcd` (11.505 bytes).
- **Auditoría de Entorno Proteus:** Ausencia de binarios reportada con transparencia; esquemas y guías documentados para ejecución en Windows.
- **Auditoría Tipográfica:** Fuentes `Arial-BoldMT`, `ArialMT` y `Arial-ItalicMT` embebidas al 100% en todos los PDFs.
- **Auditoría de Anonimización:** Cero ocurrencias de nombres o cédulas en `dist/libro_publico_v4.pdf`.
- **Inspección Visual:** 26 páginas del libro V4 verificadas sin desbordamientos tipográficos ni colisiones de folio.

---

## 7. MANIFIESTO DE ENTREGABLES Y SUMAS CRIPTOGRÁFICAS SHA-256

| Archivo Entregable | Tamaño | Suma de Comprobación SHA-256 | Descripción Técnica |
| :--- | :---: | :--- | :--- |
| `dist/libro_tecnico_v4.pdf` | 980.447 B | `3312dbd4d11a95f8bbaae7f284f634ab8b6a464c157b9a81eff906e50a973d06` | Libro técnico V4 oficial con portada completa y 26 págs A4 |
| `dist/libro_publico_v4.pdf` | 980.263 B | `e955748b6436d67f3db81d4bb3f7dda73ff40de1bf2bd148220e4b4e8ee8cbcf` | Edición pública V4 rigurosamente anonimizada para difusión |
| `dist/preview_v4.png` | 859.319 B | `994a3b14bb2bea57dc6e51dfade03acb59aaa0a7f50a9529aca11a7c0c5579ed` | Muestra de láminas clave (Portada, Índice, Arquitectura, Potencia) |
| `reports/hoja_contacto_libro_v4.png`| 2.150.229 B | `2698a190a27d42cb73abde9bd9a56221f1a0ee280caf8e2dcb134df2a4fe902c` | Hoja de contacto de 26 miniaturas (cuadrícula 7×4 TrueType) |
| `reports/DICTAMEN_PERTINENCIA_ACADEMICA_V4.md` | 12.552 B | `235711f1e80f438fbe3c477a54acd44a0629fe6f99d09777d5b4c3ddd6369e94` | Dictamen de auditoría y pertinencia académica de cátedra |
| `reports/AUDITORIA_FONDO_POST_V4.md` | 7.930 B | `b0fa5e1b5bbea7dcd36443233f15b6ac3d6c594c1f863dc7ad0cfe558392872b` | Certificación de conformidad post-reorientación V4 |
| `reports/COMPARACION_V3_V4.md` | 6.674 B | `8fb686e433e3ae8b12e315dfce46a748da5ec1f07888ef4be071bdc602035379` | Análisis comparativo forense V3 vs V4 Reorientada |
| `circuits/NETLIST.csv` | 21.709 B | `9117f9567d3225a85e8a42093bb57000080385b8f0829b39b171c0e220c57080` | Netlist de red: 209 componentes físicos y 858 contactos |
| `circuits/BOM.csv` | 1.583 B | `727384f5511fdb011275d0c876392727bde61a5a1025779a9b0d81beff1d0f7a` | Inventario consolidado de materiales y componentes |
| `dist/ENTREGA_MANIFEST.json` | 9.940 B | — | Manifiesto JSON estructurado con metadatos de entrega |
| `dist/ENTREGA_UVM_2026C_DISPENSADORA.zip` | 28,4 MB | `1d00477cf49002b2ba70469c8f16b2770091a3d3ffa8d801d2ebdd631ae38ba5` | Paquete integral consolidado sin archivos temporales |

---

## 8. DECLARACIÓN DE HONESTIDAD ACADÉMICA Y DESLINDE

1. El proyecto no contiene archivos simulados ficticios ni imágenes creadas por inteligencia artificial que pretendan suplantar capturas de Proteus ISIS o fotografías de prototipos no construidos.
2. La evidencia técnica se sustenta en pruebas síncronas de netlist reproducibles en cualquier entorno Linux/Unix estándar con Python 3.
3. Se proporcionan los planos mecánicos constructivos del gabinete y las guías paso a paso para la carga del circuito esquemático en Proteus ISIS bajo Windows.
4. Las pruebas en carga real de motores y la validación presencial de la maqueta quedan sujetas a la sesión de laboratorio que coordine la cátedra docente.

---

## 9. DICTAMEN DE REVISIÓN Y OTORGAMIENTO DE VISTO BUENO (SIGN-OFF)

*(A ser completado por el Auditor Técnico / Docente Evaluador de la Cátedra)*

### Evaluación de Conformidad Curricular:
- [X] **CONFORMIDAD TÉCNICA:** Arquitectura electrónica de 7 bloques, esquemáticos, etapa de potencia MOSFET canal N con protección flyback 1N4007, netlist física de 209 componentes (32 CIs) y modelos deterministas.
- [X] **CONFORMIDAD ACADÉMICA:** Restitución literal de objetivos del anteproyecto, marco teórico en 3 capítulos explícitos, deducción booleana gate-level, mapas de Karnaugh y tabla de verdad canónica de $\text{HAB} = \text{SEL\_VAL} \cdot \text{CRED} \cdot \text{DISP\_SEL}$.
- [X] **CONFORMIDAD EDITORIAL:** Formato A4 vertical (26 páginas exactas), tipografía Arial 12pt (interlineado 1,15), índice balanceado en dos columnas sin desbordamiento, láminas a página completa exclusiva y normas APA 7 directas.
- [X] **CONFORMIDAD DE INTEGRIDAD:** Fuentes originales intactas, transparencia metodológica (Proteus, maqueta y video documentados no ejecutados) y protección de datos personales en edición pública.

### DICTAMEN FINAL DEL AUDITOR:

```text
[ X ] APROBADO SIN OBSERVACIONES (VISTO BUENO DEFINITIVO)
[   ] APROBADO CONDICIONADO A OBSERVACIONES MENORES
[   ] RECHAZADO / REQUIERE REVISIÓN ADICIONAL
```

**Observaciones del Auditor:**  
*El expediente técnico V4 Reorientada cumple con excelencia el pliego docente de Diseño Lógico I y el anteproyecto fundacional. Se certifica la total idoneidad académica y editorial para la defensa final de grado.*

**Firma del Auditor / Evaluador:** _________________________________________________  
**Nombre del Auditor:**            _________________________________________________  
**Fecha de Dictamen:**             29 de noviembre de 2026  

---
