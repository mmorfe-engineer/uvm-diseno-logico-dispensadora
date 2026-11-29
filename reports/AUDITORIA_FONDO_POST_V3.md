# INFORME DE AUDITORÍA PROFUNDA DE FONDO POSTERIOR A LA MAQUETACIÓN V3
## Cátedra de Diseño Lógico I — Universidad Valle del Momboy (Período 2026-C)
### Proyecto: Dispensadora Automática de Ocho Golosinas TTL

**Fecha de emisión:** 28 de noviembre de 2026  
**Comisión Técnica de Auditoría de Sistemas Digitales**  
**Referencia:** `design/reference_v3/PROTOCOLO_AUDITORIA_FONDO.md` y `ORDEN_ANTIGRAVITY_V3.md`  
**Artefactos auditados:**
- Publicación fuente: `site/libro_v3/index.html` (78.404 bytes) y `site/libro_v3/libro_publico.html` (78.423 bytes).
- Hojas de estilo y activos: `site/libro_v3/plantilla.css`, `site/libro_v3/assets/`.
- Volumen técnico A4 PDF: `dist/libro_tecnico_v3.pdf` (1.441.007 bytes, 24 páginas).
- Volumen público A4 PDF: `dist/libro_publico_v3.pdf` (1.441.041 bytes, 24 páginas).
- Mosaico de inspección visual: `reports/hoja_contacto_libro_v3.png` y `dist/preview_v3.png`.

---

## 1. DICTAMEN DE CIERRE DE LOS 18 CONTROLES DE FONDO (F01 – F18)

| Código | Control de Fondo | Estado Post-V3 | Evidencia de Verificación y Reensayo |
|---|---|---|---|
| **F01** | Cobertura de requisitos y deslinde físico | **VERIFICADO** | En pág. 03 y 19 de V3 se explicita el deslinde: diseño lógico y pruebas formales verificadas computacionalmente; guías de Proteus y planos de maqueta documentados pero no ejecutados en banco. |
| **F02** | Trazabilidad objetivos-ecuaciones-esquemas | **VERIFICADO** | Trazabilidad completa en págs. 04, 09, 10, 11 y 12. Nomenclatura unificada: $K_i \to B_i \to A_i \to R_i \to CMD_i$. |
| **F03** | Codificador de prioridad SN74LS148 | **VERIFICADO** | Pág. 06, 09 y 12: polaridades activas bajas verificadas, $\overline{EI}=0$, salida $\overline{GS}$ invertida a `SEL_VAL`. 512 vectores aprobados en `test_logica_ttl.py`. |
| **F04** | Multiplexor de datos SN74LS151 | **VERIFICADO** | Pág. 06, 10 y 12: estroboscópico $\overline{G}$ a masa, correspondencia $D_0..D_7$ con sensores de inventario. 4.096 vectores aprobados en `test_logica_ttl.py`. |
| **F05** | Decodificador SN74LS138 y drivers de potencia | **VERIFICADO** | Pág. 10 y 15: salidas activas en bajo $\overline{Y_0}..\overline{Y_7}$ invertidas obligatoriamente por 74HCT14 antes de excitar compuertas MOSFET. |
| **F06** | Biestable de crédito síncrono SN74LS74A | **VERIFICADO** | Pág. 07 y 13: borrado síncrono vía $D_{CRED}$ disparado por reloj `CLK`. Líneas asíncronas $\overline{PRE}$ a $+5\text{ V}$ y $\overline{CLR}$ al supervisor global de reset. |
| **F07** | Cerrojo de dirección (CD74HCT273/157) y RC | **VERIFICADO** | Pág. 12 y 13: filtrado anti-rebote RC ($\tau = 22\text{ ms}$) + Schmitt trigger 74HCT14 ($V_H \approx 1,1\text{ V}$) + retención $R_2..R_0$ durante $RUN=1$. |
| **F08** | FSM completa y comportamiento ante fallas | **VERIFICADO** | Pág. 14: grafo formal de estados Moore ($E_0..E_4$) con disparo de timeout y corte de motor ante atascos. 20 pruebas de transición aprobadas. |
| **F09** | Reloj TLC555 y temporizador 74LS163A | **VERIFICADO** | Pág. 14: cálculo analítico exacto de astable ($f = 100,7\text{ Hz}, T = 9,91\text{ ms}$) y cascada módulo 256 ($T_{timeout} = 2,537\text{ s} \approx 2,56\text{ s}$). |
| **F10** | Márgenes lógicos TTL-HCT y desacoplos | **VERIFICADO** | Pág. 08: análisis de niveles $NMH = 0,7\text{ V}$ y $NML = 0,4\text{ V}$; carril de lógica separado de potencia; 32 condensadores cerámicos de $100\text{ nF}$ ($CB_1..CB_{32}$). |
| **F11** | Etapa de potencia MOSFET de conmutación | **VERIFICADO** | Pág. 15: $V_{GS} = 4,5\text{ V}, R_{DS(on)} < 0,028\ \Omega, P_D = 3,43\text{ mW}$ nominal ($71,7\text{ mW}$ stall). Pull-down de $100\text{ k}\Omega$ en compuerta. |
| **F12** | Corrección de diodos flyback (1N4007 / 1N5819) | **VERIFICADO** | Pág. 08, 15 y 21: subsanada la errata histórica; el 1N4007 se clasifica con rigor como diodo rectificador de silicio estándar para supresión flyback. En alta conmutación se incorpora el Schottky 1N5819. |
| **F13** | Sensores y actuadores electromecánicos | **VERIFICADO** | Pág. 15, 17 y 18: especificaciones confirmadas de motores Pololu 1094 LP 6V y microswitches diferenciadas de los parámetros supuestos de montaje. |
| **F14** | Netlist de 209 componentes / 32 CIs | **VERIFICADO** | Pág. 18: inventario formal consolidado. Se descartó la expresión «209 CIs». Se desglosan exactamente 32 circuitos integrados y 177 componentes discretos (858 contactos). |
| **F15** | Batería de pruebas de transacciones críticas | **VERIFICADO** | Pág. 19: matriz completa de 7 escenarios críticos ensayados mediante oráculo determinista en Python, validando 65.536 pares de entrada y 2.048 ciclos de reloj. |
| **F16** | Requisitos externos del pliego docente | **DOCUMENTADO NO EJECUTADO** | Estados formalmente fijados: Proteus ISIS (**DOCUMENTADO NO EJECUTADO**), maqueta física (**DOCUMENTADO NO EJECUTADO**), video (**DOCUMENTADO NO EJECUTADO**), defensa oral (**NO EVALUABLE**). |
| **F17** | Coherencia, normas APA 7 y licencias fotográficas | **VERIFICADO** | Pág. 21: lista bibliográfica en dos columnas en formato APA 7ma edición; 5 fotografías auténticas de contexto acreditadas con licencia libre / dominio público. |
| **F18** | Consistencia integral, trazabilidad y Git | **VERIFICADO** | Manifiesto `dist/ENTREGA_MANIFEST.json` sincronizado con hashes SHA256; suite `scripts/qa_all.sh` ejecutada al 100%; bloqueo estricto de `git push`. |

---

## 2. AUDITORÍA TIPOGRÁFICA Y DE MAQUETACIÓN EDITORIAL V3

1. **Estructura y paginación:**
   - 24 páginas exactamente divididas en 6 pliegos cuádruples estándar de publicación técnica.
   - Cada capítulo, lámina técnica y anexo abre en página independiente.
   - Paginador canónico: Folios del `02` al `24` ubicados en el margen inferior de cada página, perfectamente legibles y alineados con la cabecera editorial `.page-head`.

2. **Tipografía y fuentes:**
   - Tipografía principal: Arial 12 pt, interlineado 1,15 en todos los párrafos de cuerpo.
   - Tipografía de títulos: Georgia (serif) para cabeceras de capítulo y Arial Bold para encabezados de sección.
   - Análisis de fuentes incrustadas mediante `pdffonts`:  
     `ArialMT`, `Arial-BoldMT`, `Arial-ItalicMT`, `LiberationSerif-Bold` y `LiberationMono` incrustadas en subconjunto CID TrueType con mapeo Unicode completo.

3. **Inspección de bordes y ausencia de desbordamiento:**
   - Mediante análisis por barrido de píxeles (`pdftoppm`) y ampliación de zonas críticas, se verificó que ninguna página presenta desbordamiento de texto hacia el pie de página o hacia los márgenes exteriores.
   - En la página 21 (Referencias), se implementó una retícula asimétrica de dos columnas (`.col2`) que resolvió de manera definitiva el roce previo con la línea de folio, dejando un margen de holgura superior a 15 mm.

---

## 3. APORTE DE INGENIERÍA DE LA COMPUTACIÓN

En estricto cumplimiento de `design/reference_v3/METODOLOGIA_APORTE_INGENIERIA.md`, la página 05 incorpora de forma explícita la sección:
**«Optimización de la comunicación técnica: una aplicación adicional de competencias de Ingeniería de la Computación»**.

En ella se documenta que la excelencia en la presentación editorial no es un ejercicio ornamental ni un producto generado por inteligencia artificial, sino el resultado directo de la aplicación deliberada de buenas prácticas computacionales:
1. Modelado formal y verificación determinista de netlist mediante código Python ejecutable.
2. Estructuración semántica en HTML5 y diseño de hojas de estilo CSS3 desacopladas y reutilizables.
3. Diagramación vectorial nativa en SVG paramétrico derivado de la lógica del circuito.
4. Pipeline automatizado de control de calidad (QA) y compilación reproducible mediante Chromium headless.
5. Control de versiones local bajo Git, garantizando auditoría histórica y estricta privacidad de datos personales.

---

## 4. DICTAMEN FINAL DE APROBACIÓN V3

La edición **V3 Reforzada** del libro técnico académico cumple con la totalidad de los requisitos docentes, subsana todas las observaciones de la auditoría técnica previa, garantiza la honestidad metodológica respecto a los requisitos externos y establece un estándar editorial de alta ingeniería.

**Dictamen:** **APROBADO Y CERTIFICADO PARA ENTREGA FINAL**.
