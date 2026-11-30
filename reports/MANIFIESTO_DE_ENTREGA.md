# Manifiesto de Entrega — Fases A, B y C
**Universidad Valle del Momboy — Escuela de Ingeniería de la Computación**  
**Cátedra:** Diseño Lógico I (Período 2026-C)  
**Proyecto:** Dispensadora automática de ocho golosinas mediante funciones lógicas construidas con compuertas  
**Estudiantes:**  
- Martin Morfe.°. — C.I. 8.263.711  
- Martin Alejandro Carballo — C.I. 30.539.018  
**Fecha:** 30 de noviembre de 2026  

---

## 1. Inventario de Entregables Producidos (Fases A, B y C)

### A. Núcleo Lógico y Código de Simulación
- `scripts/circuito_compuertas.py`: Modelo ejecutable a nivel de compuertas primitivas (NOT, AND, OR, NAND, NOR) que implementa:
  - Codificador de 8 entradas a 3 bits con red de prioridad y señal de validez $GS$.
  - Multiplexor de 8 entradas a 1 salida para selección de disponibilidad de stock.
  - Decodificador de 3 bits a 8 salidas basado en minitérminos.
  - Demultiplexor de 1 entrada a 8 salidas para enrutamiento de la señal de despacho.
  - Control de crédito y autorización mediante biestables latch SR con compuertas NOR y registro de retención de 3 bits.
  - Salidas de dispensación para 8 canales independientes.
- `scripts/generar_tablas_compuertas.py`: Generador automatizado de tablas de verdad y matrices de verificación en CSV.

### B. Pruebas y Aseguramiento de Calidad
- `tests/test_circuito_compuertas.py`: Suite formal de pruebas en pytest que verifica los 14 casos de prueba obligatorios del pliego docente con 100% de éxito (15 pruebas en total).
- `tests/tablas/tabla_codificador_compuertas.csv`: Tabla de verdad completa del codificador con prioridad.
- `tests/tablas/tabla_multiplexor_compuertas.csv`: Tabla de verdad del multiplexor 8:1 con minitérminos.
- `tests/tablas/tabla_decodificador_compuertas.csv`: Tabla de verdad del decodificador 3:8.
- `tests/tablas/tabla_demultiplexor_compuertas.csv`: Tabla de verdad del demultiplexor 1:8.
- `tests/tablas/tabla_integracion_compuertas.csv`: Traza del ciclo completo de compra y rearme.

### C. Informes y Expedientes de Validación
- `reports/PLIEGO_ACTUALIZADO_MATRIZ.csv`: Matriz de correspondencia con los 12 requisitos del pliego docente.
- `reports/MATRIZ_PLIEGO_CONTENIDO_EVIDENCIA.csv`: Matriz de correspondencia: Qué explica $\to$ Qué requisito satisface $\to$ Qué aprendizaje demuestra $\to$ Qué evidencia la respalda.
- `reports/VALIDACION_ACADEMICA_DEL_CONTENIDO.md`: Dictamen formal de auditoría de cada capítulo.
- `reports/PRUEBAS_DEL_CIRCUITO.md`: Informe detallado de la ejecución de las 14 pruebas obligatorias.
- `reports/PRUEBAS_FUNCIONALES.md`: Informe comparativo entre la arquitectura canónica de compuertas y la arquitectura MSI.
- `reports/VIABILIDAD_PROTOTIPO_DOMESTICO.md`: Anteproyecto constructivo de la maqueta doméstica con planos, despiece de cartón, análisis de actuadores y medidas de seguridad.
- `reports/OBSERVACIONES_PENDIENTES.md`: Declaración honesta de estado real, limitaciones del entorno y requisitos pendientes.
- `reports/ESTADO_RESCATE_FINAL.md`: Respuestas expresas a los 16 criterios de aceptación.
- `reports/MANIFIESTO_DE_ENTREGA.md`: El presente documento con inventario, guion de video y material de defensa.

### D. Documento Académico Principal (Borrador Técnico de Validación)
- `docs/BORRADOR_ACADEMICO_DISENO_LOGICO.md`: Borrador completo y estructurado en Markdown técnico listo para someterse a la revisión del usuario antes de la maquetación editorial final.

---

## 2. Preparación para la Defensa (Foro-Chat con el Jurado Evaluador)

A continuación se presenta el banco de 20 preguntas y respuestas críticas para la defensa oral/escrita del proyecto:

1. **¿Por qué utilizar compuertas lógicas elementales en lugar de un microcontrolador?**  
   *Respuesta:* El objetivo pedagógico de Diseño Lógico I es comprender y aplicar la síntesis booleana fundamental, el álgebra de Boole, los mapas de Karnaugh y el diseño de circuitos secuenciales discretos. Un microcontrolador sustituye la lógica cableada por firmware secuencial en software, ocultando las funciones lógicas que la cátedra evalúa.

2. **¿Cómo se resuelve la ambigüedad en el codificador cuando no se presiona ningún botón?**  
   *Respuesta:* Se sintetizó una compuerta OR de 8 entradas que recolecta todas las solicitudes ($GS = S_0 \lor S_1 \lor \dots \lor S_7$). Si ningún botón está presionado, $GS=0$, lo que invalida cualquier código en el bus $(A_2, A_1, A_0)$ y bloquea la autorización de despacho.

3. **¿Cómo se maneja la pulsación simultánea de dos o más botones?**  
   *Respuesta:* Se implementó una red de prioridad combinacional donde cada canal superior inhibe a los inferiores ($P_i = S_i \land \overline{S_{i+1}} \land \dots \land \overline{S_7}$). Esto garantiza una salida determinista y unívoca, priorizando el canal de mayor índice sin estados indeterminados.

4. **¿Cuál es la diferencia conceptual y estructural entre un Decodificador y un Demultiplexor?**  
   *Respuesta:* Estructuralmente son idénticos: ambos generan minitérminos a partir de un bus de dirección. La diferencia radica en su función: el decodificador interpreta una dirección de $n$ bits para activar una de $2^n$ líneas de salida; el demultiplexor toma una línea de datos de entrada ($DATA\_IN$) y la encamina hacia una sola de las $2^n$ salidas seleccionada por la dirección, actuando la señal de datos como la entrada de habilitación (Enable).

5. **¿Por qué es necesario un registro de retención para la dirección seleccionada?**  
   *Respuesta:* Porque el usuario presiona el pulsador durante un tiempo breve (fracción de segundo) y luego lo suelta, o podría presionar otro botón mientras el dulce cae. El registro de 3 bits captura la dirección en el instante exacto de la autorización ($AUTORIZACION=1$) y la mantiene enclavada e inalterable hasta que el sensor FIN confirma la entrega física.

6. **¿Cómo se evita que un usuario obtenga dos golosinas con una sola moneda?**  
   *Respuesta:* El crédito se almacena en un biestable latch SR. En cuanto el sensor mecánico FIN detecta el paso de la golosina, activa la línea de reinicio ($R$), borrando inmediatamente el crédito ($Q_{credito} = 0$) y desactivando el despacho ($Q_{despacho} = 0$). Para un nuevo despacho es obligatorio introducir otra moneda.

7. **¿Qué ocurre si el usuario mantiene la moneda atascada o sostenida en la ranura?**  
   *Respuesta:* El circuito incluye detección de flanco ascendente combinacional, exigiendo una transición de $0 \to 1$. Mantener el nivel en alto constante no genera créditos adicionales.

8. **¿Por qué no se conectan los motores directamente a las compuertas lógicas?**  
   *Respuesta:* Una compuerta lógica TTL estándar entrega un máximo de 4 a 8 mA a 5V. Un motor DC o solenoide demanda entre 200 mA y 1 A. Conectar la compuerta directamente destruiría el circuito integrado por sobrecorriente. Se requiere una etapa de potencia intermedia con transistores (MOSFET o Darlington).

9. **¿Qué función cumple el diodo en antiparalelo (flyback) en los motores?**  
   *Respuesta:* Al conmutar una carga inductiva (como la bobina de un motor), la desconexión abrupta genera un pulso de tensión inversa elevado ($V = -L \frac{di}{dt}$). El diodo flyback ofrece un camino de descarga seguro para esa corriente, protegiendo al transistor de conmutación contra sobrevoltajes destructivos.

10. **¿Cómo se sincroniza el fin de carrera mecánico con la lógica digital?**  
    *Respuesta:* El sensor FIN es un microswitch acoplado a una resistencia pull-up/pull-down y una celda RC que elimina los rebotes mecánicos, entregando una señal limpia de 5V al latch de reset.

11. **¿Qué sucede si un producto seleccionado está agotado en el compartimento?**  
    *Respuesta:* El multiplexor 8:1 lee el sensor de stock $D_i$ del canal. Si $D_i=0$, la salida $Y_{mux}=0$. Como la ecuación de autorización exige $Y_{mux}=1$, el circuito no autoriza el despacho, no arranca ningún motor y preserva el crédito intacto para que el usuario elija otra golosina.

12. **¿Qué papel cumple el pulsador de RESET maestro?**  
    *Respuesta:* Es una línea asíncrona de prioridad absoluta conectada a los pines de borrado de todos los biestables y registros, forzando al sistema a un estado seguro de reposo en cualquier momento de emergencia.

13. **¿Cuál es la complejidad en cantidad de compuertas del circuito propuesto?**  
    *Respuesta:* El diseño canónico requiere aproximadamente 12 compuertas NOT, 28 compuertas AND, 10 compuertas OR y 4 compuertas NOR (o 2 flip-flops D y 3 latches), lo que se traduce en apenas 10 a 12 circuitos integrados TTL estándar, perfectamente distribuibles en 3 o 4 protoboards.

14. **¿Por qué la versión anterior con 74LS148 y 74LS138 fue reorientada?**  
    *Respuesta:* La profesora especificó en el pliego actualizado que el circuito debe "usar compuertas que formen multiplexores, decodificadores, etc.". Usar chips integrados comerciales MSI elude la construcción con compuertas, por lo que se diseñaron las redes booleanas completas a nivel de compuertas primitivas.

15. **¿Cómo se comprobó el funcionamiento del diseño si no hay Proteus en Linux?**  
    *Respuesta:* Se construyó un oráculo booleano determinista en Python (`scripts/circuito_compuertas.py`) que evalúa la función de transferencia de cada compuerta y biestable, ejecutando una batería automatizada con `pytest` que cubrió los 14 casos obligatorios del pliego con 100% de aserciones aprobadas.

16. **¿Qué se necesita para abrir y probar el circuito en Proteus?**  
    *Respuesta:* Seguir la guía de ingeniería de la Sección 12 del borrador académico: abrir Proteus ISIS en Windows, colocar los componentes genéricos TTL (7404, 7408, 7432, 7402/7474), interconectar los buses según la netlist y aplicar generadores lógicos interactivos (Logicstate y Logictoggle).

17. **¿Es viable construir la maqueta físicamente en el hogar?**  
    *Respuesta:* Es altamente viable a nivel estructural (cartón corrugado, tolva de gravedad y piezas de plástico reciclado). Para el accionamiento, se propone como solución óptima el uso de servomotores miniatura SG90 o compuertas basculantes mecánicas, con un costo muy reducido.

18. **¿Qué diferencia existe entre un latch SR y un flip-flop D en este circuito?**  
    *Respuesta:* El latch SR opera por niveles asíncronos para enclavar eventos rápidos (inserción de moneda o contacto FIN), mientras que el flip-flop D sincronizado por Enable permite muestrear y retener la palabra de dirección binaria en un instante temporal específico.

19. **¿Cómo se comportan los ocho canales en términos de exclusión mutua?**  
    *Respuesta:* Las salidas provienen de un decodificador/demultiplexor basado en minitérminos ortogonales ($m_i \land m_j = 0$ para todo $i \ne j$). Por definición algebraica, es imposible que dos salidas se activen simultáneamente.

20. **¿Cuál es la conclusión principal de este trabajo para la carrera de Ingeniería de la Computación?**  
    *Respuesta:* Demuestra que las arquitecturas de control digital complejas pueden descomponerse, diseñarse y verificarse rigurosamente a partir de los principios matemáticos elementales del álgebra de Boole, tendiendo el puente entre la teoría lógica abstracta y la implementación física de hardware.

---

## 3. Escaleta Técnica para el Video Explicativo

- **Minuto 0:00 - 0:45:** Portada institucional, presentación de los estudiantes y planteamiento del problema (dispensadora de 8 canales sin microcontrolador).
- **Minuto 0:45 - 1:45:** Demostración de las funciones lógicas por compuertas: codificador 8:3 con prioridad, multiplexor 8:1 de existencia, decodificador 3:8 y demultiplexor 1:8.
- **Minuto 1:45 - 2:45:** Lógica secuencial: inserción de moneda, autorización booleana, registro inmutable de canal y consumo seguro de crédito por sensor FIN.
- **Minuto 2:45 - 3:45:** Demostración en vivo de la batería de pruebas automatizadas y explicación del montaje en protoboard digital.
- **Minuto 3:45 - 4:30:** Explicación del anteproyecto de maqueta doméstica (planos, tolva por gravedad y seguridad eléctrica).
- **Minuto 4:30 - 5:00:** Conclusiones académicas y despedida.

---

## 4. Estado de Git y Próximos Pasos

- **Rama:** `main`.
- **Commits:** Se realizará un commit local de cierre de las Fases A, B y C con mensaje descriptivo y conforme al estándar Conventional Commits.
- **Restricción:** No se ejecuta `git push` conforme a la orden expresa del usuario.
- **Próximo hito:** Esperar la revisión y visto bueno del usuario sobre el borrador académico y las matrices de evidencia antes de iniciar la **Fase D** (publicación editorial, tríptico y arte final).
