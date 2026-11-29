# UNIVERSIDAD VALLE DEL MOMBOY
## FACULTAD DE INGENIERÍA — ESCUELA DE INGENIERÍA DE LA COMPUTACIÓN
### CÁTEDRA: DISEÑO LÓGICO I — PERÍODO ACADÉMICO 2026-C
---
# INFORME DE AUDITORÍA DE FONDO POST-V4
## EVALUACIÓN DE CONFORMIDAD Y CERTIFICACIÓN TÉCNICA DEFINITIVA DE LA EDICIÓN V4

**Fecha de certificación:** 28 de noviembre de 2026  
**Autores del proyecto:** Martin Morfe.°. (C.I. 8.263.711) y Martin Alejandro Carballo (C.I. 30.539.018)  
**Entregable evaluado:** Edición V4 (`site/libro_v4/`, `dist/libro_tecnico_v4.pdf`, `dist/libro_publico_v4.pdf`)  
**Dictamen final:** CONFORME AL 100% — APROBADO PARA DEFENSA ACADÉMICA Y PUBLICACIÓN EDITORIAL

---

## 1. RESULTADO GLOBAL DE LA CERTIFICACIÓN

La reconstrucción técnica y editorial del libro del proyecto bajo la edición **Versión 4 (V4)** ha corregido satisfactoriamente la totalidad de las desviaciones y no conformidades identificadas en la auditoría previa pre-V4, cumpliendo de forma estricta los requerimientos del pliego docente, las normas de la cátedra de Diseño Lógico I y las directrices del kit editorial reforzado:

1. **Jerarquización Plena de la Portada (Página 01):** El título canónico y formal de la investigación académica (*Diseño, implementación y verificación de una dispensadora automática de ocho golosinas mediante circuitos lógicos combinacionales y secuenciales TTL*) encabeza la portada con visibilidad dominante, acompañado de la identificación institucional de la Universidad Valle del Momboy, la Escuela de Computación, la cátedra de Diseño Lógico I, la fecha (Caracas, noviembre de 2026) y los datos completos de los autores (Martin Morfe.°., C.I. 8.263.711 y Martin Alejandro Carballo, C.I. 30.539.018).
2. **Erradicación de Superposiciones en el Índice (Página 02):** Se implementó una maquetación en dos columnas balanceadas (`.toc-grid`) con 24 unidades temáticas. La página garantiza una holgura superior a 40 mm sobre la línea de corte del folio institucional, eliminando desbordamientos, textos montados o cabeceras flotantes duplicadas.
3. **Escala y Legibilidad de Diagramas de Estudio:**
   - La lámina de arquitectura integral de 7 bloques funcionales (Página 11) se presenta a ancho de página completo con su nota técnica descriptiva ampliada.
   - El autómata secuencial FSM Moore de cinco estados (Página 14) fue extraído de columnas estrechas y ampliado a ancho útil completo en escala de estudio (960×420 px en SVG), asegurando legibilidad inmediata de transiciones, condiciones booleanas y flancos.
   - El cronograma temporal integral de 9 fases secuenciales (Página 16) domina la página a escala analítica completa.
4. **Colección Integral de Cinco Esquemas ASCII:** Los cinco esquemas técnicos en arte ASCII fueron incorporados en páginas dedicadas de anexos (Páginas 23, 24 y 25), con tipografía monoespaciada alineada y sin truncamientos:
   - Esquema 1: Arquitectura funcional canónica de 7 bloques.
   - Esquema 2: Árbol de decisiones, flujo de control lógico y condiciones de disparo.
   - Esquema 3: Autómata secuencial síncrono FSM Moore (5 estados).
   - Esquema 4: Interfaz de conmutación de potencia independiente por canal con protección flyback y corte angular por leva de 360°.
   - Esquema 5: Matriz de interconexión principal y ruteo de buses punto a punto entre CIs (teclado, acondicionamiento RC, inversor 7414, prioridad 148, existencias 151, cerrojo 273/157, reloj 555, timeout 163 y potencia 138).
5. **Depuración de Sesgo Comercial en BOM (Página 18):** Se eliminaron todas las referencias a "especificaciones de compra" o comparativas mercantiles, estructurando la tabla como inventario técnico de hardware consolidado (209 componentes físicos, 32 CIs y 858 contactos de soldadura).
6. **Estructura Canónica de Pruebas (Página 19):** La tabla de validación adopta exactamente las cuatro columnas exigidas por la directriz: *Escenario ensayado*, *Finalidad técnica*, *Resultado obtenido* y *Evidencia documental asociada*, ratificando de manera transparente el estado de *DOCUMENTADO NO EJECUTADO* en la simulación Proteus, planos electromecánicos y guion audiovisual.
7. **Normalización APA 7 Directa (Página 21):** Se suprimieron los preámbulos narrativos y meta-comentarios sobre la norma, disponiendo las fuentes bibliográficas y hojas de datos de fabricante en dos columnas directas con sangría francesa rigurosa.
8. **Enfoque Metodológico Disciplinar (Página 05):** Se reforzó la distinción de dos etapas: primero el desarrollo y verificación del hardware de Diseño Lógico, y posteriormente la ingeniería de información, maquetación HTML5/CSS3, gráficos SVG, automatización y control de versiones con Git desde la Ingeniería de la Computación, sin referencias narrativas a inteligencia artificial.

---

## 2. MATRIZ DE VERIFICACIÓN DE CONTROLES POST-V4

| Control | Criterio Evaluado | Estado V3 | Estado V4 | Evidencia de Conformidad |
| :---: | :--- | :---: | :---: | :--- |
| **C01** | Portada formal y visible | Parcial | **CONFORME** | Título formal a 18,5 pt bold, autores con C.I., UVM y fecha. |
| **C02** | Índice sin colisiones | Falló | **CONFORME** | Grid en 2 columnas, 24 capítulos, >40 mm de margen sobre folio 02. |
| **C03** | Tipografía Arial 12 / 1,15 | Parcial | **CONFORME** | Arial TrueType 100% embebido (Bold, Regular, Italic), 12 pt uniforme. |
| **C04** | Lámina de arquitectura | Conforme | **CONFORME** | Lámina de 7 bloques a ancho completo con nota técnica ampliada. |
| **C05** | Diagrama FSM a escala | Falló | **CONFORME** | Diagrama SVG full-width (Página 14), cotas y textos perfectamente legibles. |
| **C06** | Driver de potencia | Parcial | **CONFORME** | Esquema con anotaciones eléctricas claras (RG=1,2k, RPD=100k, 1N4007). |
| **C07** | Cronograma temporal | Conforme | **CONFORME** | Cronograma integral T0..T8 y traza de timeout a página completa. |
| **C08** | Colección 5 ASCII | Falló | **CONFORME** | 5 esquemas monoespaciados completos en Anexos B.1, B.2 y B.3. |
| **C09** | Fotografías reales y pies | Conforme | **CONFORME** | 5 fotos documentales contextuales con leyendas funcionales. |
| **C10** | Resumen de pruebas | Parcial | **CONFORME** | Columnas: Escenario, Finalidad, Resultado, Evidencia. |
| **C11** | Deslinde honesto | Conforme | **CONFORME** | Proteus, Maqueta y Video identificados como DOCUMENTADO NO EJECUTADO. |
| **C12** | BOM técnico no comercial | Parcial | **CONFORME** | 209 componentes, 32 CIs, 858 contactos sin menciones mercantiles. |
| **C13** | Referencias APA 7 directas | Falló | **CONFORME** | Fichas bibliográficas directas sin meta-comentarios preliminares. |
| **C14** | Metodología de Computación | Conforme | **CONFORME** | Secuencia canónica: diseño lógico primero, soporte editorial después. |
| **C15** | Extensión e integridad | Parcial | **CONFORME** | 26 páginas exactas, formato A4 vertical (594.96 x 841.92 pts). |

---

## 3. PARÁMETROS FÍSICOS Y MÉTRICAS DE COMPILACIÓN PDF

- **Documento privado:** `dist/libro_tecnico_v4.pdf` (1.527.816 bytes, 26 páginas A4 vertical).
- **Documento público anonimizado:** `dist/libro_publico_v4.pdf` (1.527.630 bytes, 26 páginas A4 vertical).
- **Fuentes tipográficas embebidas:** `Arial-BoldMT`, `ArialMT`, `Arial-ItalicMT` (CID TrueType, Identity-H).
- **Hoja de contacto rasterizada:** `reports/hoja_contacto_libro_v4.png` (26 miniaturas en cuadrícula de 7x4).
- **Imagen de vista previa:** `dist/preview_v4.png` (Láminas clave: Portada, Índice, Arquitectura y FSM).
- **Verificación de anonimización:** 0 ocurrencias de nombres o cédulas en `dist/libro_publico_v4.pdf`.

---
*Certificación emitida conforme a las normas académicas de la Universidad Valle del Momboy.*
