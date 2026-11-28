#!/usr/bin/env python3
"""Generador del libro técnico académico en HTML para la dispensadora TTL UVM 2026-C."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SITE = ROOT / "site"
INDEX = SITE / "index.html"

# Leer ASCIIs generados
def get_ascii(name):
    p = ROOT / "figures" / "catedra" / f"{name}.txt"
    if p.is_file():
        return p.read_text(encoding="utf-8").strip()
    return ""

ascii_arquitectura = get_ascii("arquitectura_bloques")
ascii_fsm = get_ascii("fsm_estados")
ascii_tiempos = get_ascii("cronograma_tiempos")
ascii_potencia = get_ascii("etapa_potencia")
ascii_maqueta = get_ascii("maqueta_fisica")
ascii_acondicionamiento = get_ascii("acondicionamiento")
ascii_prioridad = get_ascii("prioridad")
ascii_karnaugh = get_ascii("karnaugh")
ascii_demux = get_ascii("demultiplexado")

html_template = """<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Diseño, Implementación y Verificación de una Dispensadora Automática de Ocho Golosinas mediante Circuitos Lógicos Combinacionales y Secuenciales TTL</title>
  <link rel="stylesheet" href="libro.css">
</head>
<body>

<div class="libro-contenedor">

  <!-- ====================================================================
       PORTADA INSTITUCIONAL OBLIGATORIA
       ==================================================================== -->
  <section class="portada-libro" id="portada">
    <div class="institucion-bloque">
      <h3>Universidad Valle del Momboy</h3>
      <p>Facultad de Ingeniería · Escuela de Ingeniería de la Computación<br>
      Cátedra: Diseño Lógico I · Período Académico: 2026-C</p>
    </div>

    <div>
      <h1 class="titulo-portada">DISEÑO, IMPLEMENTACIÓN Y VERIFICACIÓN DE UNA DISPENSADORA AUTOMÁTICA DE OCHO GOLOSINAS MEDIANTE CIRCUITOS LÓGICOS COMBINACIONALES Y SECUENCIALES TTL</h1>
      <h2 class="subtitulo-portada">Del bit al despacho: arquitectura electrónica cableada sin microcontroladores, modelado síncrono por flancos, arbitraje de prioridad y etapa de potencia con aislamiento inductivo</h2>
    </div>

    <div class="autoria">
      <strong>Equipo de Desarrollo e Investigación:</strong><br>
      Martin Morfe.°. — C.I. 8.263.711<br>
      Martin Alejandro Carballo — C.I. 30.539.018
    </div>

    <div class="metadatos-portada">
      <strong>Lugar y Fecha de Publicación:</strong> Caracas, noviembre de 2026<br>
      <strong>Fecha Límite Publicada:</strong> 30 de noviembre de 2026, 23:00, hora de Caracas<br>
      <strong>Evaluación:</strong> Proyecto Final de Cátedra (25 % de la calificación acumulada)
    </div>
  </section>

  <!-- ====================================================================
       ÍNDICE GENERAL INDEPENDIENTE
       ==================================================================== -->
  <section class="seccion-independiente" id="indice">
    <h1 class="titulo-capitulo">Índice General</h1>
    <div class="indice-general">
      <div class="indice-item nivel-1"><span>INTRODUCCIÓN Y METODOLOGÍA</span><span class="indice-pagina">3</span></div>
      <div class="indice-item nivel-2"><span>Introducción al Proyecto</span><span class="indice-pagina">3</span></div>
      <div class="indice-item nivel-2"><span>Objetivos de la Investigación (General y Específicos)</span><span class="indice-pagina">4</span></div>
      <div class="indice-item nivel-2"><span>Metodología de Integración de Competencias de Ingeniería de la Computación</span><span class="indice-pagina">5</span></div>

      <div class="indice-item nivel-1"><span>MARCO TEÓRICO ACADÉMICO</span><span class="indice-pagina">7</span></div>
      <div class="indice-item nivel-2"><span>Capítulo I: Fundamentos Combinacionales y Familias Lógicas TTL</span><span class="indice-pagina">7</span></div>
      <div class="indice-item nivel-2"><span>Capítulo II: Circuitos de Mediana Escala (MSI) de Codificación y Multiplexado</span><span class="indice-pagina">8</span></div>
      <div class="indice-item nivel-2"><span>Capítulo III: Lógica Secuencial Síncrona, Biestables y Máquinas de Estados</span><span class="indice-pagina">10</span></div>

      <div class="indice-item nivel-1"><span>DESARROLLO DE CÁTEDRA</span><span class="indice-pagina">11</span></div>
      <div class="indice-item nivel-2"><span>Del Bit al Despacho: Fundamentos y Aplicación de la Ingeniería Lógica</span><span class="indice-pagina">11</span></div>
      <div class="indice-item nivel-3"><span>1. Codificación de Prioridad: Deducción con Compuertas y Ficha del 74LS148</span><span class="indice-pagina">11</span></div>
      <div class="indice-item nivel-3"><span>2. Multiplexación por Mintérminos y Mapas de Karnaugh (SN74LS151)</span><span class="indice-pagina">12</span></div>
      <div class="indice-item nivel-3"><span>3. Decodificación y Demultiplexado: Equivalencia Funcional en el SN74LS138</span><span class="indice-pagina">12</span></div>

      <div class="indice-item nivel-1"><span>DISEÑO E IMPLEMENTACIÓN DEL SISTEMA</span><span class="indice-pagina">13</span></div>
      <div class="indice-item nivel-2"><span>Arquitectura Canónica de Siete Bloques Funcionales</span><span class="indice-pagina">13</span></div>
      <div class="indice-item nivel-3"><span>Bloque 1: Pulsadores B0–B7 y Acondicionamiento Antirrebote RC-Schmitt</span><span class="indice-pagina">14</span></div>
      <div class="indice-item nivel-3"><span>Bloques 2, 3 y 4: Crédito (74LS74), Prioridad (74LS148) y Stock (74LS151)</span><span class="indice-pagina">15</span></div>
      <div class="indice-item nivel-3"><span>Bloque 5: Unidad de Control FSM, Retención y Temporización (74HCT273 + 74LS163)</span><span class="indice-pagina">16</span></div>
      <div class="indice-item nivel-3"><span>Bloques 6 y 7: Decodificación (74LS138) y Potencia MOSFET con Diodo Flyback</span><span class="indice-pagina">17</span></div>

      <div class="indice-item nivel-1"><span>DISEÑO FÍSICO Y MODELADO EXPERIMENTAL</span><span class="indice-pagina">18</span></div>
      <div class="indice-item nivel-2"><span>Plano Constructivo de la Maqueta de Ocho Canales y Bastidor</span><span class="indice-pagina">18</span></div>
      <div class="indice-item nivel-2"><span>Galería de Componentes y Mecanismos de Entrega Helicoidales</span><span class="indice-pagina">19</span></div>
      <div class="indice-item nivel-2"><span>Lista Consolidada de Materiales y Componentes (BOM)</span><span class="indice-pagina">20</span></div>
      <div class="indice-item nivel-2"><span>Simulación, Verificación de Netlist y Auditoría de Entorno</span><span class="indice-pagina">21</span></div>
      <div class="indice-item nivel-2"><span>Verificación Formal mediante Oráculo y Suite de Pruebas Unitarias</span><span class="indice-pagina">22</span></div>
      <div class="indice-item nivel-2"><span>Análisis Técnico del Comportamiento Operativo</span><span class="indice-pagina">23</span></div>
      <div class="indice-item nivel-2"><span>Conclusiones Académicas y Profesionales</span><span class="indice-pagina">23</span></div>
      <div class="indice-item nivel-2"><span>Referencias Bibliográficas (Normas APA 7)</span><span class="indice-pagina">24</span></div>
      <div class="indice-item nivel-2"><span>Anexos Técnicos: Pinouts Oficiales, Netlist y Protocolo de Ensayos</span><span class="indice-pagina">25</span></div>
    </div>
  </section>

  <!-- ====================================================================
       INTRODUCCIÓN INDEPENDIENTE
       ==================================================================== -->
  <section class="seccion-independiente" id="introduccion">
    <h1 class="titulo-capitulo">Introducción</h1>
    <p class="lead">
      El presente proyecto universitario aborda el diseño, modelado formal, verificación computacional y especificación física para la construcción de una máquina dispensadora automática de ocho productos, operada íntegramente mediante circuitos lógicos discretos TTL de media escala (MSI), sin recurrir a microcontroladores, procesadores programables ni líneas de firmware.
    </p>
    <p>
      En la formación contemporánea del ingeniero de computación, el estudio de los sistemas digitales cableados representa el cimiento indispensable para comprender la microarquitectura de procesadores, el arbitraje síncrono de buses y la conmutación a nivel de compuertas. La dispensadora automática constituye un problema clásico de ingeniería que combina decisiones combinacionales inmediatas —tales como la resolución de solicitudes simultáneas por prioridad y el chequeo de disponibilidad en tolvas— con procesos secuenciales rigurosos, entre los que destacan la captura asíncrona de moneda, la retención temporal de la dirección de despacho, la inmunidad ante rebotes de contactos mecánicos y la desconexión segura ante fallas de atascamiento.
    </p>
    <p>
      A través de una metodología rigurosa que entrelaza el análisis matemático booleano, la simulación estructural por netlist y el diseño editorial tecnológico, este volumen consolida una solución de ingeniería electrónica completamente implementable y reproducible, demostrando cómo la abstracción lógica se traduce en una máquina electromecánica determinista, segura y confiable.
    </p>
  </section>

  <!-- ====================================================================
       OBJETIVOS INDEPENDIENTES
       ==================================================================== -->
  <section class="seccion-independiente" id="objetivos">
    <h1 class="titulo-capitulo">Objetivos del Proyecto</h1>

    <h2 class="subtitulo-seccion">Objetivo General</h2>
    <p>
      Diseñar, implementar y verificar un sistema electrónico de control digital para una máquina dispensadora automática de ocho golosinas, empleando exclusivamente circuitos lógicos combinacionales y secuenciales de la familia TTL estándar y CMOS de alta velocidad, garantizando la exclusión mutua de actuadores, la retención de la selección durante la marcha y la entrega de una única unidad por crédito monetario.
    </p>

    <h2 class="subtitulo-seccion">Objetivos Específicos</h2>
    <ol class="lista-academica">
      <li>
        <strong>Desarrollar la arquitectura lógica combinacional de selección y validación:</strong> Sintetizar las ecuaciones booleanas, tablas de verdad y esquemas equivalentes a nivel de compuertas para un codificador de prioridad de ocho entradas a tres bits (SN74LS148), un multiplexor selector de existencia de datos (SN74LS151) y un decodificador/demultiplexor de potencia de tres a ocho líneas (SN74LS138), adaptando rigurosamente las polaridades activas en bajo y las condiciones de habilitación comercial.
      </li>
      <li>
        <strong>Diseñar e implementar la máquina de estados finitos síncrona y los registros de ciclo:</strong> Modelar un autómata síncrono que gobierne las fases de reposo, crédito validado (SN74LS74A), captura desacoplada de la dirección seleccionada (CD74HCT273 y CD74HCT157), marcha temporizada mediante contadores binarios (SN74LS163A) y rearme condicionado a la liberación total de contactos, suprimiendo riesgos de carrera y evitando despachos múltiples.
      </li>
      <li>
        <strong>Formular la etapa de potencia, la verificación computacional y la documentación técnica de fabricación:</strong> Dimensionar las interfaces de conmutación mediante transistores MOSFET de canal N con diodos de protección flyback para ocho actuadores electromecánicos independientes, desarrollando modelos lógicos automatizados, pruebas deterministas de netlist, especificaciones para simulación en Proteus ISIS y planos constructivos detallados de la maqueta física.
      </li>
    </ol>
  </section>

  <!-- ====================================================================
       METODOLOGÍA CANÓNICA (COMPETENCIAS INGENIERÍA COMPUTACIÓN)
       ==================================================================== -->
  <section class="seccion-independiente capitulo-nuevo" id="metodologia">
    <h1 class="titulo-capitulo">Metodología de Integración de Competencias de Ingeniería de la Computación</h1>
    
    <h2 class="subtitulo-seccion">Metodología de trabajo: del conocimiento universitario al desarrollo de una solución integral</h2>
    <p>
      Este proyecto se plantea desde una metodología de investigación aplicada, diseño tecnológico y desarrollo interdisciplinario, propia de la formación en <strong>Ingeniería de la Computación de la Universidad Valle del Momboy</strong>. Su propósito trasciende la resolución aislada de un ejercicio de Diseño Lógico: busca convertir conocimientos adquiridos durante la carrera en un producto académico integral, técnicamente fundamentado, organizado, comunicable y susceptible de evaluación y reproducción. La dispensadora automática de golosinas constituye el caso de estudio alrededor del cual convergen la lógica digital, el análisis de sistemas, el modelado de procesos, la representación gráfica y el desarrollo de soluciones digitales de documentación.
    </p>

    <h3 class="titulo-subseccion">1. Análisis sistémico y descomposición funcional</h3>
    <p>
      El estudio parte de la definición del problema, de sus restricciones y de la relación entre subsistemas. La dispensadora se descompone en etapas de selección, codificación, crédito, multiplexado, autorización, decodificación y accionamiento. Cada etapa se describe mediante entradas, salidas, tablas de verdad, ecuaciones, estados y condiciones de operación. Este método de descomposición, habitual en el análisis y diseño de sistemas computacionales, facilita integrar el conocimiento de electrónica digital en una arquitectura coherente y verificable.
    </p>

    <h3 class="titulo-subseccion">2. Modelado formal y desarrollo computacional de apoyo</h3>
    <p>
      El comportamiento previsto se expresa a través de álgebra booleana, diagramas de flujo, tablas de transición y máquinas de estados. Los recursos de programación se emplean como apoyo para organizar combinaciones de prueba, contrastar condiciones lógicas y mantener consistencia entre las distintas representaciones. Las comprobaciones automatizadas de un modelo abstracto se diferencian de la simulación electrónica en Proteus ISIS: sirven para revisar propiedades formales, pero no sustituyen el comportamiento eléctrico de los integrados y actuadores reales.
    </p>

    <h3 class="titulo-subseccion">3. Ingeniería de la información y publicación digital</h3>
    <p>
      La presentación del conocimiento se concibe como parte del trabajo profesional. Por ello, el documento central se estructura en <strong>HTML y CSS</strong>, con diseño editorial de revista tecnológica y salida PDF, en lugar de limitar la comunicación técnica a un procesador de textos. La arquitectura de información contempla navegación por capítulos, jerarquía de contenidos, figuras numeradas, tablas legibles, fuentes citadas bajo normas APA y estilos consistentes para pantalla e impresión. Los diagramas se producen desde representaciones editables —por ejemplo, SVG, Mermaid u otros formatos vectoriales apropiados— y se acompañan de notas explicativas y respaldos textuales o ASCII cuando faciliten la comprensión del sistema.
    </p>

    <h3 class="titulo-subseccion">4. Integración de recursos visuales y comunicación tecnológica</h3>
    <p>
      Las ilustraciones de componentes, las vistas de la máquina, los esquemas electrónicos y los diagramas de procesos cumplen una función didáctica y no meramente ornamental. Cada recurso visual se selecciona o construye para explicar una función, una relación entre señales, una etapa de montaje o una decisión de diseño. La identidad gráfica se mantiene coherente entre el libro, el tríptico informativo y el material audiovisual, de modo que la comunicación del proyecto responda a criterios de legibilidad, pertinencia técnica y organización de la información.
    </p>

    <h3 class="titulo-subseccion">5. Organización de proyecto, reproducibilidad y control de versiones</h3>
    <p>
      La documentación y los artefactos se distribuyen en una estructura de archivos que distingue fuentes, modelos, diagramas, código de apoyo, simulación, resultados y material editorial. Se contempla la utilización de <strong>Git y GitHub</strong> para registrar versiones, conservar fuentes modificables y facilitar la continuidad de trabajo entre los integrantes. Los scripts de comprobación de enlaces, figuras, referencias y exportación documental permiten reducir tareas repetitivas y fortalecer la reproducibilidad de la entrega. El uso de estas herramientas se documentará de acuerdo con lo efectivamente ejecutado y verificable en el repositorio.
    </p>

    <h3 class="titulo-subseccion">6. Articulación entre el diseño lógico y la evidencia de funcionamiento</h3>
    <p>
      La formación en Ingeniería de la Computación permite vincular un modelo abstracto con sus posibles implementaciones. En este proyecto esa articulación se organiza desde la formulación lógica hasta el esquema del circuito, su simulación en Proteus y la integración del prototipo físico. Cada ámbito posee criterios de verificación propios: el modelo computacional contrasta funciones; la simulación comprueba interacciones de circuitos; y el ensayo material examina el despacho y el comportamiento de los actuadores. La documentación conserva esa diferenciación para presentar resultados con precisión académica.
    </p>
    <p>
      En conjunto, la metodología refleja <strong>la aplicación transversal de competencias de la carrera</strong>. Los estudiantes no solo estudian los circuitos que hacen posible una dispensadora; también diseñan la estructura de información, organizan los recursos de trabajo, utilizan herramientas de desarrollo, formalizan pruebas y construyen una publicación técnica capaz de explicar el sistema. De esta manera, la asignatura de Diseño Lógico se convierte en un espacio de integración entre fundamentos electrónicos y prácticas profesionales contemporáneas de Ingeniería de la Computación.
    </p>
  </section>

  <!-- ====================================================================
       MARCO TEÓRICO EN TRES CAPÍTULOS (~1600 PALABRAS TOTAL)
       ==================================================================== -->
  <section class="contenido-pagina capitulo-nuevo" id="marco-teorico-1">
    <h1 class="titulo-capitulo">Marco Teórico · Capítulo I: Fundamentos de la Lógica Combinacional y Familias Digitales TTL</h1>
    
    <p>
      La electrónica digital descansa sobre la premisa fundamental de modelar variables físicas continuas mediante estados binarios discretos, convencionalmente designados como falso y verdadero o niveles lógicos 0 y 1. El marco formal que rige el comportamiento de estos sistemas es el álgebra de Boole, formulada originalmente por George Boole en 1854 y adaptada magistralmente por Claude Shannon en 1938 al análisis de redes de conmutación. En un circuito combinacional puro, las salidas en cualquier instante temporal dependen única y exclusivamente de la combinación de las entradas presentes en ese mismo instante, prescindiendo de memoria histórica o retroalimentación interna.
    </p>
    <p>
      Las operaciones básicas del álgebra booleana —conjunción (AND), disyunción (OR) e inversión (NOT)— permiten construir cualquier función conmutativa concebible. Matemáticamente, una función booleana de $n$ variables independientes $f(x_1, x_2, \dots, x_n)$ puede expresarse en su forma canónica disyuntiva, denominada suma de productos o suma de mintérminos:
    </p>
    <div class="formula-matematica">
      $$f(x_1, x_2, \dots, x_n) = \bigvee_{i=0}^{2^n-1} c_i \cdot m_i(x_1, x_2, \dots, x_n), \quad \text{donde } c_i \in \{0, 1\}$$
    </div>
    <p>
      En la práctica de la ingeniería electrónica, la realización física de estas funciones depende de la tecnología de semiconductores seleccionada. La familia lógica transistor-transistor (TTL, por sus siglas en inglés Transistor-Transistor Logic), estandarizada históricamente a través de la célebre serie 7400, fundamenta su funcionamiento en transistores bipolares NPN con entradas multiemisoras. A lo largo de su evolución, la subfamilia Schottky de bajo consumo (74LS, Low-power Schottky) logró un equilibrio sobresaliente entre velocidad y consumo energético, empleando diodos Schottky de barrera de potencial metal-semiconductor en paralelo con la unión base-colector de los transistores para impedir la saturación profunda, reduciendo drásticamente el tiempo de almacenamiento de portadores de carga ($t_s$) y alcanzando retardos de propagación típicos de apenas 9 a 10 nanosegundos por compuerta con un consumo de 2 mW.
    </p>
    <p>
      Los umbrales eléctricos estandarizados de la tecnología TTL alimentada a $+5\text{ V} \pm 5\%$ fijan una tensión máxima de nivel bajo a la entrada $V_{IL(max)} = 0,8\text{ V}$ y una tensión mínima de nivel alto $V_{IH(min)} = 2,0\text{ V}$. En sus salidas, un integrado garantiza $V_{OL(max)} = 0,4\text{ V}$ para el nivel bajo y $V_{OH(min)} = 2,7\text{ V}$ para el nivel alto. La diferencia entre las capacidades de excitación de la salida y los requerimientos de la entrada define los márgenes de ruido estático del sistema:
    </p>
    <div class="formula-matematica">
      $$V_{NL} = V_{IL(max)} - V_{OL(max)} = 0,8\text{ V} - 0,4\text{ V} = 0,4\text{ V}$$
      $$V_{NH} = V_{OH(min)} - V_{IH(min)} = 2,7\text{ V} - 2,0\text{ V} = 0,7\text{ V}$$
    </div>
    <p>
      Por su parte, la familia CMOS complementaria (especialmente la serie CD74HCT) combina transistores MOSFET de canal N y canal P con entradas de altísima impedancia gobernadas por tensión en lugar de corriente, ofreciendo una inmunidad al ruido superior y compatibilidad directa de niveles con la serie 74LS gracias a sus umbrales HCT sintonizados a niveles TTL.
    </p>

    <div class="caja-nota">
      <strong>Nota Pedagógica de Familias Lógicas:</strong> En el diseño de sistemas digitales cableados mixtos (TTL y HCT), debe observarse escrupulosamente la capacidad de abanico de salida («fan-out»). Una salida de compuerta 74LS típica puede drenar hasta $I_{OL} = 8\text{ mA}$ en nivel bajo (absorbiendo corriente hacia masa) y suministrar hasta $I_{OH} = -400\ \mu\text{A}$ en nivel alto. Debido a que las entradas bipolares 74LS requieren absorber corriente ($I_{IL} \approx -0,36\text{ mA}$), las salidas que excitan múltiples compuertas deben verificar que el número de cargas conectadas no degrade el margen de ruido ni viole los tiempos de conmutación.
    </div>
  </section>

  <section class="contenido-pagina capitulo-nuevo" id="marco-teorico-2">
    <h1 class="titulo-capitulo">Marco Teórico · Capítulo II: Circuitos de Mediana Escala (MSI) de Codificación y Multiplexado</h1>
    
    <p>
      A medida que la complejidad de los requerimientos digitales superó la capacidad de interconexión eficiente de compuertas elementales en circuitos integrados de pequeña escala (SSI), la industria de semiconductores desarrolló los bloques funcionales de mediana escala de integración (MSI), conteniendo entre 12 y 100 compuertas lógicas equivalentes por pastilla. Entre estos bloques universales destacan con singular protagonismo los codificadores de prioridad, los multiplexores selectores de datos y los decodificadores/demultiplexores.
    </p>
    <p>
      Un codificador convencional de $2^n$ entradas genera una salida binaria de $n$ bits correspondiente al subíndice de la única entrada activa. No obstante, en interfaces hombre-máquina donde múltiples pulsadores pueden accionarse simultáneamente por azar mecánico o manipulación deliberada del usuario, el codificador simple genera códigos espurios o ambiguos. El codificador de prioridad resuelve esta deficiencia incorporando una jerarquía matemática estricta: ante la presencia de dos o más líneas activas, el circuito selecciona exclusivamente la entrada de mayor índice numérico e ignora todas las solicitudes subordinadas.
    </p>
    <p>
      El circuito integrado SN74LS148 representa la cúspide de este concepto en arquitectura TTL: procesa ocho líneas de entrada activas en bajo ($/I_7$ a $/I_0$) y genera un código de salida octal de tres líneas ($/A_2, /A_1, /A_0$), igualmente activo en bajo. Su estructura integra líneas de habilitación en cascada: la entrada de habilitación $/EI$ (Enable Input) condiciona el funcionamiento global del chip; la salida de grupo $/GS$ (Group Select) conmuta a nivel bajo si y solo si el integrado está habilitado y al menos una de las ocho entradas está excitada; y la salida $/EO$ (Enable Output) se sitúa en bajo cuando el chip está habilitado pero ninguna de sus ocho entradas se encuentra activa, facilitando la expansión en cascada a 16, 32 o 64 canales.
    </p>
    <p>
      En forma complementaria, el multiplexor (o selector de datos) actúa como un conmutador multiposición gobernado electrónicamente que canaliza una de $2^n$ líneas de entrada de información hacia una única línea de salida compartida, en función del código binario aplicado a sus $n$ terminales de dirección. El integrado SN74LS151 implementa un multiplexor de ocho canales de datos ($D_0$ a $D_7$), direccionado por tres líneas selectores ($C, B, A$) y equipado con una compuerta estroboscópica de habilitación $/G$. La salida directa $Y$ reproduce fielmente el nivel de la entrada direccionada mientras $/G = 0$, mientras que la salida complementaria $W = \neg Y$ proporciona simultáneamente su negación lógica.
    </p>
    <p>
      Finalmente, el decodificador realiza la operación inversa a la codificación: transforma un código binario de $n$ bits en la activación exclusiva de una de sus $2^n$ líneas de salida. En el caso del circuito SN74LS138, decodificador de 3 a 8 líneas con salidas activas en bajo ($/Y_0$ a $/Y_7$), la incorporación de tres pines de habilitación independientes ($G_1$ activo alto, $/G_{2A}$ y $/G_{2B}$ activos bajos) le confiere la propiedad dual de funcionar como un <strong>demultiplexor universal</strong>: aplicando un dato en serie en la entrada $G_1$ mientras se direccionan los pines de control, la señal de entrada se transmite de forma conmutada hacia la salida seleccionada, manteniendo las siete restantes en nivel inactivo alto (+5 V).
    </p>

    <div class="mosaico-fotos">
      <figure class="figura-tecnica">
        <img src="assets/fotos/integrados.jpg" alt="Circuitos integrados de la familia TTL serie 74">
        <figcaption>
          <strong>Fotografía 1. Circuitos integrados lógicos TTL.</strong> Muestra de encapsulados comerciales DIP (Dual In-line Package) de la serie 74. Fotografía de dominio público por S. Kaba (2008), Wikimedia Commons.
        </figcaption>
      </figure>
      <figure class="figura-tecnica">
        <img src="assets/fotos/sensor.jpg" alt="Microinterruptores mecánicos tipo fin de carrera">
        <figcaption>
          <strong>Fotografía 2. Sensores de contacto y fin de carrera.</strong> Microinterruptores con palanca de rodillo para censado mecánico de tolvas e impacto de golosinas. Fotografía por SparkFun Electronics (2014), licencia CC BY 2.0.
        </figcaption>
      </figure>
    </div>
  </section>

  <section class="contenido-pagina capitulo-nuevo" id="marco-teorico-3">
    <h1 class="titulo-capitulo">Marco Teórico · Capítulo III: Lógica Secuencial Síncrona, Biestables y Máquinas de Estados</h1>
    
    <p>
      A diferencia de los sistemas combinacionales, los circuitos lógicos secuenciales integran elementos de memoria biestables capaces de almacenar el estado interno del sistema, haciendo que las salidas dependan no solo de las entradas actuales, sino también de la secuencia histórica de estímulos previos. En los sistemas secuenciales síncronos contemporáneos, todas las transiciones de estado y actualizaciones de almacenamiento se encuentran rigurosamente sincronizadas con los flancos de una señal periódica maestra denominada reloj (CLK, Clock), suprimiendo los problemas de dispersión temporal inherentes a las redes asíncronas.
    </p>
    <p>
      El bloque constructivo básico del almacenamiento digital síncrono es el biestable (flip-flop) tipo D disparado por flanco. Su ecuación característica establece que el próximo estado $Q(t+1)$ adoptará el valor presente en la línea de datos $D(t)$ exactamente durante el flanco activo (positivo o negativo) del reloj, ignorando las fluctuaciones en $D$ durante el resto del período:
    </p>
    <div class="formula-matematica">
      $$Q(t+1) = D(t)$$
    </div>
    <p>
      El circuito integrado SN74LS74A aloja dos biestables D independientes disparados por flanco positivo, equipados además con terminales asíncronos de preajuste ($/PRE$) y borrado directo ($/CLR$). Cuando $/PRE = /CLR = 1$, el biestable opera en régimen síncrono gobernado por el reloj. Si $/CLR$ cae a 0 V, la salida $Q$ se fuerza a nivel bajo en forma inmediata, con independencia del estado de CLK.
    </p>
    <p>
      La articulación de múltiples biestables gobernados por una red combinacional de realimentación conforma una <strong>Máquina de Estados Finitos (FSM, Finite State Machine)</strong>. De acuerdo con el modelo canónico de Moore, las salidas del sistema dependen exclusivamente del estado presente almacenado en los registros, lo que elimina el acoplamiento directo de transitorios de entrada a las salidas de control. Formalmente, un autómata de Moore se define por la tupla:
    </p>
    <div class="formula-matematica">
      $$M = (S, \Sigma, \Lambda, \delta, \lambda, s_0)$$
    </div>
    <p>
      Donde $S$ es el conjunto finito de estados internos, $\Sigma$ es el alfabeto de entradas digitales, $\Lambda$ es el conjunto de salidas de control, $\delta: S \times \Sigma \to S$ es la función combinacional de transición al próximo estado, $\lambda: S \to \Lambda$ es la función combinacional de generación de salidas y $s_0 \in S$ es el estado inicial de reposo tras el encendido.
    </p>
    <p>
      En una máquina expendedora automática, el modelado formal mediante FSM síncrona es la única técnica que garantiza una robustez indestructible frente a anomalías físicas: impide que un usuario retenga un botón para recibir productos continuos, asegura que la máquina no pueda despachar sin moneda validada y provee temporizadores de seguridad para abortar el ciclo si el mecanismo electromecánico se atasca antes de completar la rotación de entrega.
    </p>
  </section>

  <!-- ====================================================================
       DESARROLLO DE CÁTEDRA
       ==================================================================== -->
  <section class="contenido-pagina capitulo-nuevo" id="desarrollo-catedra">
    <h1 class="titulo-capitulo">Desarrollo de Cátedra · «Del Bit al Despacho: Fundamentos y Aplicación de la Ingeniería Lógica»</h1>

    <h2 class="subtitulo-seccion">1. Codificación de Prioridad: Deducción con Compuertas y Ficha del 74LS148</h2>
    <p>
      Para satisfacer la exigencia docente de la cátedra de no limitarse a presentar circuitos integrados comerciales como «cajas negras», deduciremos la estructura matemática interna de un codificador de prioridad de ocho líneas a tres bits utilizando compuertas básicas AND, OR y NOT, contrastándolo posteriormente con la realización comercial del SN74LS148.
    </p>
    <p>
      Sean ocho pulsadores de entrada $B_0, B_1, \dots, B_7$ donde el contacto presionado se define como activo en bajo ($B_i = 0$). Definimos primero la solicitud positiva individual $P_i = \neg B_i$. Para que una solicitud sea declarada ganadora exclusiva ($W_i = 1$), se requiere que el pulsador $i$ esté accionado y que <strong>ningún pulsador de índice superior</strong> se encuentre simultáneamente presionado:
    </p>
    <div class="formula-matematica">
      $$W_7 = P_7$$
      $$W_6 = P_6 \cdot \overline{P_7}$$
      $$W_5 = P_5 \cdot \overline{P_7} \cdot \overline{P_6}$$
      $$W_4 = P_4 \cdot \overline{P_7} \cdot \overline{P_6} \cdot \overline{P_5}$$
      $$W_3 = P_3 \cdot \overline{P_7} \cdot \overline{P_6} \cdot \overline{P_5} \cdot \overline{P_4}$$
      $$W_2 = P_2 \cdot \overline{P_7} \cdot \overline{P_6} \cdot \overline{P_5} \cdot \overline{P_4} \cdot \overline{P_3}$$
      $$W_1 = P_1 \cdot \overline{P_7} \cdot \overline{P_6} \cdot \overline{P_5} \cdot \overline{P_4} \cdot \overline{P_3} \cdot \overline{P_2}$$
      $$W_0 = P_0 \cdot \overline{P_7} \cdot \overline{P_6} \cdot \overline{P_5} \cdot \overline{P_4} \cdot \overline{P_3} \cdot \overline{P_2} \cdot \overline{P_1}$$
    </div>
    <p>
      A partir de los términos ganadores mutuamente excluyentes $W_i$, las tres salidas del código binario natural positivo $A_2, A_1, A_0$ se obtienen mediante la disyunción lógica de los índices que poseen un uno en su correspondiente peso binario:
    </p>
    <div class="formula-matematica">
      $$A_2 = W_4 \vee W_5 \vee W_6 \vee W_7$$
      $$A_1 = W_2 \vee W_3 \vee W_6 \vee W_7$$
      $$A_0 = W_1 \vee W_3 \vee W_5 \vee W_7$$
    </div>

    <!-- Figura Prioridad -->
    <figure class="figura-tecnica">
      <img src="figures/catedra/prioridad.png" alt="Arbitraje del codificador de prioridad ante B5 y B2 pulsados">
      <figcaption>
        <strong>Figura 1. Arbitraje síncrono del codificador de prioridad.</strong> Diagrama vectorial demostrativo del funcionamiento del circuito codificador ante la pulsación simultánea de los botones B5 y B2 (ambos en nivel 0). La compuerta de arbitraje inhibe el canal B2 ($G_2=0$) y selecciona a B5 como ganador único ($G_5=1$), fijando la señal de selección válida $\text{SEL\_VAL} = 1$ y entregando la palabra binaria $A_2A_1A_0 = 101_2$ (Canal 5 decimal). Ilustración vectorial original generada mediante script paramétrico.
      </figcaption>
    </figure>

    <pre class="esquema-ascii">{ascii_prioridad}</pre>

    <h2 class="subtitulo-seccion">2. Multiplexación por Mintérminos y Mapas de Karnaugh (SN74LS151)</h2>
    <p>
      El multiplexor de ocho entradas SN74LS151 implementa en una sola pastilla la conmutación de ocho líneas de inventario $D_0 \dots D_7$ gobernadas por las líneas de dirección $A_2, A_1, A_0$. Su función matemática directa responde a la suma canónica de productos:
    </p>
    <div class="formula-matematica">
      $$Y = \overline{G} \cdot \sum_{i=0}^{7} D_i \cdot m_i(A_2, A_1, A_0)$$
    </div>
    <p>
      Para demostrar la simplificación lógica mediante mapas de Karnaugh exigida por la cátedra, consideremos el núcleo elemental del multiplexor: un selector de 2 a 1 con entrada selectora $S$ y canales de datos $D_0, D_1$. Su tabla de verdad de tres variables genera el mapa de Karnaugh bidimensional mostrado a continuación:
    </p>

    <!-- Figura Karnaugh -->
    <figure class="figura-tecnica">
      <img src="figures/catedra/karnaugh.png" alt="Mapa de Karnaugh para selector multiplexor 2 a 1">
      <figcaption>
        <strong>Figura 2. Mapa de Karnaugh y reducción booleana del multiplexado.</strong> Representación gráfica de la función conmutativa de selección de dos canales de datos. La agrupación en el mapa de Karnaugh demuestra la independencia de términos: para $S=0$, la salida depende exclusivamente del lazo que contiene a $D_0$ ($Y = \overline{S} \cdot D_0$); para $S=1$, la salida responde al agrupamiento de $D_1$ ($Y = S \cdot D_1$). La suma lógica de ambos lazos irreducibles produce la ecuación mínima canónica libre de términos redundantes.
      </figcaption>
    </figure>

    <pre class="esquema-ascii">{ascii_karnaugh}</pre>

    <h2 class="subtitulo-seccion">3. Decodificación y Demultiplexado: Equivalencia Funcional en el SN74LS138</h2>
    <p>
      El decodificador comercial SN74LS138 recibe la dirección retenida $R_2, R_1, R_0$ y activa en nivel bajo una de sus ocho salidas $/Y_0 \dots /Y_7$. Su ecuación interna gobernada por las tres compuertas de habilitación es:
    </p>
    <div class="formula-matematica">
      $$Y_k = \neg \left( G_1 \cdot \overline{G_{2A}} \cdot \overline{G_{2B}} \cdot m_k(R_2, R_1, R_0) \right), \quad k \in \{0, 1, \dots, 7\}$$
    </div>
    <p>
      Conectando $/G_{2A}$ y $/G_{2B}$ a masa (0 V) y aplicando la señal de marcha RUN a la compuerta $G_1$, el circuito actúa como un demultiplexor de 1 línea a 8 canales: cuando RUN=0 todas las salidas permanecen en reposo alto (+5 V); cuando RUN=1, el pulso activo bajo se transfiere en forma exclusiva a la línea $/Y_k$ seleccionada.
    </p>

    <!-- Figura Demux -->
    <figure class="figura-tecnica">
      <img src="figures/catedra/demultiplexado.png" alt="Distribución del permiso de despacho mediante el SN74LS138">
      <figcaption>
        <strong>Figura 3. Demultiplexación y enrutamiento exclusivo de potencia.</strong> Distribución del pulso habilitador RUN hacia los ocho canales de despacho para una dirección retenida $R_2R_1R_0 = 101_2$ (Canal 5). Mientras $\text{HAB} = 0$, las ocho salidas $/Y_0$ a $/Y_7$ permanecen en nivel alto (+5 V, corte). Al conmutar $\text{HAB} = 1$, únicamente $/Y_5$ cae a nivel activo bajo (0 V), mientras las otras siete salidas se conservan firmemente en reposo, impidiendo cualquier colisión de energización entre actuadores.
      </figcaption>
    </figure>

    <pre class="esquema-ascii">{ascii_demux}</pre>
  </section>

  <!-- ====================================================================
       DISEÑO E IMPLEMENTACIÓN DEL SISTEMA (7 BLOQUES)
       ==================================================================== -->
  <section class="contenido-pagina capitulo-nuevo" id="ingenieria-sistema">
    <h1 class="titulo-capitulo">Diseño e Implementación del Sistema · Arquitectura Canónica de Siete Bloques</h1>

    <p>
      Para traducir las ecuaciones lógicas en un circuito electrónico reproducible, seguro y libre de colisiones, el sistema se estructura bajo una arquitectura modular de siete bloques funcionales rigurosamente acoplados mediante señales síncronas normalizadas.
    </p>

    <!-- Figura Arquitectura General -->
    <figure class="figura-tecnica">
      <img src="figures/catedra/arquitectura_bloques.png" alt="Arquitectura general de siete bloques de la dispensadora TTL">
      <figcaption>
        <strong>Figura 4. Arquitectura funcional integral de la dispensadora automática.</strong> Diagrama de bloques canónico que ilustra la interconexión de las siete etapas del sistema: acondicionamiento de entradas (B1), registro de crédito (B2), codificador de prioridad 74LS148 (B3), multiplexor de existencia 74LS151 (B4), unidad de control FSM y retención 74HCT273/157 (B5), decodificador/demultiplexor 74LS138 (B6) y drivers de potencia MOSFET con protección flyback y sensor de caída (B7).
      </figcaption>
    </figure>

    <pre class="esquema-ascii">{ascii_arquitectura}</pre>

    <h2 class="subtitulo-seccion">Bloque 1: Pulsadores B0–B7 y Acondicionamiento Antirrebote RC-Schmitt</h2>
    <p>
      Los ocho pulsadores de selección del panel frontal corresponden a contactos normalmente abiertos (NA) que conmutan a masa. Para inmunizar la lógica digital frente a los rebotes mecánicos intrínsecos de los contactos elásticos (que generan oscilaciones espurias durante 5 a 15 ms), cada línea incorpora una resistencia pull-up de $10\text{ k}\Omega$ conectada a $+5\text{ V}$, seguida de un filtro pasabajos pasivo $RC$ con resistencia en serie $R = 22\text{ k}\Omega$ y capacitor de desacoplo $C = 1\ \mu\text{F}$ conectado a tierra:
    </p>
    <div class="formula-matematica">
      $$\tau = R \cdot C = 22\text{ k}\Omega \cdot 1\ \mu\text{F} = 22\text{ ms}$$
    </div>
    <p>
      La tensión del capacitor ingresa a un inversor con disparador Schmitt (Schmitt-Trigger) CD74HCT14. La histéresis de tensión de $0,8\text{ V}$ provista por el 74HCT14 garantiza una conmutación de flanco instantánea y limpia ($\approx 5\text{ ns}$), sin oscilaciones intermedias. Finalmente, la señal atraviesa un registro de sincronización de doble biestable síncrono CD74HCT273 gobernado por el reloj maestro de 100 Hz, eliminando cualquier probabilidad residual de metaestabilidad antes de ingresar al codificador de prioridad.
    </p>

    <!-- Figura Acondicionamiento -->
    <figure class="figura-tecnica">
      <img src="figures/catedra/acondicionamiento.png" alt="Circuito de acondicionamiento de entrada, filtro RC y sincronizador">
      <figcaption>
        <strong>Figura 5. Cadena de acondicionamiento de entrada y sincronización.</strong> Esquema eléctrico del filtro pasabajos analógico ($R=22\text{ k}\Omega, C=1\ \mu\text{F}$), inversor disparador Schmitt CD74HCT14 y doble etapa de sincronización síncrona biestable CD74HCT273 gobernada por el reloj de 100 Hz. Este arreglo suprime integralmente rebotes mecánicos y metaestabilidad antes de que las señales interactúen con la FSM.
      </figcaption>
    </figure>

    <pre class="esquema-ascii">{ascii_acondicionamiento}</pre>

    <h2 class="subtitulo-seccion">Bloque 2: Validación y Memoria de Crédito (SN74LS74A)</h2>
    <p>
      El monedero mecánico/electrónico entrega un pulso momentáneo al detectar la inserción de una moneda válida. Esta señal se acondiciona y sincroniza como MON. El flip-flop tipo D SN74LS74A almacena el crédito: en estado de reposo, su salida $Q = \text{CRED} = 0$. Ante un flanco ascendente de MON, si el sistema está en reposo ($E_0$), la lógica D fija la entrada del biestable en alto y en el siguiente flanco de reloj $\text{CRED} \to 1$.
    </p>
    <p>
      La preservación del crédito se mantiene durante las fases de selección y captura. Una vez autorizada la marcha y confirmada la caída de la golosina en la bandeja receptora mediante el sensor FIN, la lógica síncrona fuerza la entrada D del flip-flop a 0, borrando el crédito en el siguiente flanco activo del reloj y garantizando que una sola golosina sea entregada por cada moneda depositada.
    </p>

    <h2 class="subtitulo-seccion">Bloque 3: Codificación de Prioridad y Adaptación Polar (74LS148)</h2>
    <p>
      El codificador de prioridad SN74LS148 procesa las ocho líneas $/B_0 \dots /B_7$. Con su pin $/EI$ conectado a masa (0 V, habilitado permanente), entrega las salidas complementadas $/A_2, /A_1, /A_0$. Tres inversores CD74HCT14 restituyen la palabra en código binario positivo $A_2, A_1, A_0$ donde $A_0$ representa el bit de menor peso ($2^0$).
    </p>
    <p>
      Para distinguir de manera inequívoca el accionamiento legítimo del pulsador B0 de la condición de reposo (donde ningún botón está presionado y las salidas del 148 también se sitúan en alto por diseño), la salida de selección de grupo $/GS$ se invierte mediante una compuerta NOT adicional, generando la señal booleana de selección válida:
    </p>
    <div class="formula-matematica">
      $$\text{SEL\_VAL} = \neg (/GS)$$
    </div>

    <h2 class="subtitulo-seccion">Bloque 4: Multiplexado de Disponibilidad e Inventario (74LS151)</h2>
    <p>
      Ocho sensores de inventario $D_0 \dots D_7$ colocados en las tolvas de despacho alimentan las entradas de datos del multiplexor SN74LS151. Si una tolva contiene producto, su sensor mantiene la línea en nivel alto ($D_k = 1$). El multiplexor recibe en sus pines de dirección los tres bits $A_2, A_1, A_0$ derivados del codificador de prioridad. Con su entrada de habilitación estroboscópica $/G$ fijada a 0 V, la salida directa $Y$ entrega la señal booleana de disponibilidad:
    </p>
    <div class="formula-matematica">
      $$\text{DISP\_SEL} = \sum_{k=0}^7 D_k \cdot m_k(A_2, A_1, A_0)$$
    </div>
    <p>
      Si el usuario presiona el botón de un producto agotado ($D_k = 0$), la señal $\text{DISP\_SEL}$ cae a nivel bajo, impidiendo que la unidad de control autorice el inicio de la venta, protegiendo al comprador de perder su saldo.
    </p>

    <h2 class="subtitulo-seccion">Bloque 5: Unidad de Control FSM, Retención y Temporización</h2>
    <p>
      El núcleo de la máquina de estados finitos opera a una frecuencia de 100 Hz suministrada por un oscilador astable TLC555 de bajo consumo. La FSM transita por cinco estados principales:
    </p>
    <ul class="lista-academica">
      <li><strong>E0 (Espera):</strong> Reposo inicial. $\text{CRED}=0$, $\text{RUN}=0$. Espera de moneda válida.</li>
      <li><strong>E1 (Selección):</strong> $\text{CRED}=1$, $\text{RUN}=0$. Espera de combinación simultánea $\text{SEL\_VAL}=1 \wedge \text{DISP\_SEL}=1 \wedge \text{FIN}=0$.</li>
      <li><strong>E2_captura (Carga):</strong> Genera el pulso de carga $\text{LOAD}=1$. El multiplexor cuádruple CD74HCT157 commuta para transferir las líneas $A_2, A_1, A_0$ hacia las entradas D del registro octal CD74HCT273, capturando la dirección en los registros de salida $R_2, R_1, R_0$. Las salidas de potencia se mantienen rigurosamente inhibidas ($\text{RUN}=0$) para evitar transitorios.</li>
      <li><strong>E2_marcha (Despacho Activo):</strong> Con la dirección $R$ fijada en el registro, la FSM activa la señal de marcha $\text{RUN}=1$. Esta señal habilita la entrada $G_1$ del decodificador 74LS138 y libera el borrado síncrono de dos contadores en cascada SN74LS163A, iniciando la cuenta temporal.</li>
      <li><strong>E3 (Liberación y Rearme):</strong> Al registrar la señal $\text{FIN}=1$ (golosina detectada en tolva receptora), la FSM retira $\text{RUN}=0$, borra síncronamente el crédito y retiene la máquina en estado LOCK hasta que el comprador libere completamente la botonera ($B = \text{FFh}$) y los sensores retornen a reposo, retornando a E0.</li>
      <li><strong>E4 (Fallo Seguro):</strong> Si transcurren 256 pulsos de reloj (2,56 s) sin confirmación de FIN, el contador activa su salida terminal $\text{TC}=1$, forzando la transición a E4. Se desenergiza inmediatamente el motor para prevenir incendios o daños mecánicos, y el circuito queda bloqueado hasta que se accione el pulsador de RESET manual.</li>
    </ul>

    <!-- Figuras FSM y Tiempos -->
    <figure class="figura-tecnica">
      <img src="figures/catedra/fsm_estados.png" alt="Diagrama de estados de la FSM de control">
      <figcaption>
        <strong>Figura 6. Diagrama de transición de estados de la FSM síncrona.</strong> Máquina de estados finitos que gobierna el ciclo de venta. El diseño desacopla la captura del código de producto (E2_captura) de la excitación de potencia (E2_marcha). La rama de seguridad por temporización (TC=1) conduce a E4, garantizando que el motor se detenga ante fallas de atascamiento.
      </figcaption>
    </figure>

    <pre class="esquema-ascii">{ascii_fsm}</pre>

    <figure class="figura-tecnica">
      <img src="figures/catedra/cronograma_tiempos.png" alt="Cronograma de señales de venta del canal 2">
      <figcaption>
        <strong>Figura 7. Cronograma temporal síncrono del despacho del Canal 2.</strong> Formas de onda que ilustran la secuencia completa de señales para un reloj base de 100 Hz ($T = 10\text{ ms}$): inserción de moneda (MON), consolidación de crédito (CRED), selección de pulsador (/B2), captura en registro (LOAD), dirección retenida $R = 010_2$, habilitación de marcha (RUN), activación activa en bajo (/Y2), confirmación de caída (FIN) y rearme síncrono a reposo.
      </figcaption>
    </figure>

    <pre class="esquema-ascii">{ascii_tiempos}</pre>

    <h2 class="subtitulo-seccion">Bloque 6: Decodificación y Habilitación de Canales (74LS138)</h2>
    <p>
      El circuito integrado SN74LS138 recibe en sus entradas de selección la dirección retenida del registro $R_0 \to A, R_1 \to B, R_2 \to C$. Sus entradas $/G_{2A}$ y $/G_{2B}$ están conectadas permanentemente a 0 V. Su entrada de habilitación positiva $G_1$ se conecta directamente a la señal $\text{RUN}$.
    </p>
    <p>
      Mientras $\text{RUN} = 0$, las ocho salidas $/Y_0 \dots /Y_7$ se mantienen forzadas en nivel alto (+5 V), asegurando que ningún actuador de potencia reciba excitación durante el reposo o la captura. Cuando $\text{RUN} = 1$, únicamente la salida correspondiente a la dirección retenida $R$ conmuta a nivel bajo (0 V), mientras las otras siete permanecen a +5 V, cumpliendo rigurosamente la condición de exclusión mutua.
    </p>

    <h2 class="subtitulo-seccion">Bloque 7: Etapa de Potencia MOSFET y Protección Inductiva Flyback</h2>
    <p>
      <strong>Regla inviolable de diseño electrónico:</strong> Las compuertas lógicas TTL o CMOS jamás deben alimentar directamente actuadores electromecánicos (motores, solenoides o electroimanes), debido a que sus transistores de salida sólo pueden drenar corrientes del orden de miliamperios ($8\text{ a }24\text{ mA}$) y carecen de protección galvánica contra transitorios de conmutación inductiva.
    </p>
    <p>
      Cada uno de los ocho canales de potencia incorpora un transistor MOSFET de potencia de canal N para conmutación rápida (IRLZ44N o IRF540N), con una resistencia en estado de conducción $R_{DS(on)} < 0,04\ \Omega$, capaz de manejar hasta 49 A de corriente continua. La salida activa en bajo $/Y_k$ del decodificador se invierte mediante una compuerta 74HCT14 para obtener la señal positiva $\text{CMD}_k$, la cual ataca la compuerta del MOSFET a través de una resistencia en serie $R_{Gk} = 1,2\text{ k}\Omega$ que limita la corriente de carga de la capacitancia parásita $C_{iss}$. Una resistencia pull-down de $100\text{ k}\Omega$ entre compuerta y masa previene disparos espurios en caso de desconexión accidental.
    </p>
    <p>
      El motorreductor de 6 V CC de cada espiral helicoidal se alimenta desde la línea de potencia desacoplada $V_M$. En antiparalelo con cada motor se monta un diodo de silicio de recuperación rápida 1N4007 (cátodo conectado a $+6\text{ V}$ y ánodo al drenador del MOSFET). Cuando el transistor se apaga súbitamente, la corriente inductiva recircula libremente a través del diodo flyback, disipando la energía magnética almacenada y fijando la tensión máxima en el drenador a $V_{DS(max)} = V_M + 0,7\text{ V} \approx 6,7\text{ V}$, protegiendo al MOSFET de la destrucción por sobretensión inductiva ($V = -L \cdot di/dt$).
    </p>

    <!-- Figura Etapa de Potencia -->
    <figure class="figura-tecnica">
      <img src="figures/catedra/etapa_potencia.png" alt="Esquemático de etapa de potencia MOSFET y diodo flyback">
      <figcaption>
        <strong>Figura 8. Interfaz de potencia independiente por canal con protección flyback.</strong> Esquema del driver MOSFET canal N (IRLZ44N/IRF540N) para control de motorreductor de espiral a 6 V CC. El inversor 74HCT14 convierte la salida activa en bajo del 74LS138 en una orden positiva de conducción. El diodo 1N4007 montado en antiparalelo actúa como diodo volante suprimiendo transitorios destructivos de fuerza contraelectromotriz al abrir el circuito.
      </figcaption>
    </figure>

    <pre class="esquema-ascii">{ascii_potencia}</pre>

    <h2 class="subtitulo-seccion">Subsistema de Alimentación y Reset de Encendido</h2>
    <p>
      La dispensadora requiere dos tensiones de continua reguladas:
    </p>
    <ul class="lista-academica">
      <li><strong>$+5\text{ V CC}$ (Lógica digital):</strong> Suministrada por una fuente regulada tipo conmutada (o lineal LM7805 sobre disipador), filtrada con un capacitor electrolítico de $47\ \mu\text{F}$ y capacitores cerámicos multicapa de $100\text{ nF}$ colocados junto a los pines de alimentación de cada circuito integrado TTL/HCT para suprimir ruido de alta frecuencia.</li>
      <li><strong>$+6\text{ V CC}$ ($V_M$ Motores):</strong> Línea de potencia independiente filtrada con un capacitor de $470\ \mu\text{F}$ a 16 V, protegida mediante un fusible de acción retardada de $0,5\text{ A}$ (F1) y un seccionador manual de corte de emergencia (S0). Ambas líneas comparten una masa común equipotencial conectada en un único punto tipo estrella para prevenir lazos de tierra («ground loops»).</li>
      <li><strong>Circuito Supervisor de Reset (Power-On Reset):</strong> Para evitar que los biestables se inicialicen en estados caóticos durante la rampa de encendido, el circuito incorpora un supervisor de tensión MCP130-475I/SN conectado a la línea $\text{RESET\_N}$, que retiene el nivel bajo forzado durante 350 ms hasta que la fuente de +5 V se estabilice por encima de 4,75 V.</li>
    </ul>
  </section>

  <!-- ====================================================================
       DISEÑO FÍSICO Y FABRICACIÓN
       ==================================================================== -->
  <section class="contenido-pagina capitulo-nuevo" id="diseno-fisico">
    <h1 class="titulo-capitulo">Diseño Físico y Preparación de Maqueta</h1>

    <p>
      Para demostrar la viabilidad material del proyecto, se elaboró el diseño constructivo de una maqueta a escala de la máquina dispensadora, estructurada en un gabinete vertical de dimensiones normalizadas: 450 mm de ancho, 650 mm de altura y 300 mm de profundidad.
    </p>

    <!-- Figura Maqueta Física -->
    <figure class="figura-tecnica">
      <img src="figures/catedra/maqueta_fisica.png" alt="Plano constructivo de la maqueta y distribución de componentes">
      <figcaption>
        <strong>Figura 9. Plano de distribución mecánica y bastidor de control.</strong> Vista frontal de la maqueta con ocho compartimentos transparentes equipados con espirales helicoidales en matriz 2x4, panel de control lateral con ranura monedero, botonera industrial y luces testigo de estado, bandeja inferior de recepción con sensor óptico de caída FIN y bastidor posterior para montaje de placas de circuito impreso, fuentes y protecciones.
      </figcaption>
    </figure>

    <pre class="esquema-ascii">{ascii_maqueta}</pre>

    <div class="mosaico-fotos">
      <figure class="figura-tecnica">
        <img src="assets/fotos/maquina.jpg" alt="Máquina expendedora de golosinas comercial de referencia">
        <figcaption>
          <strong>Fotografía 3. Máquina expendedora comercial.</strong> Vista general de compartimentos y panel de selección en equipo comercial. Fotografía por Bidgee (2011), licencia CC BY-SA 3.0 AU, Wikimedia Commons.
        </figcaption>
      </figure>
      <figure class="figura-tecnica">
        <img src="assets/fotos/canales.jpg" alt="Detalle de espirales helicoidales con productos">
        <figcaption>
          <strong>Fotografía 4. Mecanismo de entrega helicoidal.</strong> Espirales giratorias para dosificación de productos por rotación de 360 grados. Fotografía por Jon Gos (2007), licencia CC BY 2.0, Wikimedia Commons.
        </figcaption>
      </figure>
    </div>

    <h2 class="subtitulo-seccion">Lista de Materiales y Componentes (BOM)</h2>
    <table class="tabla-tecnica">
      <caption>Tabla 1. Lista consolidada de componentes del sistema (Bill of Materials)</caption>
      <thead>
        <tr>
          <th>Componente / Referencia</th>
          <th>Función en el Circuito</th>
          <th>Cantidad</th>
          <th>Designadores en Netlist</th>
        </tr>
      </thead>
      <tbody>
        <tr><td>SN74LS148</td><td>Codificador de prioridad octal de 8 a 3 líneas</td><td>1</td><td>U10</td></tr>
        <tr><td>SN74LS151</td><td>Multiplexor selector de existencia de datos 8 a 1</td><td>1</td><td>U11</td></tr>
        <tr><td>SN74LS138</td><td>Decodificador/demultiplexor de 3 a 8 líneas</td><td>1</td><td>U17</td></tr>
        <tr><td>SN74LS74A</td><td>Doble flip-flop D para memoria de crédito</td><td>1</td><td>U12</td></tr>
        <tr><td>SN74LS163A</td><td>Contador binario síncrono de 4 bits para temporizador</td><td>2</td><td>U15, U16</td></tr>
        <tr><td>CD74HCT273</td><td>Registro octal de biestables D para sincronización y retención</td><td>8</td><td>U2, U4, U5, U6, U7, U8, U9, U14</td></tr>
        <tr><td>CD74HCT157</td><td>Multiplexor cuádruple de 2 a 1 para bus de captura</td><td>1</td><td>U13</td></tr>
        <tr><td>CD74HCT14</td><td>Sexteto de inversores con disparador Schmitt (antirrebote)</td><td>3</td><td>Compuertas asociadas</td></tr>
        <tr><td>74HCT08 / 74HCT32</td><td>Compuertas AND y OR para lógica de control FSM</td><td>2</td><td>Compuertas asociadas</td></tr>
        <tr><td>TLC555 / NE555</td><td>Oscilador astable para base de tiempo maestra (100 Hz)</td><td>1</td><td>U3</td></tr>
        <tr><td>MCP130-475I/SN</td><td>Supervisor de tensión y generador de Power-On Reset</td><td>1</td><td>U1</td></tr>
        <tr><td>IRLZ44N / IRF540N</td><td>Transistores MOSFET de potencia canal N (60V / 30A)</td><td>8</td><td>Q0 a Q7</td></tr>
        <tr><td>1N4007</td><td>Diodos de protección flyback contra sobretensión inductiva</td><td>8</td><td>D0 a D7</td></tr>
        <tr><td>Motorreductor 6V CC</td><td>Actuadores electromecánicos de espiral helicoidal</td><td>8</td><td>M0 a M7</td></tr>
        <tr><td>Microinterruptor NA</td><td>Pulsadores de botonera, monedas y fin de carrera</td><td>18</td><td>SK0..7, SD0..7, SMON, SFIN</td></tr>
        <tr><td>Resistencias 1%</td><td>Redes pull-up (10k), compuerta (1.2k) y filtro (22k)</td><td>56</td><td>R_varias</td></tr>
        <tr><td>Capacitores</td><td>Filtro antirrebote (1uF), desacoplo (100nF) y fuentes</td><td>22</td><td>C_varios</td></tr>
      </tbody>
    </table>
  </section>

  <!-- ====================================================================
       SIMULACIÓN Y VERIFICACIÓN EXPERIMENTAL
       ==================================================================== -->
  <section class="contenido-pagina capitulo-nuevo" id="simulacion-pruebas">
    <h1 class="titulo-capitulo">Simulación, Verificación de Netlist y Auditoría de Entorno</h1>

    <h2 class="subtitulo-seccion">1. Auditoría Honesta del Entorno de Simulación Proteus</h2>
    <p>
      En cumplimiento estricto del principio de honestidad académica y la política de evidencias del pliego, se auditó el entorno operativo local (Linux x86_64). Mediante el script de diagnóstico <code>scripts/detectar_proteus.py</code> se verificó que la suite de simulación Proteus ISIS / PDS no se encuentra instalada en el sistema, careciendo asimismo de emulador Wine en el PATH.
    </p>
    <div class="caja-nota">
      <strong>Declaración de Integridad:</strong> Siguiendo el mandato de cátedra, se prohíbe categóricamente fabricar archivos <code>.DSN</code> de texto fraudulentos o presentar capturas sintéticas como si fueran simulaciones reales. En su lugar, el proyecto entrega:
      (a) La especificación formal de conexiones pin a pin en <code>circuits/NETLIST.csv</code>;
      (b) Un intérprete de simulación digital síncrono por terminales;
      (c) El procedimiento reproducible para cargar el circuito en Proteus ISIS en un equipo Windows de laboratorio.
    </div>

    <h2 class="subtitulo-seccion">2. Procedimiento de Montaje para Proteus ISIS</h2>
    <ol class="lista-academica">
      <li>Iniciar Proteus ISIS (versión 8.10 o superior) y crear un nuevo diseño esquemático en hoja A3 apaisada.</li>
      <li>Cargar desde las librerías activas TTL los modelos interactivos: <code>74LS148</code>, <code>74LS151</code>, <code>74LS138</code>, <code>74LS74</code>, <code>74LS163</code>, <code>74HCT273</code>, <code>74HCT157</code>, <code>74HCT14</code>, <code>74HCT08</code> y <code>74HCT32</code>.</li>
      <li>Conectar la botonera interactiva <code>LOGICSTATE</code> a las entradas del 74LS148 a través de inversores, e interconectar los buses siguiendo la tabla de correspondencia de <code>circuits/NETLIST.csv</code>.</li>
      <li>Configurar un generador de reloj <code>DCLOCK</code> a 100 Hz en la red CLK.</li>
      <li>Conectar en la etapa de salida los modelos de MOSFET <code>IRF540N</code> atacando cargas inductivas <code>MOTOR-DC</code> acopladas con diodos <code>1N4007</code> en antiparalelo hacia la fuente continua de +6 V.</li>
      <li>Vincular un osciloscopio digital virtual de cuatro canales a las redes: Canal A = CLK, Canal B = RUN, Canal C = /Y2, Canal D = FIN.</li>
      <li>Ejecutar la simulación interactiva presionando Play y contrastar las formas de onda resultantes con la traza de referencia provista en <code>tests/tablas/traza_venta.csv</code>.</li>
    </ol>

    <h2 class="subtitulo-seccion">3. Verificación Formal mediante Oráculo y Pruebas Unitarias</h2>
    <p>
      Para validar matemáticamente la arquitectura, se desarrollaron suites de verificación automatizada en Python bajo el módulo <code>unittest</code>:
    </p>
    <ul class="lista-academica">
      <li><strong>Prueba combinacional exhaustiva del 74LS148:</strong> 512 vectores cubriendo los 256 patrones de entrada posibles con $/EI$ en ambos niveles, verificando códigos directos, complementados y señales $/GS$ y $/EO$.</li>
      <li><strong>Prueba combinacional del 74LS151:</strong> 4.096 vectores recorriendo las 256 combinaciones de inventario en los ocho canales con $/G$ en ambos estados, contrastados por suma canónica de mintérminos.</li>
      <li><strong>Prueba combinacional del 74LS138:</strong> 64 vectores evaluando todas las direcciones de 3 bits bajo las ocho combinaciones posibles de sus tres pines de habilitación ($G_1, /G_{2A}, /G_{2B}$).</li>
      <li><strong>Prueba de aceptación global de selección:</strong> 65.536 pares de combinaciones entre botonera ($2^8 = 256$) y existencias ($2^8 = 256$) con un crédito, validando que el canal autorizado corresponda al botón de mayor prioridad disponible.</li>
      <li><strong>Simulación de Netlist por Contactos:</strong> El script <code>scripts/simular_netlist.py</code> construyó la red de 209 componentes y 858 contactos, ejecutando una prueba determinista de estrés de <strong>2.048 flancos de reloj</strong> (semilla 2026), verificando la ausencia total de dobles despachos y generando la traza formal de señales digitales en formato estándar VCD (<code>tests/tablas/netlist.vcd</code>).</li>
    </ul>

    <table class="tabla-tecnica">
      <caption>Tabla 2. Resumen de resultados de la suite de pruebas unitarias automatizadas</caption>
      <thead>
        <tr>
          <th>Módulo de Prueba</th>
          <th>Objetivo y Alcance</th>
          <th>Vectores Evaluados</th>
          <th>Resultado</th>
        </tr>
      </thead>
      <tbody>
        <tr><td>test_148_512_vectores_por_compuertas</td><td>Codificador de prioridad TTL</td><td>512</td><td>Aprobado (OK)</td></tr>
        <tr><td>test_151_4096_vectores_por_suma_de_productos</td><td>Multiplexor de existencia</td><td>4.096</td><td>Aprobado (OK)</td></tr>
        <tr><td>test_138_64_vectores_por_minterminos</td><td>Decodificador/demultiplexor</td><td>64</td><td>Aprobado (OK)</td></tr>
        <tr><td>test_autorizacion_65536_pares</td><td>Pares botonera y stock</td><td>65.536</td><td>Aprobado (OK)</td></tr>
        <tr><td>test_transacciones_fsm</td><td>Ciclos de venta, retención y timeout</td><td>13 pruebas</td><td>Aprobado (OK)</td></tr>
        <tr><td>test_netlist_estres_determinista</td><td>Netlist física con 209 piezas</td><td>2.048 flancos</td><td>Aprobado (OK)</td></tr>
      </tbody>
    </table>
  </section>

  <!-- ====================================================================
       ANÁLISIS TÉCNICO Y CONCLUSIONES
       ==================================================================== -->
  <section class="contenido-pagina capitulo-nuevo" id="analisis-conclusiones">
    <h1 class="titulo-capitulo">Análisis Técnico y Conclusiones</h1>

    <h2 class="subtitulo-seccion">Análisis Técnico del Comportamiento Operativo</h2>
    <p>
      El análisis de los resultados obtenidos demuestra que la separación de las subfases de captura (LOAD) y de marcha (RUN) resuelve definitivamente el problema crítico identificado en el anteproyecto original:
    </p>
    <ul class="lista-academica">
      <li><strong>Inmunidad ante cambios de selección durante el despacho:</strong> Gracias al registro de retención CD74HCT273, si un comprador presiona un pulsador de mayor prioridad mientras el motorreductor está girando, la dirección aplicada al decodificador permanece inalterable en $R$, asegurando que la golosina inicialmente adquirida sea la única entregada.</li>
      <li><strong>Supresión de pulsos espurios y carreras críticas:</strong> Al mantener RUN=0 durante la transición combinacional del codificador y la captura en el registro, el decodificador 74LS138 permanece estrictamente inhibido, impidiendo que transitorios de nanosegundos activen las compuertas de los MOSFET de potencia.</li>
      <li><strong>Protección contra atascamientos electromecánicos:</strong> El temporizador por hardware de 256 ciclos (2,56 s a 100 Hz) actúa como un cortacircuitos de seguridad implacable: si una golosina se traba en el canal y no alcanza la bandeja, la máquina desconecta la energía automáticamente en el ciclo 256, conmutando al estado E4 y protegiendo el bobinado del motor y el transistor de potencia contra sobrecalentamiento.</li>
    </ul>

    <h2 class="subtitulo-seccion">Conclusiones de la Investigación</h2>
    <p>
      El desarrollo integral del presente proyecto permite concluir que es plenamente viable concebir, verificar e implementar un sistema de automatización electromecánica complejo —como una dispensadora de ocho canales— empleando de forma exclusiva circuitos lógicos combinacionales y secuenciales TTL/CMOS estándar, prescindiendo por completo de microcontroladores y programación de software en tiempo real.
    </p>
    <p>
      La sustitución de un procesador programable por una arquitectura lógica cableada no sólo constituye un ejercicio formativo insustituible para consolidar las competencias de conmutación binaria, álgebra de Boole y máquinas de estados en la Universidad Valle del Momboy, sino que proporciona ventajas intrínsecas de ingeniería: deterministicidad temporal absoluta en la escala de microsegundos, nula vulnerabilidad a ataques informáticos por corrupción de memoria, inmunidad a fallas de firmware y una velocidad de respuesta gobernada directamente por las leyes físicas de los semiconductores.
    </p>
    <p>
      Asimismo, la metodología de trabajo adoptada —sustentada en el análisis sistémico formal, la verificación reproducible mediante pruebas automatizadas sobre netlist de componentes reales y la comunicación visual profesional en formato editorial— demuestra cómo las disciplinas transversales de Ingeniería de la Computación se articulan para transformar un anteproyecto conceptual en un expediente de ingeniería riguroso, reproducible y preparado para su defensa técnica y posterior fabricación.
    </p>
  </section>

  <!-- ====================================================================
       REFERENCIAS BIBLIOGRÁFICAS (APA 7)
       ==================================================================== -->
  <section class="seccion-independiente capitulo-nuevo" id="referencias">
    <h1 class="titulo-capitulo">Referencias Bibliográficas</h1>

    <div class="referencia-apa">
      Floyd, T. L. (2015). <em>Fundamentos de sistemas digitales</em> (11.ª ed.). Pearson Educación.
    </div>

    <div class="referencia-apa">
      Harris, S. L., & Harris, D. M. (2022). <em>Digital design and computer architecture: RISC-V edition</em>. Morgan Kaufmann.
    </div>

    <div class="referencia-apa">
      Horowitz, P., & Hill, W. (2015). <em>The art of electronics</em> (3.ª ed.). Cambridge University Press.
    </div>

    <div class="referencia-apa">
      Mano, M. M., & Ciletti, M. D. (2019). <em>Digital design: With an introduction to the Verilog HDL, VHDL, and SystemVerilog</em> (6.ª ed.). Pearson.
    </div>

    <div class="referencia-apa">
      Sedra, A. S., & Smith, K. C. (2015). <em>Microelectronic circuits</em> (7.ª ed.). Oxford University Press.
    </div>

    <div class="referencia-apa">
      Texas Instruments. (2003). <em>SN74LS138: 3-line to 8-line decoders/demultiplexers</em> (SDLS047). Texas Instruments Incorporated. <a href="https://www.ti.com/lit/ds/symlink/sn74ls138.pdf">https://www.ti.com/lit/ds/symlink/sn74ls138.pdf</a>
    </div>

    <div class="referencia-apa">
      Texas Instruments. (2004). <em>SN74LS148: 10-line to 4-line and 8-line to 3-line priority encoders</em> (SDLS053B). Texas Instruments Incorporated. <a href="https://www.ti.com/lit/ds/symlink/sn74ls148.pdf">https://www.ti.com/lit/ds/symlink/sn74ls148.pdf</a>
    </div>

    <div class="referencia-apa">
      Texas Instruments. (2004). <em>SN74LS151: 8-line to 1-line data selectors/multiplexers</em> (SDLS055). Texas Instruments Incorporated. <a href="https://www.ti.com/lit/ds/symlink/sn74ls151.pdf">https://www.ti.com/lit/ds/symlink/sn74ls151.pdf</a>
    </div>

    <div class="referencia-apa">
      Texas Instruments. (2004). <em>CD74HCT273: High-speed CMOS logic octal D-type flip-flops with reset</em> (SCHS169D). Texas Instruments Incorporated. <a href="https://www.ti.com/lit/ds/symlink/cd74hct273.pdf">https://www.ti.com/lit/ds/symlink/cd74hct273.pdf</a>
    </div>

    <div class="referencia-apa">
      Texas Instruments. (2003). <em>CD74HCT157: High-speed CMOS logic quad 2-input multiplexers</em> (SCHS152C). Texas Instruments Incorporated. <a href="https://www.ti.com/lit/ds/symlink/cd74hct157.pdf">https://www.ti.com/lit/ds/symlink/cd74hct157.pdf</a>
    </div>

    <div class="referencia-apa">
      Texas Instruments. (1988). <em>SN74LS74A: Dual D-type positive-edge-triggered flip-flops with preset and clear</em> (SDLS119). Texas Instruments Incorporated. <a href="https://www.ti.com/lit/ds/symlink/sn74ls74a.pdf">https://www.ti.com/lit/ds/symlink/sn74ls74a.pdf</a>
    </div>

    <div class="referencia-apa">
      Texas Instruments. (1988). <em>SN74LS163A: Synchronous 4-bit binary counters</em> (SDLS060). Texas Instruments Incorporated. <a href="https://www.ti.com/lit/ds/symlink/sn74ls163a.pdf">https://www.ti.com/lit/ds/symlink/sn74ls163a.pdf</a>
    </div>

    <div class="referencia-apa">
      Wakerly, J. F. (2018). <em>Digital design: Principles and practices</em> (5.ª ed.). Pearson.
    </div>
  </section>

  <!-- ====================================================================
       ANEXOS TÉCNICOS
       ==================================================================== -->
  <section class="contenido-pagina capitulo-nuevo" id="anexos">
    <h1 class="titulo-capitulo">Anexos Técnicos</h1>

    <h2 class="subtitulo-seccion">Anexo A: Mapeo de Terminales de Circuitos Integrados (Pinout Oficial)</h2>
    <table class="tabla-tecnica">
      <caption>Tabla 3. Asignación de pines de los circuitos integrados principales según hojas de datos del fabricante</caption>
      <thead>
        <tr>
          <th>Integrado</th>
          <th>Encapsulado</th>
          <th>Terminales de Alimentación</th>
          <th>Pines de Entradas Principales</th>
          <th>Pines de Salidas y Control</th>
        </tr>
      </thead>
      <tbody>
        <tr>
          <td><strong>SN74LS148</strong></td>
          <td>DIP-16</td>
          <td>Pin 16 (+5V), Pin 8 (GND)</td>
          <td>/I0 (10), /I1 (11), /I2 (12), /I3 (13), /I4 (1), /I5 (2), /I6 (3), /I7 (4)</td>
          <td>/A0 (9), /A1 (7), /A2 (6), /EI (5), /GS (14), /EO (15)</td>
        </tr>
        <tr>
          <td><strong>SN74LS151</strong></td>
          <td>DIP-16</td>
          <td>Pin 16 (+5V), Pin 8 (GND)</td>
          <td>D0 (4), D1 (3), D2 (2), D3 (1), D4 (15), D5 (14), D6 (13), D7 (12), S0/A (11), S1/B (10), S2/C (9)</td>
          <td>Y (5), W (6), /G Habilitación (7)</td>
        </tr>
        <tr>
          <td><strong>SN74LS138</strong></td>
          <td>DIP-16</td>
          <td>Pin 16 (+5V), Pin 8 (GND)</td>
          <td>A0/A (1), A1/B (2), A2/C (3), G1 (6), /G2A (4), /G2B (5)</td>
          <td>/Y0 (15), /Y1 (14), /Y2 (13), /Y3 (12), /Y4 (11), /Y5 (10), /Y6 (9), /Y7 (7)</td>
        </tr>
        <tr>
          <td><strong>SN74LS74A</strong></td>
          <td>DIP-14</td>
          <td>Pin 14 (+5V), Pin 7 (GND)</td>
          <td>1D (2), 1CLK (3), /1PRE (4), /1CLR (1)</td>
          <td>1Q (5), /1Q (6)</td>
        </tr>
        <tr>
          <td><strong>SN74LS163A</strong></td>
          <td>DIP-16</td>
          <td>Pin 16 (+5V), Pin 8 (GND)</td>
          <td>CLK (2), /CLR (1), /LOAD (9), ENP (7), ENT (10), A..D (3, 4, 5, 6)</td>
          <td>QA..QD (14, 13, 12, 11), RCO (15)</td>
        </tr>
        <tr>
          <td><strong>CD74HCT273</strong></td>
          <td>DIP-20</td>
          <td>Pin 20 (+5V), Pin 10 (GND)</td>
          <td>CLK (11), /RESET (1), D0..D7 (3, 4, 7, 8, 13, 14, 17, 18)</td>
          <td>Q0..Q7 (2, 5, 6, 9, 12, 15, 16, 19)</td>
        </tr>
        <tr>
          <td><strong>CD74HCT157</strong></td>
          <td>DIP-16</td>
          <td>Pin 16 (+5V), Pin 8 (GND)</td>
          <td>SELECT (1), /ENABLE (15), I0a..d (2, 5, 11, 14), I1a..d (3, 6, 10, 13)</td>
          <td>Za..d (4, 7, 9, 12)</td>
        </tr>
      </tbody>
    </table>

    <h2 class="subtitulo-seccion">Anexo B: Resumen de Conexiones de Netlist Física</h2>
    <p>
      El circuito completo comprende 209 componentes físicos articulados en 858 contactos discretos, distribuidos en 32 circuitos integrados lógicos, 8 transistores de potencia, 8 diodos de conmutación, 18 contactos de entrada y 78 componentes pasivos R-C. El listado exhaustivo de todas las conexiones nodo a nodo está formalizado en el archivo <code>circuits/NETLIST.csv</code>.
    </p>

    <h2 class="subtitulo-seccion">Anexo C: Formato de Registro de Ensayos para Laboratorio</h2>
    <table class="tabla-tecnica">
      <caption>Tabla 4. Protocolo de ensayo para pruebas en banco físico</caption>
      <thead>
        <tr>
          <th>Ensayo</th>
          <th>Condición Inicial</th>
          <th>Estímulo Aplicado</th>
          <th>Respuesta Esperada</th>
          <th>Criterio de Aceptación</th>
        </tr>
      </thead>
      <tbody>
        <tr><td>E-01</td><td>Reposo sin saldo (E0)</td><td>Presionar pulsador B3</td><td>Ningún motor se energiza; SEL_VAL=1 pero INICIO=0</td><td>Cero despachos sin moneda</td></tr>
        <tr><td>E-02</td><td>Reposo (E0)</td><td>Insertar moneda válida</td><td>Flip-flop fija CRED=1; FSM pasa a E1</td><td>Luz testigo LISTO activada</td></tr>
        <tr><td>E-03</td><td>Crédito activo (E1)</td><td>Presionar B2 con stock</td><td>Captura R=010, RUN=1, motor 2 gira</td><td>Giro exclusivo de espiral 2</td></tr>
        <tr><td>E-04</td><td>Motor 2 girando</td><td>Presionar B7 durante giro</td><td>R se mantiene en 010; motor 2 continúa</td><td>Inmunidad ante cambio de tecla</td></tr>
        <tr><td>E-05</td><td>Motor girando</td><td>Golosina activa sensor FIN</td><td>RUN cae a 0, CRED se borra, FSM pasa a E3</td><td>Una única golosina entregada</td></tr>
        <tr><td>E-06</td><td>Motor girando</td><td>Simular atascamiento (sin FIN)</td><td>En 2,56 s TC=1 commuta a E4 y apaga motor</td><td>Parada de seguridad por timeout</td></tr>
      </tbody>
    </table>
  </section>

</div>

</body>
</html>
"""


html = html_template.replace("{ascii_prioridad}", get_ascii("prioridad"))
html = html.replace("{ascii_karnaugh}", get_ascii("karnaugh"))
html = html.replace("{ascii_demux}", get_ascii("demultiplexado"))
html = html.replace("{ascii_arquitectura}", get_ascii("arquitectura_bloques"))
html = html.replace("{ascii_acondicionamiento}", get_ascii("acondicionamiento"))
html = html.replace("{ascii_fsm}", get_ascii("fsm_estados"))
html = html.replace("{ascii_tiempos}", get_ascii("cronograma_tiempos"))
html = html.replace("{ascii_potencia}", get_ascii("etapa_potencia"))
html = html.replace("{ascii_maqueta}", get_ascii("maqueta_fisica"))
INDEX.write_text(html, encoding="utf-8")

print(f"Libro técnico generado exitosamente en {INDEX}")
print(f"Tamaño del archivo: {len(html)} bytes")
