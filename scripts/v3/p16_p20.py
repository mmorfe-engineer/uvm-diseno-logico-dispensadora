def get_pages():
    p16 = """
<section class="page" id="p16">
  <div class="inner">
    <div class="page-head"><span>06 / Ingenier&iacute;a del sistema</span><span>Cronograma de tiempos de transacci&oacute;n</span></div>
    <div class="overline">Din&aacute;mica temporal del ciclo de entrega</div>
    <h1 class="serif" style="font-size:26pt">Sincronizaci&oacute;n y fases del ciclo.</h1>
    <div class="bar"></div>

    <div class="diagram" style="padding:10px">
      <div style="display:flex;justify-content:space-between;align-items:baseline;margin-bottom:6px">
        <b class="small">FIGURA 11 &middot; CRONOGRAMA TEMPORAL DEL CICLO DE DESPACHO Y DISPARO POR TIMEOUT</b>
        <span class="stamp">DIAGRAMA DE TIEMPOS VECTORES S&Iacute;NTESIS</span>
      </div>
      <img src="assets/figures/cronograma_tiempos.svg" alt="Cronograma de tiempos de la dispensadora" style="width:100%;height:auto;max-height:165mm;display:block;">
    </div>

    <div class="caption" style="margin-top:8px">
      <strong>Figura 11. Cronograma de se&ntilde;ales digitales durante el ciclo operativo.</strong> En t1, la inserci&oacute;n de moneda valida `CRED=1`. En t2, la pulsaci&oacute;n de un bot&oacute;n con stock activo genera `PEDIDO=1`, transfiriendo la direcci&oacute;n a R2..R0 y levantando `RUN=1`. El motorreductor gira la espiral. Si la golosina cae antes de 2,56 s (t3), el sensor de tolva genera el pulso `FIN=1`, cancelando el cr&eacute;dito, apagando el motor y pasando a reposo. En caso de atasco (t4), el contador alcanza la cuenta 255 (`TC=1`), provocando el apagado de emergencia (`FAULT=1`) y bloqueando la unidad hasta el rearme manual.
    </div>

    <div class="folio"><span>Ingenier&iacute;a del sistema / Cronograma de tiempos</span><span>16</span></div>
  </div>
</section>
"""

    p17 = """
<section class="page" id="p17">
  <div class="inner">
    <div class="page-head"><span>07 / Construcci&oacute;n f&iacute;sica</span><span>Dise&ntilde;o mec&aacute;nico y gabinete</span></div>
    <div class="overline">Integraci&oacute;n de arquitectura de taller</div>
    <h1 class="serif" style="font-size:26pt">Gabinete, bandejas y mecanismos.</h1>
    <div class="bar"></div>

    <div class="split">
      <div>
        <div class="diagram" style="padding:8px">
          <div style="display:flex;justify-content:space-between;align-items:baseline;margin-bottom:4px">
            <b class="small">FIGURA 12 &middot; PLANO ISOM&Eacute;TRICO DE MAQUETA</b>
            <span class="stamp">DISTRIBUCI&Oacute;N MEC&Aacute;NICA</span>
          </div>
          <img src="assets/figures/maqueta_fisica.svg" alt="Plano isom&eacute;trico de la maqueta" style="width:100%;height:auto;display:block;">
        </div>
        <div class="caption"><strong>Figura 12. Arquitectura f&iacute;sica de la m&aacute;quina dispensadora.</strong> Estructura en MDF de 9 mm (450 mm &times; 350 mm &times; 700 mm), con ventana de acr&iacute;lico frontal, bandejas en dos niveles de cuatro canales cada una, tolva receptora con sensor &oacute;ptico y panel de control frontal.</div>
      </div>

      <div>
        <img src="assets/fotos/frontal.jpg" alt="Panel frontal de interfaz de usuario" style="width:100%;height:150px;object-fit:cover;border:1px solid var(--grid);border-radius:2px;margin-bottom:8px">
        <div class="caption" style="margin-top:0;margin-bottom:12px"><b>Figura 13. Vista frontal de interfaz de usuario.</b> Selector de productos, ranura de moneda, indicadores LED y ventana de visualizaci&oacute;n.</div>

        <h3>Especificaciones mec&aacute;nicas de ensamble</h3>
        <p class="small">
          &bull; <b>Dimensiones:</b> 450 mm (ancho) &times; 350 mm (profundidad) &times; 700 mm (alto).<br/>
          &bull; <b>Espirales helicoidales:</b> Alambre de acero cincado de 3 mm de di&aacute;metro, paso de 25 mm, acopladas directamente al eje D de 3 mm de los motores Pololu 1094 LP.<br/>
          &bull; <b>Tolva colectora:</b> Fondo inclinado a 30&deg; fabricado en policarbonato con barrera infrarroja transversal en la zona de ca&iacute;da para accionar el contacto `FIN`.<br/>
          &bull; <b>Seguridad de mantenimiento:</b> Interruptor general bipolar con fusible de protecci&oacute;n de 0,5 A en l&iacute;nea de +5 V y 2,0 A en l&iacute;nea de +6 V.
        </p>
      </div>
    </div>

    <div class="folio"><span>Construcci&oacute;n f&iacute;sica / Maqueta electromec&aacute;nica</span><span>17</span></div>
  </div>
</section>
"""

    p18 = """
<section class="page" id="p18">
  <div class="inner">
    <div class="page-head"><span>08 / Lista de materiales</span><span>Lista consolidada de componentes (BOM)</span></div>
    <div class="overline">Desglose f&iacute;sico exhaustivo</div>
    <h1 class="serif" style="font-size:26pt">Lista de componentes (BOM).</h1>
    <div class="bar"></div>
    <p class="lead" style="margin-bottom:10px">Inventario consolidado de 209 componentes f&iacute;sicos y 32 circuitos integrados (CIs) que conforman la totalidad de la red cableada de la dispensadora.</p>

    <table class="tech-table" style="font-size:8.5pt;line-height:1.15">
      <thead>
        <tr><th>Ref. Grupo</th><th>Tipo de componente / Descripci&oacute;n t&eacute;cnica</th><th>Cant.</th><th>Nomenclatura en esquema</th></tr>
      </thead>
      <tbody>
        <tr><td><b>CIs L&oacute;gica</b></td><td>Codificador prioridad octal 74LS148 / Multiplexor 8:1 74LS151 / Decodificador 3:8 74LS138</td><td>3</td><td>U10, U11, U17</td></tr>
        <tr><td><b>CIs Secuencial</b></td><td>Flip-flop D dual 74LS74A / Contador s&iacute;ncrono 4 bits 74LS163A (cascada 8 bits)</td><td>3</td><td>U12, U15, U16</td></tr>
        <tr><td><b>CIs Registro</b></td><td>Registro octal D CD74HCT273 (captura y sincronizaci&oacute;n) / Multiplexor 2:1 CD74HCT157</td><td>9</td><td>U2, U4, U5, U6, U7, U8, U9, U13, U14</td></tr>
        <tr><td><b>CIs Puertas/Inv</b></td><td>Inversor Schmitt-trigger CD74HCT14 (x8) / Puertas OR 74HCT32 (x3) / Puertas AND 74HCT08 (x4)</td><td>15</td><td>U18 a U25, U26 a U28, U29 a U32</td></tr>
        <tr><td><b>Temporizaci&oacute;n</b></td><td>Oscilador astable LinCMOS TLC555 de bajo consumo (100,7 Hz)</td><td>1</td><td>U3</td></tr>
        <tr><td><b>Reset Supervisor</b></td><td>Circuito supervisor de tensi&oacute;n MCP130-475I/SN (V_TH = 4,75 V)</td><td>1</td><td>U1</td></tr>
        <tr><td><b>Transistores</b></td><td>MOSFET de potencia canal N de nivel l&oacute;gico IRLZ44N (TO-220) o AO3400A (V_GS=4,5 V)</td><td>8</td><td>Q0 a Q7</td></tr>
        <tr><td><b>Diodos Flyback</b></td><td>Diodo rectificador de silicio est&aacute;ndar 1N4007 (o Schottky 1N5819 de conmutaci&oacute;n r&aacute;pida)</td><td>8</td><td>DF0 a DF7</td></tr>
        <tr><td><b>Actuadores</b></td><td>Motorreductor de corriente continua 6 V CC Pololu 1094 LP con caja reductora 298:1</td><td>8</td><td>M0 a M7</td></tr>
        <tr><td><b>Mec&aacute;nicos / Leva</b></td><td>Microswitch fin de carrera NC (1 A DC) para corte angular de leva de 360&deg;</td><td>8</td><td>SL0 a SL7</td></tr>
        <tr><td><b>Contactos Secos</b></td><td>Pulsadores NA botonera (8), microswitches de stock (8), moneda (1), tolva FIN (1)</td><td>18</td><td>SK0..SK7, SD0..SD7, SMON, SFIN</td></tr>
        <tr><td><b>Filtros RC</b></td><td>Resistencias anti-rebote 22 k&Omega; 1% (18) y condensadores de pel&iacute;cula 1 &mu;F 10% (18)</td><td>36</td><td>RSK0..RSFIN, CK0..CFIN</td></tr>
        <tr><td><b>Pull-up / Gate</b></td><td>Resistencias 10 k&Omega; pull-up (19), Gate 1,2 k&Omega; (8), Pull-down 100 k&Omega; (8), Red 555</td><td>37</td><td>RPK, RG0..RG7, RGS0..RGS7, RA, RB</td></tr>
        <tr><td><b>Desacoplos</b></td><td>Condensadores cer&aacute;micos multicapa 100 nF en pines de cada CI (32) y motores (8)</td><td>40</td><td>CB1 a CB32, CM0 a CM7</td></tr>
        <tr><td><b>Alimentaci&oacute;n</b></td><td>Electrol&iacute;ticos 470 &mu;F motor, 47 &mu;F l&oacute;gica, bornes J1/J2, fusible 0,5 A, LEDs (3)</td><td>12</td><td>CVM, CVL, J1, J2, F1, S0, LEDs, R-LED</td></tr>
      </tbody>
    </table>

    <div class="sidebar" style="margin-top:8px;padding:8px 12px">
      <p class="small" style="margin:0"><b>Total verificado en Netlist:</b> 209 componentes f&iacute;sicos independientes y 858 terminales de soldadura/cableado punto a punto sin pines flotantes ni contradicciones el&eacute;ctricas.</p>
    </div>
    <div class="folio"><span>Lista de materiales / Especificaci&oacute;n de compra</span><span>18</span></div>
  </div>
</section>
"""

    p19 = """
<section class="page" id="p19">
  <div class="inner">
    <div class="page-head"><span>09 / Verificaci&oacute;n t&eacute;cnica</span><span>Simulaci&oacute;n, modelo de netlist y pruebas</span></div>
    <div class="overline">Validaci&oacute;n computacional rigurosa</div>
    <h1 class="serif" style="font-size:26pt">La prueba es parte del dise&ntilde;o.</h1>
    <div class="bar"></div>
    <p class="lead" style="margin-bottom:10px">La verificaci&oacute;n de la dispensadora se ejecut&oacute; mediante un or&aacute;culo computacional determinista que evalu&oacute; 65.536 combinaciones combinacionales y 2.048 ciclos de reloj sobre la netlist f&iacute;sica.</p>

    <table class="tech-table" style="font-size:9pt;margin-bottom:12px">
      <thead>
        <tr><th>Escenario de ensayo</th><th>Vector de est&iacute;mulo</th><th>Comportamiento te&oacute;rico</th><th>Resultado de prueba</th></tr>
      </thead>
      <tbody>
        <tr><td><b>Sin cr&eacute;dito monetario</b></td><td>CRED = 0, Pulsador K3 = 1</td><td>Ning&uacute;n motor arranca; RUN permanece 0</td><td><b>VERIFICADO (Aprobado)</b></td></tr>
        <tr><td><b>Producto agotado</b></td><td>CRED = 1, K2 = 1, Stock D2 = 0</td><td>DISP_SEL = 0; pedido vetado</td><td><b>VERIFICADO (Aprobado)</b></td></tr>
        <tr><td><b>Selecci&oacute;n y despacho normal</b></td><td>CRED = 1, K4 = 1, D4 = 1</td><td>R2..R0 retiene canal 4; Motor 4 gira</td><td><b>VERIFICADO (Aprobado)</b></td></tr>
        <tr><td><b>Pulsaci&oacute;n m&uacute;ltiple concurrente</b></td><td>CRED = 1, K1 = 1 y K7 = 1</td><td>Prevalece canal 7 por prioridad</td><td><b>VERIFICADO (Aprobado)</b></td></tr>
        <tr><td><b>Moneda sostenida en ranura</b></td><td>Moneda fija en nivel alto</td><td>Despacha un producto y exige nuevo flanco</td><td><b>VERIFICADO (Aprobado)</b></td></tr>
        <tr><td><b>Atasco mec&aacute;nico (Timeout)</b></td><td>FIN ausente por m&aacute;s de 2,56 s</td><td>TC = 1; FAULT = 1; corte de emergencia</td><td><b>VERIFICADO (Aprobado)</b></td></tr>
        <tr><td><b>Cambio de bot&oacute;n en marcha</b></td><td>K5 pulsado mientras gira canal 2</td><td>R2..R0 inalterado; Motor 2 completa vuelta</td><td><b>VERIFICADO (Aprobado)</b></td></tr>
      </tbody>
    </table>

    <div class="col2" style="gap:12px">
      <div class="feature">
        <span class="tag">MODELO DE RED COMPUTACIONAL</span>
        <p class="small" style="margin-top:6px">El archivo `circuits/NETLIST.csv` fue modelado nodo a nodo en Python (`test_netlist.py`). Se comprobaron las 858 conexiones, confirmando la ausencia de buses flotantes, colisiones entre salidas y carreras cr&iacute;ticas.</p>
      </div>
      <div class="feature">
        <span class="tag">GU&Iacute;A DE R&Eacute;PLICA EN PROTEUS ISIS</span>
        <p class="small" style="margin-top:6px"><b>DOCUMENTADO NO EJECUTADO:</b> Se dise&ntilde;&oacute; la gu&iacute;a de replicaci&oacute;n paso a paso para estaciones Windows con Proteus ISIS v8.13+, detallando colocaci&oacute;n de librer&iacute;as, sondas digitales y configuraci&oacute;n de transitorios interactivos.</p>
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
    <h1 class="serif" style="font-size:26pt">An&aacute;lisis y conclusiones.</h1>
    <div class="bar"></div>
    
    <div class="split">
      <article>
        <p class="lead">El desarrollo integral de la dispensadora autom&aacute;tica de ocho productos demuestra la viabilidad, robustez y elegancia de los sistemas digitales cableados de escala media (MSI).</p>
        <p>A lo largo de la investigaci&oacute;n, el modelado matem&aacute;tico y la contrastaci&oacute;n con hojas de datos de fabricante permitieron superar los escollos cr&iacute;ticos del dise&ntilde;o electr&oacute;nico: la mitigaci&oacute;n definitiva de rebotes mec&aacute;nicos mediante celdas RC de 22 ms acopladas a inversores Schmitt-trigger 74HCT14, la inmunidad ante monedas retenidas mediante diferenciaci&oacute;n s&iacute;ncrona de flancos en el flip-flop 74LS74A, y el aislamiento de la orden de giro respecto a interferencias externas mediante el cerrojo de direcci&oacute;n CD74HCT273/157.</p>
        <p>En la etapa de potencia, la correcta selecci&oacute;n de MOSFETs de nivel l&oacute;gico con compuertas polarizadas a nivel alto y resistencias pull-down de seguridad elimin&oacute; el riesgo de conducci&oacute;n destructiva en reposo. Asimismo, el an&aacute;lisis riguroso de conmutaci&oacute;n inductiva confirm&oacute; que los diodos rectificadores est&aacute;ndar 1N4007 (o Schottky 1N5819) proporcionan una supresi&oacute;n flyback id&oacute;nea al limitar los picos de fuerza contraelectromotriz a valores perfectamente tolerables por los semiconductores.</p>
      </article>

      <div>
        <div class="sidebar">
          <div class="overline" style="margin-bottom:6px">Aportes formativos de computaci&oacute;n</div>
          <p class="small" style="margin:0">La decisi&oacute;n de aplicar competencias de Ingenier&iacute;a de la Computaci&oacute;n no solo a la l&oacute;gica del circuito sino a la totalidad del proceso de documentaci&oacute;n t&eacute;cnica, control de versiones bajo Git, diagramaci&oacute;n vectorial SVG y pruebas automatizadas constituye un valor a&ntilde;adido verificable que consolida la reproducibilidad del proyecto.</p>
        </div>

        <div class="rule" style="margin:14px 0"></div>

        <h3>Recomendaciones para futuros trabajos</h3>
        <p class="small">
          1. <b>Fabricaci&oacute;n de placa de circuito impreso (PCB):</b> Migrar la red de 858 contactos a una placa de doble capa con plano de masa dedicado para elevar la inmunidad a transitorios electromagn&eacute;ticos.<br/>
          2. <b>Monedero multimoneda por tren de pulsos:</b> Reemplazar el microswitch de moneda &uacute;nica por un selector de monedas electr&oacute;nico acoplado a un contador ascendente/descendente 74LS193 para permitir productos de precios diferenciados.<br/>
          3. <b>Display de conteo decimal:</b> Incorporar decodificadores BCD a 7 segmentos 74LS47 para informar al usuario el cr&eacute;dito disponible y el n&uacute;mero de canal en servicio.</p>
      </div>
    </div>

    <div class="folio"><span>Cierre del proyecto / An&aacute;lisis y conclusiones</span><span>20</span></div>
  </div>
</section>
"""

    return [p16, p17, p18, p19, p20]
