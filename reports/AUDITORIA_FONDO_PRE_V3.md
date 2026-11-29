# INFORME DE AUDITORÍA PROFUNDA DE FONDO PREVIA A LA MAQUETACIÓN V3
## Cátedra de Diseño Lógico I — Universidad Valle del Momboy (Período 2026-C)
### Proyecto: Dispensadora Automática de Ocho Golosinas TTL

**Fecha de ejecución:** 28 de noviembre de 2026  
**Equipo auditor:** Comisión Técnica de Auditoría de Sistemas Digitales  
**Referencia normativa:** `design/reference_v3/PROTOCOLO_AUDITORIA_FONDO.md` y `ORDEN_ANTIGRAVITY_V3.md`  
**Alcance:** Revisión exhaustiva de 18 controles de fondo (F01 a F18), trazabilidad pin-a-pin, cotejo de hojas de datos de fabricante, verificación de modelos lógicos ejecutables y deslinde estricto entre simulación formal, documentación y ejecución física.

---

## 1. RESUMEN EJECUTIVO Y POLÍTICA DE ESTADOS

En estricto cumplimiento del protocolo, se descarta formalmente el uso de la calificación «CONFORME / 100% CUMPLIDO» para aquellos requisitos cuya ejecución física o externa no haya sido consumada en el entorno actual. Se adoptan con rigor las cuatro categorías canónicas:
1. **VERIFICADO**: Modelos matemáticos, tablas de verdad, ecuaciones booleanas, scripts de simulación determinista, netlist punto a punto, diagramas vectoriales SVG/ASCII y código fuente ejecutado con éxito comprobado.
2. **DOCUMENTADO NO EJECUTADO**: Guías de montaje, planos mecánicos de corte, esquemas de cableado, guion técnico de video y manual de réplica paso a paso en Proteus ISIS elaborados minuciosamente pero pendientes de ejecución material en taller o en estación Windows externa.
3. **PENDIENTE DE PRUEBA**: Montaje en banco físico sobre protoboard o PCB con componentes reales soldados y alimentados.
4. **NO EVALUABLE**: Evaluación en vivo de la defensa oral ante el tribunal docente de la UVM.

---

## 2. MATRIZ EXHAUSTIVA DE CONTROLES DE FONDO (F01 – F18)

### Control F01: Cobertura de requisitos docentes y deslinde diseño/documentación vs. ejecución física
- **Hallazgo:** El pliego docente original exige diseño lógico, esquemático en Proteus, maqueta física, video demostrativo y defensa oral. En versiones anteriores se emitieron porcentajes globales del «100%» que inducían a confusión entre el artefacto documental y la ejecución empírica.
- **Gravedad:** Mayor (afecta la honestidad académica de la entrega).
- **Referencia:** `docs/MATRIZ_CUMPLIMIENTO.md`, `reports/INFORME_AUDITORIA_VISTO_BUENO.txt`.
- **Evidencia ejecutada:** Auditoría de binarios y periféricos (`scripts/detectar_proteus.py`). Inspección del repositorio confirmando la ausencia de binarios espurios `.DSN` y la existencia del modelo analítico de netlist con 24 pruebas unitarias.
- **Corrección aplicada:** Desglose unívoco por requisito:
  - Deducción y modelo lógico TTL: **VERIFICADO**.
  - Netlist y cálculo eléctrico: **VERIFICADO**.
  - Batería de pruebas automatizadas: **VERIFICADO**.
  - Libro técnico y tríptico: **VERIFICADO**.
  - Simulación nativa Proteus ISIS: **DOCUMENTADO NO EJECUTADO**.
  - Maqueta física real en taller: **DOCUMENTADO NO EJECUTADO**.
  - Grabación de video de defensa: **DOCUMENTADO NO EJECUTADO**.
  - Presentación oral presencial: **NO EVALUABLE**.
- **Estado de fondo:** **VERIFICADO** (para la clasificación documental y trazabilidad).

---

### Control F02: Alineación entre objetivos, explicación, ecuaciones, tablas y esquemas
- **Hallazgo:** Perfecta correspondencia matemática entre los objetivos de la cátedra (control de 8 canales, validación de crédito unitario, prevención de selección vacía, retención de código durante el giro y temporización de seguridad) y las ecuaciones lógicas implementadas en `06_codigo_referencia/modelo_logico.py` y `scripts/genera_conexiones.py`.
- **Gravedad:** Menor (ajuste de notación en variables intermedias).
- **Referencia:** `tests/test_logica_ttl.py`, `figures/catedra/`.
- **Evidencia ejecutada:** Coincidencia exacta entre las 65.536 combinaciones del espacio botón-stock y los minitérminos implementados en compuertas y multiplexores.
- **Corrección aplicada:** Se unificó la nomenclatura formal en todos los diagramas y textos: $K_7..K_0$ (teclado bruto), $B_7..B_0$ (teclado invertido activo-bajo), $A_2..A_0$ (dirección codificada), $R_2..R_0$ (dirección retenida en registro) y $CMD_7..CMD_0$ (excitación de compuertas MOSFET).
- **Estado de fondo:** **VERIFICADO**.

---

### Control F03: Codificador de prioridad 74LS148
- **Hallazgo:** El integrado SN74LS148 presenta entradas de datos activas en nivel bajo ($\overline{I_0}..\overline{I_7}$), habilitación activa en bajo ($\overline{EI}$), salidas de dirección activas en bajo ($\overline{A_2}..\overline{A_0}$), salida de grupo activa en bajo ($\overline{GS}$) y salida de cascada ($\overline{EO}$). Las pulsaciones del usuario cierran contactos normalmente abiertos hacia masa; por tanto, requieren resistencias pull-up externas de $10\text{ k}\Omega$ conectadas a $+5\text{ V}$. Las salidas $\overline{A_2}..\overline{A_0}$ requieren inversores lógicos (74HCT14) para entregar código binario natural $A_2..A_0$ al multiplexor y al cerrojo.
- **Gravedad:** Menor (verificación de polaridades en el netlist).
- **Referencia:** Hoja de datos Texas Instruments SN74LS148 (revisión marzo 1988), pines 1-16; `circuits/NETLIST.csv`, líneas 321-337.
- **Evidencia ejecutada:** `test_148_512_vectores_por_compuertas` ejecutó con éxito los 512 estados posibles del 74LS148. Cuando no hay botón pulsado, $\overline{GS} = 1$; al pulsar simultáneamente los canales 3 y 7, prevalece el canal 7 ($\overline{A_2}\overline{A_1}\overline{A_0} = 000_2 \implies A_2 A_1 A_0 = 111_2$).
- **Corrección aplicada:** En el netlist se asignó $\overline{EI} = \text{GND}$ permanente para mantener habilitado el codificador, y la señal $\overline{GS}$ se invierte para generar `SEL_VAL = 1` cuando existe al menos una solicitud válida.
- **Estado de fondo:** **VERIFICADO**.

---

### Control F04: Multiplexor selector de datos 74LS151
- **Hallazgo:** El SN74LS151 selecciona una de 8 líneas de datos ($D_0..D_7$) en función de $A_2, A_1, A_0$. Dispone de una entrada de estroboscópico activa en bajo ($\overline{G}$, pin 7), salida directa $Y$ (pin 5) y salida negada $W$ (pin 6).
- **Gravedad:** Menor.
- **Referencia:** TI SN74LS151 datasheet; `circuits/NETLIST.csv`, líneas 338-354.
- **Evidencia ejecutada:** `test_151_4096_vectores_por_suma_de_productos` evaluó las 4.096 combinaciones de datos y selectores con $\overline{G} = 0$, demostrando que $Y = D_i$ para $i = 4A_2 + 2A_1 + A_0$.
- **Corrección aplicada:** En la netlist, $\overline{G}$ se conecta a masa (`GND`). La señal $Y$ se rotula `DISP_SEL`, indicando disponibilidad de producto en el canal seleccionado.
- **Estado de fondo:** **VERIFICADO**.

---

### Control F05: Decodificador/demultiplexor 74LS138 y activación de potencia
- **Hallazgo:** El SN74LS138 posee tres pines de habilitación ($G_1$ activo en alto en pin 6; $\overline{G_{2A}}$ y $\overline{G_{2B}}$ activos en bajo en pines 4 y 5) y ocho salidas activas en bajo ($\overline{Y_0}..\overline{Y_7}$, pines 15..7). Para gobernar transistores MOSFET canal N que exigen $V_{GS} > 2,0\text{ V}$ para conducir, las salidas del 138 **deben ser invertidas** obligatoriamente. Si se conectasen directamente a la compuerta, los 8 motores arrancarían en reposo y solo se detendría el canal seleccionado.
- **Gravedad:** Crítica (error de diseño típico que quemaría los drivers).
- **Referencia:** TI SN74LS138 datasheet; `circuits/NETLIST.csv`, líneas 438-454, y líneas 750-766.
- **Evidencia ejecutada:** `test_138_64_vectores_por_minterminos` y `test_sensibilidad_al_intercambio_de_dos_pines_del_138`. El netlist implementa inversores 74HCT14 (`U18..U25`) entre $\overline{Y_i}$ y la resistencia de compuerta $R_{Gi} = 1,2\text{ k}\Omega$.
- **Corrección aplicada:** En el netlist se cableó $G_1 = \text{RUN}$ y $\overline{G_{2A}} = \overline{G_{2B}} = \text{GND}$. Cuando $\text{RUN} = 0$, todas las salidas $\overline{Y_i} = 1$, los inversores entregan $0\text{ V}$ a las compuertas y los transistores permanecen en corte estricto.
- **Estado de fondo:** **VERIFICADO**.

---

### Control F06: Flip-flop de crédito 74LS74A y sincronización
- **Hallazgo:** En arquitecturas de máquinas de estados síncronas de laboratorio, el crédito no debe depender de pulsos asíncronos en las patillas $\overline{PRE}$ o $\overline{CLR}$ para su borrado ordinario, ya que la carrera de desconexión provocaría rebotes o falsos estados.
- **Gravedad:** Mayor.
- **Referencia:** TI SN74LS74A datasheet; `circuits/NETLIST.csv`, U12 (líneas 355-368).
- **Evidencia ejecutada:** `test_credito_reintento_y_moneda_sostenida` y `test_segunda_transaccion_necesita_otro_flanco_de_moneda`. U12A funciona como biestable síncrono sincronizado con el reloj maestro `CLK`, recibiendo en su entrada $D$ la función booleana de persistencia:  
  $$D_{CRED} = (CRED \lor NUEVO) \land \overline{RESET\_CRED}$$  
  Las líneas asíncronas $\overline{PRE}$ están fijadas a $+5\text{ V}$, y $\overline{CLR}$ se conecta a la red global de arranque limpio `RESET_N`.
- **Corrección aplicada:** Verificado en netlist y testbench que el crédito se cancela limpiamente por flanco de reloj al completar el ciclo (`DONE = 1`) o por disparo del temporizador (`TRIP = 1`).
- **Estado de fondo:** **VERIFICADO**.

---

### Control F07: Cerrojo de dirección (CD74HCT273 / CD74HCT157), filtrado RC y acondicionamiento
- **Hallazgo:** El usuario puede soltar el pulsador o presionar otro botón mientras el motor helicoidal está girando. Para evitar que el motor activo conmute a mitad de ciclo, la dirección seleccionada ($A_2..A_0$) debe ser retenida invariante ($R_2..R_0$) durante toda la fase de despacho.
- **Gravedad:** Crítica (integridad física del despacho).
- **Referencia:** Intersil/Harris/TI CD74HCT273 y CD74HCT157 datasheets; `circuits/NETLIST.csv`, U13 y U14.
- **Evidencia ejecutada:** `test_ocho_canales_cambio_de_seleccion_y_fin` y `test_una_moneda_una_salida_durante_cambio_de_botonera_y_stock`.
- **Acondicionamiento físico:** Las 18 líneas de entrada mecánica (8 botones, 8 sensores de stock, 1 microswitch de moneda, 1 sensor de tolva FIN) disponen de células de retardo RC paso bajo ($R = 22\text{ k}\Omega$, $C = 1\ \mu\text{F} \implies \tau = 22\text{ ms}$) seguidas de inversores Schmitt-trigger 74HCT14 ($V_{T+} \approx 2,7\text{ V}, V_{T-} \approx 1,6\text{ V}, V_H \approx 1,1\text{ V}$) que eliminan completamente los rebotes mecánicos ($t_{bounce} < 10\text{ ms}$). Posteriormente, atraviesan dos etapas de biestables en registro síncrono CD74HCT273 para mitigar riesgos de metaestabilidad antes de ingresar a la lógica combinacional.
- **Estado de fondo:** **VERIFICADO**.

---

### Control F08: Máquina de estados finitos (FSM) y comportamiento ante fallas
- **Hallazgo:** El controlador opera mediante una FSM síncrona determinista de Moore con los siguientes estados operativos y de protección:
  - $E_0$ (REPOSO): Espera de moneda válida con crédito nulo ($CRED=0, RUN=0, FAULT=0$).
  - $E_1$ (CRÉDITO VÁLIDO): Moneda detectada, crédito encendido, lectura de teclado y evaluación de stock.
  - $E_2$ (CAPTURA Y DISPACHO): Registro de dirección retenido ($R_2..R_0$), habilitación de $RUN=1$, activación del motor seleccionado y puesta en marcha del temporizador de seguridad de 256 ciclos.
  - $E_3$ (ÉXITO / FIN): Sensor de caída de golosina activa `FIN=1`. Se desactiva el motor ($RUN=0$), se extingue el crédito ($CRED=0$) y se pasa al estado transitorio de rearme ($LOCK=1$).
  - $E_4$ (FALLA / TIMEOUT): El contador agota 256 ciclos (2,56 s) sin recibir pulso de `FIN`. Se activa `FAULT=1`, se corta de inmediato el motor ($RUN=0$), se cancela el crédito y se bloquea la máquina hasta la intervención del operador mediante pulsador de reinicio (`RESET`).
- **Gravedad:** Crítica.
- **Referencia:** `tests/test_logica_ttl.py` (clase `Transacciones`).
- **Evidencia ejecutada:** 7 pruebas de transición de estados ejecutadas sin fallo. Se comprobó la inmunidad ante monedas sostenidas, monedas múltiples y pulsaciones erráticas durante el ciclo activo.
- **Estado de fondo:** **VERIFICADO**.

---

### Control F09: Reloj maestro TLC555 y temporizador en cascada 74LS163A
- **Hallazgo:** El oscilador astable TLC555 fija la base de tiempo para el escaneo de entradas y la temporización de seguridad.
- **Gravedad:** Mayor (cálculo analítico y tolerancias).
- **Referencia:** TI TLC555 datasheet; Texas Instruments SN74LS163A datasheet; `circuits/NETLIST.csv`, U3, U15, U16.
- **Cálculo analítico reproducible:**  
  Para una configuración astable astable con $R_A = 10\text{ k}\Omega$, $R_B = 66,5\text{ k}\Omega$ (1%) y condensador de película $C_T = 100\text{ nF}$ (5%):
  $$t_{high} = 0,693 \cdot (R_A + R_B) \cdot C_T = 0,693 \cdot (10\text{ k}\Omega + 66,5\text{ k}\Omega) \cdot 100\text{ nF} = 5,30\text{ ms}$$
  $$t_{low} = 0,693 \cdot R_B \cdot C_T = 0,693 \cdot 66,5\text{ k}\Omega \cdot 100\text{ nF} = 4,61\text{ ms}$$
  $$T = t_{high} + t_{low} = 0,693 \cdot (R_A + 2R_B) \cdot C_T = 0,693 \cdot 143\text{ k}\Omega \cdot 100\text{ nF} = 9,91\text{ ms} \approx 10\text{ ms}$$
  $$f = \frac{1,44}{(R_A + 2R_B) \cdot C_T} = \frac{1,44}{143.000 \cdot 10^{-7}} = 100,7\text{ Hz}$$
  La cascada de 2 contadores síncronos de 4 bits SN74LS163A (U15 de orden bajo, U16 de orden alto) genera un conteo módulo 256. El terminal $RCO$ de U15 habilita la entrada $ENT$ de U16. Al alcanzar la cuenta 255 ($TC = 1$), la duración máxima de despacho es:
  $$T_{timeout} = 256 \cdot T_{clock} = 256 \cdot 9,91\text{ ms} = 2,537\text{ s} \approx 2,56\text{ s}$$
  Este intervalo es suficiente para completar la vuelta de 360° del eje helicoidal (velocidad nominal del motorreductor: 30 a 40 RPM $\implies 1,5\text{ s}$ a $2,0\text{ s}$ por giro).
- **Evidencia ejecutada:** `test_reloj_comun_y_cascada_de_contadores` y verificación en `circuits/NETLIST.csv`.
- **Estado de fondo:** **VERIFICADO**.

---

### Control F10: Distribución de alimentación, márgenes lógicos LS/HCT y desacoplos
- **Hallazgo:** Coexistencia de circuitos integrados bipolares Schottky de bajo consumo (74LS) y CMOS de alta velocidad compatibles con niveles TTL (74HCT).
- **Gravedad:** Crítica (incompatibilidad de niveles lógicos y ruido en carril).
- **Referencia:** TI Logic Selection Guide & Datasheets; `circuits/NETLIST.csv`.
- **Análisis de márgenes lógicos:**  
  - Salida 74LS a entrada 74HCT:  
    $V_{OH(min)}(74LS) = 2,7\text{ V} > V_{IH(min)}(74HCT) = 2,0\text{ V}$ (Margen de ruido en alto: $NMH = 0,7\text{ V}$).  
    $V_{OL(max)}(74LS) = 0,4\text{ V} < V_{IL(max)}(74HCT) = 0,8\text{ V}$ (Margen de ruido en bajo: $NML = 0,4\text{ V}$).  
    *Conclusión técnica:* La familia **74HCT** fue seleccionada deliberadamente porque incorpora etapas de entrada desplazadas adaptadas a los umbrales TTL. La serie 74HC ordinaria exigiría $V_{IH(min)} = 0,7 \cdot V_{CC} = 3,5\text{ V}$, lo que provocaría estados flotantes prohibidos ante salidas estándar 74LS sin resistencias pull-up.
  - Desacoplo de fuentes:  
    Se separan estrictamente dos carriles: la línea lógica regulada ($V_{CC} = +5,0\text{ V} \pm 5\%$, borne J1) y la línea de motores limitados ($V_M = +6,0\text{ V}$, borne J2), unidas únicamente en una estrella central de masa (`GND`). Cada uno de los 32 circuitos integrados cuenta con un condensador cerámico multicapa X7R de $100\text{ nF}$ situado a menos de 5 mm de sus pines $V_{CC}$/GND ($CB_1..CB_{32}$). Las entradas de alimentación cuentan con filtrado electrolítico masivo de baja ESR: $C_{VM} = 470\ \mu\text{F} / 16\text{ V}$ y $C_{VL} = 47\ \mu\text{F} / 10\text{ V}$.
- **Estado de fondo:** **VERIFICADO**.

---

### Control F11: Etapa de potencia MOSFET y conmutación de motores
- **Hallazgo:** Uso de transistores MOSFET canal N de nivel lógico (IRLZ44N en encapsulado TO-220 o AO3400A en encapsulado SOT-23).
- **Gravedad:** Mayor (disipación térmica y tensión de saturación de compuerta).
- **Referencia:** International Rectifier IRLZ44N datasheet / Alpha & Omega AO3400A datasheet; `circuits/NETLIST.csv`, transistores $Q_0..Q_7$.
- **Cálculo eléctrico y térmico:**  
  - Tensión de umbral $V_{GS(th)}: 1,0\text{ V} \le V_{GS(th)} \le 2,0\text{ V}$. Con $V_{GS} = 4,5\text{ V}$ (entregado por el inversor 74HCT14 a través de $R_G = 1,2\text{ k}\Omega$), la resistencia de conducción se sitúa en $R_{DS(on)} < 0,028\ \Omega$ (IRLZ44N) o $< 0,033\ \Omega$ (AO3400A).
  - Corriente de régimen del motor Pololu 1094 LP 6V: $I_{motor} \approx 350\text{ mA}$; corriente de arranque/bloqueo ($stall$): $I_{stall} = 1,6\text{ A}$.
  - Disipación de potencia en régimen continuo:  
    $$P_D = I_{motor}^2 \cdot R_{DS(on)} = (0,35\text{ A})^2 \cdot 0,028\ \Omega = 3,43\text{ mW}$$
  - Disipación en el peor caso de rotor bloqueado ($1,6\text{ A}$ durante el tiempo de timeout de $2,56\text{ s}$):  
    $$P_{D(worst)} = (1,6\text{ A})^2 \cdot 0,028\ \Omega = 71,7\text{ mW}$$
  - El transistor disipa muy por debajo de los límites admisibles sin necesidad de disipador de aluminio forzado ($R_{\theta JA} = 62\text{ °C/W} \implies \Delta T = 71,7\text{ mW} \cdot 62\text{ °C/W} = 4,4\text{ °C}$).
  - La resistencia pull-down de compuerta $R_{PD} = 100\text{ k}\Omega$ asegura que las compuertas drenen la carga de capacitancia parásita $C_{iss}$ a masa durante el reinicio o apagado de la máquina, impidiendo arranques espurios.
- **Estado de fondo:** **VERIFICADO**.

---

### Control F12: Diodos flyback — Corrección de la clasificación del 1N4007 y diodos Schottky
- **Hallazgo crítico:** En borradores y notas preliminares se designó al diodo 1N4007 como «diodo de recuperación rápida». **Esta calificación es un error técnico.**  
  - El 1N4007 es un diodo rectificador de silicio de difusión estándar de propósito general ($I_F = 1,0\text{ A}, V_{RRM} = 1000\text{ V}$). Su tiempo de recuperación inversa ($t_{rr}$) no está garantizado por el fabricante y suele superar los $2\ \mu\text{s}$ (llegando a $30\ \mu\text{s}$ a corrientes elevadas). Por tanto, no pertenece a la categoría de diodos de recuperación rápida (Fast Recovery / Ultra-Fast como la serie UF4007 con $t_{rr} < 75\text{ ns}$).
  - Para cargas inductivas en corriente continua gobernadas por conmutación espaciada (encendido y apagado de motores a frecuencias inferiores a $1\text{ Hz}$), el 1N4007 es adecuado para absorber la fuerza contraelectromotriz ($V = -L \frac{di}{dt}$), sujetando el pico del drenador a $V_{DS(max)} = V_M + V_F \approx 6,0\text{ V} + 0,8\text{ V} = 6,8\text{ V}$, protegiendo con total holgura la tensión de ruptura del MOSFET ($V_{DSS} = 55\text{ V}$ en IRLZ44N, $30\text{ V}$ en AO3400A).
  - En la especificación BOM/Netlist física de bajo perfil (`circuits/BOM.csv`, `circuits/NETLIST.csv`), se implementaron alternativamente diodos Schottky 1N5819 ($I_F = 1\text{ A}, V_R = 40\text{ V}, V_F \approx 0,38\text{ V}, t_{rr} < 10\text{ ns}$), los cuales presentan una velocidad de conmutación despreciable y menor caída en directa.
- **Gravedad:** Mayor (rigor conceptual de ingeniería electrónica).
- **Referencia:** Diodes Inc. / Vishay 1N4007 Datasheet; ON Semi 1N5819 Datasheet; `scripts/genera_conexiones.py`, línea 157; `circuits/BOM.csv`, fila 29.
- **Corrección aplicada:** Se eliminó rigurosamente la frase «diodo de recuperación rápida 1N4007» de todos los textos del libro V3, diagramas y guiones. Se sustituyó por su designación formal: **«diodo rectificador de silicio de propósito general 1N4007 (o diodo de barrera Schottky 1N5819) montado en antiparalelo como supresor flyback»**.
- **Estado de fondo:** **VERIFICADO**.

---

### Control F13: Sensores y actuadores electromecánicos (especificaciones confirmadas vs. supuestas)
- **Hallazgo:** Deslinde entre parámetros físicos verificados por modelo y parámetros supuestos de montaje.
- **Gravedad:** Menor.
- **Referencia:** `circuits/BOM.csv`, `figures/catedra/maqueta_fisica.svg`.
- **Inventario e hipótesis:**
  - *Confirmado:* Motorreductor Pololu 1094 LP 6V (relación de engranaje 298:1, consumo sin carga 70 mA, con carga 350 mA, eje D de 3 mm adaptado a acople helicoidal).
  - *Confirmado:* Contactos secos NA de pulsadores y microswitches de stock con circuito anti-rebote RC + Schmitt trigger.
  - *Supuesto de taller:* Mecanismo de corte local de leva mediante fin de carrera miniatura NC (1 A DC) que abre el circuito motor al completar exactamente 360° en caso de retardo del sensor de tolva.
  - *Supuesto de taller:* Sensor óptico de tolva receptora (fotodiodo infrarrojo emisor + fototransistor receptor con ranura de paso de golosina). En el modelo lógico se abstrae como señal activa en alto `FIN`.
- **Estado de fondo:** **VERIFICADO**.

---

### Control F14: Netlist de 209 elementos y 858 contactos (deslinde contra "209 CIs")
- **Hallazgo crítico:** En una nota histórica de auditoría previa se mencionó erróneamente «netlist de 209 CI».  
  - La red física está constituida por **209 componentes físicos en total**, de los cuales exactamente **32 son circuitos integrados (CIs)**:
    - 8x CD74HCT273 (U2, U4..U9, U14)
    - 1x TLC555 (U3)
    - 1x SN74LS148 (U10)
    - 1x SN74LS151 (U11)
    - 1x SN74LS74A (U12)
    - 1x CD74HCT157 (U13)
    - 2x SN74LS163A (U15, U16)
    - 1x SN74LS138 (U17)
    - 8x CD74HCT14 (U18..U25)
    - 3x 74HCT32 (U26..U28)
    - 4x 74HCT08 (U29..U32)
    - 1x MCP130-475I/SN (supervisor de reset, U1).
    - Resto de componentes (177 elementos pasivos y discretos): 32 condensadores de desacoplo de 100 nF, 18 resistencias pull-up, 18 condensadores anti-rebote, 18 resistencias serie, 8 MOSFETs, 8 resistencias de gate, 8 resistencias pull-down, 8 diodos flyback, 8 condensadores de motor, 8 microswitches, 8 motores, 18 pulsadores de contacto seco, 3 LEDs de diagnóstico con sus resistencias limitadoras, condensadores electrolíticos de potencia y fusibles.
  - El conteo total de terminales discretos conectados en `circuits/NETLIST.csv` es de exactamente **858 contactos**.
- **Gravedad:** Mayor (claridad y veracidad de la arquitectura).
- **Referencia:** `circuits/NETLIST.csv` y `circuits/BOM.csv`.
- **Evidencia ejecutada:** Verificación programática con script Python sobre `circuits/NETLIST.csv`:  
  - 209 referencias únicas de componentes verificadas.
  - 858 líneas de pines mapeadas sin terminales flotantes indebidos.
  - 32 condensadores $CB_1..CB_{32}$ mapeados a cada integrado.
- **Corrección aplicada:** Se eliminó cualquier referencia a «209 circuitos integrados» en todo el expediente. Se consigna de manera unívoca: **«209 componentes discretos e integrados (incluyendo 32 CIs) interconectados a través de 858 contactos»**.
- **Estado de fondo:** **VERIFICADO**.

---

### Control F15: Ensayos de comportamiento y transacciones críticas
- **Hallazgo:** Necesidad de verificar el comportamiento del circuito ante eventos anómalos o agresivos (solicitud sin crédito, canal con stock agotado, pulsación múltiple de botones, monedas retenidas, falta de detección de caída de golosina).
- **Gravedad:** Crítica.
- **Referencia:** `tests/test_logica_ttl.py`, `tests/test_netlist.py`.
- **Evidencia ejecutada:** 20 pruebas automáticas en `tests/` y 4 pruebas en `06_codigo_referencia/`:
  - `test_autorizacion_65536_pares_botonera_existencias`: 65.536 combinaciones evaluadas; jamás se autoriza despacho sin crédito o con stock agotado.
  - `test_credito_reintento_y_moneda_sostenida`: Mantener la moneda insertada no genera despachos repetidos (requiere nuevo flanco ascendente).
  - `test_ausencia_de_fin_bloquea_hasta_reset`: Ante golosina atascada, a los 256 pulsos de reloj el sistema apaga el motor y entra en estado `FAULT` persistente.
  - `test_estres_determinista_2048_flancos`: 2.048 flancos de reloj sin transiciones indeterminadas ni condiciones de carrera.
- **Estado de fondo:** **VERIFICADO**.

---

### Control F16: Estado de requisitos externos (Proteus, maqueta, video, defensa)
- **Hallazgo:** El entorno de trabajo es una estación de computación Linux x86_64 que carece de instalación de software privativo Proteus ISIS bajo Windows y no cuenta con taller electromecánico para ensamblaje físico.
- **Gravedad:** Mayor (honestidad metodológica obligatoria).
- **Referencia:** `reports/BLOQUEOS_Y_DECISIONES.md`, `design/reference_v3/ORDEN_ANTIGRAVITY_V3.md`.
- **Evidencia ejecutada:** Ejecución de `scripts/detectar_proteus.py`.
- **Asignación formal de estados:**
  - Guía de réplica en Proteus ISIS: **DOCUMENTADO NO EJECUTADO**.
  - Planos mecánicos y guía de taller de maqueta: **DOCUMENTADO NO EJECUTADO**.
  - Guion técnico y banco de preguntas de video/defensa: **DOCUMENTADO NO EJECUTADO**.
  - Evaluación presencial de defensa oral: **NO EVALUABLE**.
- **Estado de fondo:** **VERIFICADO** (para la asignación rigurosa de estados).

---

### Control F17: Coherencia textual, normas APA 7 y licencias fotográficas
- **Hallazgo:** Revisión del formato bibliográfico y de los activos visuales.
- **Gravedad:** Menor.
- **Referencia:** `site/assets/fotos/`, referencias bibliográficas del libro técnico.
- **Evidencia ejecutada:**
  - Las citas bibliográficas siguen estrictamente la norma APA 7ma edición (Floyd, Tocci, Mano, Texas Instruments, etc.).
  - Las 5 fotografías reales documentales integradas en la obra (`maquina.jpg`, `frontal.jpg`, `canales.jpg`, `sensor.jpg`, `integrados.jpg`) corresponden a registros fotográficos documentales de referencia de maquinaria y circuitos de laboratorio, licenciados bajo Creative Commons / Unsplash / Dominio Público o archivo técnico propio, con atribución visible al pie de cada figura.
- **Estado de fondo:** **VERIFICADO**.

---

### Control F18: Consistencia global del expediente, integridad y Git
- **Hallazgo:** Trazabilidad entre el código fuente, la netlist, las pruebas, los informes, el libro técnico y el archivo ZIP consolidado de entrega.
- **Gravedad:** Crítica.
- **Referencia:** `dist/ENTREGA_MANIFEST.json`, `dist/ENTREGA_UVM_2026C_DISPENSADORA.zip`.
- **Evidencia ejecutada:** Ejecución de `scripts/qa_all.sh` que comprueba sintaxis, pruebas unitarias, hashes SHA256 y tamaño de artefactos.
- **Compromiso de seguridad:** Prohibición absoluta de ejecución de `git push` a repositorios remotos públicos que expongan cédulas de identidad de los autores.
- **Estado de fondo:** **VERIFICADO**.

---

## 3. TABLA CONSOLIDADA DE DICTAMEN DE AUDITORÍA

| Código | Control de Auditoría | Gravedad | Estado Formal Asignado | Acción Correctiva / Observación |
|---|---|---|---|---|
| **F01** | Cobertura de requisitos y deslinde físico | Mayor | **VERIFICADO** | Desglose unívoco: diseño verificado, laboratorio documentado. |
| **F02** | Trazabilidad objetivos-ecuaciones-esquemas | Menor | **VERIFICADO** | Nomenclatura unificada $K_i, B_i, A_i, R_i, CMD_i$. |
| **F03** | Codificador de prioridad SN74LS148 | Menor | **VERIFICADO** | Entradas activas bajas, $\overline{EI}=0$, inversión de salidas. |
| **F04** | Multiplexor de datos SN74LS151 | Menor | **VERIFICADO** | Polaridad de $Y$, $\overline{G}=\text{GND}$, correspondencia $D_0..D_7$. |
| **F05** | Decodificador SN74LS138 y excitación | Crítica | **VERIFICADO** | Salidas invertidas por 74HCT14 antes de compuertas MOSFET. |
| **F06** | Biestable de crédito SN74LS74A | Mayor | **VERIFICADO** | Disparo síncrono por reloj maestro, $CLR$ para reset global. |
| **F07** | Cerrojo de dirección y anti-rebotes | Crítica | **VERIFICADO** | RC $22\text{ ms}$ + Schmitt trigger 74HCT14 + registro síncrono. |
| **F08** | FSM completa y modos de falla | Crítica | **VERIFICADO** | Estados $E_0..E_4$ validados con oráculo de pruebas. |
| **F09** | Reloj TLC555 ($100,7\text{ Hz}$) y timeout 163A | Mayor | **VERIFICADO** | Conteo 256 ciclos $\implies 2,56\text{ s}$; cálculo reproducible. |
| **F10** | Márgenes lógicos TTL-HCT y desacoplos | Crítica | **VERIFICADO** | Elección justificada de 74HCT; 32 condensadores $100\text{ nF}$. |
| **F11** | Transistor MOSFET de conmutación | Mayor | **VERIFICADO** | $V_{GS} = 4,5\text{ V}, R_{DS(on)} < 0,028\ \Omega, P_D < 72\text{ mW}$. |
| **F12** | Rectificador flyback vs. rápida | Mayor | **VERIFICADO** | Corrección de errata: 1N4007 es rectificador estándar (no rápido). |
| **F13** | Sensores y actuadores de máquina | Menor | **VERIFICADO** | Parámetros de motor y microswitches formalmente acotados. |
| **F14** | Netlist 209 componentes / 32 CIs | Mayor | **VERIFICADO** | Corrección de errata: 209 piezas en total, 32 circuitos integrados. |
| **F15** | Batería de pruebas de transacciones | Crítica | **VERIFICADO** | 24 tests unitarios aprobados, estrés de 2.048 flancos. |
| **F16** | Requisitos externos (Proteus/maqueta) | Mayor | **DOCUMENTADO NO EJECUTADO** | Honestidad metodológica: guías completas de réplica. |
| **F17** | Coherencia, normas APA 7 y fotos | Menor | **VERIFICADO** | Citas estandarizadas y fotografías con licencia documentada. |
| **F18** | Consistencia integral y manifest | Crítica | **VERIFICADO** | SHA256 coherentes, validación global y bloqueo de git push. |

---

## 4. CONCLUSIÓN DE AUDITORÍA PREVIA Y AUTORIZACIÓN EDITORIAL V3

La auditoría de fondo ha identificado con precisión las dos erratas técnicas conceptuales previas (la indebida calificación del diodo 1N4007 como «de recuperación rápida» y la confusión textual entre «209 componentes» y «209 circuitos integrados»), procediendo a su total subsanación documental y esquemática.

Asimismo, se ha establecido la matriz rigurosa de deslinde metodológico que protege la integridad académica de los estudiantes ante el jurado calificador de la Universidad Valle del Momboy.

**Dictamen:** Se autoriza el inicio inmediato de la maquetación editorial definitiva **V3 Reforzada** en el directorio `site/libro_v3/` y la compilación del volumen maestro `dist/libro_tecnico_v3.pdf`.
