# Del anteproyecto al circuito por flancos

La señal combinacional del anteproyecto comprobaba selección, crédito y disponibilidad. El diseño implementable usa esa condición durante E1 para producir INICIO, incorpora el veto de FIN y registra tres bits de dirección. Un período con LOAD activo separa la conmutación del registro de la habilitación del 138. Las salidas reciben los bits retenidos R0, R1 y R2 en A, B y C. El crédito permanece durante la entrega. El fin válido y el tiempo máximo lo consumen. El rearme requiere liberación de los contactos.

El contrato contiene la polaridad y relación funcional de las señales. La topología del bus y la secuencia por flancos se detallan en [Especificación lógica](ESPECIFICACION_LOGICA.md). Los resultados del oráculo binario se identifican en [Verificación lógica](../docs/VERIFICACION_LOGICA.md).
