# UVM — Diseño Lógico I: Dispensadora Automática de Golosinas (2026-C)
## Proyecto Académico Final de Ingeniería Electrónica y Computacional
**Institución:** Universidad Valle del Momboy  
**Facultad:** Ingeniería · Escuela de Ingeniería de la Computación  
**Cátedra:** Diseño Lógico I · Período Académico: 2026-C  
**Estudiantes:**  
- Martin Morfe.°. — C.I. 8.263.711  
- Martin Alejandro Carballo — C.I. 30.539.018  
**Lugar y Fecha:** Caracas, noviembre de 2026  
**Fecha Límite Oficial Publicada:** 30 de noviembre de 2026, 23:00, hora de Caracas

---

## 1. Descripción General del Proyecto

Este repositorio contiene el desarrollo integral del proyecto de ingeniería para el **Diseño, Implementación y Verificación de una Dispensadora Automática de Ocho Golosinas mediante Circuitos Lógicos Combinacionales y Secuenciales TTL**.

El sistema opera de forma totalmente autónoma mediante lógica cableada, **sin recurrir a microcontroladores, microprocesadores ni firmware**. Implementa un arbitraje de selección con prioridad octal, validación de crédito monetario, verificación de existencias por tolva, retención síncrona del código seleccionado, temporizador de seguridad de marcha a 256 ciclos de reloj (2,56 s a 100 Hz), decodificación mutuamente excluyente y una etapa de potencia aislada gobernada por transistores MOSFET con diodos de recirculación inductiva flyback.

---

## 2. Arquitectura Electrónica Canónica (Siete Bloques)

1. **Bloque 1 — Selección de Producto:** Ocho pulsadores NA ($B_0 \dots B_7$) con resistencias pull-up de $10\text{ k}\Omega$, filtros pasabajos $RC$ ($\tau = 22\text{ ms}$), inversores con disparador Schmitt CD74HCT14 y doble sincronización biestable síncrona CD74HCT273 a 100 Hz.
2. **Bloque 2 — Validación y Memoria de Crédito:** Flip-flop D SN74LS74A condicionado por pulso de monedero (MON) y borrado síncrono tras confirmación de caída (FIN).
3. **Bloque 3 — Codificador de Prioridad:** SN74LS148 octal con prioridad $B_7 > B_0$, adaptación polar a código positivo $A_2, A_1, A_0$ mediante inversores y generación de señal de validez $\text{SEL\_VAL} = \neg (/GS)$.
4. **Bloque 4 — Multiplexor de Disponibilidad:** SN74LS151 direccionado por $A_2..A_0$, monitoreando ocho sensores de tolva $D_0 \dots D_7$ para entregar $\text{DISP\_SEL}$.
5. **Bloque 5 — Control Síncrono y Memoria de Ciclo (FSM):** Máquina de estados finitos ($E_0$ a $E_4$) con registro de retención de dirección $R_2..R_0$ (CD74HCT273 + CD74HCT157), desacoplando la botonera viva del actuador, y temporizador de seguridad de 256 pulsos gobernado por dos contadores SN74LS163A en cascada ($\text{TC}=1$ conmuta a fallo seguro $E_4$).
6. **Bloque 6 — Decodificador y Demultiplexor:** SN74LS138 direccionado por $R_2..R_0$, con habilitación $G_1 = \text{RUN}$ y ocho salidas activas en bajo $/Y_0 \dots /Y_7$.
7. **Bloque 7 — Potencia y Despacho:** Ocho canales independientes con transistores MOSFET canal N IRLZ44N, resistencias de compuerta de $1,2\text{ k}\Omega$, resistencias pull-down de $100\text{ k}\Omega$, diodos flyback de silicio 1N4007 en antiparalelo y sensor óptico de tolva receptora (FIN).

---

## 3. Estructura de Directorios del Repositorio

```text
├── 01_fuentes_originales/      # Anteproyecto DOCX y PDF originales e íntegros (SHA-256 verificado)
├── 02_pliego/                  # Matriz de trazabilidad pliego-requisito-evidencia
├── 03_arquitectura/            # Contrato funcional JSON, diagrama Mermaid y especificaciones
├── 04_qa/                      # Metodología canónica UVM, políticas de evidencia y criterios
├── 05_prompts/                 # Mandato técnico rector de ejecución
├── 06_codigo_referencia/       # Modelo lógico abstracto inicial de referencia
├── assets/fuentes/             # Paquete tipográfico Arial compatible generado para Chromium
├── circuits/                   # NETLIST.csv (209 componentes, 858 terminales) y BOM.csv
├── defensa/                    # GUION_VIDEO.md, GUION_DEFENSA.md y BANCO_PREGUNTAS_JURADO.md
├── dist/                       # libro_tecnico.pdf (26 págs), libro_publico.pdf y triptico.pdf
├── docs/                       # VERIFICACION_LOGICA.md, TEST_REPORT.md, MATRIZ_CUMPLIMIENTO.md
├── figures/catedra/            # 9 figuras técnicas vectoriales SVG, PNG y esquemáticos ASCII
├── reports/                    # Bitácora, matriz de avance, bloqueos, cierre y hojas de contacto
├── scripts/                    # qa_all.sh, preflight.sh, render_libro.py, simular_netlist.py
├── site/                       # index.html, libro.css, triptico.html, triptico.css, fotos CC/CC0
└── tests/                      # 24 pruebas unitarias, tablas de vectores y traza digital VCD
```

---

## 4. Reproducción y Verificación en una Sola Orden

Para ejecutar la batería completa de pruebas unitarias, simulación de netlist física, regeneración de gráficos vectoriales, compilación editorial de PDFs y autoauditoría independiente:

```bash
cd ~/projects/uvm-diseno-logico-dispensadora-2026c
./scripts/qa_all.sh
```

### Comprobaciones individuales:
- **Verificación de preflight y fuentes originales:**
  `bash scripts/preflight.sh`
- **Ejecución de las 24 pruebas unitarias de lógica y netlist:**
  `python3 -m unittest discover -s tests -v`
- **Comprobación de tablas combinacionales (148, 151, 138):**
  `python3 scripts/tablas_logicas.py --check`
- **Simulación de netlist física de 209 piezas y exportación VCD:**
  `python3 scripts/simular_netlist.py --check`
- **Detección de entorno Proteus ISIS:**
  `python3 scripts/detectar_proteus.py`
- **Compilación de los libros técnicos en PDF:**
  `python3 scripts/render_libro.py --edicion privada --fuentes assets/fuentes`
  `python3 scripts/render_libro.py --edicion publica --fuentes assets/fuentes`
- **Compilación del tríptico digital:**
  `python3 scripts/imprimir_html.py site/triptico.html dist/triptico.pdf`

---

## 5. Entregables Principales y Evidencias

1. **Libro Técnico Académico (`dist/libro_tecnico.pdf`):** Publicación de 26 páginas en formato A4 vertical, Arial 12pt, interlineado 1.15, con portada oficial, índice con paginación verificada, 3 capítulos de marco teórico, desarrollo de cátedra («Del bit al despacho»), especificación de los 7 bloques, planos y anexos.
2. **Edición Pública Anonimizada (`dist/libro_publico.pdf`):** Versión institucional preparada para repositorios públicos sin números de cédula ni autoría personal.
3. **Tríptico Digital (`dist/triptico.pdf`):** Publicación de seis paneles en formato de revista tecnológica (2 páginas A4 apaisadas).
4. **Recursos de Defensa (`defensa/`):** Guion de video (12 a 15 min), protocolo de defensa y banco de 8 preguntas técnicas con respuestas canónicas.
5. **Simulación y Netlist (`circuits/NETLIST.csv` y `tests/tablas/netlist.vcd`):** 209 componentes interconectados, evaluados bajo 2.048 flancos de reloj síncronos sin fallas.
6. **Inspección Visual (`reports/hoja_contacto_libro.png`):** Hoja de contacto con miniaturas de las 26 páginas del libro para auditar márgenes y maquetación.

---

## 6. Política de Integridad y Privacidad

- **Prohibición de Push Remoto:** Debido a que el repositorio remoto en GitHub es público y las fuentes originales del anteproyecto contienen datos personales (cédulas de identidad), este repositorio se gestiona estrictamente de forma **local**. Se prohíbe terminantemente ejecutar `git push` sin autorización y sin anonimización previa.
- **Proteus y Hardware:** En apego a la honestidad académica, no se fabricaron archivos `.DSN` fraudulentos ni capturas sintéticas. La verificación formal se realizó mediante el oráculo de netlist digital por terminales, y se documentó el procedimiento de réplica en laboratorio bajo Proteus ISIS en Windows.

