"""Módulo de páginas 01 a 05 para el libro técnico V4 (UVM 2026-C)."""

def get_pages(anonymize=False):
    if not anonymize:
        autoria = """<b>Autores:</b> Martin Morfe.&deg;. &mdash; C.I. 8.263.711 &nbsp;&middot;&nbsp; Martin Alejandro Carballo &mdash; C.I. 30.539.018<br/>
Caracas, noviembre de 2026<br/>
<span style="font-size:8pt;opacity:.8">Ingenier&iacute;a de la Computaci&oacute;n &middot; C&aacute;tedra Dise&ntilde;o L&oacute;gico I &middot; Universidad Valle del Momboy &middot; Gr&aacute;fica: concepto arquitect&oacute;nico digital.</span>"""
    else:
        autoria = """<b>Autores:</b> Estudiantes de la Escuela de Computaci&oacute;n &nbsp;&middot;&nbsp; C&aacute;tedra Dise&ntilde;o L&oacute;gico I<br/>
Universidad Valle del Momboy &middot; Caracas, noviembre de 2026<br/>
<span style="font-size:8pt;opacity:.8">Edici&oacute;n institucional p&uacute;blica &middot; Registro acad&eacute;mico UVM-2026C-DISP.</span>"""

    p1 = f"""
<section class="page cover" id="p01">
  <div class="hero">
    <img src="assets/vending-concept.svg" alt="Esquema conceptual de la dispensadora">
  </div>
  <div class="cover-content" style="width:65%;padding:22mm 15mm 22mm 18mm">
    <div class="cover-label">UNIVERSIDAD VALLE DEL MOMBOY<br/>FACULTAD DE INGENIER&Iacute;A &middot; ESCUELA DE COMPUTACI&Oacute;N<br/>C&Aacute;TEDRA: DISE&Ntilde;O L&Oacute;GICO I &middot; PER&Iacute;ODO 2026-C</div>
    <h1 style="font-size:18.5pt;line-height:1.2;margin-top:32mm;letter-spacing:-0.015em;text-transform:uppercase;color:#ffffff;font-family:Arial,Helvetica,sans-serif;font-weight:bold">
      Dise&ntilde;o, implementaci&oacute;n y verificaci&oacute;n de una dispensadora autom&aacute;tica de ocho golosinas mediante circuitos l&oacute;gicos combinacionales y secuenciales TTL
    </h1>
    <div class="bar" style="margin:12px 0 16px"></div>
    <p class="subtitle" style="font-size:11.5pt;line-height:1.3;color:#c0dedf;margin:0">
      Arquitectura de control cableado SSI/MSI, filtrado anal&oacute;gico anti-rebote RC, validaci&oacute;n s&iacute;ncrona de cr&eacute;dito y stock, cerrojo de canal, temporizaci&oacute;n de seguridad y conmutaci&oacute;n inductiva por canal
    </p>
    <p style="font-size:8.5pt;color:#8cc0c6;margin-top:16px;letter-spacing:.08em;font-weight:bold">
      CUADERNO DE INGENIER&Iacute;A &middot; EDICI&Oacute;N ACAD&Eacute;MICA V4 DEFINITIVA
    </p>
  </div>
  <div class="bottom-meta" style="left:18mm;right:18mm;bottom:15mm;font-size:9.5pt;line-height:1.3">
    {autoria}
  </div>
</section>
"""

    p2 = """
<section class="page" id="p02">
  <div class="inner">
    <div class="page-head"><span>UVM &middot; DISE&Ntilde;O L&Oacute;GICO I</span><span>CUADERNO DE INGENIER&Iacute;A V4</span></div>
    <div class="overline" style="margin-bottom:6px">Estructura general de la publicaci&oacute;n</div>
    <h1 class="serif" style="font-size:26pt">Contenido</h1>
    <div class="bar" style="margin:10px 0 14px"></div>
    <p class="lead" style="font-size:11pt;line-height:1.3;margin-bottom:12px">
      Publicaci&oacute;n t&eacute;cnico-acad&eacute;mica integral para la comprensi&oacute;n, an&aacute;lisis y verificaci&oacute;n de la dispensadora autom&aacute;tica TTL, estructurada en 24 unidades independientes y anexos de laboratorio.
    </p>
    
    <div class="toc-grid">
      <div>
        <ul class="toc-list">
          <li><span><b>01</b> Introducci&oacute;n <small>Planteamiento y deslinde metodol&oacute;gico</small></span><span class="toc-page">03</span></li>
          <li><span><b>02</b> Objetivos de ingenier&iacute;a <small>Especificaci&oacute;n can&oacute;nica y desaf&iacute;os</small></span><span class="toc-page">04</span></li>
          <li><span><b>03</b> Metodolog&iacute;a integrada <small>Aporte desde la Ingenier&iacute;a de la Computaci&oacute;n</small></span><span class="toc-page">05</span></li>
          <li><span><b>04</b> Marco te&oacute;rico I <small>L&oacute;gica combinacional, 74LS148 y 74LS151</small></span><span class="toc-page">06</span></li>
          <li><span><b>05</b> Marco te&oacute;rico II <small>L&oacute;gica secuencial, 74LS74A, TLC555 y 163A</small></span><span class="toc-page">07</span></li>
          <li><span><b>06</b> Marco te&oacute;rico III <small>Familias LS vs HCT, MOSFETs y flyback</small></span><span class="toc-page">08</span></li>
          <li><span><b>07</b> Desarrollo de c&aacute;tedra I <small>Deducci&oacute;n booleana y mapas de Karnaugh</small></span><span class="toc-page">09</span></li>
          <li><span><b>08</b> Desarrollo de c&aacute;tedra II <small>Demultiplexado 138 y evaluaci&oacute;n de stock</small></span><span class="toc-page">10</span></li>
          <li><span><b>09</b> Arquitectura general <small>L&aacute;mina t&eacute;cnica completa de los 7 bloques</small></span><span class="toc-page">11</span></li>
          <li><span><b>10</b> Bloques 1, 2 y 3 <small>Filtro RC, prioridad 148 y multiplexado 151</small></span><span class="toc-page">12</span></li>
          <li><span><b>11</b> Bloques 4 y 5 <small>Cr&eacute;dito 74LS74A y retenci&oacute;n 273/157</small></span><span class="toc-page">13</span></li>
          <li><span><b>12</b> Bloque 6 <small>Aut&oacute;mata FSM Moore y timeout 2,56 s</small></span><span class="toc-page">14</span></li>
        </ul>
      </div>

      <div>
        <ul class="toc-list">
          <li><span><b>13</b> Bloque 7 <small>Drivers MOSFET, diodos y corte por leva</small></span><span class="toc-page">15</span></li>
          <li><span><b>14</b> Cronograma temporal <small>Din&aacute;mica secuencial y 9 fases de ciclo</small></span><span class="toc-page">16</span></li>
          <li><span><b>15</b> Dise&ntilde;o f&iacute;sico y mec&aacute;nico <small>Gabinete MDF, espirales y sensor tolva</small></span><span class="toc-page">17</span></li>
          <li><span><b>16</b> Lista de materiales (BOM) <small>Inventario t&eacute;cnico: 209 componentes y 32 CIs</small></span><span class="toc-page">18</span></li>
          <li><span><b>17</b> Resumen de pruebas <small>Escenarios ensayados, finalidad y evidencia</small></span><span class="toc-page">19</span></li>
          <li><span><b>18</b> An&aacute;lisis y conclusiones <small>Balance formativo y resiliencia de hardware</small></span><span class="toc-page">20</span></li>
          <li><span><b>19</b> Referencias bibliogr&aacute;ficas <small>Aparato cr&iacute;tico formal seg&uacute;n normas APA 7</small></span><span class="toc-page">21</span></li>
          <li><span><b>20</b> Anexo A &middot; Pinouts de CIs <small>Distribuci&oacute;n de pines de integrados TTL</small></span><span class="toc-page">22</span></li>
          <li><span><b>21</b> Anexo B.1 &middot; ASCII 1 y 2 <small>Arquitectura general y flujo de control</small></span><span class="toc-page">23</span></li>
          <li><span><b>22</b> Anexo B.2 &middot; ASCII 3 y 4 <small>Aut&oacute;mata FSM y etapa de potencia</small></span><span class="toc-page">24</span></li>
          <li><span><b>23</b> Anexo B.3 &middot; ASCII 5 <small>Matriz de interconexi&oacute;n de buses</small></span><span class="toc-page">25</span></li>
          <li><span><b>24</b> Anexo C &middot; Banco de pruebas <small>Protocolo de laboratorio y vectores de ensayo</small></span><span class="toc-page">26</span></li>
        </ul>
      </div>
    </div>

    <div style="background:#e8f0f1;padding:10px 14px;margin-top:16px;border-left:4px solid var(--teal)">
      <div class="overline" style="margin:0 0 3px;font-size:8pt">Principio de rigor editorial y trazabilidad</div>
      <p class="small" style="margin:0;font-size:8.3pt;line-height:1.25">
        Cada unidad tem&aacute;tica inicia en p&aacute;gina propia. Todos los esquemas, tablas, mapas y formulaciones corresponden a la netlist determinista verificada computacionalmente, garantizando total consistencia con las hojas de datos de los fabricantes.
      </p>
    </div>
    <div class="folio"><span>&Iacute;ndice general &middot; Estructura de la publicaci&oacute;n</span><span>02</span></div>
  </div>
</section>
"""

    p3 = """
<section class="page" id="p03">
  <div class="inner">
    <div class="page-head"><span>01 / Planteamiento</span><span>Introducci&oacute;n al sistema</span></div>
    <div class="overline">Perspectiva metodol&oacute;gica y contexto</div>
    <h1 class="serif" style="font-size:26pt">Ingenier&iacute;a que<br/>se puede explicar.</h1>
    <div class="bar"></div>
    <div class="split">
      <article>
        <p class="lead">La arquitectura digital constituye el v&iacute;nculo formal entre la deducci&oacute;n matem&aacute;tica de una funci&oacute;n l&oacute;gica y el comportamiento determinista de un sistema f&iacute;sico.</p>
        <p>El dise&ntilde;o de una dispensadora autom&aacute;tica de ocho productos comerciales mediante l&oacute;gica cableada TTL representa un problema formativo medular en la carrera de Ingenier&iacute;a de la Computaci&oacute;n. En ausencia deliberada de microcontroladores o software embebido, toda la inteligencia de control descansa en la correcta interconexi&oacute;n de circuitos integrados combinacionales y secuenciales de peque&ntilde;a y mediana escala (SSI/MSI).</p>
        <p>El sistema debe gestionar m&uacute;ltiples eventos as&iacute;ncronos del entorno operativo: monedas depositadas en la ranura, rebotes mec&aacute;nicos en pulsadores, selecciones simult&aacute;neas de teclas, bandejas con inventario agotado y contingencias mec&aacute;nicas en los mecanismos helicoidales de entrega.</p>
        <p>Para resolver estas contingencias con rigor determinista, el proyecto organiza la m&aacute;quina en siete bloques funcionales, verificando cada transici&oacute;n mediante el &aacute;lgebra de Boole, el an&aacute;lisis de tiempos de propagaci&oacute;n y la validaci&oacute;n sistem&aacute;tica de su netlist el&eacute;ctrica.</p>
        <div class="sidebar" style="margin-top:12px;padding:10px 12px">
          <div class="overline" style="margin-bottom:3px;font-size:8pt">Deslinde de honestidad acad&eacute;mica</div>
          <p class="small" style="margin:0;font-size:8.3pt">El proyecto distingue con total transparencia entre el modelo l&oacute;gico computacionalmente verificado en netlist, los planos de ensamble electromec&aacute;nico y la gu&iacute;a de simulaci&oacute;n para laboratorio.</p>
        </div>
      </article>
      <div>
        <img src="assets/fotos/maquina.jpg" alt="M&aacute;quina expendedora autom&aacute;tica en entorno real" style="width:100%;height:190px;object-fit:cover;border:1px solid var(--grid);border-radius:2px;">
        <div class="caption"><strong>Figura 1. Sistema electromec&aacute;nico de dispensaci&oacute;n autom&aacute;tica.</strong> Configuraci&oacute;n comercial t&iacute;pica de gabinete con bandejas en dos niveles, espirales helicoidales y tolva basculante inferior. El circuito l&oacute;gico gobierna ocho canales independientes mediante compuertas TTL y etapas de potencia MOSFET con supresi&oacute;n flyback. Fotograf&iacute;a documental (Unsplash/CC).</div>
        <div class="rule" style="margin:14px 0"></div>
        <p class="small"><b>Interacci&oacute;n de dos mundos:</b> El control digital a baja potencia (+5 V TTL) debe interactuar de forma segura con cargas inductivas de alta corriente (motores de 6 V CC), requiriendo desacoplo el&eacute;ctrico y protecci&oacute;n contra transitorios.</p>
      </div>
    </div>
    <div class="folio"><span>Planteamiento / Introducci&oacute;n al sistema</span><span>03</span></div>
  </div>
</section>
"""

    p4 = """
<section class="page" id="p04">
  <div class="inner">
    <div class="page-head"><span>02 / Prop&oacute;sito</span><span>Objetivos de ingenier&iacute;a</span></div>
    <div class="overline">Marco de aplicaci&oacute;n y l&iacute;mites</div>
    <h1 class="serif" style="font-size:26pt">Un sistema.<br/>Tres desaf&iacute;os.</h1>
    <div class="bar"></div>
    <div class="chapter-intro" style="margin-bottom:16px;padding:14px 16px">
      <div class="overline" style="color:#80c6c7;font-size:8pt;margin-bottom:4px">Objetivo general can&oacute;nico</div>
      <p style="font-size:11pt;line-height:1.35;margin:0">Dise&ntilde;ar, implementar te&oacute;ricamente y verificar la arquitectura l&oacute;gica de control para una m&aacute;quina dispensadora autom&aacute;tica de ocho golosinas mediante circuitos integrados combinacionales y secuenciales TTL, garantizando despacho unitario exclusivo, validaci&oacute;n estricta de cr&eacute;dito e inventario, retenci&oacute;n estable de direcci&oacute;n de canal y temporizaci&oacute;n de seguridad ante fallas mec&aacute;nicas.</p>
    </div>
    
    <div class="feature" style="display:grid;grid-template-columns:50px 1fr;gap:12px;margin-bottom:12px;padding:10px 12px">
      <div class="number" style="font-size:32pt">01</div>
      <div>
        <h3 style="font-size:12pt">Selecci&oacute;n y codificaci&oacute;n de prioridad</h3>
        <p class="small" style="margin-top:3px">Implementar la reducci&oacute;n determinista de ocho pulsadores mec&aacute;nicos a un c&oacute;digo binario natural de 3 bits (A2..A0) mediante el codificador de prioridad SN74LS148, resolviendo pulsaciones simult&aacute;neas por orden de jerarqu&iacute;a y adaptando se&ntilde;ales activas en bajo a niveles l&oacute;gicos positivos.</p>
      </div>
    </div>

    <div class="feature" style="display:grid;grid-template-columns:50px 1fr;gap:12px;margin-bottom:12px;padding:10px 12px">
      <div class="number" style="font-size:32pt">02</div>
      <div>
        <h3 style="font-size:12pt">Validaci&oacute;n de cr&eacute;dito y cerrojo de direcci&oacute;n</h3>
        <p class="small" style="margin-top:3px">Integrar un biestable de memoria s&iacute;ncrono (SN74LS74A), multiplexado de sensores de inventario (SN74LS151) y registro de retenci&oacute;n de direcci&oacute;n (CD74HCT273/157) para bloquear selecciones no autorizadas y blindar el canal activo durante el giro del motorreductor.</p>
      </div>
    </div>

    <div class="feature" style="display:grid;grid-template-columns:50px 1fr;gap:12px;margin-bottom:14px;padding:10px 12px">
      <div class="number" style="font-size:32pt">03</div>
      <div>
        <h3 style="font-size:12pt">Despacho exclusivo, temporizaci&oacute;n y rearme</h3>
        <p class="small" style="margin-top:3px">Desarrollar la decodificaci&oacute;n de potencia (SN74LS138) con drivers MOSFET independientes y diodos flyback, oscilador TLC555 a 100,7 Hz con cascada de contadores 74LS163A (timeout de 2,56 s) y circuito de reinicio seguro por detecci&oacute;n en tolva o rearme manual.</p>
      </div>
    </div>

    <div class="concept-frame" style="justify-content:space-between;padding:10px">
      <div class="pill" style="padding:8px 6px;font-size:8.5pt"><b>FILTRADO RC</b><br/>Anti-rebote 22 ms</div><div class="arrow">&rarr;</div>
      <div class="pill" style="padding:8px 6px;font-size:8.5pt"><b>74LS148</b><br/>Prioridad 8 a 3</div><div class="arrow">&rarr;</div>
      <div class="pill" style="padding:8px 6px;font-size:8.5pt"><b>74LS151</b><br/>MUX existencias</div><div class="arrow">&rarr;</div>
      <div class="pill" style="padding:8px 6px;font-size:8.5pt"><b>FSM &amp; CERROJO</b><br/>Retenci&oacute;n R2..R0</div><div class="arrow">&rarr;</div>
      <div class="pill" style="padding:8px 6px;font-size:8.5pt"><b>74LS138</b><br/>DEMUX potencia</div>
    </div>
    <div class="folio"><span>Alcance / Objetivos del proyecto</span><span>04</span></div>
  </div>
</section>
"""

    p5 = """
<section class="page" id="p05">
  <div class="inner">
    <div class="page-head"><span>03 / Metodolog&iacute;a integrada</span><span>Ingenier&iacute;a de la Computaci&oacute;n &middot; aporte disciplinar</span></div>
    <div class="overline">Optimizaci&oacute;n de la documentaci&oacute;n t&eacute;cnica</div>
    <h1 class="serif" style="font-size:24pt">Dise&ntilde;ar tambi&eacute;n c&oacute;mo se explica.</h1>
    <div class="bar"></div>
    <p class="lead" style="margin-bottom:12px">El circuito l&oacute;gico constituye el objeto central del proyecto. La optimizaci&oacute;n met&oacute;dica de su documentaci&oacute;n es una iniciativa complementaria: aplicar competencias propias de la Ingenier&iacute;a de la Computaci&oacute;n para estructurar, mantener, verificar y reproducir el conocimiento tecnol&oacute;gico.</p>
    
    <div class="concept-frame" style="margin:6px 0 14px;justify-content:space-between;padding:8px 12px">
      <div class="pill" style="width:30%;padding:8px">1. An&aacute;lisis y<br/><b>verificaci&oacute;n t&eacute;cnica</b></div><div class="arrow">&rarr;</div>
      <div class="pill" style="width:30%;padding:8px">2. Estructura y<br/><b>representaci&oacute;n digital</b></div><div class="arrow">&rarr;</div>
      <div class="pill" style="width:30%;padding:8px">3. Publicaci&oacute;n<br/><b>reproducible</b></div>
    </div>

    <h3 style="font-size:12pt">Distinci&oacute;n secuencial de la metodolog&iacute;a de ingenier&iacute;a</h3>
    <p style="margin-top:6px">En primer lugar, se desarroll&oacute;, formaliz&oacute; matem&aacute;ticamente y valid&oacute; el dise&ntilde;o electr&oacute;nico digital de acuerdo con los requerimientos can&oacute;nicos de Dise&ntilde;o L&oacute;gico I. Posteriormente, como valor agregado de la disciplina de computaci&oacute;n, se proyect&oacute; un marco editorial reproducible que garantiza consistencia absoluta entre c&aacute;lculos te&oacute;ricos, netlist circuital y artefactos entregables.</p>

    <div class="col2" style="margin-top:12px;gap:10px">
      <div class="feature" style="padding:10px"><div class="overline" style="margin-bottom:2px;font-size:7.5pt">01 &middot; Arquitectura de Informaci&oacute;n</div><h3 style="font-size:10.5pt">Estructuraci&oacute;n t&eacute;cnica</h3><p class="small" style="margin-top:4px;font-size:8.3pt">Descomposici&oacute;n modular sem&aacute;ntica que vincula deducciones booleanas, netlist el&eacute;ctrica, inventario BOM y bancos de prueba.</p></div>
      <div class="feature" style="padding:10px"><div class="overline" style="margin-bottom:2px;font-size:7.5pt">02 &middot; Tecnolog&iacute;as Web Abiertas</div><h3 style="font-size:10.5pt">HTML5, CSS3 y gr&aacute;ficos SVG</h3><p class="small" style="margin-top:4px;font-size:8.3pt">Maquetaci&oacute;n vectorial de alta fidelidad, con diagramas que derivan de fuentes estructuradas editables e independientes de plataformas privativas.</p></div>
      <div class="feature" style="padding:10px"><div class="overline" style="margin-bottom:2px;font-size:7.5pt">03 &middot; Trazabilidad Continua</div><h3 style="font-size:10.5pt">Control de versiones con Git</h3><p class="small" style="margin-top:4px;font-size:8.3pt">Historial auditable local de cada modificaci&oacute;n sobre esquemas, c&oacute;digo y par&aacute;metros t&eacute;cnicos, asegurando custodia de datos y reproducibilidad.</p></div>
      <div class="feature" style="padding:10px"><div class="overline" style="margin-bottom:2px;font-size:7.5pt">04 &middot; Automatizaci&oacute;n y QA</div><h3 style="font-size:10.5pt">Compilaci&oacute;n y pruebas autom&aacute;ticas</h3><p class="small" style="margin-top:4px;font-size:8.3pt">Bater&iacute;a de scripts deterministas para comprobaci&oacute;n de tablas de verdad, simulaci&oacute;n de contactos e inspecci&oacute;n de l&iacute;mites tipogr&aacute;ficos.</p>
    </div>

    <div class="sidebar" style="margin-top:12px;padding:8px 12px">
      <b class="small" style="font-size:8.5pt">Principio de evidencia y buenas pr&aacute;cticas de desarrollo</b>
      <p class="small" style="margin:4px 0 0;font-size:8pt">La publicaci&oacute;n t&eacute;cnica refleja las mejores pr&aacute;cticas de la ingenier&iacute;a de software y documentaci&oacute;n cient&iacute;fica: separar el modelo l&oacute;gico del renderizado visual, reportar como ejecutadas &uacute;nicamente las pruebas respaldadas por evidencia material y suministrar c&oacute;digo verificable para cada tabla y figura.</p>
    </div>
    <div class="folio"><span>Metodolog&iacute;a / Aporte disciplinar</span><span>05</span></div>
  </div>
</section>
"""

    return [p1, p2, p3, p4, p5]
