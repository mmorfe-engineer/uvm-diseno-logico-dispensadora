# UNIVERSIDAD VALLE DEL MOMBOY
## FACULTAD DE INGENIERÍA — ESCUELA DE INGENIERÍA DE LA COMPUTACIÓN
### CÁTEDRA: DISEÑO LÓGICO I — PERÍODO ACADÉMICO: 2026-C

---

# INFORME TÉCNICO DE AUDITORÍA Y EXPEDIENTE PARA EVALUACIÓN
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
| **Fecha de Entrega Publicada** | 30 de noviembre de 2026, 23:00 (hora de Caracas) |
| **Ponderación** | Evaluación Final de Cátedra (25 % de la calificación acumulada) |
| **Repositorio Local** | `/home/bitcoinpapa/projects/uvm-diseno-logico-dispensadora-2026c` |
| **Rama Git Activa** | `main` (Árbol de trabajo limpio, sin envíos remotos públicos) |

---

## 2. OBJETO DE ESTE INFORME

El presente documento somete a consideración del **Cuerpo Docente de la Cátedra** y del **Auditor Evaluador** el inventario exhaustivo, los resultados de pruebas reproducibles, la verificación de integridad y las evidencias documentales de la **Versión 4 (V4)**, al efecto de facilitar la revisión técnica previa a la defensa académica.

---

## 3. FUENTE CANÓNICA Y OBJETIVOS DEL ANTEPROYECTO

El desarrollo técnico toma como referencia el anteproyecto original de siete páginas (`01_fuentes_originales/Anteproyecto_Dispensadora_Definitivo.pdf`):

### 3.1. Objetivo General (Literal)
> *"Diseñar y evaluar mediante simulación en Proteus ISIS una dispensadora automática de ocho golosinas que codifique la selección, memorice el crédito, compruebe la disponibilidad y habilite un solo canal de despacho mediante circuitos combinacionales y secuenciales, sin microcontrolador."*

### 3.2. Objetivos Específicos (Literales)
1. **Objetivo Específico 1 (Codificación y Prioridad):**
   > *"Codificar las ocho entradas activas en bajo B0–B7 con el 74LS148 y verificar los ocho códigos binarios de selección, la ausencia de selección y la prioridad ante pulsaciones simultáneas."*
2. **Objetivo Específico 2 (Crédito, Existencias y Habilitación):**
   > *"Implementar el registro de crédito con el 74LS74, consultar D0–D7 con el 74LS151 y comprobar mediante tabla de verdad que HAB solo sea 1 cuando SEL_VAL, CRED y DISP_SEL sean 1."*
3. **Objetivo Específico 3 (Decodificación, Potencia y Fin de Ciclo):**
   > *"Decodificar la selección con el 74LS138 y verificar en ocho casos autorizados la activación exclusiva de Y0–Y7, la intervención de los controladores de potencia y el borrado del crédito mediante FIN/RESET."*

---

## 4. CUADRO DE REQUISITOS DEL PLIEGO Y ESTADO DE EVIDENCIA

| ID | Requisito Docente / Criterio de Pliego | Evidencia Acreditada | Estado de Verificación |
| :---: | :--- | :--- | :---: |
| **R01** | Dispensadora 8 canales con 148, 151, 74 y 138 | Deducción gate-level, tablas y netlist de 26 págs. | Verificado documentalmente y por prueba |
| **R02** | Objetivos literales del anteproyecto | Página 04 del libro V4: Restitución exacta sin parafraseo. | Verificado documentalmente |
| **R03** | Ecuación canónica de habilitación $\text{HAB}$ | Página 10: Tabla de verdad $\text{HAB} = \text{SEL\_VAL} \cdot \text{CRED} \cdot \text{DISP\_SEL}$. | Verificado documentalmente y por prueba |
| **R04** | Marco teórico de 3 capítulos explícitos | Páginas 06, 07 y 08: Combinacional, Secuencial y Familias/Interfaz. | Verificado documentalmente |
| **R05** | Depuración de meta-narrativa procedimental | Supresión de recuadros sobre reglas internas de producción. | Verificado documentalmente |
| **R06** | Lámina de potencia a página completa | Página 15: Driver MOSFET, RG=1,2k, RPD=100k y flyback 1N4007. | Verificado documentalmente |
| **R07** | Plano de gabinete a página completa | Página 17: Vista frontal acotada MDF 9 mm y 8 espirales en 2 niveles. | Verificado documentalmente |
| **R08** | Cronograma de 9 fases a página completa | Página 16: Secuencia T0..T8 y traza de atasco TC (2,56 s). | Verificado documentalmente |
| **R09** | Grafo de estados FSM a escala de estudio | Página 14: Autómata Moore de 5 estados y cálculo analítico 555/163. | Verificado documentalmente y por prueba |
| **R10** | Lista de Materiales (BOM) en Anexo A | Página 21: Inventario técnico consolidado (209 comp. / 32 CIs). | Verificado documentalmente |
| **R11** | Matriz de pruebas (4 columnas) | Página 18: Escenario, Finalidad, Resultado y Evidencia documental. | Verificado documentalmente y por prueba |
| **R12** | Simulación interactiva en Proteus ISIS | Ausencia de software en entorno Linux; esquemas documentados. | Pendiente de comprobación en Windows |
| **R13** | Prototipo físico / Maqueta terminada | Planos constructivos y componentes definidos; sin maqueta construida. | Pendiente de ejecución física |
| **R14** | Video explicativo de defensa | Guion y escaleta detallados en `defensa/GUION_VIDEO.md`. | Pendiente de grabación y montaje |
| **R15** | Referencias académicas APA 7 directas | Página 20: Fuentes y hojas de datos oficiales. | Verificado documentalmente |
| **R16** | Colección de 5 esquemas ASCII | Páginas 23, 24 y 25 (Anexos C.1, C.2 y C.3) en arte ASCII. | Verificado documentalmente |
| **R17** | Pinouts DIP de integrados TTL | Página 22 (Anexo B): 74LS148, 74LS151, 74LS138 y 74LS74A. | Verificado documentalmente |
| **R18** | Protocolo de banco de pruebas | Página 26 (Anexo D): 4 fases experimentales con instrumental. | Verificado documentalmente |
| **R19** | Formato A4 vertical, Arial 12pt / 1,15 | 26 páginas exactas, tipografía Arial TrueType embebida. | Verificado por inspección y herramientas PDF |
| **R20** | Protección de datos en versión pública | `dist/libro_publico_v4.pdf`: 0 coincidencias de nombres o cédulas. | Verificado por prueba automatizada |

---

## 5. CORRELACIÓN DE BLOQUES: ANTEPROYECTO vs. IMPLEMENTACIÓN FÍSICA

Se documenta la correspondencia unívoca entre las 7 etapas didácticas del anteproyecto original y la distribución de módulos en la netlist física:

| Etapa | Denominación en Anteproyecto (Didáctico) | Denominación en Netlist e Informe V4 | Componentes Físicos Asignados |
| :---: | :--- | :--- | :--- |
| **1** | [1] Selección de producto | Bloque 1: Botonera y acondicionamiento | 8 pulsadores SK0..7, pull-up 10k, RC 22k/1uF, U18..21 (74HCT14), U4..9 (273). |
| **2** | [2] Validación de crédito | Bloque 4: Memoria de crédito | U12 (SN74LS74A mitad 1), señal de moneda MON y borrado síncrono FIN. |
| **3** | [3] Codificador de prioridad | Bloque 2: Codificador de prioridad | U10 (SN74LS148 octal) + inversores CD74HCT14 (genera A2..A0 y SEL_VAL). |
| **4** | [4] Multiplexor de datos | Bloque 3: Consulta de existencias | U11 (SN74LS151 multiplexor 8:1) con entradas D0..D7 (sensores SD0..7). |
| **5** | [5] Lógica de control | Bloque 5/6: Decisión, cerrojo y FSM | Compuertas AND/OR, U13 (157), U14 (273), TLC555 (U3) y contadores U15..16 (163). |
| **6** | [6] Decodificador de salida | Bloque 6/7: Decodificación y selección | U17 (SN74LS138 demux 3:8) direccionado por R2..R0, habilitado por RUN. |
| **7** | [7] Actuadores, potencia y reinicio | Bloque 7: Etapa de potencia e inductancia | 8x MOSFET IRLZ44N (Q0..7), 8x diodos 1N4007 (DF0..7), 8x motores M0..7 y sensor FIN. |

*Nota explicativa:* El anteproyecto conceptual agrupó la lógica combinacional y secuencial en bloques didácticos de flujo conceptual (1: Botones, 2: Crédito, 3: Prioridad, 4: MUX, 5: Control, 6: Decodificador, 7: Potencia). En el circuito implementado, para dotar de estabilidad frente a rebotes y desacoplar el teclado durante el giro del motor, se introdujeron el cerrojo de dirección (U13/U14) y la máquina de estados síncrona (FSM Moore), preservando la función booleana exacta de cada etapa.

---

## 6. VERIFICACIÓN DE HARDWARE Y PARÁMETROS CRÍTICOS

1. **Conexiones del Flip-Flop SN74LS74A (U12):**
   - El integrado SN74LS74A contiene dos biestables tipo D síncronos con reset y preset asíncronos activos en bajo.
   - En el netlist (`circuits/NETLIST.csv`):
     - Pin 1 (1/CLR): Conectado a la red de inicialización general `RESET_N`.
     - Pin 4 (1/PRE): Conectado permanentemente a nivel alto (`+5V`), inactivo.
     - Pin 3 (1CLK): Conectado al reloj del sistema `CLK` (100,7 Hz generado por el TLC555 U3 pin 3).
     - Pin 2 (1D): Conectado a la señal lógica `CRED_D`.
     - Pin 5 (1Q): Entrega la señal de crédito `CRED`.
   - *Mecanismo de borrado:* En el anteproyecto conceptual, el sensor de impacto en tolva `FIN` aplicaba un pulso de nivel bajo al pin asíncrono `/CLR`. En el netlist físico verificado, para evitar carreras críticas e interferencias electromagnéticas por la conmutación de motores, el borrado se efectúa **de forma síncrona**: al activarse `FIN`, la lógica combinacional fuerza `CRED_D = 0`, de modo que en el siguiente flanco activo de reloj, la salida `1Q` pasa limpiamente a `0`.

2. **Retención de Selección en Marcha (Registro Latch):**
   - Implementado mediante el multiplexor 2:1 cuádruple CD74HCT157 (U13) y el registro octal D CD74HCT273 (U14).
   - Cuando el sistema entra en estado de marcha (`RUN = 1`), la línea de control `LOCK` conmuta el multiplexor para realimentar las salidas $R_2..R_0$ del registro sobre sus propias entradas, bloqueando el bus hacia el decodificador 74LS138. Pulsaciones adicionales en la botonera durante el ciclo de despacho no afectan el canal activo.

3. **Cálculo Analítico del Temporizador de Seguridad:**
   - Oscilador astable LinCMOS TLC555 (U3):
     $$T_{\text{high}} = 0,693 \cdot (R_A + R_B) \cdot C_T = 0,693 \cdot (10\text{ k}\Omega + 66,5\text{ k}\Omega) \cdot 100\text{ nF} = 5,30\text{ ms}$$
     $$T_{\text{low}} = 0,693 \cdot R_B \cdot C_T = 0,693 \cdot 66,5\text{ k}\Omega \cdot 100\text{ nF} = 4,61\text{ ms}$$
     $$T = T_{\text{high}} + T_{\text{low}} = 9,91\text{ ms} \quad (f \approx 100,7\text{ Hz})$$
   - Contadores síncronos en cascada SN74LS163A (U15 y U16):
     Divisor de 8 bits ($2^8 = 256$ estados síncronos).
     $$T_{\text{timeout}} = 256 \cdot T = 256 \cdot 9,91\text{ ms} = 2,537\text{ s} \approx 2,56\text{ s}$$
     Si el motor permanece encendido 2,56 s sin que se detecte caída de producto en tolva (`FIN = 1`), la salida $\text{TC}$ de U16 pasa a alto forzando la transición a estado $\text{E4}$ (`FAULT`), cortando la excitación de compuerta del MOSFET.

---

## 7. MANIFIESTO DE ARCHIVOS FÍSICOS Y SUMAS SHA-256 (VERIFICADAS)

Valores calculados directamente sobre los archivos reales alojados en el repositorio:

| Archivo Real en Disco | Tamaño en Bytes | Suma de Comprobación SHA-256 |
| :--- | :---: | :--- |
| `circuits/NETLIST.csv` | 21.709 bytes | `9117f9567d3225a85e8a42093bb57000080385b8f0829b39b171c0e220c57080` |
| `circuits/BOM.csv` | 1.583 bytes | `727384f5511fdb011275d0c876392727bde61a5a1025779a9b0d81beff1d0f7a` |
| `dist/libro_tecnico_v4.pdf` | 980.447 bytes | `3312dbd4d11a95f8bbaae7f284f634ab8b6a464c157b9a81eff906e50a973d06` |
| `dist/libro_publico_v4.pdf` | 980.263 bytes | `e955748b6436d67f3db81d4bb3f7dda73ff40de1bf2bd148220e4b4e8ee8cbcf` |
| `dist/libro_tecnico_v3.pdf` | 1.441.007 bytes | `98803e7046f5a5992440401eb9b2f3bdf4b1e9636476aa52d2b1654cf8b896a5` |
| `dist/libro_publico_v3.pdf` | 1.441.041 bytes | `e13becd2bc24dc1765c5c9951b78e0db282e6b86c0ebcf97c0065272f715056b` |
| `dist/libro_tecnico.pdf` | 1.261.682 bytes | `588ca970129b0353b52a158fe0093bf035f6de329a40702cb3f9ecb78d1bfcb5` |
| `dist/libro_publico.pdf` | 1.261.374 bytes | `fb67b94d3a4eef864abf8ff36fe6a379a2ccdda10e96ff9293406934a79e6558` |
| `dist/triptico.pdf` | 459.385 bytes | `2955b9bbc81f7632d67b413040dbe5683d402f3f600e53936e4b5d1b7c06e77f` |
| `dist/preview_v4.png` | 859.319 bytes | `994a3b14bb2bea57dc6e51dfade03acb59aaa0a7f50a9529aca11a7c0c5579ed` |
| `reports/hoja_contacto_libro_v4.png` | 2.150.229 bytes | `2698a190a27d42cb73abde9bd9a56221f1a0ee280caf8e2dcb134df2a4fe902c` |
| `dist/ENTREGA_UVM_2026C_DISPENSADORA.zip` | 28.398.018 bytes | `1d00477cf49002b2ba70469c8f16b2770091a3d3ffa8d801d2ebdd631ae38ba5` |

---

## 8. FORMULARIO DE EVALUACIÓN Y DICTAMEN DOCENTE (PLANTILLA EN BLANCO)

*(Espacio reservado para ser completado por el profesor o jurado evaluador de la cátedra Diseño Lógico I)*

### Verificación de Conformidad con el Pliego:
- [ ] **DISEÑO LÓGICO Y MATEMÁTICO:** Deducción booleana, tablas de verdad, codificación 148, multiplexación 151, compuerta AND de control $\text{HAB}$ y decodificación 138.
- [ ] **MEMORIA Y TEMPORIZACIÓN:** Flip-flop 74LS74, retención de selección (latch) y temporizador TLC555/163.
- [ ] **ETAPA DE POTENCIA:** Interfaz MOSFET de conmutación de motores y diodos de protección flyback.
- [ ] **EVIDENCIA COMPUTACIONAL:** Pruebas unitarias de modelos, simulación determinista de netlist y traza VCD.
- [ ] **CALIDAD EDITORIAL:** Formato A4 vertical, tipografía Arial regular y negrita, 26 páginas exactas, referencias APA 7 y versión pública anonimizada.

### DICTAMEN DE LA EVALUACIÓN:

```text
[   ] APROBADO SIN OBSERVACIONES
[   ] APROBADO CONDICIONADO A MODIFICACIONES
[   ] RECHAZADO / REQUIERE NUEVA REVISIÓN
```

**Observaciones del Evaluador:**  
________________________________________________________________________________  
________________________________________________________________________________  
________________________________________________________________________________  

**Firma del Evaluador / Jurado:** _________________________________________________  
**Nombre del Evaluador:**         _________________________________________________  
**Fecha de Evaluación:**          _____ / _____ / 2026  

---
