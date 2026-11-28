# Verificación lógica reproducible

La interfaz de prueba por flancos comprende B7…B0, D7…D0, MON, FIN y READY a la salida del acondicionamiento y de la sincronización. El algoritmo de selección del modelo usa la posición del bit más significativo. Un segundo algoritmo construye, por separado, el término ganador de cada entrada con compuertas. En el MUX los casos esperados se obtienen por suma de minterms y en el 138 se evalúan ocho comparaciones bit a bit y las tres habilitaciones. Las pruebas recorren entradas de habilitación aunque el cableado final fije algunas de ellas a masa.

## Reproducir desde la raíz

Requiere Python 3.10 o superior con biblioteca estándar. El generador escribe CSV en UTF-8 con finales de línea LF. El modo de comprobación detecta cualquier alteración en una salida generada, incluidos los nombres de señales.

```sh
python3 -m unittest discover -s 06_codigo_referencia -v
python3 -m unittest discover -s tests -v
python3 scripts/tablas_logicas.py --check
python3 scripts/detectar_proteus.py
```

Para reconstruir los CSV, ejecutar `python3 scripts/tablas_logicas.py` y comparar los cambios en Git.

| Objeto | Cobertura contrastada | Evidencia |
|---|---|---|
| Codificador | 256 patrones de botones con EI_N en ambos niveles, GS_N y EO_N, direcciones complementadas | [512 vectores](../tests/tablas/148.csv) |
| Multiplexor | Las 256 palabras de existencia, las ocho direcciones y ambos niveles de G_N, salidas Y y W | [4.096 vectores](../tests/tablas/151.csv) |
| Decodificador/demultiplexor | Ocho direcciones y ocho combinaciones de G1/G2A_N/G2B_N; los ocho niveles Y | [64 vectores](../tests/tablas/138.csv) |
| Aceptación de selección | 65.536 pares botonera/existencias con un crédito y FIN inactivo. Contraste independiente con el botón de mayor prioridad | [Pruebas de lógica](../tests/test_logica_ttl.py) |
| Exclusión y consumo | Ocho adquisiciones, cambios posteriores de botón y stock, monedas recibidas durante marcha, FIN, tecla sostenida, rearme completo y segunda compra | [Pruebas de transacción](../tests/test_logica_ttl.py) |
| Abandono y fallos | FIN antes de autorizar, FIN durante LOAD, FIN en cada una de las 256 edades posibles, timeout sin FIN, prioridad de timeout y reset desde cada fase | [Pruebas de transacción](../tests/test_logica_ttl.py) |
| Trazado para banco | Calentamiento, falta de stock, selección simultánea B2/B1, aparición de B7, moneda en marcha, FIN y rearme | [11 flancos anotados](../tests/tablas/traza_venta.csv) |

El borrado del contador es síncrono. Después de un FIN normal puede observarse un incremento en el flanco que apaga RUN antes del borrado del contador en el siguiente flanco. En el registro de la traza se observa esta distinción. El valor de cuenta sólo participa en la decisión de fallo durante la marcha.

## Alcance de la comprobación electrónica externa

En esta ejecución se detectó Linux x86_64. Proteus/ISIS, PDS y Wine carecían de una entrada en PATH. La búsqueda adicional en /opt, /usr/local, el prefijo Wine habitual, los lanzadores locales y el repositorio quedó sin coincidencias para aplicaciones Proteus; tampoco encontró archivo nativo de circuito en el proyecto. Esta exploración tiene alcance local y acotado. El registro de ensayos de la asignatura debe llenarse en el sistema equipado y en la maqueta durante las ejecuciones respectivas.

El modelo Python trata cada contacto sincronizado como un nivel binario definido antes del flanco. Propagación analógica, rebotes reales, metastabilidad, caída de alimentación, corriente, enclavamiento del mecanismo y número de piezas que llegan a la bandeja requieren sus propios ensayos. Una orden eléctrica exclusiva representa la excitación de un canal. La equivalencia entre esa orden y la entrega física de una unidad depende de la geometría de la compuerta, del tiempo de respuesta y de la ubicación de FIN.

## Fuentes de las funciones lógicas

- Texas Instruments. (2004). *10-line to 4-line and 8-line to 3-line priority encoders* (SDLS053B, tabla de la familia 148, p. 3). [Hoja de datos](https://www.ti.com/lit/ds/symlink/sn74ls148.pdf)
- Texas Instruments. *Data selectors/multiplexers* (SN74LS151, tabla de funciones). [Hoja de datos](https://www.ti.com/lit/ds/symlink/sn74ls151.pdf)
- Texas Instruments. *3-line to 8-line decoders/demultiplexers* (SN74LS138, tabla de funciones). [Hoja de datos](https://www.ti.com/lit/ds/symlink/sn74ls138.pdf)

## Contraste de la lista de conexiones

El segundo modelo lee [NETLIST.csv](../circuits/NETLIST.csv). Interpreta los números de patilla de 30 integrados digitales y construye las conexiones de 87 funciones combinacionales, 66 biestables D y dos contadores de cuatro bits. Comprueba alimentación, continuidad del reloj común, unicidad de los excitadores digitales y orden acíclico de las puertas combinacionales. La actualización de todos los registros ocurre con la misma muestra previa al flanco. Los borrados directos se propagan también entre flancos. El supervisor y el oscilador se sustituyen por señales ideales. Las redes RC se estimulan en sus dos niveles estables.

Un oráculo separado calcula los resultados desde los estímulos externos, incluidos los dos flancos del sincronizador de reset, los dos de cada entrada y los tres de READY. A cada flanco se comparan INICIO antes de captura y B, D, MON, FIN, estado, dirección retenida, contador, Y y órdenes positivas CMD después de captura. Se ejecutaron siete pruebas sobre la netlist además de las trece pruebas funcionales y las cuatro del modelo de referencia. El recorrido determinista de 2.048 flancos, semilla 2026, alcanzó las seis fases; las pruebas dirigidas recorrieron los ocho canales y el acarreo de ambos contadores hasta el tiempo máximo. Para comprobar la sensibilidad de la prueba se intercambiaron las dos patillas de dirección menos significativas del decodificador en una copia temporal. El comparador detectó el canal incorrecto durante la marcha.

La verificación de potencia coteja la topología declarada de ocho FET, resistencias de puerta, drenadores, retornos, diodos, motores y fines de carrera. La comprobación de la botonera y los sensores coteja los contactos, polarización y redes RC de 18 canales. Son comprobaciones de cableado especificado. Los niveles reales de señal, los umbrales de disparo, el margen de ruido y la respuesta del mecanismo pertenecen al banco electrónico.

El archivo [netlist.vcd](../tests/tablas/netlist.vcd) contiene una compra de canal 2, liberación y segunda compra de canal 5 con timeout. La escala usa un reloj ideal de 100 Hz y la fecha se omite para conservar la reproducibilidad. Puede abrirse en un visor VCD y organizar las señales, en este orden, por B, D, MON, FIN, SEL_VAL, DISP_SEL, INICIO, R, LOAD, RUN, T, TC, FAULT, Y_N y CMD. La distancia entre flancos se expresa en milisegundos nominales. Para regenerarlo y comprobarlo se utilizan los siguientes comandos.

```sh
python3 scripts/simular_netlist.py
python3 scripts/simular_netlist.py --check
python3 -m unittest discover -s tests -p test_netlist.py -v
```

La tabla de transiciones de los biestables y la semántica de habilitación y borrado se contrastaron con los documentos de Texas Instruments. [CD74HCT273](https://www.ti.com/lit/ds/symlink/cd74hct273.pdf), [CD74HCT157](https://www.ti.com/lit/ds/symlink/cd74hct157.pdf), [SN74LS74A](https://www.ti.com/lit/ds/symlink/sn74ls74a.pdf) y [SN74LS163A](https://www.ti.com/lit/ds/symlink/sn74ls163a.pdf).
