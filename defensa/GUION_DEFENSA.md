# Guion y Estrategia de Defensa Técnica ante el Jurado
## Cátedra de Diseño Lógico I — Universidad Valle del Momboy — Período 2026-C
**Proyecto:** Dispensadora Automática de Ocho Golosinas mediante Circuitos Combinacionales y Secuenciales TTL  
**Estudiantes:** Martin Morfe.°. (C.I. 8.263.711) y Martin Alejandro Carballo (C.I. 30.539.018)  
**Sede y Fecha:** Caracas, noviembre de 2026

---

## 1. Protocolo y Roles de Exposición

| Bloque Temático | Responsable Principal | Apoyo Técnico y Demostración |
|---|---|---|
| 1. Introducción, pliego y arquitectura global | Martin Morfe | Martin Carballo |
| 2. Cadena combinacional: 74LS148, 74LS151 y compuertas | Martin Carballo | Martin Morfe |
| 3. Máquina de estados síncrona, memoria de crédito y retención | Martin Morfe | Martin Carballo |
| 4. Decodificación 74LS138, etapa de potencia y aislamiento | Martin Carballo | Martin Morfe |
| 5. Verificación formal, simulación, netlist y conclusiones | Martin Morfe | Martin Carballo |

---

## 2. Argumentario Técnico Fundamental

### A. ¿Por qué no usar microcontroladores?
- **Respuesta Canónica:** El objetivo pedagógico y técnico de Diseño Lógico I es comprender y dominar los fundamentos de la conmutación binaria, las propiedades del álgebra de Boole, la temporización de compuertas y los biestables síncronos. La lógica cableada ofrece determinismo absoluto en escala de nanosegundos/microsegundos, inmunidad a bloqueos de firmware y nula vulnerabilidad a corrupción de memoria o ataques por inyección de código.

### B. ¿Cómo se garantiza un único despacho por moneda?
- **Respuesta Canónica:** Se implementa un enclavamiento secuencial de cuatro barreras:
  1. *Detector de flanco síncrono:* La moneda genera un único pulso de disparo que fija CRED=1 en el 74LS74.
  2. *Transición E1 → E2_captura:* En el instante en que se autoriza la venta, la FSM inhabilita inmediatamente la aceptación de nuevos créditos.
  3. *Borrado síncrono de crédito:* El avance hacia el estado E3 (activado por FIN) pone la entrada D del 74LS74 en nivel bajo, borrando el crédito en el flanco ascendente del reloj.
  4. *Estado E3 de liberación (LOCK):* La máquina permanece bloqueada hasta que el usuario suelte el pulsador (B = FFh), el sensor de moneda esté en reposo (¬MON) y la bandeja receptora se libere (¬FIN).

### C. ¿Qué ocurre si un usuario cambia de pulsador durante el despacho?
- **Respuesta Canónica:** El sistema no conecta el codificador 74LS148 directamente al decodificador 74LS138. En la subfase E2_captura, el código binario A2..A0 se carga en el registro CD74HCT273 mediante el multiplexor CD74HCT157. A partir de E2_marcha, el registro queda desacoplado de la botonera y alimenta al decodificador con la dirección retenida R2..R0. Si el usuario pulsa otro botón o suelta el actual, las líneas R permanecen estables y el canal activado no se altera.

### D. ¿Cómo se protege el sistema contra motores trabados?
- **Respuesta Canónica:** Se implementa un temporizador de seguridad de hardware basado en dos contadores síncronos SN74LS163A en cascada. Al activarse RUN, los contadores inician la cuenta desde 0 a una base de reloj de 100 Hz. Si transcurren 256 ciclos (2,56 s) sin que el sensor de caída FIN se active, el acarreo terminal TC pasa a nivel alto (TC=1) con prioridad absoluta sobre FIN, forzando la transición inmediata a E4 (Fallo Seguro). Esto apaga la señal RUN, desenergiza el motor y enclava el circuito hasta un reinicio manual, previniendo sobrecalentamiento, daños al MOSFET y riesgo de incendio.

---

## 3. Demostración Paso a Paso para la Sesión de Chat/Foro

1. **Paso 1: Reposo inicial.** Mostrar que en estado E0 todas las salidas Y0_N a Y7_N están en nivel alto (+5V) y no fluye corriente hacia las compuertas de los MOSFET.
2. **Paso 2: Depósito de moneda.** Simular pulso MON. Indicar cómo CRED pasa a 1 y la FSM transita a E1.
3. **Paso 3: Arbitraje de botones concurrentes.** Simular pulsación simultánea de B2 y B6 con stock disponible. Mostrar que el 74LS148 entrega el código binario 110 (Canal 6) por estricta prioridad sobre B2.
4. **Paso 4: Captura y retención.** Mostrar el pulso LOAD activando el reloj del registro CD74HCT273. Confirmar que R2..R0 queda fijado en 110.
5. **Paso 5: Despacho activo.** RUN pasa a 1, habilitando G1 del 74LS138. La salida /Y6 cae a nivel bajo (0 V), el inversor 74HCT14 entrega 5 V en CMD6 y el MOSFET conduce corriente hacia el motor 6.
6. **Paso 6: Detección de caída FIN y rearme.** Simular pulso de sensor FIN. RUN cae a 0, CRED se borra, el motor se apaga y la máquina entra en E3 hasta que se suelten los pulsadores.

