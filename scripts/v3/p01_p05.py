def get_pages(anonymize=False):
    if not anonymize:
        autoria = "Martin Morfe.&deg;. &nbsp;&middot;&nbsp; Martin Alejandro Carballo<br/>Caracas, noviembre de 2026<br/><span style=\"font-size:8pt;opacity:.7\">C.I. 8.263.711 &nbsp;&middot;&nbsp; C.I. 30.539.018 &nbsp;&middot;&nbsp; Gr&aacute;fica de portada: ilustraci&oacute;n conceptual de arquitectura digital.</span>"
    else:
        autoria = "Ingenier&iacute;a de la Computaci&oacute;n &nbsp;&middot;&nbsp; C&aacute;tedra Dise&ntilde;o L&oacute;gico I<br/>Universidad Valle del Momboy &middot; Caracas, noviembre de 2026<br/><span style=\"font-size:8pt;opacity:.7\">Edici&oacute;n institucional p&uacute;blica &middot; Registro acad&eacute;mico UVM-2026C-DISP</span>"

    p1 = f"""
<section class="page cover" id="p01">
  <div class="hero">
    <img src="assets/vending-concept.svg" alt="Esquema conceptual de la dispensadora">
  </div>
  <div class="cover-content">
    <div class="cover-label">UNIVERSIDAD VALLE DEL MOMBOY<br/>INGENIER&Iacute;A DE LA COMPUTACI&Oacute;N<br/>DISE&Ntilde;O L&Oacute;GICO I &middot; 2026-C</div>
    <h1>Del bit<br/>al despacho.</h1>
    <div class="bar"></div>
    <p class="subtitle">Dise&ntilde;o l&oacute;gico, control secuencial y arquitectura de una dispensadora autom&aacute;tica de ocho productos mediante circuitos TTL</p>
    <p style="font-size:9pt;color:#8cc0c6;margin-top:20px;letter-spacing:.08em;font-weight:bold">CUADERNO DE INGENIER&Iacute;A &middot; EDICI&Oacute;N ACAD&Eacute;MICA V3</p>
  </div>
  <div class="bottom-meta">
    {autoria}
  </div>
</section>
"""

    p2 = """
<section class="page" id="p02">
  <div class="inner">
    <div class="page-head"><span>UVM &middot; DISE&Ntilde;O L&Oacute;GICO I</span><span>CUADERNO DE INGENIER&Iacute;A 2026-C</span></div>
    <div class="overline">Estructura general de la obra</div>
    <h1 class="serif">Contenido</h1>
    <div class="bar"></div>
    <p class="lead">Una publicaci&oacute;n t&eacute;cnica para comprender la arquitectura de control, desde la deducci&oacute;n matem&aacute;tica y el dise&ntilde;o combinacional hasta la verificaci&oacute;n determinista del sistema.</p>
    
    <ol class="contents" style="margin-top:14px">
      <li style="padding:9px 0"><span><b>01</b> Introducci&oacute;n <small>&middot; planteamiento y perspectiva metodol&oacute;gica</small></span><span>03</span></li>
      <li style="padding:9px 0"><span><b>02</b> Objetivos de ingenier&iacute;a <small>&middot; especificaci&oacute;n can&oacute;nica y desaf&iacute;os</small></span><span>04</span></li>
      <li style="padding:9px 0"><span><b>03</b> Metodolog&iacute;a de aporte <small>&middot; integraci&oacute;n de competencias en computaci&oacute;n</small></span><span>05</span></li>
      <li style="padding:9px 0"><span><b>04</b> Marco te&oacute;rico I <small>&middot; l&oacute;gica combinacional, codificaci&oacute;n y multiplexado</small></span><span>06</span></li>
      <li style="padding:9px 0"><span><b>05</b> Marco te&oacute;rico II <small>&middot; l&oacute;gica secuencial, cerrojos y temporizaci&oacute;n</small></span><span>07</span></li>
      <li style="padding:9px 0"><span><b>06</b> Marco te&oacute;rico III <small>&middot; familias l&oacute;gicas (LS vs. HCT) y conmutaci&oacute;n de potencia</small></span><span>08</span></li>
      <li style="padding:9px 0"><span><b>07</b> Desarrollo de c&aacute;tedra I <small>&middot; deducci&oacute;n booleana, tablas y mapas de Karnaugh</small></span><span>09</span></li>
      <li style="padding:9px 0"><span><b>08</b> Desarrollo de c&aacute;tedra II <small>&middot; decodificaci&oacute;n 138 y control de existencias 151</small></span><span>10</span></li>
      <li style="padding:9px 0"><span><b>09</b> Arquitectura del sistema <small>&middot; l&aacute;mina t&eacute;cnica general de los 7 bloques</small></span><span>11</span></li>
      <li style="padding:9px 0"><span><b>10</b> Bloques 1, 2 y 3 <small>&middot; anti-rebote RC, codificador 74LS148 y selecci&oacute;n de stock</small></span><span>12</span></li>
      <li style="padding:9px 0"><span><b>11</b> Bloques 4 y 5 <small>&middot; cr&eacute;dito s&iacute;ncrono 74LS74A y retenci&oacute;n de direcci&oacute;n 273/157</small></span><span>13</span></li>
      <li style="padding:9px 0"><span><b>12</b> Bloque 6 <small>&middot; m&aacute;quina de estados FSM, reloj TLC555 y timeout 74LS163A</small></span><span>14</span></li>
      <li style="padding:9px 0"><span><b>13</b> Bloque 7 <small>&middot; drivers MOSFET IRLZ44N, diodos flyback y corte por leva</small></span><span>15</span></li>
      <li style="padding:9px 0"><span><b>14</b> Cronograma temporal <small>&middot; sincronizaci&oacute;n de fases y transacciones cr&iacute;ticas</small></span><span>16</span></li>
      <li style="padding:9px 0"><span><b>15</b> Dise&ntilde;o f&iacute;sico y mec&aacute;nico <small>&middot; gabinete, bandejas, espirales helicoidales y tolva</small></span><span>17</span></li>
      <li style="padding:9px 0"><span><b>16</b> Lista consolidada de materiales <small>&middot; BOM de 209 componentes f&iacute;sicos y 32 CIs</small></span><span>18</span></li>
      <li style="padding:9px 0"><span><b>17</b> Simulaci&oacute;n y verificaci&oacute;n <small>&middot; modelo de netlist, 858 contactos y gu&iacute;a Proteus</small></span><span>19</span></li>
      <li style="padding:9px 0"><span><b>18</b> An&aacute;lisis y conclusiones <small>&middot; balance t&eacute;cnico, resiliencia y recomendaciones</small></span><span>20</span></li>
      <li style="padding:9px 0"><span><b>19</b> Referencias bibliogr&aacute;ficas <small>&middot; fuentes acad&eacute;micas y fichas seg&uacute;n normas APA 7</small></span><span>21</span></li>
      <li style="padding:9px 0"><span><b>20</b> Anexos t&eacute;cnicos A, B y C <small>&middot; pinouts de CIs, esquemas ASCII y banco de laboratorio</small></span><span>22</span></li>
    </ol>

    <div style="background:#e8f0f1;padding:10px 16px;margin-top:16px;border-left:4px solid var(--teal)">
      <div class="overline" style="margin:0 0 3px">Principio de rigor editorial</div>
      <p class="small" style="margin:0">Cada cap&iacute;tulo inicia en p&aacute;gina propia. Todos los esquemas y tablas corresponden al dise&ntilde;o l&oacute;gico verificado mediante modelos deterministas y netlists punto a punto.</p>
    </div>
    <div class="folio"><span>&Iacute;ndice general &middot; Estructura de la publicaci&oacute;n</span><span>02</span></div>
  </div>
</section>
"""

    p3 = """
<section class="page" id="p03">
  <div class="inner">
    <div class="page-head"><span>01 / Planteamiento</span><span>Introducci&oacute;n</span></div>
    <div class="overline">Perspectiva metodol&oacute;gica</div>
    <h1 class="serif">Ingenier&iacute;a que<br/>se puede explicar.</h1>
    <div class="bar"></div>
    <div class="split">
      <article>
        <p class="lead">La arquitectura digital constituye el v&iacute;nculo formal entre la deducci&oacute;n matem&aacute;tica de una funci&oacute;n l&oacute;gica y el comportamiento determinista de un sistema f&iacute;sico.</p>
        <p>El dise&ntilde;o de una dispensadora autom&aacute;tica de ocho productos comerciales mediante l&oacute;gica cableada TTL representa un problema cl&aacute;sico y formativo fundamental en la Ingenier&iacute;a de la Computaci&oacute;n. En ausencia deliberada de microcontroladores o software embebido, toda la inteligencia del sistema descansa en la correcta interconexi&oacute;n de circuitos integrados combinacionales y secuenciales de peque&ntilde;a y mediana escala (SSI/MSI).</p>
        <p>El sistema debe gestionar m&uacute;ltiples condiciones as&iacute;ncronas del mundo real: monedas insertadas de forma sostenida, rebotes mec&aacute;nicos en pulsadores, solicitudes simult&aacute;neas de productos, bandejas con inventario agotado y atascos mec&aacute;nicos en los actuadores de entrega.</p>
        <p>Para solventar estos desaf&iacute;os, este cuaderno documenta una arquitectura segmentada en siete bloques funcionales, verificando matem&aacute;ticamente cada transici&oacute;n mediante el &aacute;lgebra de Boole, el an&aacute;lisis de tiempos de propagaci&oacute;n y la validaci&oacute;n computacional de su netlist.</p>
        <div class="sidebar" style="margin-top:16px">
          <div class="overline" style="margin-bottom:5px">Deslinde metodol&oacute;gico</div>
          <p class="small" style="margin:0">El proyecto distingue con total transparencia entre el modelo l&oacute;gico computacional formalmente verificado, la gu&iacute;a de montaje para simulaci&oacute;n y el prototipo electromec&aacute;nico de taller.</p>
        </div>
      </article>
      <div>
        <img src="assets/fotos/maquina.jpg" alt="M&aacute;quina expendedora autom&aacute;tica en entorno real" style="width:100%;height:190px;object-fit:cover;border:1px solid var(--grid);border-radius:2px;">
        <div class="caption"><strong>Figura 1. Sistema electromec&aacute;nico de dispensaci&oacute;n.</strong> Configuraci&oacute;n t&iacute;pica de gabinete comercial con compartimiento de bandejas, espirales helicoidales y tolva basculante inferior. El circuito dise&ntilde;ado en este proyecto gobierna ocho canales con arquitectura TTL y drivers MOSFET. Fotograf&iacute;a documental (Unsplash/CC).</div>
        <div class="rule" style="margin:16px 0"></div>
        <p class="small"><b>La imagen explica el contexto:</b> La automatizaci&oacute;n por hardware requiere acoplar la toma de decisiones binaria a baja corriente (+5 V TTL) con actuadores de potencia inductivos (motores de 6 V CC), exigiendo aislamiento y protecci&oacute;n contra sobretensiones.</p>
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
    <div class="overline">Marco de aplicaci&oacute;n</div>
    <h1 class="serif">Un sistema.<br/>Tres desaf&iacute;os.</h1>
    <div class="bar"></div>
    <div class="chapter-intro" style="margin-bottom:18px">
      <div class="overline" style="color:#80c6c7">Objetivo general can&oacute;nico</div>
      <p style="font-size:12.5pt;line-height:1.35;margin:0">Dise&ntilde;ar, modelar y verificar la arquitectura l&oacute;gica de control para una m&aacute;quina dispensadora autom&aacute;tica de ocho productos mediante circuitos integrados combinacionales y secuenciales TTL, garantizando despacho unitario exclusivo, validaci&oacute;n estricta de cr&eacute;dito y existencias, retenci&oacute;n estable de direcci&oacute;n y temporizaci&oacute;n de seguridad ante fallos mec&aacute;nicos.</p>
    </div>
    
    <div class="feature" style="display:grid;grid-template-columns:55px 1fr;gap:12px;margin-bottom:14px">
      <div class="number">01</div>
      <div>
        <h3>Selecci&oacute;n y codificaci&oacute;n de prioridad</h3>
        <p class="small" style="margin-top:4px">Implementar la reducci&oacute;n determinista de ocho pulsadores de teclado a un c&oacute;digo binario natural de 3 bits (A2..A0) mediante el integrado SN74LS148, resolviendo pulsaciones simult&aacute;neas por orden de prioridad y adaptando las polaridades activas en bajo a niveles l&oacute;gicos positivos.</p>
      </div>
    </div>

    <div class="feature" style="display:grid;grid-template-columns:55px 1fr;gap:12px;margin-bottom:14px">
      <div class="number">02</div>
      <div>
        <h3>Validaci&oacute;n de cr&eacute;dito y cerrojo de direcci&oacute;n</h3>
        <p class="small" style="margin-top:4px">Integrar un biestable de memoria s&iacute;ncrono (SN74LS74A), multiplexado de sensores de inventario (SN74LS151) y registro de retenci&oacute;n de direcci&oacute;n (CD74HCT273/157) para bloquear solicitudes no autorizadas y evitar la conmutaci&oacute;n de canal durante el ciclo de giro del motor.</p>
      </div>
    </div>

    <div class="feature" style="display:grid;grid-template-columns:55px 1fr;gap:12px;margin-bottom:18px">
      <div class="number">03</div>
      <div>
        <h3>Despacho exclusivo, temporizaci&oacute;n y rearme</h3>
        <p class="small" style="margin-top:4px">Desarrollar la decodificaci&oacute;n de potencia (SN74LS138) con drivers MOSFET independientes y diodos flyback, temporizador astable TLC555 a 100,7 Hz con cascada 74LS163A (timeout de 2,56 s) y circuito de reinicio seguro por detecci&oacute;n de impacto en tolva o intervenci&oacute;n manual.</p>
      </div>
    </div>

    <div class="concept-frame" style="justify-content:space-between">
      <div class="pill"><b>FILTRADO RC</b><br/>Anti-rebote 22 ms</div><div class="arrow">&rarr;</div>
      <div class="pill"><b>74LS148</b><br/>Prioridad 8 a 3</div><div class="arrow">&rarr;</div>
      <div class="pill"><b>74LS151</b><br/>MUX existencias</div><div class="arrow">&rarr;</div>
      <div class="pill"><b>FSM &amp; CERROJO</b><br/>Retenci&oacute;n R2..R0</div><div class="arrow">&rarr;</div>
      <div class="pill"><b>74LS138</b><br/>DEMUX potencia</div>
    </div>
    <div class="folio"><span>Alcance / Objetivos del proyecto</span><span>04</span></div>
  </div>
</section>
"""

    p5 = """
<section class="page" id="p05">
  <div class="inner">
    <div class="page-head"><span>03 / Metodolog&iacute;a integrada</span><span>Ingenier&iacute;a de la Computaci&oacute;n &middot; valor adicional</span></div>
    <div class="overline">Optimizaci&oacute;n de la comunicaci&oacute;n t&eacute;cnica</div>
    <h1 class="serif" style="font-size:28pt">Dise&ntilde;ar tambi&eacute;n c&oacute;mo se explica.</h1>
    <div class="bar"></div>
    <p class="lead" style="margin-bottom:14px">El circuito l&oacute;gico constituye el objeto central del proyecto. La optimizaci&oacute;n sistem&aacute;tica de su documentaci&oacute;n es una iniciativa complementaria: aplicar competencias de Ingenier&iacute;a de la Computaci&oacute;n para estructurar, mantener, verificar y reproducir el conocimiento t&eacute;cnico.</p>
    
    <div class="concept-frame" style="margin:8px 0 18px;justify-content:space-between">
      <div class="pill" style="width:28%">An&aacute;lisis y<br/><b>verificaci&oacute;n t&eacute;cnica</b></div><div class="arrow">&rarr;</div>
      <div class="pill" style="width:28%">Estructura y<br/><b>representaci&oacute;n digital</b></div><div class="arrow">&rarr;</div>
      <div class="pill" style="width:28%">Publicaci&oacute;n<br/><b>reproducible</b></div>
    </div>

    <h3>Una ampliaci&oacute;n deliberada del alcance formativo</h3>
    <p style="margin-top:8px">Como iniciativa complementaria al desarrollo electr&oacute;nico, se propuso optimizar la forma en que se organiza, transmite y verifica la informaci&oacute;n t&eacute;cnica del proyecto. La decisi&oacute;n parte de una consideraci&oacute;n propia de la Ingenier&iacute;a de la Computaci&oacute;n: un resultado t&eacute;cnico adquiere mayor utilidad cuando su documentaci&oacute;n puede consultarse, comprobarse, mantenerse y reproducirse sin ambig&uuml;edad.</p>
    <p>Por ello, una vez formulado el contenido conforme a los requisitos de la c&aacute;tedra, se implement&oacute; un proceso editorial basado en descomposici&oacute;n modular, estructuraci&oacute;n sem&aacute;ntica de contenidos, maquetaci&oacute;n HTML/CSS, construcci&oacute;n de gr&aacute;ficos vectoriales SVG, control de versiones y verificaci&oacute;n automatizada de la publicaci&oacute;n.</p>

    <div class="col2" style="margin-top:16px;gap:12px">
      <div class="feature"><div class="overline" style="margin-bottom:4px">01 &middot; Arquitectura</div><h3>Informaci&oacute;n estructurada</h3><p class="small" style="margin-top:6px">Jerarqu&iacute;a sem&aacute;ntica un&iacute;voca entre requisitos docentes, deducciones booleanas, netlist, BOM consolidada y anexos.</p></div>
      <div class="feature"><div class="overline" style="margin-bottom:4px">02 &middot; Implementaci&oacute;n</div><h3>HTML5/CSS3 y gr&aacute;ficos SVG</h3><p class="small" style="margin-top:6px">Maquetaci&oacute;n editorial precisa en c&oacute;digo abierto, con diagramas vectoriales escalables derivados de la verdad del circuito.</p></div>
      <div class="feature"><div class="overline" style="margin-bottom:4px">03 &middot; Trazabilidad</div><h3>Control de versiones local</h3><p class="small" style="margin-top:6px">Trazabilidad hist&oacute;rica en Git de cada modificaci&oacute;n t&eacute;cnica, garantizando reproducibilidad y custodia estricta de datos.</p></div>
      <div class="feature"><div class="overline" style="margin-bottom:4px">04 &middot; Verificaci&oacute;n</div><h3>Control de calidad (QA)</h3><p class="small" style="margin-top:6px">Scripts de compilaci&oacute;n determinista, verificaci&oacute;n de tipograf&iacute;a Arial 12 pt e inspecci&oacute;n de l&iacute;mites de p&aacute;gina sin desbordamiento.</p></div>
    </div>

    <div class="sidebar" style="margin-top:16px">
      <b>Principio de evidencia y honestidad acad&eacute;mica</b>
      <p class="small" style="margin:6px 0 0">La calidad del resultado se juzga tanto por la fidelidad entre textos, ecuaciones y esquemas como por la accesibilidad visual, la trazabilidad de las fuentes y la consistencia del documento final, describiendo como realizadas &uacute;nicamente las actividades plenamente corroboradas.</p>
    </div>
    <div class="folio"><span>Metodolog&iacute;a / Competencias integradas</span><span>05</span></div>
  </div>
</section>
"""

    return [p1, p2, p3, p4, p5]
