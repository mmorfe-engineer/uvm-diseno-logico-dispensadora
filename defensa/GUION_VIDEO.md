# Guion Técnico para el Video Explicativo del Proyecto Final
## Dispensadora Automática de Ocho Golosinas mediante Lógica Combinacional y Secuencial TTL
### Universidad Valle del Momboy — Ingeniería de la Computación — Período 2026-C
**Estudiantes:** Martin Morfe.°. (C.I. 8.263.711) y Martin Alejandro Carballo (C.I. 30.539.018)  
**Cátedra:** Diseño Lógico I — Caracas, noviembre de 2026

---

## 1. Ficha Técnica del Video
- **Duración estimada:** 12 a 15 minutos.
- **Formato audiovisual:** Resolución 1080p (1920x1080), 30 fps, audio estéreo normalizado (-14 LUFS).
- **Estructura narrativa:** Introducción institucional → Planteamiento y restricciones → Arquitectura de 7 bloques → Demostración lógica por simulación/oráculo → Diseño físico y etapa de potencia → Conclusiones y cierre.
- **Principio de honestidad científica:** Se distingue con total precisión entre las comprobaciones lógicas síncronas verificadas y el procedimiento de montaje para banco y laboratorio físico.

---

## 2. Escaleta y Guion por Escenas

### Escena 1: Presentación Institucional y Objetivos (0:00 - 1:30)
- **Visual:** Portada institucional con logotipos de la Universidad Valle del Momboy, título del proyecto, nombres de los estudiantes y cámara en plano medio.
- **Locución (Martin Morfe):**
  > "Saludos cordiales al jurado calificador y a la comunidad académica de la Universidad Valle del Momboy. Presentamos el proyecto final de la cátedra Diseño Lógico I: el diseño, verificación e implementación de una dispensadora automática de ocho golosinas construida íntegramente con circuitos lógicos combinacionales y secuenciales TTL, sin recurrir a microcontroladores ni firmware.
  > 
  > El objetivo general es concebir un sistema digital autosuficiente que arbitre selecciones concurrentes, valide el crédito monetario, verifique existencias, capture la dirección solicitada y energice de forma exclusiva y temporizada el canal de potencia correspondiente, garantizando una única dispensación por moneda introducida. Este desarrollo integra competencias fundamentales de Ingeniería de la Computación: análisis sistémico, diseño a nivel de compuertas, modelado síncrono, diseño editorial y verificación formal."

### Escena 2: Planteamiento del Problema y Desafío de Diseño (1:30 - 3:00)
- **Visual:** Diagrama de bloques inicial en pantalla compartida (`figures/catedra/arquitectura_bloques.svg`) y tabla comparativa de selección libre versus retención.
- **Locución (Martin Carballo):**
  > "El pliego de la asignatura exige operar ocho canales independientes mediante compuertas, codificador, multiplexor, decodificador y circuitos secuenciales. Al auditar el anteproyecto original, identificamos un desafío crítico de ingeniería electrónica: si el código de la botonera se envía directamente al decodificador de salida, cualquier cambio en los pulsadores durante el giro del motor —o un rebote mecánico— alteraría el canal activo en plena marcha, energizando dos actuadores o entregando un producto equivocado.
  > 
  > Para resolver esta vulnerabilidad, diseñamos una arquitectura robusta de siete bloques que incorpora una Máquina de Estados Finitos y un registro de retención de dirección. La dirección seleccionada se captura en el instante de autorización y se mantiene inalterable hasta que el sensor de caída confirme la entrega o un temporizador de seguridad interrumpa el ciclo."

### Escena 3: Bloques Combinacionales: Codificación, Prioridad y Disponibilidad (3:00 - 6:00)
- **Visual:** Animación o esquemático del 74LS148 con la tabla de verdad y el mapa de Karnaugh (`figures/catedra/prioridad.svg` y `figures/catedra/karnaugh.svg`), seguido del multiplexor 74LS151.
- **Locución (Martin Morfe):**
  > "Analicemos la cadena combinacional. En el Bloque 1, ocho pulsadores normalmente abiertos B0 a B7 entregan niveles activos en bajo, acondicionados mediante filtros pasabajos RC y disparadores Schmitt 74HCT14 para eliminar rebotes.
  > 
  > En el Bloque 3, el codificador de prioridad SN74LS148 procesa las solicitudes asignando máxima prioridad a B7. Si un usuario presiona simultáneamente B2 y B5, el codificador ignora B2 y procesa B5. Sus salidas complementadas se invierten para generar el código binario natural A2, A1, A0, mientras que la salida /GS se invierte para generar la señal SEL_VAL, que discrimina inequívocamente entre el canal B0 y el estado de reposo.
  > 
  > Simultáneamente, en el Bloque 4, el multiplexor de datos SN74LS151 recibe en sus canales D0 a D7 el estado de los sensores de existencia de cada compartimento. Direccionado por A2, A1, A0, entrega en su salida Y la señal DISP_SEL, que valida si el artículo seleccionado está disponible para entrega."

### Escena 4: Bloques Secuenciales: Crédito, Control FSM y Temporización (6:00 - 9:00)
- **Visual:** Diagrama de estados FSM (`figures/catedra/fsm_estados.svg`) y cronograma de señales (`figures/catedra/cronograma_tiempos.svg`).
- **Locución (Martin Carballo):**
  > "El núcleo del sistema reside en los bloques secuenciales. El Bloque 2 implementa la memoria de crédito mediante un flip-flop D SN74LS74A. Al ingresar una moneda válida, el flanco ascendente acondicionada conmuta la salida CRED a nivel alto.
  > 
  > El Bloque 5 ejecuta la Máquina de Estados Finitos a una frecuencia síncrona de 100 Hz suministrada por un oscilador TLC555. La FSM transita de E0 (Espera) a E1 (Selección) con CRED activo. Cuando coinciden SEL_VAL y DISP_SEL, se activa INICIO y se entra en E2_captura, donde el registro CD74HCT273 almacena la dirección A en R2..R0 mediante el multiplexor CD74HCT157. Durante este ciclo las salidas de potencia se mantienen rigurosamente inhibidas.
  > 
  > En el siguiente flanco, la FSM avanza a E2_marcha, activando la señal RUN (HAB). Esta habilita la entrada G1 del decodificador SN74LS138 (Bloque 6), llevando a nivel bajo exclusivamente la salida /Yk seleccionada. Paralelamente, dos contadores SN74LS163A en cascada inician una cuenta de seguridad de 256 pulsos (2,56 segundos). Si el sensor óptico de caída detecta la golosina, la señal FIN pasa a nivel alto, la FSM transita a E3 (Liberación), borra síncronamente el crédito y retira RUN. Si la golosina se traba y el contador alcanza 255 (TC=1), el sistema transita a E4 (Fallo Seguro), desactivando de inmediato la energía para proteger el motor."

### Escena 5: Etapa de Potencia, Diseño Físico y Ensayos (9:00 - 12:30)
- **Visual:** Esquemático de potencia (`figures/catedra/etapa_potencia.svg`), plano de la maqueta (`figures/catedra/maqueta_fisica.svg`) y fotografías de referencia (`site/assets/fotos/`).
- **Locución (Martin Morfe):**
  > "Una regla inviolable en diseño electrónico es que los circuitos lógicos TTL jamás alimentan actuadores inductivos. En el Bloque 7, cada una de las ocho salidas activas en bajo del 74LS138 se invierte para excitar la compuerta de un transistor MOSFET de potencia canal N IRLZ44N, protegido con una resistencia pull-down de 100 kΩ. El motor de 6 V CC de cada canal cuenta con un diodo de recirculación rápida 1N4007 en antiparalelo para suprimir transitorios destructivos generados por el corte inductivo.
  > 
  > El diseño físico propone una maqueta con ocho compartimentos transparentes equipados con espirales helicoidales, tolva de caída con sensor óptico, panel lateral con ranura monedero, botonera industrial y pulsador de reset manual.
  > 
  > A nivel de verificación computacional, desarrollamos una suite automatizada de pruebas exhaustivas: validamos 65.536 combinaciones de botones y stock, modelamos la netlist completa con 209 componentes y 858 contactos, y sometimos el diseño a un ensayo determinista de estrés de 2.048 flancos de reloj, verificando la ausencia total de dobles despachos o estados indeterminados."

### Escena 6: Conclusiones y Defensa Técnica (12:30 - 14:00)
- **Visual:** Imagen del tríptico digital, portada del libro técnico y ambos estudiantes en cámara.
- **Locución (Ambos estudiantes alternados):**
  > (Martin Carballo): "Este proyecto demuestra que la ingeniería digital rigurosa permite sustituir sistemas programables por lógica cableada de alta confiabilidad, deterministicidad absoluta y tiempo de respuesta instantáneo."
  > 
  > (Martin Morfe): "Agradecemos a la cátedra de Diseño Lógico I y a la Universidad Valle del Momboy por exigirnos alcanzar el estándar de la ingeniería profesional: exactitud matemática, reproducibilidad y rigor metodológico. Quedamos a disposición del distinguido jurado calificador para la sesión de defensa técnica."

