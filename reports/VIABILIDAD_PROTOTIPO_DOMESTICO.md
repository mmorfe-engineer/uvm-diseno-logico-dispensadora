# Estudio de Viabilidad y Anteproyecto de Maqueta Doméstica
**Universidad Valle del Momboy — Escuela de Ingeniería de la Computación**  
**Cátedra:** Diseño Lógico I (2026-C)  
**Proyecto:** Dispensadora automática de ocho golosinas  
**Objetivo:** Especificación técnica completa de un prototipo realizable en el hogar con materiales accesibles  

---

## A. Descripción del Funcionamiento Físico

La máquina dispensadora doméstica se concibe como una estructura vertical compacta de alimentación por gravedad. Consta de ocho columnas verticales independientes que alojan las golosinas (chocolates planos, paquetes de caramelos o barras de cereal). Cada canal dispone de una compuerta de retención en la base impulsada por un actuador de baja potencia.

1. **Reposo:** Las golosinas están apiladas verticalmente en sus respectivos canales. La compuerta inferior impide el paso por gravedad.
2. **Autorización y Selección:** Al confirmarse el crédito y seleccionarse un canal válido con stock, la salida lógica correspondiente ($OUT_i$) pasa a nivel alto, saturando el transistor de potencia asociado.
3. **Accionamiento:** El actuador retira la compuerta durante una fracción de segundo, permitiendo que la golosina inferior caiga por gravedad hacia una tolva inclinada común.
4. **Confirmación (FIN):** El paso del dulce acciona un microinterruptor o palanca mecánica ligera situada en la boca de la tolva (contacto FIN), lo cual conmuta la señal de fin de carrera, reseteando inmediatamente el crédito y desconectando el actuador.
5. **Recepción:** El usuario retira la golosina en la bandeja frontal inferior.

---

## B. Plano Frontal (ASCII Dimensionado en cm)

```
        +-------------------------------------------------------+
        |        UNIVERSIDAD VALLE DEL MOMBOY - DISPENSADORA   |  (Alto: 60 cm)
        +-------------------------------------------------------+
        | [C0]   [C1]   [C2]   [C3]   [C4]   [C5]   [C6]   [C7] |  (Ventanas transparentes
        |  []     []     []     []     []     []     []     []  |   de acetato/plástico)
        |  []     []     []     []     []     []     []     []  |
        |  []     []     []     []     []     []     []     []  |
        +-------------------------------------------------------+
        |  B0     B1     B2     B3     B4     B5     B6     B7  |  (Botonera de 8 canales
        | ( o)   ( o)   ( o)   ( o)   ( o)   ( o)   ( o)   ( o) |   con pulsadores NA)
        | LED0   LED1   LED2   LED3   LED4   LED5   LED6   LED7 |  (LEDs indicadores)
        +-------------------------------------------------------+
        | [RANURA MONEDA: ( | ) ]        [RESET: (R)]          |
        | LED CREDITO: (*)               LED DESPACHO: (*)      |
        +-------------------------------------------------------+
        |                                                       |
        |             =============================             |  (Bandeja de entrega
        |             |   BANDEJA DE RECOGIDA     |             |   inferior por gravedad)
        |             =============================             |
        +-------------------------------------------------------+
        <----------------------- Ancho: 50 cm ------------------>
                                                                 (Profundidad: 25 cm)
```

---

## C. Vista Interna y Mecanismo Lateral

```
      Pared trasera
         |
         |   +---------+  <-- Columna vertical de cartón (Canal i)
         |   | Golosina|
         |   |---------|
         |   | Golosina|
         |   |---------|
         |   | Golosina|  <-- Caída libre por gravedad
         |   +---------+
         |     \     /
         |      \   /
         |       [====]  <-- Compuerta deslizante / Paleta de retención
         |         ^
         |         |--- Acoplada a Servomotor SG90 o Solenoide 5V
         |
         |         |  (Caída de golosina al abrirse compuerta)
         |         V
         |       \
         |        \   <-- Rampa inclinada colectora (Tolva de cartón)
         |         \
         |          o  <-- Palanca ligera del microswitch (Sensor FIN)
         |           \
         |            +-----------------------+
         |            | Bandeja de Salida (U) |
         +------------+-----------------------+
```

---

## D. Esquema de los Ocho Canales

1. **Canales 0 al 7:** Distribución equidistante en 8 módulos verticales de 5 cm de ancho cada uno (ancho total 40 cm + 10 cm para compartimento de control).
2. **Capacidad:** 4 a 5 unidades por canal (formato chocolate o galleta individual de dimensiones estándar 4x8 cm).
3. **Colector común:** Una rampa transversal continua de cartón pulido o plástico con 35° de inclinación que converge en la abertura central inferior.

---

## E. Comparativa de Alternativas de Mecanismo de Liberación

| Tipo de Mecanismo | Principio de Operación | Ventajas en Hogar | Desventajas / Riesgos | Veredicto de Viabilidad |
|---|---|---|---|---|
| **1. Servomotor SG90 (Recomendado)** | Rotación de 60° que retira una paleta de cartón/plástico bajo el canal. | Bajo consumo (5V), torque suficiente (1,8 kg·cm), control sencillo por compuertas/monoestable. | Requiere señal PWM o pulso temporizado calibrado. | **Alta Viabilidad** |
| **2. Electroimán / Solenoide Casero** | Bobina de alambre de cobre esmaltado que atrae un núcleo de hierro. | Rápido, puramente digital (ON/OFF directo por transistor). | Consume alta corriente (1-2 A), riesgo de calentamiento, difícil bobinado uniforme casero. | **Media-Baja Viabilidad** |
| **3. Motorreductor DC con Tornillo** | Espiral de alambre (tipo vending tradicional) que avanza una vuelta. | Retención mecánica muy segura, aspecto comercial clásico. | Difícil de fabricar a mano en casa; requiere fin de carrera por vuelta exacta. | **Baja Viabilidad Doméstica** |
| **4. Compuerta basculante por electroimán de relé** | Desarme de relé de 5V aprovechando su armadura móvil como pestillo. | Componente comercial estándar de bajo costo, interfaz directa. | Recorrido mecánico muy pequeño (1 a 2 mm); exige alineación milimétrica. | **Media Viabilidad** |

---

## F. Materiales Domésticos Reutilizables

1. **Estructura principal:** Cajas de cartón corrugado de doble pared (embalaje de electrodomésticos o paquetería).
2. **Columnas de canales:** Cajas de cereal o tubos rectangulares de embalaje cortados a medida.
3. **Tolva y guías deslizantes:** Láminas de acetato transparente, plástico PET de botellas lisas o cartón prensado recubierto con cinta de embalar para reducir fricción.
4. **Fijaciones:** Pegamento termofusible (silicón caliente), cinta de carrocero/tirro, clips metálicos para palancas y resortes de bolígrafos para retorno de compuertas.

---

## G. Componentes Electrónicos Imprescindibles

1. **Lógica Digital:**
   - 2x 74HCT04 (Inversores NOT).
   - 4x 74HCT08 (Compuertas AND de 2 entradas).
   - 2x 74HCT32 (Compuertas OR de 2 entradas).
   - 2x 74HCT02 (Compuertas NOR para latches SR) o 74HCT74 (Flip-Flops D).
2. **Interfaz de Potencia y Señalización:**
   - 8x Transistores MOSFET logic-level (2N7000 o IRLZ44N) o 1x Arreglo Darlington ULN2803.
   - 8x Diodos de protección flyback 1N4007 (en caso de actuadores inductivos).
   - 8x LEDs rojos de 5 mm (testigos de canal) + 2x LEDs verdes (crédito y autorización).
   - 10x Resistencias de 330 $\Omega$ (para LEDs).
   - 10x Resistencias de 10 k$\Omega$ (pull-up/pull-down de botonera y sensores).
3. **Sensores y Pulsadores:**
   - 8x Pulsadores normalmente abiertos (B0..B7).
   - 1x Pulsador para simulación de Moneda.
   - 1x Microswitch de palanca ligera para sensor FIN.
   - 1x Pulsador para RESET.
4. **Alimentación:**
   - Fuente regulada de 5V DC / 2A (cargador de teléfono USB de calidad o fuente de laboratorio).

---

## H. Herramientas Necesarias en Casa

- Pistola de silicona caliente con barras adhesivas.
- Cúter / bisturí de corte y regla metálica.
- Tijeras fuertes.
- Protoboards (mínimo 2 o 3 para lógica y potencia) y cables jumper Dupont.
- Multímetro digital básico (voltaje y continuidad).

---

## I. Procedimiento de Construcción Paso a Paso

1. **Fase Estructural (Cartón):**
   - Cortar la base, laterales y panel trasero según las dimensiones del plano (60x50x25 cm).
   - Fabricar los 8 separadores de columna y pegarlos verticalmente con espaciado de 5 cm.
   - Construir la tolva inferior con una pendiente mínima de 35° dirigida a la ventana frontal.
2. **Fase Mecánica:**
   - Instalar las paletas deslizantes o compuertas basculantes en la base de cada canal.
   - Instalar el actuador (servo/solenoide) vinculado a la paleta mediante alambre rígido (clip desdoblado).
   - Colocar el microswitch de fin de carrera en el piso de la tolva para que sea accionado por la golosina al deslizarse.
3. **Fase Eléctrica y Montaje en Protoboard:**
   - Ensamblar la botonera y los LEDs en el panel frontal de cartón.
   - Conectar los pulsadores y resistencias pull-down hacia las entradas de los protoboards lógicos.
   - Conectar las salidas del DEMUX a los transistores de potencia y a los actuadores.
4. **Fase de Calibración:**
   - Comprobar la caída libre sin atascos con paquetes de prueba.
   - Ajustar la sensibilidad del sensor FIN para evitar rebotes o disparos accidentales.

---

## J. Método de Integración de Compuertas y Salidas

Las compuertas lógicas operan a 5V TTL/CMOS ($I_{OH} \approx 4\text{ mA}$), por lo que **NUNCA deben excitar directamente actuadores**.  
Cada salida $OUT_i$ del demultiplexor se bifurca:
- Una rama alimenta un LED testigo a través de $330\ \Omega$ (consumo $\approx 8\text{ mA}$).
- La segunda rama excita la base/compuerta del transistor de conmutación.
- El transistor maneja la corriente del actuador (hasta $300-500\text{ mA}$) desde la línea de alimentación, protegiendo las compuertas lógicas mediante un plano de masa común y desacoplo capacitivo.

---

## K. Medidas de Seguridad Eléctrica y Mecánica

- **Bajo Voltaje Seguro (SELV):** El sistema opera exclusivamente a 5V DC; no existe presencia de tensión de red eléctrica (110V/220V) en el chasis.
- **Fusible de Protección:** Se ubica un fusible rápido de 1,5 A en la entrada de 5V para proteger la fuente ante cortocircuitos o atascos de motor.
- **Diodos de Rueda Libre:** Obligatorios en paralelo con cualquier carga inductiva para absorber sobretensiones destructivas ($V = -L \frac{di}{dt}$).
- **Material Ignífugo / Distanciamiento:** Los transistores de potencia no deben estar en contacto directo con el cartón; se montan sobre regleta de protoboard con espacio de aire.

---

## L. Plan de Pruebas de Funcionamiento Físico

1. **Ensayo de caída libre:** 10 lanzamientos manuales por cada canal evaluando si la golosina rueda limpiamente hasta la bandeja.
2. **Ensayo de accionamiento en vacío:** Activación de los 8 actuadores sin golosina, comprobando carrera y retorno.
3. **Ensayo de ciclo completo:** Insertar moneda, pulsar botón, verificar apertura de compuerta, caída del dulce, toque de microswitch FIN y corte de energía en menos de 1,5 segundos.
4. **Ensayo de fallo por stock vacío:** Evaluar que el canal no se abra si se retira el producto y el interruptor de stock detecta nivel 0.

---

## M. Hoja de Registro de Resultados para Ensayos Físicos

| Canal | Golosina Utilizada | ¿Hubo Atasco? | Tiempo de Entrega (s) | ¿Sensor FIN Detectó? | ¿Desconectó Motor? | Observaciones |
|:---:|:---:|:---:|:---:|:---:|:---:|:---|
| 0 | Barra de chocolate 25g | [ ] Sí  [ ] No | ______ | [ ] Sí  [ ] No | [ ] Sí  [ ] No | |
| 1 | Galleta tipo wafer | [ ] Sí  [ ] No | ______ | [ ] Sí  [ ] No | [ ] Sí  [ ] No | |
| 2 | Paquete de caramelos | [ ] Sí  [ ] No | ______ | [ ] Sí  [ ] No | [ ] Sí  [ ] No | |
| 3 | Barra de cereal | [ ] Sí  [ ] No | ______ | [ ] Sí  [ ] No | [ ] Sí  [ ] No | |
| 4 | Bombón esférico | [ ] Sí  [ ] No | ______ | [ ] Sí  [ ] No | [ ] Sí  [ ] No | |
| 5 | Paquete de chicles | [ ] Sí  [ ] No | ______ | [ ] Sí  [ ] No | [ ] Sí  [ ] No | |
| 6 | Pastillas de menta | [ ] Sí  [ ] No | ______ | [ ] Sí  [ ] No | [ ] Sí  [ ] No | |
| 7 | Turrón plano 30g | [ ] Sí  [ ] No | ______ | [ ] Sí  [ ] No | [ ] Sí  [ ] No | |

*(Esta hoja está diseñada para completarse con tinta en el laboratorio doméstico durante la fase constructiva final).*

---

## N. Evaluación Honesta de Viabilidad

- **Viabilidad Estructural (Cartón y Chasis): ALTA (95%).** El costo es prácticamente cero y requiere herramientas disponibles en cualquier hogar.
- **Viabilidad Electrónica (Compuertas y Control): ALTA (90%).** Las compuertas TTL/CMOS estándar son económicas y fáciles de ensamblar en protoboard siguiendo el plano.
- **Viabilidad Electromecánica (8 Actuadores independientes): MEDIA (60%).** Requiere adquirir 8 servomotores o solenoides idénticos y calibrar sus varillas mecánicas. Como alternativa académica ultra-simple y viable sin costo, se puede construir la maqueta con **1 canal motorizado real y 7 canales simulados mediante LEDs indicadores y palancas manuales de demostración**, o utilizar servomotores reciclados de juguetes.
- **Recomendación al Usuario:** Mantener la decisión de postergar la compra y fabricación material hasta la evaluación final del semestre, presentando este anteproyecto como evidencia formal de ingeniería constructiva aprobada.
