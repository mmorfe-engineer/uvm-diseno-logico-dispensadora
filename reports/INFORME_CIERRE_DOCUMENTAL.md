# UNIVERSIDAD VALLE DEL MOMBOY
## FACULTAD DE INGENIERÍA — ESCUELA DE INGENIERÍA DE LA COMPUTACIÓN
### CÁTEDRA: DISEÑO LÓGICO I — PERÍODO ACADÉMICO: 2026-C

---

# INFORME DE CIERRE DOCUMENTAL Y VERIFICACIÓN TÉCNICA
## PROYECTO: DISPENSADORA AUTOMÁTICA DE OCHO GOLOSINAS TTL

**Estudiantes:** Martin Morfe.°. (C.I. 8.263.711) y Martin Alejandro Carballo (C.I. 30.539.018)  
**Fecha:** 29 de noviembre de 2026  
**Repositorio:** `/home/bitcoinpapa/projects/uvm-diseno-logico-dispensadora-2026c`  
**Rama Git:** `main`

---

## 1. RESOLUCIÓN DE CONTROLES PENDIENTES

### Control 1: Depuración del Expediente de Visto Bueno
- Se actualizaron `reports/INFORME_AUDITORIA_VISTO_BUENO.md` y `reports/INFORME_AUDITORIA_VISTO_BUENO.txt`.
- Se eliminaron las casillas premarcadas de aprobación docente y frases como «100% conforme» o «certificación oficial».
- La sección final se estructuró como una plantilla en blanco con casillas desmarcadas `[ ]` para la evaluación objetiva del docente o jurado calificador.

### Control 2: Reconciliación de Hashes y Métricas Reales en Manifiestos
Se midieron directamente los archivos reales en disco mediante `hashlib.sha256` y `stat().st_size`, reconciliando las discrepancias de reportes previos:
- `circuits/NETLIST.csv`: **21.709 bytes** | SHA-256: `9117f9567d3225a85e8a42093bb57000080385b8f0829b39b171c0e220c57080` (red de 209 componentes físicos y 858 pines de conexión).
- `circuits/BOM.csv`: **1.583 bytes** | SHA-256: `727384f5511fdb011275d0c876392727bde61a5a1025779a9b0d81beff1d0f7a` (15 familias agrupadas en inventario técnico).
- `dist/libro_tecnico_v4.pdf`: **980.447 bytes** | SHA-256: `3312dbd4d11a95f8bbaae7f284f634ab8b6a464c157b9a81eff906e50a973d06` (26 páginas A4 portrait).
- `dist/libro_publico_v4.pdf`: **980.263 bytes** | SHA-256: `e955748b6436d67f3db81d4bb3f7dda73ff40de1bf2bd148220e4b4e8ee8cbcf` (26 páginas anonimizadas).
- `dist/ENTREGA_UVM_2026C_DISPENSADORA.zip`: **28.398.018 bytes** | SHA-256: `1d00477cf49002b2ba70469c8f16b2770091a3d3ffa8d801d2ebdd631ae38ba5` (empaquetado sin archivos temporales ni `.git`).

### Control 3: Correlación de Bloques (Anteproyecto vs. Netlist Física)
- **En Anteproyecto Didáctico:** Las 7 etapas siguen un orden de flujo de señal: [1] Selección de producto (teclas), [2] Validación de crédito (74LS74), [3] Codificador de prioridad (74LS148), [4] Multiplexor de datos (74LS151), [5] Lógica de control (compuertas AND/OR), [6] Decodificador de salida (74LS138) y [7] Actuadores de potencia.
- **En Netlist e Implementación Física:** La arquitectura conserva exactamente la función de cada etapa pero añade estabilidad síncrona: Bloque 1 (Botonera acondicionada por RC y Schmitt), Bloque 2 (74LS148 con inversores), Bloque 3 (74LS151), Bloque 4 (74LS74), Bloque 5 (Cerrojo 273/157), Bloque 6 (FSM Moore y temporizador 555/163) y Bloque 7 (Potencia MOSFET con flyback y decodificador 74LS138). Ambas representaciones son plenamente coherentes y equivalentes.

### Control 4: Verificación de Conexiones de U12 (SN74LS74A), Borrado, Latch y Temporizador
- **Biestable SN74LS74A (U12):**
  - Pin 1 (1/CLR) y Pin 10 (2/CLR): Conectados a la red de inicialización general `RESET_N`.
  - Pin 4 (1/PRE) y Pin 13 (2/PRE): Conectados a `+5V` (inactivos).
  - Pin 3 (1CLK) y Pin 11 (2CLK): Conectados al reloj central `CLK` (100,7 Hz).
  - Pin 2 (1D): Conectado a la señal `CRED_D`.
  - Pin 5 (1Q): Conectado a `CRED`.
  - Pin 12 (2D): Conectado a `LOCK_D`.
  - Pin 9 (2Q): Conectado a `LOCK`.
- **Borrado de Crédito:** Es síncrono. Al activarse el sensor de tolva `FIN`, la lógica combinacional fuerza `CRED_D = 0`. En el siguiente flanco ascendente de reloj `CLK`, la salida `CRED` pasa a `0`.
- **Retención de Selección (Latch):** El multiplexor CD74HCT157 (U13) conmuta ante `LOCK = 1` realimentando las salidas del registro CD74HCT273 (U14) hacia sus entradas, congelando las líneas $R_2..R_0$ hacia el 74LS138 durante el despacho.
- **Cálculo del Temporizador TLC555 + 74LS163A:**
  - $R_A = 10\text{ k}\Omega$, $R_B = 66,5\text{ k}\Omega$, $C_T = 100\text{ nF}$.
  - $T_{\text{high}} = 0,693 \cdot 76,5\text{ k}\Omega \cdot 100\text{ nF} = 5,30\text{ ms}$; $T_{\text{low}} = 0,693 \cdot 66,5\text{ k}\Omega \cdot 100\text{ nF} = 4,61\text{ ms}$; Periodo $T = 9,91\text{ ms}$ ($f \approx 100,7\text{ Hz}$).
  - Divisor de 8 bits en cascada (2x 74LS163A, 256 ciclos): $T_{\text{timeout}} = 256 \times 9,91\text{ ms} = 2,537\text{ s} \approx 2,56\text{ s}$.

### Control 5: Contenido Real del Marco Teórico e Índice del PDF
- El marco teórico cuenta con tres capítulos explícitos con desarrollo sustantivo y fórmulas analíticas:
  - **Capítulo 4 (Página 06, 1 pág):** Marco Teórico I · Lógica Combinacional SSI/MSI (74LS148, 74LS151, 74LS138).
  - **Capítulo 5 (Página 07, 1 pág):** Marco Teórico II · Lógica Secuencial y Memoria (74LS74A, TLC555, 74LS163A).
  - **Capítulo 6 (Página 08, 1 pág):** Marco Teórico III · Familias Lógicas e Interfaz (74LS vs 74HCT, MOSFET IRLZ44N, flyback 1N4007).
- El índice en la Página 02 (`.toc-grid`) posee 24 entradas distribuidas en 2 columnas, coincidiendo exactamente con la numeración de páginas (03 a 26) de `dist/libro_tecnico_v4.pdf`.

### Control 6: Requisitos Pendientes Claramente Delimitados
- La simulación interactiva en Proteus ISIS, la construcción física de la maqueta y la grabación del video explicativo se mantienen formalmente clasificados como pendientes de comprobación o de ejecución física.

### Control 7: Preservación de la Calidad Editorial y del Historial Git
- Se conservaron todas las mejoras tipográficas (Arial TrueType), diagramas vectoriales a página completa exclusiva (Páginas 11, 14, 15, 16, 17) y la colección de respaldos ASCII (Páginas 23, 24, 25).
- El historial Git permanece intacto, sin reinicios ni reescritura de commits, y sin ejecución de `git push`.

---

## 2. MATRIZ DE ESTADO DE VERIFICACIÓN DEL PROYECTO

### A. Verificado Mediante Prueba
Elementos validados algorítmicamente mediante software ejecutable y baterías de prueba automatizadas:
1. **Modelo Lógico de Referencia:** 4 pruebas unitarias aprobadas (`test_modelo_logico.py`).
2. **Lógica TTL Combinacional y Secuencial:** 13 pruebas unitarias aprobadas (`test_logica_ttl.py`).
3. **Simulación de Netlist Física por Contactos:** 7 pruebas unitarias aprobadas sobre 209 componentes y 858 pines (`test_netlist.py`).
4. **Espacio Combinacional Completo:** 65.536 combinaciones evaluadas sin colisiones entre pulsadores de teclado y sensores de stock.
5. **Ensayo Determinista de Estrés:** 2.048 flancos de reloj síncronos bajo semilla determinista 2026 sin dobles despachos ni activaciones simultáneas de potencia.
6. **Traza Digital Estándar:** Generación del archivo Value Change Dump `tests/tablas/netlist.vcd` (11.505 bytes).
7. **Anonimización Criptográfica:** Ausencia de nombres y cédulas en `dist/libro_publico_v4.pdf` comprobada con `pdftotext` y expresiones regulares.
8. **Parámetros Físicos del PDF:** 26 páginas exactas A4 vertical (594.96 × 841.92 pts) y fuentes Arial embebidas comprobadas con `pdfinfo` y `pdffonts`.

### B. Verificado Documentalmente
Elementos cuya exactitud técnica, teórica y editorial está plenamente desarrollada y comprobada en el expediente:
1. **Restitución Literal de Objetivos:** Objetivo general y tres específicos idénticos a `01_fuentes_originales/Anteproyecto_Dispensadora_Definitivo.pdf`.
2. **Marco Teórico de Tres Capítulos:** Fundamentación académica en lógica combinacional (pág. 06), secuencial (pág. 07) y familias/interfaz (pág. 08).
3. **Deducción Gate-Level y Mapas de Karnaugh:** Deducción de bits de prioridad A2, A1, A0 por minitérminos y tabla de 8 filas de $\text{HAB} = \text{SEL\_VAL} \cdot \text{CRED} \cdot \text{DISP\_SEL}$ (págs. 09 y 10).
4. **Láminas Técnicas a Página Completa Exclusiva:** Arquitectura (pág. 11), FSM Moore (pág. 14), Driver de Potencia (pág. 15), Cronograma temporal (pág. 16) y Plano de Gabinete (pág. 17).
5. **Lista de Materiales (BOM) en Anexo:** Inventario técnico consolidado de 209 componentes y 32 CIs en la página 21 (Anexo A).
6. **Aparato Crítico APA 7:** Citas bibliográficas y hojas de datos en página 20 con sangría francesa directa.
7. **Colección de 5 Esquemas ASCII:** Anexos C.1, C.2 y C.3 (págs. 23 a 25) con diagramación textual íntegra.
8. **Pinouts DIP y Protocolo de Laboratorio:** Terminales de CIs TTL en página 22 (Anexo B) y guía de taller de 4 fases en página 26 (Anexo D).

### C. Pendiente de Comprobación
Elementos que cuentan con especificación completa pero requieren ejecución en un entorno específico de software:
1. **Simulación Esquemática en Proteus ISIS v8.13+:**
   - *Estado actual:* Documentado con guía de carga paso a paso y valores de componentes.
   - *Motivo:* El entorno de desarrollo opera sobre Linux (sin disponibilidad nativa de Proteus ISIS ni emulación Wine instalada).
   - *Acción requerida:* Apertura y ensayo interactivo del circuito esquemático en una estación de trabajo bajo sistema operativo Windows.

### D. Pendiente de Ejecución Física
Elementos de manufactura, taller y producción audiovisual que requieren recursos y sesiones presenciales:
1. **Construcción y Ensamble de la Maqueta Física:**
   - *Estado actual:* Planos isométricos acotados de gabinete en MDF de 9 mm, distribución de bandejas y BOM completa documentados.
   - *Acción requerida:* Corte de tableros, devanado de espirales de 25 mm, montaje de 8 motorreductores Pololu y cableado de protoboards/PCB en banco de taller.
2. **Grabación y Edición del Video Explicativo de Defensa:**
   - *Estado actual:* Escaleta y guion técnico detallados en `defensa/GUION_VIDEO.md` (6 escenas, 12 a 15 minutos).
   - *Acción requerida:* Grabación en cámara de la sustentación técnica y demostración audiovisual una vez realizada la evaluación preliminar.

---
