# Límite de la arquitectura de referencia

El 74LS148/151/138/74 se documenta en el anteproyecto, pero no está implementado y verificado aún el ciclo completo de despacho. Es obligatorio decidir en qué hardware se retiene A2 A1 A0 (al menos tres bits), cómo se implementa OCUPADO, cómo se inicia una entrega de duración finita, cómo se acondiciona FIN y cómo se asegura apagado ante timeout. No atribuir estas soluciones al anteproyecto. Cada nueva solución requiere circuito lógico, tabla de verdad/estados, diagrama temporal, pinout respaldado por fabricante y verificación en Proteus o hardware.

A2 es el MSB; A0 el LSB. 74LS148 data activa en bajo; 74LS151 seleccionar Y/W según tabla fabricante; 74LS138 entradas A/B/C con A0/A1/A2 y G1 alto, G2A/G2B bajos. Para el ULN2803C evaluar inversión y capacidad real, o elegir otro driver justificadamente. Debe presentarse implementación de puertas equivalentes a las funciones vistas en la materia, no solo bloques integrados.
