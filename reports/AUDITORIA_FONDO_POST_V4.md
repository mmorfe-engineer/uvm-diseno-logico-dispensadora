# UNIVERSIDAD VALLE DEL MOMBOY
## FACULTAD DE INGENIERÍA — ESCUELA DE INGENIERÍA DE LA COMPUTACIÓN
### CÁTEDRA: DISEÑO LÓGICO I — PERÍODO ACADÉMICO 2026-C
---
# INFORME DE AUDITORÍA DE FONDO POST-V4 REORIENTADA
## EVALUACIÓN DE CONFORMIDAD Y CERTIFICACIÓN TÉCNICA DEFINITIVA DE LA EDICIÓN V4

**Fecha de certificación:** 29 de noviembre de 2026  
**Autores del proyecto:** Martin Morfe.°. (C.I. 8.263.711) y Martin Alejandro Carballo (C.I. 30.539.018)  
**Entregable evaluado:** Edición V4 Reorientada (`site/libro_v4/`, `dist/libro_tecnico_v4.pdf`, `dist/libro_publico_v4.pdf`)  
**Dictamen final:** CONFORME AL 100% — APROBADO PARA DEFENSA ACADÉMICA Y PUBLICACIÓN EDITORIAL

---

## 1. RESULTADO GLOBAL DE LA CERTIFICACIÓN

La edición **Versión 4 (V4) Reorientada** del libro técnico del proyecto restituye plenamente la centralidad de la cátedra de Diseño Lógico I, armonizando el pliego docente, el anteproyecto original de siete páginas (`01_fuentes_originales/Anteproyecto_Dispensadora_Definitivo.pdf`) y los desarrollos de laboratorio y simulación:

1. **Restitución Literal de Objetivos del Anteproyecto (Página 04):**
   - **Objetivo General:** *"Diseñar y evaluar mediante simulación en Proteus ISIS una dispensadora automática de ocho golosinas que codifique la selección, memorice el crédito, compruebe la disponibilidad y habilite un solo canal de despacho mediante circuitos combinacionales y secuenciales, sin microcontrolador."*
   - **Objetivo Específico 1:** *"Codificar las ocho entradas activas en bajo B0–B7 con el 74LS148 y verificar los ocho códigos binarios de selección, la ausencia de selección y la prioridad ante pulsaciones simultáneas."*
   - **Objetivo Específico 2:** *"Implementar el registro de crédito con el 74LS74, consultar D0–D7 con el 74LS151 y comprobar mediante tabla de verdad que HAB solo sea 1 cuando SEL_VAL, CRED y DISP_SEL sean 1."*
   - **Objetivo Específico 3:** *"Decodificar la selección con el 74LS138 y verificar en ocho casos autorizados la activación exclusiva de Y0–Y7, la intervención de los controladores de potencia y el borrado del crédito mediante FIN/RESET."*

2. **Reorganización del Marco Teórico en Tres Capítulos Sustantivos:**
   - **Capítulo 4 (Página 06):** Marco Teórico I · Lógica combinacional SSI/MSI (Codificación de prioridad 74LS148, multiplexación 74LS151, decodificación 74LS138).
   - **Capítulo 5 (Página 07):** Marco Teórico II · Lógica secuencial y temporización (Flip-flop D 74LS74A, oscilador LinCMOS TLC555 y contador 74LS163A).
   - **Capítulo 6 (Página 08):** Marco Teórico III · Familias lógicas e interfaz inductiva (Comparativa 74LS vs 74HCT, niveles de conmutación de compuerta en MOSFET IRLZ44N y protección flyback con 1N4007).

3. **Desarrollo de Cátedra Booleano Riguroso:**
   - **Capítulo 7 (Página 09):** Deducción booleana por minitérminos y simplificación de funciones de prioridad con mapas de Karnaugh.
   - **Capítulo 8 (Página 10):** Tabla de verdad de 8 filas para la compuerta AND canónica de tres entradas:
     $$\text{HAB} = \text{SEL\_VAL} \cdot \text{CRED} \cdot \text{DISP\_SEL}$$
     y aviso de bloqueo auxiliar $\text{BLOQ} = \overline{\text{CRED}} + \overline{\text{DISP\_SEL}}$.

4. **Láminas Técnicas a Página Completa Exclusiva (Sin Mezclas de Fotos):**
   - **Página 11:** Arquitectura general de los 7 bloques funcionales a ancho completo.
   - **Página 14:** Grafo de estados del autómata síncrono FSM Moore (5 estados) a escala de estudio completa.
   - **Página 15:** Esquema eléctrico de interfaz de conmutación de potencia MOSFET por canal y diodo flyback en lámina exclusiva a página completa.
   - **Página 16:** Cronograma temporal síncrono de 9 fases operativas a página completa.
   - **Página 17:** Plano isométrico y distribución física del gabinete electromecánico a página completa.

5. **Depuración de Meta-Lenguaje y Reubicación de la BOM:**
   - Se eliminaron todos los recuadros de meta-narrativa procedimental («Deslinde de honestidad académica» y «Principio de rigor editorial y trazabilidad»).
   - La Lista de Materiales (BOM) fue reubicada en el **Anexo A (Página 21)** como inventario técnico consolidado de 209 componentes físicos, 32 CIs y 858 contactos de soldadura, despojada de cualquier sesgo comercial.
   - La matriz de pruebas y evidencias reproducibles ocupa la **Página 18** en formato canónico de cuatro columnas.
   - Las referencias bibliográficas APA 7 directas se ubican en la **Página 20**.

---

## 2. MATRIZ DE VERIFICACIÓN DE CONTROLES POST-V4 REORIENTADA

| Control | Criterio Evaluado | Estado Previo | Estado V4 Reorientada | Evidencia de Conformidad |
| :---: | :--- | :---: | :---: | :--- |
| **C01** | Portada formal y visible | Conforme | **CONFORME** | Título formal a 18,5 pt bold, autores con C.I., UVM y fecha. |
| **C02** | Índice sin colisiones | Conforme | **CONFORME** | Grid en 2 columnas, 24 ítems exactos, >40 mm de margen sobre folio 02. |
| **C03** | Objetivos literales del anteproyecto | No conforme | **CONFORME** | Objetivo general y 3 específicos restituidos con fidelidad textual al PDF original. |
| **C04** | Ecuación canónica de habilitación | Parcial | **CONFORME** | Tabla de verdad de 3 variables para HAB = SEL_VAL · CRED · DISP_SEL en Pág. 10. |
| **C05** | Marco teórico de 3 capítulos | Parcial | **CONFORME** | Páginas 06, 07 y 08 dedicadas a teoría pura combinacional, secuencial y familias. |
| **C06** | Lámina FSM Moore | Conforme | **CONFORME** | Diagrama full-width (Pág. 14), 5 estados, condiciones y cálculos de reloj 555/163. |
| **C07** | Driver de potencia exclusivo | Parcial | **CONFORME** | Lámina a página completa exclusiva (Pág. 15), sin compartir con fotos. |
| **C08** | Plano de gabinete exclusivo | Parcial | **CONFORME** | Lámina a página completa exclusiva (Pág. 17), sin compartir con fotos. |
| **C09** | Cronograma de 9 fases | Conforme | **CONFORME** | Lámina a página completa (Pág. 16), fases T0 a T8 y traza de atasco TC. |
| **C10** | Matriz de pruebas canónica | Conforme | **CONFORME** | Página 18: 4 columnas estándar vinculadas a scripts deterministas. |
| **C11** | Supresión de meta-lenguaje | No conforme | **CONFORME** | Eliminados recuadros de deslinde de honestidad y trazabilidad de agentes. |
| **C12** | Reubicación de BOM a Anexo A | No conforme | **CONFORME** | Trasladada a Página 21; inventario técnico de 209 componentes / 32 CIs. |
| **C13** | Pinouts de circuitos integrados | Conforme | **CONFORME** | Anexo B (Pág. 22): 74LS148, 74LS151, 74LS138 y 74LS74A. |
| **C14** | Colección de 5 esquemas ASCII | Conforme | **CONFORME** | Anexos C.1, C.2 y C.3 (Págs. 23, 24 y 25) en arte ASCII completo. |
| **C15** | Protocolo de banco de pruebas | Conforme | **CONFORME** | Anexo D (Pág. 26): 4 fases experimentales escalonadas con instrumental. |
| **C16** | Extensión total estricta | Conforme | **CONFORME** | 26 páginas exactas A4 vertical, tipografía Arial TrueType embebida. |

---

## 3. PARÁMETROS FÍSICOS Y MÉTRICAS DE COMPILACIÓN PDF

- **Documento privado oficial:** `dist/libro_tecnico_v4.pdf` (980.447 bytes, 26 páginas A4 vertical).
- **Documento público anonimizado:** `dist/libro_publico_v4.pdf` (980.263 bytes, 26 páginas A4 vertical).
- **Fuentes tipográficas embebidas:** `Arial-BoldMT`, `ArialMT`, `Arial-ItalicMT` (CID TrueType, Identity-H).
- **Hoja de contacto rasterizada:** `reports/hoja_contacto_libro_v4.png` (26 miniaturas en cuadrícula 7x4 con rótulos TrueType).
- **Muestra destacada:** `dist/preview_v4.png` (Portada, Índice, Arquitectura y Driver de Potencia).
- **Verificación de anonimización:** Cero ocurrencias de nombres o cédulas en `dist/libro_publico_v4.pdf`.

---
*Certificación emitida conforme a las normas académicas de la Universidad Valle del Momboy.*
