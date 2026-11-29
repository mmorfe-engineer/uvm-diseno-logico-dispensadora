"""Módulo de páginas 01 a 05 (Portada, Índice, Introducción, Objetivos, Metodología) para V4 Reorientado."""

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
    <h1 style="font-size:18pt;line-height:1.2;margin-top:32mm;letter-spacing:-0.015em;text-transform:uppercase;color:#ffffff;font-family:Arial,Helvetica,sans-serif;font-weight:bold">
      Dise&ntilde;o, implementaci&oacute;n y verificaci&oacute;n de una dispensadora autom&aacute;tica de ocho golosinas mediante circuitos l&oacute;gicos combinacionales y secuenciales TTL
    </h1>
    <div class="bar" style="margin:12px 0 16px"></div>
    <p class="subtitle" style="font-size:11pt;line-height:1.3;color:#c0dedf;margin:0">
      Dise&ntilde;o l&oacute;gico, control combinacional y secuencial, validaci&oacute;n s&iacute;ncrona de cr&eacute;dito y disponibilidad, y decodificaci&oacute;n de potencia mediante circuitos integrados de peque&ntilde;a y mediana escala (SSI/MSI)
    </p>
    <p style="font-size:8.5pt;color:#8cc0c6;margin-top:16px;letter-spacing:.08em;font-weight:bold">
      CUADERNO DE INGENIER&Iacute;A &middot; EDICI&Oacute;N ACAD&Eacute;MICA DEFINITIVA V4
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
      Publicaci&oacute;n t&eacute;cnico-acad&eacute;mica integral de la asignatura Dise&ntilde;o L&oacute;gico I, organizada conforme al pliego docente y al anteproyecto original en 18 cap&iacute;tulos y 4 anexos especializados.
    </p>
    
    <div class="toc-grid">
      <div>
        <ul class="toc-list">
          <li><span><b>01</b> Introducci&oacute;n <small>Contexto y planteamiento del problema</small></span><span class="toc-page">03</span></li>
          <li><span><b>02</b> Objetivos de investigaci&oacute;n <small>Objetivo general y espec&iacute;ficos can&oacute;nicos</small></span><span class="toc-page">04</span></li>
          <li><span><b>03</b> Metodolog&iacute;a integrada <small>Aporte disciplinar en computaci&oacute;n</small></span><span class="toc-page">05</span></li>
          <li><span><b>04</b> Marco te&oacute;rico I <small>L&oacute;gica combinacional SSI/MSI (148/151/138)</small></span><span class="toc-page">06</span></li>
          <li><span><b>05</b> Marco te&oacute;rico II <small>L&oacute;gica secuencial, memoria y tiempo (7474/555)</small></span><span class="toc-page">07</span></li>
          <li><span><b>06</b> Marco te&oacute;rico III <small>Familias l&oacute;gicas (LS vs HCT) y potencia</small></span><span class="toc-page">08</span></li>
          <li><span><b>07</b> Desarrollo de c&aacute;tedra I <small>Deducci&oacute;n booleana y mapas de Karnaugh</small></span><span class="toc-page">09</span></li>
          <li><span><b>08</b> Desarrollo de c&aacute;tedra II <small>L&oacute;gica de control: HAB = SEL_VAL &middot; CRED &middot; DISP_SEL</small></span><span class="toc-page">10</span></li>
          <li><span><b>09</b> Arquitectura general <small>L&aacute;mina t&eacute;cnica de los 7 bloques funcionales</small></span><span class="toc-page">11</span></li>
          <li><span><b>10</b> Bloques 1, 2 y 3 <small>Filtrado RC, prioridad 74LS148 y MUX 74LS151</small></span><span class="toc-page">12</span></li>
          <li><span><b>11</b> Bloques 4 y 5 <small>Cr&eacute;dito 74LS74A y retenci&oacute;n s&iacute;ncrona 273/157</small></span><span class="toc-page">13</span></li>
          <li><span><b>12</b> Bloque 6 <small>Control secuencial y aut&oacute;mata FSM Moore</small></span><span class="toc-page">14</span></li>
        </ul>
      </div>

      <div>
        <ul class="toc-list">
          <li><span><b>13</b> Bloque 7 <small>Etapa de potencia y conmutaci&oacute;n inductiva</small></span><span class="toc-page">15</span></li>
          <li><span><b>14</b> Cronograma temporal <small>Din&aacute;mica y sincronizaci&oacute;n de 9 fases</small></span><span class="toc-page">16</span></li>
          <li><span><b>15</b> Dise&ntilde;o mec&aacute;nico y gabinete <small>Estructura f&iacute;sica y distribuci&oacute;n de canales</small></span><span class="toc-page">17</span></li>
          <li><span><b>16</b> Resumen de pruebas <small>Verificaci&oacute;n y matriz de ensayos reproducibles</small></span><span class="toc-page">18</span></li>
          <li><span><b>17</b> An&aacute;lisis y conclusiones <small>Balance formativo y resiliencia de hardware</small></span><span class="toc-page">19</span></li>
          <li><span><b>18</b> Referencias bibliogr&aacute;ficas <small>Fuentes acad&eacute;micas seg&uacute;n normas APA 7</small></span><span class="toc-page">20</span></li>
          <li><span><b>19</b> Anexo A &middot; Lista de materiales <small>BOM t&eacute;cnica: 209 componentes y 32 CIs</small></span><span class="toc-page">21</span></li>
          <li><span><b>20</b> Anexo B &middot; Pinouts de CIs <small>Distribuci&oacute;n de pines DIP de la serie 74LS</small></span><span class="toc-page">22</span></li>
          <li><span><b>21</b> Anexo C.1 &middot; ASCII 1 y 2 <small>Arquitectura general y flujo de control l&oacute;gico</small></span><span class="toc-page">23</span></li>
          <li><span><b>22</b> Anexo C.2 &middot; ASCII 3 y 4 <small>Aut&oacute;mata FSM y etapa de potencia con flyback</small></span><span class="toc-page">24</span></li>
          <li><span><b>23</b> Anexo C.3 &middot; ASCII 5 <small>Matriz de interconexi&oacute;n y ruteo de buses</small></span><span class="toc-page">25</span></li>
          <li><span><b>24</b> Anexo D &middot; Banco de pruebas <small>Protocolo de laboratorio y vectores de ensayo</small></span><span class="toc-page">26</span></li>
        </ul>
      </div>
    </div>

    <div style="background:#e8f0f1;padding:10px 14px;margin-top:16px;border-left:4px solid var(--teal)">
      <div class="overline" style="margin:0 0 3px;font-size:8pt">Marco de referencia curricular</div>
      <p class="small" style="margin:0;font-size:8.3pt;line-height:1.25">
        El presente volumen constituye el informe t&eacute;cnico final de la asignatura Dise&ntilde;o L&oacute;gico I. Todos los desarrollos combinacionales y secuenciales corresponden al problema can&oacute;nico formulado en el anteproyecto docente, demostrando el aprendizaje te&oacute;rico, matem&aacute;tico y circuital exigido por la c&aacute;tedra.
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
    <div class="overline">Contexto acad&eacute;mico y problema de ingenier&iacute;a</div>
    <h1 class="serif" style="font-size:26pt">Ingenier&iacute;a l&oacute;gica<br/>determinista.</h1>
    <div class="bar"></div>
    <div class="split">
      <article>
        <p class="lead">El dise&ntilde;o digital constituye el puente formal entre la deducci&oacute;n matem&aacute;tica del &aacute;lgebra de Boole y el comportamiento determinista de un circuito f&iacute;sico en hardware.</p>
        <p>El dise&ntilde;o y evaluaci&oacute;n de una dispensadora autom&aacute;tica de ocho golosinas comerciales mediante circuitos l&oacute;gicos TTL representa un problema formativo medular en la carrera de Ingenier&iacute;a de la Computaci&oacute;n. En ausencia deliberada de microcontroladores o software embebido, toda la toma de decisiones descansa en la interconexi&oacute;n exacta de circuitos integrados combinacionales y secuenciales de peque&ntilde;a y mediana escala (SSI/MSI).</p>
        <p>El sistema debe gestionar m&uacute;ltiples eventos del mundo real: monedas depositadas en la ranura, pulsaciones de teclas por el usuario, bandejas con inventario agotado y la activaci&oacute;n de actuadores electromec&aacute;nicos de despacho. Cada transacci&oacute;n debe ser unitaria, excluyente y segura.</p>
        <p>Para abordar el problema con rigor cient&iacute;fico, este informe documenta la s&iacute;ntesis booleana de los siete bloques del sistema, contrastando el modelo matem&aacute;tico con el comportamiento de los circuitos integrados can&oacute;nicos (74LS148, 74LS151, 74LS74, compuertas y 74LS138) y delimitando objetivamente los niveles de verificaci&oacute;n mediante simulaci&oacute;n digital y pruebas computacionales.</p>
      </article>
      <div>
        <img src="assets/fotos/maquina.jpg" alt="M&aacute;quina expendedora autom&aacute;tica en entorno real" style="width:100%;height:190px;object-fit:cover;border:1px solid var(--grid);border-radius:2px;">
        <div class="caption"><strong>Figura 1. Sistema electromec&aacute;nico de dispensaci&oacute;n autom&aacute;tica.</strong> Configuraci&oacute;n de gabinete comercial con bandejas en dos niveles, espirales helicoidales y tolva receptora. El circuito l&oacute;gico dise&ntilde;ado en este trabajo gobierna ocho canales independientes mediante compuertas TTL y etapas de potencia MOSFET con supresi&oacute;n flyback. Fotograf&iacute;a documental (Unsplash/CC).</div>
        <div class="rule" style="margin:14px 0"></div>
        <p class="small"><b>Acoplamiento el&eacute;ctrico:</b> La l&oacute;gica digital a baja potencia (+5 V TTL) toma decisiones r&aacute;pidas (&lt;50 ns) y gobierna cargas inductivas de alta corriente (motores de 6 V CC), exigiendo aislamiento y diodos de protecci&oacute;n.</p>
      </div>
    </div>
    <div class="folio"><span>Planteamiento / Introducci&oacute;n al sistema</span><span>03</span></div>
  </div>
</section>
"""

    p4 = """
<section class="page" id="p04">
  <div class="inner">
    <div class="page-head"><span>02 / Prop&oacute;sito</span><span>Objetivos de investigaci&oacute;n</span></div>
    <div class="overline">Formulaci&oacute;n can&oacute;nica del anteproyecto original</div>
    <h1 class="serif" style="font-size:26pt">Objetivos de ingenier&iacute;a.</h1>
    <div class="bar"></div>
    <div class="chapter-intro" style="margin-bottom:16px;padding:14px 16px">
      <div class="overline" style="color:#80c6c7;font-size:8pt;margin-bottom:4px">Objetivo general (Literal del Anteproyecto)</div>
      <p style="font-size:11.5pt;line-height:1.35;margin:0;font-style:italic">
        &laquo;Dise&ntilde;ar y evaluar mediante simulaci&oacute;n en Proteus ISIS una dispensadora autom&aacute;tica de ocho golosinas que codifique la selecci&oacute;n, memorice el cr&eacute;dito, compruebe la disponibilidad y habilite un solo canal de despacho mediante circuitos combinacionales y secuenciales, sin microcontrolador.&raquo;
      </p>
    </div>
    
    <div class="feature" style="display:grid;grid-template-columns:50px 1fr;gap:12px;margin-bottom:12px;padding:10px 12px">
      <div class="number" style="font-size:32pt">01</div>
      <div>
        <h3 style="font-size:11.5pt">Objetivo espec&iacute;fico 1 &middot; Codificaci&oacute;n y prioridad</h3>
        <p class="small" style="margin-top:3px;font-style:italic">
          &laquo;Codificar las ocho entradas activas en bajo B0&ndash;B7 con el 74LS148 y verificar los ocho c&oacute;digos binarios de selecci&oacute;n, la ausencia de selecci&oacute;n y la prioridad ante pulsaciones simult&aacute;neas.&raquo;
        </p>
      </div>
    </div>

    <div class="feature" style="display:grid;grid-template-columns:50px 1fr;gap:12px;margin-bottom:12px;padding:10px 12px">
      <div class="number" style="font-size:32pt">02</div>
      <div>
        <h3 style="font-size:11.5pt">Objetivo espec&iacute;fico 2 &middot; Memoria de cr&eacute;dito, disponibilidad y control</h3>
        <p class="small" style="margin-top:3px;font-style:italic">
          &laquo;Implementar el registro de cr&eacute;dito con el 74LS74, consultar D0&ndash;D7 con el 74LS151 y comprobar mediante tabla de verdad que HAB solo sea 1 cuando SEL_VAL, CRED y DISP_SEL sean 1.&raquo;
        </p>
      </div>
    </div>

    <div class="feature" style="display:grid;grid-template-columns:50px 1fr;gap:12px;margin-bottom:14px;padding:10px 12px">
      <div class="number" style="font-size:32pt">03</div>
      <div>
        <h3 style="font-size:11.5pt">Objetivo espec&iacute;fico 3 &middot; Decodificaci&oacute;n, actuadores y reinicio</h3>
        <p class="small" style="margin-top:3px;font-style:italic">
          &laquo;Decodificar la selecci&oacute;n con el 74LS138 y verificar en ocho casos autorizados la activaci&oacute;n exclusiva de Y0&ndash;Y7, la intervenci&oacute;n de los controladores de potencia y el borrado del cr&eacute;dito mediante FIN/RESET.&raquo;
        </p>
      </div>
    </div>

    <div class="concept-frame" style="justify-content:space-between;padding:10px">
      <div class="pill" style="padding:8px 6px;font-size:8.5pt"><b>BOTONES B0..B7</b><br/>Entradas activas en 0</div><div class="arrow">&rarr;</div>
      <div class="pill" style="padding:8px 6px;font-size:8.5pt"><b>74LS148</b><br/>Prioridad 8 a 3</div><div class="arrow">&rarr;</div>
      <div class="pill" style="padding:8px 6px;font-size:8.5pt"><b>74LS151</b><br/>MUX stock D0..D7</div><div class="arrow">&rarr;</div>
      <div class="pill" style="padding:8px 6px;font-size:8.5pt"><b>CONTROL AND</b><br/>HAB = SEL&middot;CRED&middot;DISP</div><div class="arrow">&rarr;</div>
      <div class="pill" style="padding:8px 6px;font-size:8.5pt"><b>74LS138</b><br/>DEMUX Y0..Y7</div>
    </div>
    <div class="folio"><span>Alcance / Objetivos del proyecto</span><span>04</span></div>
  </div>
</section>
"""

    p5 = """
<section class="page" id="p05">
  <div class="inner">
    <div class="page-head"><span>03 / Metodolog&iacute;a integrada</span><span>Ingenier&iacute;a de la Computaci&oacute;n &middot; aporte disciplinar</span></div>
    <div class="overline">Soporte metodol&oacute;gico y comunicaci&oacute;n t&eacute;cnica</div>
    <h1 class="serif" style="font-size:24pt">Aporte complementario en computaci&oacute;n.</h1>
    <div class="bar"></div>
    <p class="lead" style="margin-bottom:12px">El circuito l&oacute;gico digital constituye el n&uacute;cleo acad&eacute;mico de este trabajo. Como valor a&ntilde;adido desde el &aacute;rea de Ingenier&iacute;a de la Computaci&oacute;n, se desarroll&oacute; un marco reproducible para la estructuraci&oacute;n, representaci&oacute;n y comprobaci&oacute;n rigurosa del proyecto.</p>
    
    <div class="concept-frame" style="margin:6px 0 14px;justify-content:space-between;padding:8px 12px">
      <div class="pill" style="width:30%;padding:8px">1. Dise&ntilde;o l&oacute;gico y<br/><b>verificaci&oacute;n electr&oacute;nica</b></div><div class="arrow">&rarr;</div>
      <div class="pill" style="width:30%;padding:8px">2. Modelado formal y<br/><b>simulaci&oacute;n computacional</b></div><div class="arrow">&rarr;</div>
      <div class="pill" style="width:30%;padding:8px">3. Documentaci&oacute;n y<br/><b>publicaci&oacute;n reproducible</b></div>
    </div>

    <h3 style="font-size:12pt">Secuencia de aplicaci&oacute;n metodol&oacute;gica</h3>
    <p style="margin-top:6px">En primer t&eacute;rmino se formul&oacute;, resolvi&oacute; matem&aacute;ticamente y valid&oacute; el dise&ntilde;o de hardware en estricto apego al pliego de Dise&ntilde;o L&oacute;gico I. Posteriormente, se integraron t&eacute;cnicas computacionales para asegurar la trazabilidad y la calidad documental de la entrega:</p>

    <div class="col2" style="margin-top:12px;gap:10px">
      <div class="feature" style="padding:10px"><div class="overline" style="margin-bottom:2px;font-size:7.5pt">01 &middot; Arquitectura de Informaci&oacute;n</div><h3 style="font-size:10.5pt">Estructura sem&aacute;ntica</h3><p class="small" style="margin-top:4px;font-size:8.3pt">Organizaci&oacute;n un&iacute;voca de deducciones algebraicas, netlist f&iacute;sica, inventario de componentes y bancos de prueba.</p></div>
      <div class="feature" style="padding:10px"><div class="overline" style="margin-bottom:2px;font-size:7.5pt">02 &middot; Tecnolog&iacute;as Abiertas</div><h3 style="font-size:10.5pt">HTML5, CSS3 y gr&aacute;ficos SVG</h3><p class="small" style="margin-top:4px;font-size:8.3pt">Maquetaci&oacute;n precisa sin software privativo y diagramas vectoriales escalables derivados de la verdad l&oacute;gica del circuito.</p></div>
      <div class="feature" style="padding:10px"><div class="overline" style="margin-bottom:2px;font-size:7.5pt">03 &middot; Trazabilidad Continua</div><h3 style="font-size:10.5pt">Control de versiones con Git</h3><p class="small" style="margin-top:4px;font-size:8.3pt">Registro hist&oacute;rico inmutable de cada modificaci&oacute;n circuital y documental en repositorio local, garantizando custodia de datos.</p></div>
      <div class="feature" style="padding:10px"><div class="overline" style="margin-bottom:2px;font-size:7.5pt">04 &middot; Verificaci&oacute;n Automatizada</div><h3 style="font-size:10.5pt">Scripts de prueba deterministas</h3><p class="small" style="margin-top:4px;font-size:8.3pt">Programas de comprobaci&oacute;n exhaustiva de tablas de verdad, comprobaci&oacute;n de netlist y control de calidad tipogr&aacute;fico.</p></div>
    </div>

    <div class="sidebar" style="margin-top:12px;padding:8px 12px">
      <b class="small" style="font-size:8.5pt">L&iacute;mites del aporte disciplinar</b>
      <p class="small" style="margin:4px 0 0;font-size:8pt">Estas competencias en computaci&oacute;n representan una optimizaci&oacute;n instrumental del informe final; no sustituyen ni desplazan el n&uacute;cleo de estudio de Dise&ntilde;o L&oacute;gico, el cual se sustenta en el an&aacute;lisis de compuertas, circuitos combinacionales, registros secuenciales y diagramas de tiempo.</p>
    </div>
    <div class="folio"><span>Metodolog&iacute;a / Aporte disciplinar</span><span>05</span></div>
  </div>
</section>
"""

    return [p1, p2, p3, p4, p5]
