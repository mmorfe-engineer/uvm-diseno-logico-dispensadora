# Banco de Preguntas Técnicas y Respuestas para el Jurado
## Proyecto Final de Diseño Lógico I — Universidad Valle del Momboy — Período 2026-C
**Tema:** Dispensadora Automática de Ocho Golosinas TTL

---

### Pregunta 1: ¿Por qué las salidas del codificador 74LS148 son activas en bajo y cómo se adaptaron para gobernar el multiplexor 74LS151?
**Respuesta:**  
El circuito integrado SN74LS148 utiliza lógica negativa internamente para maximizar la velocidad de propagación de los transistores bipolares multiemisores TTL, entregando salidas complementadas /A2, /A1, /A0. Cuando se pulsa el botón B5 (nivel bajo en pin 12), las salidas físicas del 148 adoptan los niveles /A2=0, /A1=1, /A0=0. Para que el multiplexor SN74LS151 seleccione correctamente la entrada D5 (101 binario natural), se interponen tres inversores lógicos de alta velocidad (1/6 74HCT14), convirtiendo la palabra a A2=1, A1=0, A0=1. Adicionalmente, la salida /GS (Group Select) se encuentra en nivel bajo siempre que haya al menos una entrada activa con EI_N=0; al invertirla obtenemos la señal de validez positiva SEL_VAL = ¬(/GS), distinguiendo inequívocamente la selección del canal 0 de la ausencia de pulsación.

---

### Pregunta 2: ¿Cómo se implementa la equivalencia entre un decodificador y un demultiplexor en el integrado 74LS138?
**Respuesta:**  
Un decodificador de 3 a 8 activa una de ocho salidas en función del código binario presente en sus entradas de dirección A, B, C. Un demultiplexor toma un único canal de datos de entrada y lo transmite hacia una de ocho salidas según la dirección seleccionada. El SN74LS138 integra tres pines de habilitación: G1 (activo alto), /G2A y /G2B (ambos activos bajos). La ecuación lógica de salida para cada canal k es:
$$Y_k = \neg \left( G1 \cdot \overline{G2A} \cdot \overline{G2B} \cdot m_k(A, B, C) \right)$$
Si fijamos $\overline{G2A} = \overline{G2B} = 0$ (conectados a masa) y aplicamos la señal de marcha RUN a la entrada G1, el decodificador funciona exactamente como un demultiplexor donde el dato de entrada es RUN: cuando RUN=0 todas las salidas permanecen en nivel alto (+5 V, reposo); cuando RUN=1, el nivel bajo se transfiere exclusivamente a la salida direccionada $Y_k$.

---

### Pregunta 3: ¿Por qué es indispensable separar las fases de captura (LOAD) y de marcha (RUN)?
**Respuesta:**  
En los circuitos combinacionales reales existen retardos de propagación finitos y dispersión entre componentes ($t_{PLH}$ y $t_{PHL}$). Si la habilitación del decodificador y la captura del registro se produjeran en el mismo instante en que se estabilizan las compuertas del codificador, se producirían riesgos de carrera («glitches» o azares lógicos) que podrían provocar un pulso espurio de corta duración en una salida no seleccionada. Al desacoplar la secuencia en dos estados síncronos —E2_captura (donde RUN permanece en 0 mientras R se carga) y E2_marcha (donde RUN pasa a 1 con las líneas de dirección R perfectamente asentadas)— se garantiza un margen de seguridad de 10 ms (un ciclo completo de 100 Hz), eliminando cualquier riesgo de energización indeseada.

---

### Pregunta 4: ¿Qué es la metaestabilidad y cómo protege el circuito a los biestables contra ella?
**Respuesta:**  
La metaestabilidad es un fenómeno físico en el cual una señal de entrada asíncrona viola los tiempos mínimos de establecimiento ($t_{setup}$) o mantenimiento ($t_{hold}$) de un biestable respecto al flanco del reloj, dejando la salida en un nivel de tensión intermedio oscilatorio e indefinido por un período impredecible. Para proteger la máquina de estados, todas las entradas externas del usuario (pulsadores B0..B7, sensor de moneda MON y sensor de fin de carrera FIN) atraviesan una doble etapa de sincronización:
1. Filtro analógico pasabajos RC ($\tau = 22 \text{ ms}$) y disparador Schmitt CD74HCT14 con histéresis de tensión.
2. Cadena de dos flip-flops D síncronos en cascada gobernados por el reloj de 100 Hz. El primer flip-flop absorbe cualquier posible condición metaestable, mientras que el segundo entrega una señal puramente binaria y sincronizada con el flanco activo.

---

### Pregunta 5: ¿Por qué se eligió un oscilador de 100 Hz en lugar de una frecuencia mayor o menor?
**Respuesta:**  
La frecuencia de 100 Hz establece un período de reloj $T = 10 \text{ ms}$. Esta escala de tiempo es óptima para la interacción electromecánica humana:
- El ojo humano percibe la respuesta del sistema como instantánea (latencia de activación < 20 ms).
- Supera con creces el tiempo de rebote mecánico típico de microinterruptores y pulsadores industriales (entre 5 y 15 ms).
- Permite construir un temporizador de seguridad de 256 estados con solo dos integrados contadores TTL SN74LS163A de 4 bits en cascada: $256 \times 10 \text{ ms} = 2,56 \text{ segundos}$, tiempo exacto requerido para que un motorreductor helicoidal efectúe una revolución completa de 360 grados y deje caer la golosina.

---

### Pregunta 6: ¿Cuál es la función del diodo 1N4007 en la etapa de potencia y qué sucedería si se omite?
**Respuesta:**  
Los motores eléctricos y los electroimanes son cargas fuertemente inductivas modeladas por una inductancia $L$ en serie con una resistencia $R$. Cuando el transistor MOSFET commuta de saturación (conducción) a corte (bloqueo), la corriente intenta extinguirse bruscamente ($di/dt < 0$). De acuerdo con la ley de inducción de Faraday:
$$V_L = -L \frac{di}{dt}$$
Esta fuerza contraelectromotriz genera un pico de tensión positivo muy elevado en el drenador del MOSFET, capaz de superar la tensión de ruptura inversa $V_{DS(max)}$ (por ejemplo 60 V en el IRLZ44N o 100 V en el IRF540N), destruyendo instantáneamente el transistor por avalancha térmica. El diodo 1N4007 conectado en antiparalelo con la carga ofrece una vía de recirculación de corriente («freewheeling» o diodo volante) que sujeta el pico al valor seguro de $V_{CC} + 0,7 \text{ V}$, disipando la energía magnética almacenada de forma no destructiva.

---

### Pregunta 7: ¿Qué criterio de diseño diferencia la disponibilidad del producto (D0..D7) de la botonera de selección (B0..B7)?
**Respuesta:**  
La botonera B0..B7 representa la solicitud intencional del comprador mediante pulsadores momentáneos normalmente abiertos. En cambio, D0..D7 representa el estado físico de inventario en cada tolva, censado mediante microinterruptores de palanca o fotosensores instalados en cada canal. Mientras B0..B7 son procesados por el codificador de prioridad para determinar cuál botón se pulsó, D0..D7 ingresan directamente a las entradas de datos del multiplexor 74LS151. Este diseño desacopla la decisión de compra del estado del inventario: si un producto está agotado ($D_k = 0$), el sistema detecta DISP_SEL=0 y bloquea la activación de INICIO aunque el usuario mantenga pulsado el botón correspondiente, protegiendo al comprador de perder su dinero.

---

### Pregunta 8: ¿Cómo se garantiza la condición de encendido seguro («Power-On Reset»)?
**Respuesta:**  
Al energizar el sistema desde la fuente de alimentación, las tensiones de línea tardan algunos milisegundos en estabilizarse y los biestables pueden inicializarse en estados arbitrarios e impredecibles. Para evitar activaciones involuntarias al encender, el circuito incorpora un supervisor de tensión de precisión MCP130-475I/SN conectado a la línea de reset general RESET_N. El MCP130 mantiene la línea RESET_N en nivel bajo forzado (0 V) durante 350 ms después de que la línea de +5V alcanza 4,75 V. Este pulso garantiza que todos los biestables CD74HCT273, el flip-flop de crédito 74LS74A y los contadores 74LS163A queden perfectamente borrados y sincronizados en reposo (E0) antes de admitir cualquier operación.

