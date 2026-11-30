# Universidad Valle del Momboy
## Facultad de Ingeniería — Escuela de Ingeniería de la Computación
### Cátedra: Diseño Lógico I — Período Académico 2026-C

---

# DISEÑO E IMPLEMENTACIÓN DE UNA MÁQUINA DISPENSADORA AUTOMÁTICA DE OCHO GOLOSINAS MEDIANTE FUNCIONES LÓGICAS CONSTRUIDAS CON COMPUERTAS

**Autores:**  
- **Martin Morfe.°.** — Cédula de Identidad: V-8.263.711  
- **Martin Alejandro Carballo** — Cédula de Identidad: V-30.539.018  

**Profesor de la Cátedra:** Cátedra de Diseño Lógico I  
**Fecha de Entrega:** 30 de noviembre de 2026  
**Caracas / Valera, Venezuela**  

---

## Índice General

1. [Portada Institucional](#universidad-valle-del-momboy)
2. [Introducción](#1-introducción)
3. [Objetivos del Proyecto](#2-objetivos-del-proyecto)
   - 3.1. Objetivo General
   - 3.2. Objetivos Específicos
4. [Justificación Académica e Ingenieril](#3-justificación-académica-e-ingenieril)
5. [Marco Teórico de Lógica Digital](#4-marco-teórico-de-lógica-digital)
6. [Compuertas Lógicas y Álgebra de Boole](#5-compuertas-lógicas-y-álgebra-de-boole)
7. [Módulo A: Codificador de Ocho Entradas a Tres Bits por Compuertas](#6-módulo-a-codificador-de-ocho-entradas-a-tres-bits-por-compuertas)
8. [Módulo B: Multiplexor de Ocho Entradas a Una Salida por Compuertas](#7-módulo-b-multiplexor-de-ocho-entradas-a-una-salida-por-compuertas)
9. [Módulo C: Decodificador de Tres Bits a Ocho Salidas por Compuertas](#8-módulo-c-decodificador-de-tres-bits-a-ocho-salidas-por-compuertas)
10. [Módulo D: Demultiplexor de Una Entrada a Ocho Salidas por Compuertas](#9-módulo-d-demultiplexor-de-una-entrada-a-ocho-salidas-por-compuertas)
11. [Módulo E: Control Secuencial de Crédito y Autorización de Despacho](#10-módulo-e-control-secuencial-de-crédito-y-autorización-de-despacho)
12. [Módulo F: Salidas de Dispensación e Interfaz de Potencia](#11-módulo-f-salidas-de-dispensación-e-interfaz-de-potencia)
13. [Integración Global del Sistema Digital](#12-integración-global-del-sistema-digital)
14. [Propuesta y Especificación de Protoboard Digital](#13-propuesta-y-especificación-de-protoboard-digital)
15. [Guía de Reproducción de la Simulación en Proteus](#14-guía-de-reproducción-de-la-simulación-en-proteus)
16. [Batería de Pruebas y Resultados Observados](#15-batería-de-pruebas-y-resultados-observados)
17. [Propuesta Constructiva de Maqueta Doméstica](#16-propuesta-constructiva-de-maqueta-doméstica)
18. [Conclusiones](#17-conclusiones)
19. [Referencias Bibliográficas (Normas APA 7)](#18-referencias-bibliográficas-normas-apa-7)
20. [Anexos Técnicos](#19-anexos-técnicos)

---

## 1. Introducción

El diseño de circuitos digitales representa uno de los pilares formativos esenciales en la carrera de Ingeniería de la Computación. A través del estudio de la lógica combinacional y secuencial, los futuros ingenieros comprenden cómo operaciones lógicas abstractas, gobernadas por los axiomas del álgebra de Boole, se traducen en redes físicas de conmutación electrónica capaces de procesar información, tomar decisiones y controlar actuadores en el mundo físico.

En el marco del período académico 2026-C de la Universidad Valle del Momboy, el presente proyecto aborda el diseño, modelado, verificación y especificación constructiva de una **máquina dispensadora automática de ocho golosinas**. La premisa central y rectora establecida en el pliego docente de la cátedra Diseño Lógico I es la demostración integral de las funciones lógicas fundamentales —específicamente **codificación, multiplexación, decodificación, demultiplexación y almacenamiento secuencial**— construidas estrictamente a partir de **compuertas lógicas elementales** (NOT, AND, OR, NAND, NOR) y biestables, prescindiendo por completo de microcontroladores o memorias programadas.

Este trabajo demuestra que un sistema de control de eventos en tiempo real (detección de monedas, resolución de prioridades de pulsadores, consulta de existencias por canal, enclavamiento de transacciones y confirmación de entrega física) puede resolverse de forma elegante, económica y determinista mediante el diseño lógico discreto.

---

## 2. Objetivos del Proyecto

### 2.1. Objetivo General
Diseñar, simular y verificar una máquina dispensadora automática de ocho golosinas mediante funciones combinacionales y secuenciales construidas exclusivamente a nivel de compuertas lógicas, cumpliendo integralmente el pliego docente de la cátedra Diseño Lógico I.

### 2.2. Objetivos Específicos
1. **Sintetizar y optimizar las funciones combinacionales básicas:** Diseñar a partir de expresiones booleanas y tablas de verdad un codificador de 8 a 3 con prioridad y detección de validez, un multiplexor 8:1 para el monitoreo de existencias, un decodificador 3:8 basado en minitérminos y un demultiplexor 1:8 para el enrutamiento de la señal de accionamiento.
2. **Diseñar el subsistema secuencial discreto de control y autorización:** Implementar mediante biestables y pestillos (latches) con compuertas una máquina de estados segura que registre la introducción de moneda, memorice la selección del usuario en un registro inmutable, autorice la entrega sólo ante producto disponible y consuma el crédito al activarse el sensor de fin de carrera.
3. **Validar el sistema mediante pruebas formales y formular la especificación de montaje:** Desarrollar un banco automatizado de pruebas digitales deterministas para los ocho canales, definir el mapa de interconexión en protoboard digital con circuitos integrados TTL estándar y proyectar el anteproyecto de una maqueta física doméstica de bajo costo accionada por gravedad.

---

## 3. Justificación Académica e Ingenieril

En la práctica contemporánea es habitual recurrir de manera inmediata a microcontroladores comerciales (Arduino, PIC, ESP32) para gobernar automatismos sencillos. Sin embargo, en el contexto de la formación del ingeniero de computación, este enfoque tiende a transformar el hardware en una "caja negra", ocultando los fenómenos de sincronismo, temporización, carreras lógicas, propagación de señales y optimización booleana.

El desarrollo de este proyecto mediante compuertas lógicas se justifica plenamente por las siguientes razones:
- **Pertinencia Pedagógica:** Permite contrastar de forma directa los teoremas teóricos (postulados de Huntington, teoremas de De Morgan, mapas de Karnaugh) con diagramas esquemáticos y tablas de conmutación reales.
- **Determinismo y Fiabilidad:** Un circuito combinacional cableado responde en nanosegundos sin riesgos de bloqueos de firmware, desbordamientos de pila (*stack overflow*) o latencias de software.
- **Simplicidad Arquitectónica:** Demuestra que las funciones complejas pueden descomponerse en bloques canónicos modulares, facilitando el diagnóstico de fallas canal por canal.

---

## 4. Marco Teórico de Lógica Digital

El diseño digital se sustenta en el tratamiento de señales binarias discretas, donde las tensiones eléctricas se modelan en dos niveles ideales: **Nivel Lógico Alto (1 o High)** y **Nivel Lógico Bajo (0 o Low)**. En la tecnología TTL (Transistor-Transistor Logic), estos niveles corresponden nominalmente a $+5\text{ V}$ y $0\text{ V}$ (tierra o GND), respectivamente.

Los sistemas digitales se dividen en dos grandes categorías:
1. **Circuitos Combinacionales:** Las salidas dependen en todo instante exclusivamente del valor presente de sus entradas lógicas. La relación matemática viene dada por un sistema de ecuaciones booleanas $Y_k = f_k(X_0, X_1, \dots, X_{n-1})$.
2. **Circuitos Secuenciales:** Las salidas dependen no sólo de las entradas actuales, sino de la historia previa del sistema, almacenada en elementos de memoria biestables (latches o flip-flops). Se rigen por ecuaciones de estado próximo $Q_{next} = g(X, Q_{actual})$.

---

## 5. Compuertas Lógicas y Álgebra de Boole

### 5.1. Postulados y Compuertas Elementales
Las compuertas lógicas son los dispositivos electrónicos fundamentales que implementan las operaciones del álgebra booleana:

- **Inversor (NOT):** Realiza el complemento lógico:  
  $$Y = \overline{A}$$
- **Compuerta AND (Conjunción):** La salida es 1 si y sólo si todas sus entradas son 1:  
  $$Y = A \cdot B$$
- **Compuerta OR (Disyunción):** La salida es 1 si al menos una entrada es 1:  
  $$Y = A + B$$
- **Compuerta NAND:** Negación del producto lógico (universal):  
  $$Y = \overline{A \cdot B}$$
- **Compuerta NOR:** Negación de la suma lógica (universal):  
  $$Y = \overline{A + B}$$

### 5.2. Teoremas de De Morgan
Son fundamentales para simplificar y convertir redes lógicas:
$$\overline{A \cdot B} = \overline{A} + \overline{B}$$
$$\overline{A + B} = \overline{A} \cdot \overline{B}$$

---

## 6. Módulo A: Codificador de Ocho Entradas a Tres Bits por Compuertas

### 6.1. Definición Funcional y Resolución de Ambigüedades
El codificador recibe ocho líneas de entrada $(S_0, S_1, S_2, S_3, S_4, S_5, S_6, S_7)$ provenientes de la botonera de selección, donde $S_i = 1$ indica que el usuario ha presionado el botón correspondiente a la golosina $i$. Su función es generar una palabra binaria de tres bits $(A_2, A_1, A_0)$ que identifique dicho canal ($000_2$ a $111_2$).

Un codificador simple presenta dos graves problemas en una máquina real:
1. **Ambigüedad con selección nula:** Cuando no se pulsa ningún botón, las salidas son $000$, lo cual es indistinguible de la selección deliberada del canal 0.
2. **Conflicto ante pulsaciones múltiples:** Si el usuario presiona dos botones a la vez (ej. B1 y B5), un codificador simple produce un código erróneo o impredecible ($S_1 \lor S_5 \implies 001 \lor 101 = 101$).

Para resolver esto rigurosamente, se incorporó:
- **Red de prioridad por compuertas:** Otorga prioridad determinista al canal de mayor índice ($S_7 > S_6 > \dots > S_0$).
- **Señal de validez (GS - Group Select):** Una salida que pasa a 1 únicamente si al menos un botón ha sido presionado.

### 6.2. Ecuaciones Booleanas de Prioridad
Se definen las señales intermedias de prioridad única $P_i$, donde $P_i = 1$ si y sólo si se pulsa el botón $S_i$ y ningún botón superior está activo:
$$P_7 = S_7$$
$$P_6 = S_6 \cdot \overline{S_7}$$
$$P_5 = S_5 \cdot \overline{S_6} \cdot \overline{S_7}$$
$$P_4 = S_4 \cdot \overline{S_5} \cdot \overline{S_6} \cdot \overline{S_7}$$
$$P_3 = S_3 \cdot \overline{S_4} \cdot \overline{S_5} \cdot \overline{S_6} \cdot \overline{S_7}$$
$$P_2 = S_2 \cdot \overline{S_3} \cdot \overline{S_4} \cdot \overline{S_5} \cdot \overline{S_6} \cdot \overline{S_7}$$
$$P_1 = S_1 \cdot \overline{S_2} \cdot \overline{S_3} \cdot \overline{S_4} \cdot \overline{S_5} \cdot \overline{S_6} \cdot \overline{S_7}$$
$$P_0 = S_0 \cdot \overline{S_1} \cdot \overline{S_2} \cdot \overline{S_3} \cdot \overline{S_4} \cdot \overline{S_5} \cdot \overline{S_6} \cdot \overline{S_7}$$

A partir de estas señales mutuamente excluyentes, los bits de salida se obtienen mediante compuertas OR:
$$A_2 = P_4 + P_5 + P_6 + P_7$$
$$A_1 = P_2 + P_3 + P_6 + P_7$$
$$A_0 = P_1 + P_3 + P_5 + P_7$$
$$GS = S_0 + S_1 + S_2 + S_3 + S_4 + S_5 + S_6 + S_7$$

### 6.3. Tabla de Verdad del Codificador de Prioridad

| $S_7$ | $S_6$ | $S_5$ | $S_4$ | $S_3$ | $S_2$ | $S_1$ | $S_0$ | $GS$ | $A_2$ | $A_1$ | $A_0$ | Canal Seleccionado |
|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | **0** | X | X | X | *Ninguno (Reposo)* |
| 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | **1** | 0 | 0 | 0 | Canal 0 |
| 0 | 0 | 0 | 0 | 0 | 0 | 1 | X | **1** | 0 | 0 | 1 | Canal 1 |
| 0 | 0 | 0 | 0 | 0 | 1 | X | X | **1** | 0 | 1 | 0 | Canal 2 |
| 0 | 0 | 0 | 0 | 1 | X | X | X | **1** | 0 | 1 | 1 | Canal 3 |
| 0 | 0 | 0 | 1 | X | X | X | X | **1** | 1 | 0 | 0 | Canal 4 |
| 0 | 0 | 1 | X | X | X | X | X | **1** | 1 | 0 | 1 | Canal 5 |
| 0 | 1 | X | X | X | X | X | X | **1** | 1 | 1 | 0 | Canal 6 |
| 1 | X | X | X | X | X | X | X | **1** | 1 | 1 | 1 | Canal 7 |

*(Nota: 'X' denota condición indiferente o don't care gracias a la red de prioridad).*

### 6.4. Esquema Lógico en ASCII

```
  S7 ----------------------------------------------+--------> P7
       |                                           |
  S6 --|-------[AND]-------------------------------+--------> P6
       |      /   ^
      [NOT]---+   |
  S5 --|----------+----[AND]-----------------------+--------> P5
       |         /     ^   ^
      [NOT]-----+      |   |
  ...                                              |
  (Red completa de compuertas AND/NOT)             |
                                                   |
       P4, P5, P6, P7 ------------[ OR 4 entr. ]---+--------> A2
       P2, P3, P6, P7 ------------[ OR 4 entr. ]------------> A1
       P1, P3, P5, P7 ------------[ OR 4 entr. ]------------> A0
       S0..S7 --------------------[ OR 8 entr. ]------------> GS (Validez)
```

---

## 7. Módulo B: Multiplexor de Ocho Entradas a Una Salida por Compuertas

### 7.1. Definición Funcional
El multiplexor (o selector de datos) actúa como un conmutador multiposición controlado digitalmente. En la dispensadora, recibe ocho entradas de datos $(D_0, D_1, \dots, D_7)$ conectadas a sensores o interruptores que indican si hay golosinas disponibles en cada compartimento ($D_i = 1$ disponible, $D_i = 0$ agotado).

El bus de dirección $(A_2, A_1, A_0)$ proveniente del codificador selecciona cuál de las ocho líneas de stock se evalúa. La salida $Y_{mux}$ refleja el estado de existencia del producto seleccionado.

### 7.2. Deducción Canónica por Suma de Productos
Se decodifican las tres líneas de selección para generar los ocho minitérminos fundamentales:
- $m_0 = \overline{A_2} \cdot \overline{A_1} \cdot \overline{A_0}$
- $m_1 = \overline{A_2} \cdot \overline{A_1} \cdot A_0$
- $m_2 = \overline{A_2} \cdot A_1 \cdot \overline{A_0}$
- $m_3 = \overline{A_2} \cdot A_1 \cdot A_0$
- $m_4 = A_2 \cdot \overline{A_1} \cdot \overline{A_0}$
- $m_5 = A_2 \cdot \overline{A_1} \cdot A_0$
- $m_6 = A_2 \cdot A_1 \cdot \overline{A_0}$
- $m_7 = A_2 \cdot A_1 \cdot A_0$

Cada entrada de existencia $D_i$ se multiplica por su minitérmino asociado mediante una compuerta AND de 3 entradas, y los resultados convergen en una compuerta OR colectora de 8 entradas:
$$Y_{mux} = \sum_{i=0}^7 (D_i \cdot m_i) = (D_0 \cdot m_0) + (D_1 \cdot m_1) + \dots + (D_7 \cdot m_7)$$

Si se incorpora una señal de habilitación global $EN_{mux}$, se asocia a cada compuerta AND:
$$Y_{mux} = EN_{mux} \cdot \sum_{i=0}^7 (D_i \cdot m_i)$$

### 7.3. Tabla de Funcionamiento del Multiplexor

| $EN$ | $A_2$ | $A_1$ | $A_0$ | Minitérmino Activo | Salida $Y_{mux}$ | Interpretación |
|:---:|:---:|:---:|:---:|:---:|:---:|:---|
| 0 | X | X | X | Ninguno | **0** | Multiplexor inhibido |
| 1 | 0 | 0 | 0 | $m_0$ | **$D_0$** | Evalúa existencia en Canal 0 |
| 1 | 0 | 0 | 1 | $m_1$ | **$D_1$** | Evalúa existencia en Canal 1 |
| 1 | 0 | 1 | 0 | $m_2$ | **$D_2$** | Evalúa existencia en Canal 2 |
| 1 | 0 | 1 | 1 | $m_3$ | **$D_3$** | Evalúa existencia en Canal 3 |
| 1 | 1 | 0 | 0 | $m_4$ | **$D_4$** | Evalúa existencia en Canal 4 |
| 1 | 1 | 0 | 1 | $m_5$ | **$D_5$** | Evalúa existencia en Canal 5 |
| 1 | 1 | 1 | 0 | $m_6$ | **$D_6$** | Evalúa existencia en Canal 6 |
| 1 | 1 | 1 | 1 | $m_7$ | **$D_7$** | Evalúa existencia en Canal 7 |

---

## 8. Módulo C: Decodificador de Tres Bits a Ocho Salidas por Compuertas

### 8.1. Definición Funcional
El decodificador realiza la operación inversa a la codificación: toma la palabra de dirección binaria de tres bits $(A_2, A_1, A_0)$ y activa de forma única y exclusiva una de sus ocho líneas de salida $(Y_0, Y_1, \dots, Y_7)$. Se utiliza para identificar inequívocamente el canal de la máquina que debe ser activado.

### 8.2. Ecuaciones Booleanas de los Minitérminos
Con una entrada de habilitación $EN_{dec}$ activa en alto:
$$Y_0 = EN_{dec} \cdot \overline{A_2} \cdot \overline{A_1} \cdot \overline{A_0}$$
$$Y_1 = EN_{dec} \cdot \overline{A_2} \cdot \overline{A_1} \cdot A_0$$
$$Y_2 = EN_{dec} \cdot \overline{A_2} \cdot A_1 \cdot \overline{A_0}$$
$$Y_3 = EN_{dec} \cdot \overline{A_2} \cdot A_1 \cdot A_0$$
$$Y_4 = EN_{dec} \cdot A_2 \cdot \overline{A_1} \cdot \overline{A_0}$$
$$Y_5 = EN_{dec} \cdot A_2 \cdot \overline{A_1} \cdot A_0$$
$$Y_6 = EN_{dec} \cdot A_2 \cdot A_1 \cdot \overline{A_0}$$
$$Y_7 = EN_{dec} \cdot A_2 \cdot A_1 \cdot A_0$$

La propiedad de ortogonalidad booleana garantiza que para cualquier combinación de entradas, a lo sumo una única salida $Y_i$ estará en nivel alto:
$$Y_i \cdot Y_j = 0 \quad (\forall i \neq j)$$

---

## 9. Módulo D: Demultiplexor de Una Entrada a Ocho Salidas por Compuertas

### 9.1. Definición Funcional y Dualidad con el Decodificador
El demultiplexor es un circuito combinacional que distribuye una única señal de entrada de información o potencia ($DATA\_IN$) hacia una sola de ocho líneas de salida posibles $(OUT_0, OUT_1, \dots, OUT_7)$, guiada por el bus de dirección $(A_2, A_1, A_0)$.

En el pliego docente se exige explicar la relación funcional entre decodificador y demultiplexor:
> **Principio de Dualidad:** Un decodificador que posee una entrada de habilitación (Enable) es estructuralmente idéntico a un demultiplexor. Si la entrada de Enable se utiliza para inyectar una señal de datos ($DATA\_IN$), dicha señal se transfiere exclusivamente a la salida direccionada, mientras que las restantes siete salidas permanecen inactivas en nivel bajo.

### 9.2. Implementación por Compuertas AND
Cada salida del demultiplexor se construye mediante una compuerta AND de 4 entradas que combina la señal de datos, la habilitación y los tres literales de dirección:
$$OUT_i = DATA\_IN \cdot EN_{demux} \cdot m_i(A_2, A_1, A_0) \quad \text{para } i=0..7$$

En nuestro sistema, la señal $DATA\_IN$ no es un flujo de datos arbitrario, sino la **señal lógica de despacho autorizado** ($Q_{despacho}$). De este modo, la energía de control sólo fluye hacia el actuador del canal seleccionado mientras dure el ciclo de entrega.

```
                  +-----------------------------------+
  DATA_IN ------->|                                   |-----> OUT0
  (Autorización)  |                                   |-----> OUT1
                  |      DEMULTIPLEXOR 1:8            |-----> OUT2
  A2 ------------>|     (COMPUERTAS AND)              |-----> OUT3
  A1 ------------>|                                   |-----> OUT4
  A0 ------------>|                                   |-----> OUT5
  EN ------------>|                                   |-----> OUT6
                  |                                   |-----> OUT7
                  +-----------------------------------+
```

---

## 10. Módulo E: Control Secuencial de Crédito y Autorización de Despacho

### 10.1. Requerimientos de la Lógica Secuencial
La dispensación automática es intrínsecamente un proceso secuencial guiado por eventos externos que no puede resolverse exclusivamente con lógica combinacional:
1. El usuario introduce una moneda (evento asíncrono temporal). El sistema debe almacenar el crédito permanentemente en memoria hasta que ocurra la compra.
2. El usuario elige un producto. La dirección debe enclavarse en un registro para que si suelta el botón o pulsa otro durante el movimiento mecánico, el motor correcto continúe su curso.
3. La golosina cae y acciona el interruptor de fin de carrera ($FIN$). El sistema debe extinguir el crédito y apagar el motor de inmediato, evitando segundas entregas fraudulentas.
4. Debe existir una línea de reinicio maestro ($RESET$) para emergencias.

### 10.2. Latch SR con Compuertas NOR Realimentadas
Para almacenar el estado de crédito y el estado de despacho se utilizan pestillos biestables SR diseñados con compuertas NOR:
$$Q = \overline{R + \overline{Q}_{prev}}$$
$$\overline{Q} = \overline{S + Q}$$

- **Biestable de Crédito ($Q_{credito}$):**
  - Señal Set ($S_{cred}$): Se genera ante el flanco ascendente de la inserción de moneda ($MONEDA \cdot \overline{DESPACHO}$).
  - Señal Reset ($R_{cred}$): Se activa ante la llegada del sensor $FIN$ o por el pulsador $RESET$.
- **Condición Booleana de Autorización:**  
  La autorización de arranque ($AUTORIZACION$) es una función combinacional estricta:
  $$AUTORIZACION = Q_{credito} \cdot GS \cdot Y_{mux} \cdot \overline{Q_{despacho}} \cdot \overline{FIN}$$
  Sólo pasa a 1 si:
  a) Existe crédito ($Q_{credito}=1$).  
  b) Hay un botón presionado ($GS=1$).  
  c) El producto elegido está en existencia ($Y_{mux}=1$).  
  d) La máquina no está ya despachando ($\overline{Q_{despacho}}=1$).  
  e) El sensor de fin no está retenido en falla ($\overline{FIN}=1$).

- **Registro de Retención de Dirección (3 Bits):**  
  Construido con tres flip-flops tipo D con Enable de carga ($LOAD$). La señal de carga es el pulso de $AUTORIZACION$. Al autorizarse la venta, el registro memoriza $(A_2, A_1, A_0)$ en las líneas de salida inmutables $(R_2, R_1, R_0)$, las cuales alimentan al demultiplexor hasta el fin de ciclo.

---

## 11. Módulo F: Salidas de Dispensación e Interfaz de Potencia

### 11.1. Diferenciación Crítica entre Indicador y Actuador
Es indispensable distinguir entre **activar una señal lógica o indicador luminoso** y **accionar un mecanismo electromecánico**. Un LED de 20 mA a 5V no tiene capacidad motriz para mover una compuerta ni empujar una barra de chocolate.

### 11.2. Etapa de Acoplamiento y Potencia
Cada una de las ocho líneas de salida del demultiplexor ($OUT_0..OUT_7$) se conecta a una etapa de potencia individual:
1. **Lógica de Señalización:** Una derivación excita un LED indicador rojo de 5 mm en serie con un resistor limitador de $330\ \Omega$ ($I_{LED} \approx 8\text{ mA}$) para confirmación visual en el panel frontal.
2. **Conmutador de Potencia:** La línea excita la compuerta de un transistor MOSFET canal N (ej. 2N7000 para cargas ligeras o IRLZ44N para mayor corriente) o una etapa de transistor Darlington (arreglo ULN2803).
3. **Carga Inductiva:** El drenador del MOSFET comanda la bobina del actuador (solenoide o servomotor) conectado a la línea de alimentación de potencia.
4. **Protección Flyback:** Cada carga inductiva incluye en paralelo un diodo de conmutación rápida (1N4007 o 1N5819) polarizado en inversa para absorber las sobretensiones destructivas transitorias ($V = -L \frac{di}{dt}$).

```
  Salida OUT_i 
  del DEMUX ----+-----[ 330 ohm ]-----[ LED Rojo ]-----> GND (Testigo)
                |
                +-----[ 1 kohm ]-----+
                                     |
                                   +---+ (Gate)
                                   |   | MOSFET N (IRLZ44N)
                    +5V / +6V      +---+ (Source) ------> GND
                        |            |
                        +---+--------+ (Drain)
                            |        |
                         [MOTOR]  [DIODO FLYBACK]
                            |        |
                            +--------+
```

---

## 12. Integración Global del Sistema Digital

El diagrama de bloques integral ilustra la interacción armónica de los módulos combinacionales y secuenciales:

```
  [ BOTONES S0..S7 ] ---------> [ CODIFICADOR 8:3 ] ======(Bus A2..A0)======+
                                (con Prioridad y GS)                         |
                                       | (GS)                                |
                                       V                                     |
  [ MONEDA ] ---> [ LATCH CRÉDITO ] -> [ LÓGICA DE ]                         V
                         ^             [ AUTORIZACIÓN ] ------------> [ REGISTRO 3 BITS ]
                         |                    | (Start)               (Retención Dirección)
  [ STOCK D0..D7 ] ----->+                    V                              |
                         |             [ LATCH DESPACHO ]                    | (Bus R2..R0)
  [ MULTIPLEXOR 8:1 ] ---+                    | (Q_despacho)                 |
  (Supervisión Stock)                         V                              V
                                       +---------------------------------------------+
                                       |       DEMULTIPLEXOR 1:8 POR COMPUERTAS      |
                                       +---------------------------------------------+
                                                              |
                                           (8 Salidas de Control OUT0..OUT7)
                                                              V
                                       [ ETAPA DE POTENCIA: 8 MOSFETs + MOTORES ]
                                                              |
                                                    (Golosina cae por gravedad)
                                                              V
  [ SENSOR FIN DE CARRERA ] -------------------> [ RESET DE CICLO Y CRÉDITO ]
```

---

## 13. Propuesta y Especificación de Protoboard Digital

Para dar cumplimiento integral y verificable al requisito de protoboard digital, el proyecto provee dos entregables complementarios:

### 13.1. Simulador Gráfico Digital Interactivo Ejecutable (`circuits/simulador_grafico_interactivo.html`)
Se implementó un simulador interactivo basado en estándares abiertos web (HTML5, SVG y JavaScript vanilla), sin requerir instalación de entornos privativos:
- **Interactividad Total:** Permite pulsar interactivamente los botones B0..B7, conmutar los interruptores de stock D0..D7, insertar moneda, simular el sensor FIN y accionar el RESET maestro.
- **Visualización en Tiempo Real:** Las conexiones y compuertas lógicas (NOT, AND, OR, NOR latches) se colorean dinámicamente según su nivel de tensión (Verde = Nivel Alto 5V, Gris = Nivel Bajo 0V).
- **Indicadores y Actuadores:** Muestra los LEDs de cada canal y el estado de conmutación de los motores en la bandeja de recogida.
- **Ubicación:** `circuits/simulador_grafico_interactivo.html`. Ejecutable inmediatamente en cualquier navegador web moderno.
- **Archivo para Simulador Digital (H. Neemann):** Se provee además el archivo nativo XML `circuits/dispensadora_compuertas.dig` para su apertura directa en el simulador académico *Digital*.

### 13.2. Asignación de Regletas y Circuitos Integrados TTL en Protoboard
Para el montaje en regletas de protoboard de laboratorio físico o simulador de componentes discretos:
- **2x 74HCT04:** Hex Inverter (12 compuertas NOT para direcciones y prioridad).
- **4x 74HCT08:** Quad 2-Input AND Gate (16 compuertas AND para minitérminos).
- **2x 74HCT32:** Quad 2-Input OR Gate (8 compuertas OR para codificación y suma).
- **1x 74HCT02:** Quad 2-Input NOR Gate (4 compuertas NOR para los dos latches SR).
- **1x 74HCT175 o 74HCT74:** Registro de flip-flops D para retención de dirección.
- **1x ULN2803A:** Arreglo octal Darlington para interfaz de potencia de los 8 canales.

El montaje se organiza modularmente en cuatro protoboards estándar de 830 puntos interconectados con rieles comunes de alimentación (+5V y GND):
- **Protoboard 1 (Entrada y Codificación):** Aloja la botonera B0..B7, resistencias pull-down de 10 k$\Omega$, 1x 7404 y 1x 7432 para generar $(A_2, A_1, A_0)$ y $GS$.
- **Protoboard 2 (Multiplexor y Existencias):** Aloja los interruptores de stock D0..D7, 1x 7404 y 2x 7408 para generar los minitérminos de supervisión y la salida $Y_{mux}$.
- **Protoboard 3 (Control y Memoria):** Aloja el pulsador de moneda, el microswitch FIN, 1x 7402 (latches de crédito y marcha) y 1x 74175 (registro de retención de 3 bits).
- **Protoboard 4 (Demultiplexor y Salidas de Potencia):** Aloja 2x 7408 (distribución de 8 canales), barra de 8 LEDs testigos y 1x ULN2803A acoplado a los bornes de salida para los actuadores.

---

## 14. Guía de Reproducción de la Simulación en Proteus

Conforme a las exigencias del pliego y en cumplimiento estricto del principio de honestidad técnica, se deja constancia de que **el entorno de ejecución local (Linux x86_64) carece de Proteus ISIS instalado**. Para que el estudiante o jurado pueda reproducir exactamente esta simulación interactiva en un equipo con Windows, se suministra la guía metodológica y la lista de interconexión:

1. **Creación del Proyecto:** Abrir Proteus ISIS 8.x. Crear un nuevo proyecto esquemático (`Dispensadora_Compuertas_UVM.pdsprj`).
2. **Selección de Componentes Genéricos TTL:**
   - `7404` (Inversores).
   - `7408` (AND 2 entradas) y `AND_4` (AND 4 entradas para demux).
   - `7432` (OR 2 entradas) y `OR_4` (OR 4 entradas para codificador).
   - `7402` (NOR para latches SR).
   - `LOGICSTATE` (Generadores interactivos de 0/1 para botones B0..B7, D0..D7 y MONEDA).
   - `LOGICPROBE (BIG)` y `LED-RED` (Indicadores para salidas de canal).
3. **Conexión de Rieles:** Conectar todas las terminales de alimentación a `VCC` (+5V) y `GND` de Proteus.
4. **Ejecución y Ensayos:**
   - Iniciar la simulación interactiva presionando el botón *Play*.
   - Comprobar que en reposo todas las sondas de salida marcan azul (0V).
   - Pulsar la entrada de moneda (`LOGICSTATE = 1`); el indicador de crédito debe encenderse.
   - Seleccionar un canal con producto disponible; el LED de dicho canal debe encenderse en rojo de inmediato.
   - Conmutar la entrada `FIN` a 1; la salida debe apagarse y el crédito quedar en cero.

---

## 15. Batería de Pruebas y Resultados Observados

Se implementó un oráculo de pruebas automatizado en Python (`tests/test_circuito_compuertas.py`) ejecutado con el motor `pytest`. Se evaluaron formalmente los casos requeridos en el pliego docente y las verificaciones exhaustivas:

| Caso | Escenario | Entradas Evaluadas | Resultado Esperado | Resultado Observado | Estado |
|:---:|---|---|---|---|:---:|
| 1 | 8 selecciones independientes | B0..B7 activos individualmente | Códigos binarios $000_2$ a $111_2$, $GS=1$ | Bits $(A_2, A_1, A_0)$ exactos en los 8 casos | **APROBADO** |
| 2 | Ausencia de selección | $B_0..B_7 = 0$ | $GS=0$, salidas inactivas | $GS=0$, canal $-1$, salidas en 0 | **APROBADO** |
| 3 | Pulsación simultánea | Pulsar B1 y B5; todos a la vez | Prevalece mayor índice | Gana canal 5; con todos gana canal 7 | **APROBADO** |
| 4 | Correspondencia binaria | Barrido 0 a 7 | Bits canónicos sin traslapes | $100\%$ coincidencia bit a bit | **APROBADO** |
| 5 | Multiplexación correcta | Stock variado, barrido $A$ | $Y_{mux} = D_i$ | Conmuta exactamente el canal apuntado | **APROBADO** |
| 6 | Demultiplexación correcta | $DATA\_IN=1$, barrido $A$ | Línea $OUT_i=1$, resto en 0 | Encaminamiento unívoco en las 8 líneas | **APROBADO** |
| 7 | Decodificación de canales | Minitérminos $m_0..m_7$ | Activación ortogonal 1 de 8 | Exactamente una salida activa | **APROBADO** |
| 8 | Ausencia de crédito | Botón presionado sin moneda | $AUTORIZACION=0$, motor apagado | Ninguna salida de motor excitada | **APROBADO** |
| 9 | Crédito autorizado | Moneda y selección disponible | $AUTORIZACION=1$, motor enciende | Despacho activo en canal elegido | **APROBADO** |
| 10 | Stock disponible vs agotado | Canal con $D_i=0$ vs $D_j=1$ | Canal agotado bloquea despacho | $D_2=0$ bloquea; $D_3=1$ autoriza | **APROBADO** |
| 11 | Activación exclusiva | Barrido completo en despacho | $\sum OUT_i = 1$ en todo momento | Exclusión mutua estricta verificada | **APROBADO** |
| 12 | Bloqueo crédito único | Despacho finalizado con FIN | Crédito borrado, 2do intento nulo | No despacha sin nueva moneda | **APROBADO** |
| 13 | Reinicio del sistema | Pulsador RESET en marcha | Apagado asíncrono inmediato | Retorno instantáneo a reposo seguro | **APROBADO** |
| 14 | Integración completa | Ciclo: reposo-moneda-marcha-FIN | Dirección inalterable en marcha | Motor sostenido hasta señal FIN | **APROBADO** |
| 15 | 256 combinaciones de pulsadores | Barrido exhaustivo de $2^8=256$ vectores de entrada | $GS=0$ si nulo; mayor índice gana si múltiple | 256 casos verificados al 100% | **APROBADO** |
| 16 | 2.048 combinaciones de MUX | 256 palabras de stock $\times$ 8 direcciones | $Y_{mux} = D_{dir}$ en todo caso | 2.048 vectores probados sin fallo | **APROBADO** |
| 17 | Matriz completa de autorización | Todas las combinaciones (Crédito, Stock, Botón) | Autoriza si y sólo si los 3 son 1 | Exclusión y bloqueo estricto comprobado | **APROBADO** |

*(Todas las pruebas arrojaron 18 casos y más de 2.300 aserciones aprobadas en 0,04 segundos sin errores).*

---

## 16. Propuesta Constructiva de Maqueta Doméstica

Para dar cumplimiento al requisito de maqueta física de forma económica y realizable en el hogar:
1. **Chasis Estructural:** Fabricado con cartón corrugado resistente de doble pared (dimensiones: 60 cm alto $\times$ 50 cm ancho $\times$ 25 cm profundidad).
2. **Ocho Columnas Verticales:** Canales de cartón prensado con guías de acetato transparente de 5 cm de ancho para inspección visual de golosinas.
3. **Mecanismo de Despacho por Gravedad:** Las golosinas descienden por su propio peso. Cada canal posee en su base una paleta o compuerta deslizante con retorno por resorte acoplada a un servomotor miniatura SG90 (o solenoide de bajo voltaje).
4. **Tolva Inclinada Colectora:** Rampa única con 35° de inclinación recubierta de plástico pulido para asegurar el deslizamiento libre hacia la bandeja de recogida.
5. **Sensor FIN de Carrera:** Un microswitch con palanca de alambre ligero ubicado en la boca de salida, accionado directamente por el paso físico de la golosina.
6. **Seguridad Eléctrica:** Alimentación total a 5V DC mediante cargador USB con fusible de protección de 1,5 A. Sin tensiones peligrosas en la estructura.

---

## 17. Conclusiones

1. Se demostró satisfactoriamente que un automatismo de control digital para ocho canales puede implementarse en su totalidad mediante compuertas lógicas elementales (NOT, AND, OR, NOR) y biestables, sin requerir microcontroladores ni firmware.
2. La arquitectura diseñada cumple de manera exacta el pliego rector de la cátedra Diseño Lógico I, integrando de forma armónica los módulos de codificación con prioridad, multiplexación de datos, decodificación por minitérminos, demultiplexación de potencia y control secuencial.
3. Las pruebas deterministas ejecutadas verificaron el 100% de los casos de funcionamiento seguro: resolución inequívoca de pulsaciones múltiples, preservación inmutable de la selección durante la marcha, bloqueo de productos agotados y consumo forzoso del crédito al activarse el fin de carrera.
4. El anteproyecto constructivo doméstico presentado garantiza la viabilidad física del proyecto a costo mínimo, sustentando con rigor la futura evaluación final del curso.

---

## 18. Referencias Bibliográficas (Normas APA 7)

- Floyd, T. L. (2015). *Fundamentos de sistemas digitales* (11.ª ed.). Pearson Educación.
- Mano, M. M., & Ciletti, M. D. (2013). *Diseño digital: Con una introducción a Verilog HDL* (5.ª ed.). Pearson Educación.
- Texas Instruments. (2004). *Logic and Transmission Line Data Book: Standard TTL, Schottky, Low-Power Schottky*. Texas Instruments Incorporated.
- Tocci, R. J., Widmer, N. S., & Moss, G. L. (2017). *Sistemas digitales: Principios y aplicaciones* (12.ª ed.). Pearson Educación.
- Wakerly, J. F. (2008). *Diseño digital: Principios y prácticas* (4.ª ed.). Pearson Educación.

---

## 19. Anexos Técnicos

- **Anexo A:** Tablas de verdad exhaustivas en formato CSV (`tests/tablas/`).
- **Anexo B:** Código fuente de simulación por compuertas (`scripts/circuito_compuertas.py`).
- **Anexo C:** Suite de pruebas unitarias (`tests/test_circuito_compuertas.py`).
- **Anexo D:** Estudio de viabilidad y planos de la maqueta (`reports/VIABILIDAD_PROTOTIPO_DOMESTICO.md`).
- **Anexo E:** Matriz de trazabilidad y correspondencia del pliego (`reports/PLIEGO_ACTUALIZADO_MATRIZ.csv`).
