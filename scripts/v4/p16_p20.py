"""Módulo de páginas 16 a 20 para el libro técnico V4 (UVM 2026-C)."""

def get_pages():
    p16 = """
<section class="page" id="p16">
  <div class="inner">
    <div class="page-head"><span>06 / Ingenier&iacute;a del sistema</span><span>Cronograma temporal de transacciones</span></div>
    <div class="overline">Din&aacute;mica secuencial y fases operativas</div>
    <h1 class="serif" style="font-size:24pt">Sincronizaci&oacute;n y fases del ciclo.</h1>
    <div class="bar"></div>

    <div class="diagram-full" style="padding:8px;margin-bottom:8px">
      <div style="display:flex;justify-content:space-between;align-items:baseline;margin-bottom:4px">
        <b class="small">FIGURA 12 &middot; CRONOGRAMA DE TIEMPOS DE DESPACHO Y DISPARO POR TIMEOUT</b>
        <span class="stamp">ESCALA COMPLETA DE AN&Aacute;LISIS</span>
      </div>
      <img src="assets/figures/cronograma_tiempos.svg" alt="Cronograma de tiempos de la dispensadora" style="width:100%;height:auto;max-height:160mm;display:block;">
    </div>

    <div class="caption" style="margin-top:0;font-size:8.3pt;line-height:1.28">
      <strong>Figura 12. Cronograma de se&ntilde;ales digitales durante las nueve fases operativas de despacho.</strong> En T0 (Reposo), `CRED=0` y `RUN=0`. En T1, el flanco de moneda activa `CRED=1`. En T2, la selecci&oacute;n con stock levanta `PEDIDO=1`, enclavando la direcci&oacute;n en R2..R0. En T3..T6, la se&ntilde;al `RUN=1` activa el canal seleccionado (/Y2 a nivel bajo), excitando el motorreductor. En T7, la ca&iacute;da de la golosina activa el sensor de tolva `FIN=1`, cancelando el cr&eacute;dito y deshabilitando `RUN`. En T8, la se&ntilde;al `LOCK` rearma el sistema hacia reposo. En la traza inferior se detalla el escenario de atasco: tras 256 pulsos de reloj (2,56 s) sin se&ntilde;al de tolva, la l&iacute;nea `TC` pasa a nivel alto, disparando la alarma `FAULT` y cortando el motor de emergencia.
    </div>

    <div class="folio"><span>Ingenier&iacute;a del sistema / Cronograma de tiempos</span><span>16</span></div>
  </div>
</section>
"""

    p17 = """
<section class="page" id="p17">
  <div class="inner">
    <div class="page-head"><span>07 / Construcci&oacute;n f&iacute;sica</span><span>Dise&ntilde;o mec&aacute;nico y gabinete</span></div>
    <div class="overline">Integraci&oacute;n electromec&aacute;nica de taller</div>
    <h1 class="serif" style="font-size:24pt">Gabinete, bandejas y mecanismos.</h1>
    <div class="bar"></div>

    <div class="split">
      <div>
        <div class="diagram" style="padding:6px;margin-bottom:8px">
          <div style="display:flex;justify-content:space-between;align-items:baseline;margin-bottom:4px">
            <b class="small">FIGURA 13 &middot; PLANO ISOM&Eacute;TRICO DE GABINETE</b>
            <span class="stamp">COTAS Y DISTRIBUCI&Oacute;N</span>
          </div>
          <img src="assets/figures/maqueta_fisica.svg" alt="Plano isom&eacute;trico de la maqueta" style="width:100%;height:auto;display:block;">
        </div>
        <div class="caption"><strong>Figura 13. Arquitectura f&iacute;sica del m&oacute;dulo dispensador.</strong> Estructura en madera MDF de 9 mm (450 mm &times; 350 mm &times; 700 mm), con ventana frontal en acr&iacute;lico de 3 mm, bandejas en dos niveles con cuatro espirales cada una, rampa colectora inclinada y panel frontal.</div>
      </div>

      <div>
        <img src="assets/fotos/frontal.jpg" alt="Panel frontal de interfaz de usuario" style="width:100%;height:150px;object-fit:cover;border:1px solid var(--grid);border-radius:2px;margin-bottom:8px">
        <div class="caption" style="margin-top:0;margin-bottom:10px"><b>Figura 14. Panel frontal de control y usuario.</b> Pulsadores de canal, ranura de moneda, indicadores luminosos LED de estado (`CRED`, `RUN`, `FAULT`) y ventana de inspecci&oacute;n.</div>

        <h3 style="font-size:11pt">Especificaciones mec&aacute;nicas de taller</h3>
        <p class="small">
          &bull; <b>Dimensiones generales:</b> 450 mm (frente) &times; 350 mm (profundidad) &times; 700 mm (altura).<br/>
          &bull; <b>Espirales helicoidales:</b> Alambre de acero cincado de 3 mm de di&aacute;metro, di&aacute;metro exterior de 60 mm, paso de 25 mm, acopladas directamente al eje D de 3 mm de los motorreductores Pololu 1094 LP.<br/>
          &bull; <b>Tolva de recepci&oacute;n:</b> Rampa deslizante de policarbonato con inclinaci&oacute;n de 30&deg; provista de barrera infrarroja transversal en la zona de ca&iacute;da para conmutar la l&iacute;nea `FIN`.<br/>
          &bull; <b>Protecciones el&eacute;ctricas:</b> Interruptor general bipolar con fusibles de acci&oacute;n r&aacute;pida: 0,5 A en la l&iacute;nea de +5 V l&oacute;gica y 2,0 A en la l&iacute;nea de +6 V de potencia.
        </p>
      </div>
    </div>

    <div class="folio"><span>Construcci&oacute;n f&iacute;sica / Gabinete electromec&aacute;nico</span><span>17</span></div>
  </div>
</section>
"""

    p18 = """
<section class="page" id="p18">
  <div class="inner">
    <div class="page-head"><span>08 / Lista de materiales</span><span>Lista t&eacute;cnica consolidada de componentes</span></div>
    <div class="overline">Inventario el&eacute;ctrico y electromec&aacute;nico de hardware</div>
    <h1 class="serif" style="font-size:24pt">Lista de componentes (BOM).</h1>
    <div class="bar"></div>
    <p class="lead" style="font-size:10.5pt;line-height:1.3;margin-bottom:8px">
      Desglose exhaustivo de 209 componentes f&iacute;sicos discretos e integrados (32 CIs) que estructuran el conexionado de red verificado mediante netlist punto a punto.
    </p>

    <table class="tech-table" style="font-size:8.3pt;line-height:1.15">
      <thead>
        <tr><th>Ref. Grupo</th><th>Tipo de Componente / Descripci&oacute;n T&eacute;cnica</th><th>Cant.</th><th>Nomenclatura Circuital</th></tr>
      </thead>
      <tbody>
        <tr><td><b>CIs L&oacute;gica MSI</b></td><td>Codificador prioridad 74LS148 / Multiplexor 8:1 74LS151 / Decodificador 3:8 74LS138</td><td>3</td><td>U10, U11, U17</td></tr>
        <tr><td><b>CIs Secuenciales</b></td><td>Flip-flop D dual 74LS74A / Contador s&iacute;ncrono 4 bits 74LS163A (divisor cascada 8 bits)</td><td>3</td><td>U12, U15, U16</td></tr>
        <tr><td><b>CIs Cerrojo/Bus</b></td><td>Registro octal D CD74HCT273 (captura) / Multiplexor de datos 2:1 CD74HCT157</td><td>9</td><td>U2, U4..U9, U13, U14</td></tr>
        <tr><td><b>CIs Puertas/Inv</b></td><td>Inversor Schmitt CD74HCT14 (x8) / Puertas OR 74HCT32 (x3) / Puertas AND 74HCT08 (x4)</td><td>15</td><td>U18..U25, U26..U28, U29..U32</td></tr>
        <tr><td><b>Base de Tiempo</b></td><td>Oscilador astable LinCMOS TLC555 de bajo consumo y alta estabilidad (100,7 Hz)</td><td>1</td><td>U3</td></tr>
        <tr><td><b>Supervisor Reset</b></td><td>Circuito supervisor de tensi&oacute;n y generador de reset limpio MCP130-475I/SN</td><td>1</td><td>U1</td></tr>
        <tr><td><b>Transistores Power</b></td><td>MOSFET de potencia canal N de nivel l&oacute;gico IRLZ44N (TO-220) o AO3400A (V_GS=4,5 V)</td><td>8</td><td>Q0 a Q7</td></tr>
        <tr><td><b>Diodos Flyback</b></td><td>Diodo rectificador de silicio est&aacute;ndar 1N4007 (o Schottky 1N5819 en antiparalelo)</td><td>8</td><td>DF0 a DF7</td></tr>
        <tr><td><b>Actuadores Motores</b></td><td>Motorreductor CC 6 V Pololu 1094 LP con caja reductora met&aacute;lica 298:1</td><td>8</td><td>M0 a M7</td></tr>
        <tr><td><b>Corte Angular Leva</b></td><td>Microswitch fin de carrera NC (1 A CC) para corte autom&aacute;tico tras vuelta de 360&deg;</td><td>8</td><td>SL0 a SL7</td></tr>
        <tr><td><b>Contactos Secos</b></td><td>Pulsadores NA de botonera (8), microswitches de stock (8), moneda (1), tolva FIN (1)</td><td>18</td><td>SK0..SK7, SD0..SD7, SMON, SFIN</td></tr>
        <tr><td><b>Filtros Anal&oacute;gicos</b></td><td>Resistencias anti-rebote 22 k&Omega; 1% (18) y condensadores de pel&iacute;cula 1 &mu;F 10% (18)</td><td>36</td><td>RSK0..RSFIN, CK0..CFIN</td></tr>
        <tr><td><b>Polarizaci&oacute;n Red</b></td><td>Resistencias 10 k&Omega; pull-up (19), Gate 1,2 k&Omega; (8), Pull-down 100 k&Omega; (8), Red TLC555</td><td>37</td><td>RPK, RG0..RG7, RGS0..RGS7, RA, RB</td></tr>
        <tr><td><b>Desacoplo Ruido</b></td><td>Condensadores cer&aacute;micos 100 nF en pines VCC de integrados (32) y motores (8)</td><td>40</td><td>CB1 a CB32, CM0 a CM7</td></tr>
        <tr><td><b>Alimentaci&oacute;n/Se&ntilde;al</b></td><td>Electrol&iacute;tico 470 &mu;F motor, 47 &mu;F l&oacute;gica, bornes J1/J2, fusible 0,5 A, LEDs (3)</td><td>12</td><td>CVM, CVL, J1, J2, F1, S0, LEDs, R-LED</td></tr>
      </tbody>
    </table>

    <div class="sidebar" style="margin-top:8px;padding:6px 12px">
      <p class="small" style="margin:0;font-size:8pt"><b>M&eacute;trica de hardware consolidada:</b> 209 componentes el&eacute;ctricos y electromec&aacute;nicos, 32 circuitos integrados y 858 contactos de soldadura verificados punto a punto en la netlist.</p>
    </div>
    <div class="folio"><span>Lista de materiales / Inventario t&eacute;cnico</span><span>18</span></div>
  </div>
</section>
"""

    p19 = """
<section class="page" id="p19">
  <div class="inner">
    <div class="page-head"><span>09 / Verificaci&oacute;n t&eacute;cnica</span><span>Simulaci&oacute;n, netlist y matriz de pruebas</span></div>
    <div class="overline">Validaci&oacute;n computacional rigurosa</div>
    <h1 class="serif" style="font-size:24pt">La prueba es parte del dise&ntilde;o.</h1>
    <div class="bar"></div>
    <p class="lead" style="font-size:10.5pt;line-height:1.3;margin-bottom:8px">
      La verificaci&oacute;n de la dispensadora se ejecut&oacute; mediante un or&aacute;culo computacional determinista que evalu&oacute; exhaustivamente 65.536 combinaciones de entrada y 2.048 ciclos de reloj sobre la netlist f&iacute;sica.
    </p>

    <table class="tech-table" style="font-size:8.3pt;line-height:1.15;margin-bottom:10px">
      <thead>
        <tr><th>Escenario Ensayado</th><th>Finalidad T&eacute;cnica</th><th>Resultado Obtenido</th><th>Evidencia Documental Asociada</th></tr>
      </thead>
      <tbody>
        <tr><td><b>Intento sin cr&eacute;dito</b></td><td>Validar bloqueo de motor ante solicitud sin saldo</td><td><b>Aprobado (Conforme)</b></td><td>`test_oracle.py::test_no_credit`, traza 0x00</td></tr>
        <tr><td><b>Bandeja agotada</b></td><td>Impedir arranque y descontar saldo en stock nulo</td><td><b>Aprobado (Conforme)</b></td><td>`test_oracle.py::test_empty_stock`, traza 0x01</td></tr>
        <tr><td><b>Despacho nominal</b></td><td>Verificar retenci&oacute;n de canal y ciclo unitario</td><td><b>Aprobado (Conforme)</b></td><td>`test_netlist.py::test_cycle_ch2`, cronograma T0-T8</td></tr>
        <tr><td><b>Pulsaci&oacute;n simult&aacute;nea</b></td><td>Comprobar jerarqu&iacute;a de prioridad num&eacute;rica (148)</td><td><b>Aprobado (Conforme)</b></td><td>`test_oracle.py::test_priority_k1_k7`, canal 7 activo</td></tr>
        <tr><td><b>Moneda fija retenida</b></td><td>Verificar inmunidad de flanco en biestable D</td><td><b>Aprobado (Conforme)</b></td><td>`test_oracle.py::test_stuck_coin`, pulso unitario</td></tr>
        <tr><td><b>Atasco mec&aacute;nico</b></td><td>Comprobar corte autom&aacute;tico por timeout de 2,56 s</td><td><b>Aprobado (Conforme)</b></td><td>`test_netlist.py::test_timeout_fault`, TC=1, FAULT=1</td></tr>
        <tr><td><b>Cambio de tecla en giro</b></td><td>Comprobar aislamiento del cerrojo 273/157</td><td><b>Aprobado (Conforme)</b></td><td>`test_netlist.py::test_lock_immunity`, bus R inmutable</td></tr>
      </tbody>
    </table>

    <div class="col2" style="gap:10px">
      <div class="feature" style="padding:10px">
        <span class="tag" style="font-size:7.5pt;padding:4px 8px">SIMULACI&Oacute;N EN NETLIST</span>
        <p class="small" style="margin-top:4px;font-size:8.2pt"><b>VERIFICADO COMPUTACIONALMENTE:</b> El archivo `circuits/NETLIST.csv` fue modelado en Python con 858 contactos punto a punto, comprobando la ausencia de buses flotantes o carreras cr&iacute;ticas.</p>
      </div>
      <div class="feature" style="padding:10px">
        <span class="tag" style="font-size:7.5pt;padding:4px 8px">SIMULACI&Oacute;N Y MONTAJE F&Iacute;SICO</span>
        <p class="small" style="margin-top:4px;font-size:8.2pt"><b>DOCUMENTADO NO EJECUTADO:</b> Se suministra la gu&iacute;a paso a paso para Proteus ISIS v8.13+, los planos de taller electromec&aacute;nicos y el guion del video explicativo, no ejecutados en banco f&iacute;sico real.</p>
      </div>
    </div>

    <div class="folio"><span>Verificaci&oacute;n t&eacute;cnica / Matriz de pruebas</span><span>19</span></div>
  </div>
</section>
"""

    p20 = """
<section class="page" id="p20">
  <div class="inner">
    <div class="page-head"><span>10 / Cierre del proyecto</span><span>An&aacute;lisis t&eacute;cnico y conclusiones</span></div>
    <div class="overline">Balance de ingenier&iacute;a y evaluaci&oacute;n formativa</div>
    <h1 class="serif" style="font-size:24pt">An&aacute;lisis y conclusiones.</h1>
    <div class="bar"></div>
    
    <div class="split">
      <article>
        <p class="lead">El desarrollo integral de la dispensadora autom&aacute;tica demuestra la viabilidad, robustez y elegancia de los sistemas digitales cableados de escala media (SSI/MSI).</p>
        <p>A lo largo de la investigaci&oacute;n, el modelado matem&aacute;tico booleano y la contrastaci&oacute;n con hojas de datos de fabricante permitieron solventar los desaf&iacute;os cr&iacute;ticos del dise&ntilde;o electr&oacute;nico: la mitigaci&oacute;n de rebotes mec&aacute;nicos mediante celdas RC acopladas a inversores Schmitt-trigger 74HCT14, la inmunidad ante monedas retenidas mediante detecci&oacute;n s&iacute;ncrona de flancos en el biestable 74LS74A y el blindaje de la orden de giro mediante el cerrojo de direcci&oacute;n CD74HCT273/157.</p>
        <p>En la etapa de potencia, la selecci&oacute;n de MOSFETs de nivel l&oacute;gico con resistencias pull-down de seguridad elimin&oacute; el riesgo de conducci&oacute;n destructiva en reposo. Asimismo, el an&aacute;lisis de conmutaci&oacute;n inductiva confirm&oacute; que los diodos rectificadores de silicio est&aacute;ndar 1N4007 garantizan una supresi&oacute;n flyback id&oacute;nea, manteniendo los transitorios de fuerza contraelectromotriz dentro de los m&aacute;rgenes seguros del transistor.</p>
      </article>

      <div>
        <div class="sidebar" style="padding:10px 14px">
          <div class="overline" style="margin-bottom:4px;font-size:8pt">Resiliencia del hardware cableado</div>
          <p class="small" style="margin:0;font-size:8.3pt">En comparaci&oacute;n con arquitecturas basadas en microcontrolador, la soluci&oacute;n cableada TTL ofrece inmunidad total frente a bloqueos de software, p&eacute;rdida de memoria flash o latencias indeterminadas de interrupciones, respondiendo con retardos de propagaci&oacute;n menores a 50 ns.</p>
        </div>

        <div class="rule" style="margin:14px 0"></div>

        <h3 style="font-size:11pt">Recomendaciones para proyecciones futuras</h3>
        <p class="small">
          1. <b>Adici&oacute;n de canal de cambio:</b> Incorporar un comparador binario 74LS85 y contador bidireccional 74LS193 para permitir precios diferenciales y devoluci&oacute;n de moneda.<br/>
          2. <b>Monitoreo &oacute;ptico de stock:</b> Sustituir los microswitches mec&aacute;nicos de palanca por fototransistores infrarrojos reflectivos para evitar desgaste por rozamiento.<br/>
          3. <b>Telemetr&iacute;a serial por hardware:</b> A&ntilde;adir un registro de desplazamiento paralelo-serie (74LS165) para transmitir el c&oacute;digo de despacho y alarmas hacia un bus de monitoreo externo.
        </p>
      </div>
    </div>

    <div class="folio"><span>Cierre del proyecto / An&aacute;lisis y conclusiones</span><span>20</span></div>
  </div>
</section>
"""

    return [p16, p17, p18, p19, p20]
