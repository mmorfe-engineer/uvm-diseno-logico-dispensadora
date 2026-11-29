"""Módulo de páginas 06 a 10 para el libro técnico V4 (UVM 2026-C)."""

def get_pages():
    p6 = """
<section class="page" id="p06">
  <div class="inner">
    <div class="page-head"><span>04 / Marco te&oacute;rico</span><span>Fundamentos de l&oacute;gica combinacional</span></div>
    <div class="overline">Bloques MSI y s&iacute;ntesis de se&ntilde;al</div>
    <h1 class="serif" style="font-size:26pt">La decisi&oacute;n combinacional</h1>
    <div class="bar"></div>
    <div class="split">
      <article>
        <p class="lead">Los circuitos combinacionales constituyen el n&uacute;cleo de captura y enrutamiento donde el estado instant&aacute;neo de las salidas depende exclusivamente de las entradas presentes.</p>
        
        <h3>Codificaci&oacute;n de prioridad (SN74LS148)</h3>
        <p class="small">El integrado SN74LS148 procesa ocho l&iacute;neas de solicitud activas en nivel bajo (/I0 a /I7). Si m&uacute;ltiples botones se pulsan al un&iacute;sono, el chip codifica &uacute;nicamente la entrada de mayor &iacute;ndice num&eacute;rico en una salida binaria negada (/A2, /A1, /A0). Adicionalmente, cuenta con la salida /GS (<i>Group Signal</i>), que transiciona a nivel bajo &uacute;nicamente cuando existe al menos una solicitud v&aacute;lida, y la se&ntilde;al /EO (<i>Enable Output</i>) para expansiones en cascada.</p>

        <h3>Selecci&oacute;n y multiplexado de datos (SN74LS151)</h3>
        <p class="small">El SN74LS151 canaliza uno de ocho canales de datos (D0..D7) hacia una salida &uacute;nica complementaria (Y y /W) en funci&oacute;n de tres l&iacute;neas selectoras (S2..S0). En la dispensadora, este bloque recibe el c&oacute;digo binario codificado y consulta instant&aacute;neamente el sensor de inventario de la bandeja correspondiente, vetando la operaci&oacute;n si el canal est&aacute; vac&iacute;o.</p>

        <h3>Decodificaci&oacute;n y demultiplexado (SN74LS138)</h3>
        <p class="small">El SN74LS138 expande tres l&iacute;neas de direcci&oacute;n a ocho salidas mutuamente excluyentes activas en bajo (/Y0 a /Y7). Sus tres terminales de habilitaci&oacute;n (G1 activo alto, /G2A y /G2B activos bajo) act&uacute;an como compuerta estrobosc&oacute;pica de disparo vinculada a la se&ntilde;al `RUN` de la m&aacute;quina de estados.</p>
      </article>

      <div>
        <img src="assets/fotos/integrados.jpg" alt="Circuitos integrados l&oacute;gicos TTL en banco de pruebas" style="width:100%;height:190px;object-fit:cover;border:1px solid var(--grid);border-radius:2px;">
        <div class="caption"><strong>Figura 2. Circuitos integrados DIP de l&oacute;gica TTL en placa experimental.</strong> Integrados SSI/MSI montados con desacoplo cer&aacute;mico individual de 100 nF entre VCC y masa para inmunidad ante ruido de conmutaci&oacute;n. Fotograf&iacute;a de laboratorio.</div>
        
        <div class="rule" style="margin:16px 0"></div>

        <div class="sidebar" style="padding:10px 12px">
          <div class="overline" style="margin-bottom:3px;font-size:8pt">Inversi&oacute;n l&oacute;gica con 74HCT14</div>
          <p class="small" style="margin:0">Dado que el 74LS148 entrega salidas invertidas (/A2../A0) y la l&oacute;gica del cerrojo opera en positiva, se emplean inversores Schmitt-trigger 74HCT14 para normalizar los buses a nivel activo alto (1 l&oacute;gico = +5 V).</p>
        </div>
      </div>
    </div>
    <div class="folio"><span>Marco te&oacute;rico / L&oacute;gica combinacional</span><span>06</span></div>
  </div>
</section>
"""

    p7 = """
<section class="page" id="p07">
  <div class="inner">
    <div class="page-head"><span>04 / Marco te&oacute;rico</span><span>L&oacute;gica secuencial, registros y temporizaci&oacute;n</span></div>
    <div class="overline">Almacenamiento s&iacute;ncrono y base de tiempo</div>
    <h1 class="serif" style="font-size:26pt">Estados, memoria y tiempo</h1>
    <div class="bar"></div>
    <div class="split">
      <article>
        <p class="lead">A diferencia de la l&oacute;gica combinacional pura, los elementos secuenciales preservan memoria hist&oacute;rica, permitiendo gobernar ciclos operativos deterministas y discriminar flancos.</p>
        
        <h3>Memoria de cr&eacute;dito con flip-flop D (SN74LS74A)</h3>
        <p class="small">El SN74LS74A es un biestable doble disparado por flanco positivo con entradas as&iacute;ncronas de inicializaci&oacute;n (/PRE y /CLR). Su entrada de datos D1 se mantiene fijada a +5 V l&oacute;gico (`1`), mientras que la l&iacute;nea de reloj CLK1 recibe la se&ntilde;al de moneda acondicionada. Al ocurrir el flanco ascendente de inserci&oacute;n, la salida Q1 pasa a nivel alto (`CRED = 1`), memorizando el saldo monetario de forma independiente a la duraci&oacute;n del paso de la moneda por la ranura.</p>

        <h3>Cerrojo de canal (CD74HCT273 y CD74HCT157)</h3>
        <p class="small">Para impedir fraudes o cambios de selecci&oacute;n durante el despacho, la direcci&oacute;n A2..A0 se enclava en un registro octal D tipo CD74HCT273 gobernado por un multiplexor de datos CD74HCT157. Una vez iniciado el giro del motorreductor (`RUN = 1`), el lazo de realimentaci&oacute;n selecciona la propia salida del registro, aislando completamente las entradas exteriores de la botonera.</p>

        <h3>Temporizaci&oacute;n s&iacute;ncrona (TLC555 y 2x 74LS163A)</h3>
        <p class="small">La base de tiempos de 100 Hz proviene de un temporizador LinCMOS TLC555 configurado como oscilador astable. Dos contadores s&iacute;ncronos binarios de 4 bits SN74LS163A conectados en cascada generan una cuenta de 256 pulsos, definiendo una ventana de seguridad m&aacute;xima de 2,56 s para interrumpir el ciclo en caso de atasco mec&aacute;nico.</p>
      </article>

      <div>
        <table class="tech-table" style="font-size:8.5pt;margin-bottom:12px">
          <thead>
            <tr><th>Dispositivo</th><th>Funci&oacute;n de C&aacute;tedra</th><th>Flanco / Disparo</th></tr>
          </thead>
          <tbody>
            <tr><td><b>74LS74A</b></td><td>Biestable de cr&eacute;dito</td><td>Ascendente (&uarr; Moneda)</td></tr>
            <tr><td><b>74HCT273</b></td><td>Retenci&oacute;n R2..R0</td><td>Ascendente (&uarr; Pedido)</td></tr>
            <tr><td><b>74HCT157</b></td><td>Selector bus / cerrojo</td><td>Nivel l&oacute;gico (`LOCK`)</td></tr>
            <tr><td><b>TLC555</b></td><td>Reloj de control</td><td>Astable 100,7 Hz cont&iacute;nuo</td></tr>
            <tr><td><b>74LS163A</b></td><td>Divisor timeout 256</td><td>S&iacute;ncrono flanco positivo</td></tr>
          </tbody>
        </table>

        <div class="sidebar" style="padding:10px 12px">
          <div class="overline" style="margin-bottom:3px;font-size:8pt">Inmunidad por flancos</div>
          <p class="small" style="margin:0">El disparo estricto por flanco ascendente en el biestable 74LS74A previene la vulnerabilidad cl&aacute;sica de cr&eacute;dito m&uacute;ltiple si una moneda queda atascada f&iacute;sicamente en el detector &oacute;ptico.</p>
        </div>

        <div class="rule" style="margin:14px 0"></div>
        <p class="small"><b>Determinismo secuencial:</b> Todas las transiciones de estado ocurren de manera s&iacute;ncrona en los flancos de subida del reloj maestro, eliminando carreras cr&iacute;ticas entre compuertas.</p>
      </div>
    </div>
    <div class="folio"><span>Marco te&oacute;rico / L&oacute;gica secuencial</span><span>07</span></div>
  </div>
</section>
"""

    p8 = """
<section class="page" id="p08">
  <div class="inner">
    <div class="page-head"><span>04 / Marco te&oacute;rico</span><span>Familias l&oacute;gicas e interfaz de potencia</span></div>
    <div class="overline">Compatibilidad el&eacute;ctrica y conmutaci&oacute;n inductiva</div>
    <h1 class="serif" style="font-size:26pt">Familias l&oacute;gicas e interfaz</h1>
    <div class="bar"></div>
    <div class="split">
      <article>
        <p class="lead">El acoplamiento el&eacute;ctrico entre circuitos integrados de distintas familias y la conmutaci&oacute;n de cargas inductivas exigen un c&aacute;lculo riguroso de m&aacute;rgenes de ruido y tensiones de corte.</p>
        
        <h3>Compatibilidad 74LS frente a 74HCT</h3>
        <p class="small">La serie 74LS (Low-power Schottky) emplea tecnolog&iacute;a bipolar con umbrales de salida t&iacute;picos V_OH &ge; 2,7 V y V_OL &le; 0,5 V. Si se acopla directamente a entradas CMOS est&aacute;ndar (serie 74HC, con V_IH &ge; 3,5 V), la salida alta de un chip LS no garantiza un nivel uno confiable. Por esta raz&oacute;n se emplea la familia 74HCT, cuyos umbrales de entrada adaptados (V_IH = 2,0 V y V_IL = 0,8 V) garantizan un margen de ruido en nivel alto de NM_H = V_OH(min) - V_IH(min) = 2,7 V - 2,0 V = 0,7 V, asegurando interoperabilidad sin niveles indeterminados.</p>

        <h3>Conmutaci&oacute;n con MOSFET de nivel l&oacute;gico</h3>
        <p class="small">Los motores de corriente continua (6 V CC, 300 mA de arranque) se gobiernan mediante transistores MOSFET canal N de nivel l&oacute;gico (IRLZ44N o AO3400A). Estos componentes alcanzan saturaci&oacute;n plena y m&iacute;nima resistencia de conducci&oacute;n R_DS(on) &le; 0,028 &Omega; con una tensi&oacute;n compuerta-surtidor V_GS de solo 4,5 V, lo que permite excitarlos directamente desde un inversor 74HCT14 a trav&eacute;s de una resistencia de compuerta de 1,2 k&Omega;.</p>

        <h3>Supresi&oacute;n flyback inductiva (1N4007)</h3>
        <p class="small">Al desconectar la alimentaci&oacute;n de un motorreductor, la inductancia del bobinado induce una fuerza contraelectromotriz inversa (V = -L &middot; di/dt) que superar&iacute;a los 50 V, destruyendo el MOSFET. Para absorber dicha energ&iacute;a, se coloca en antiparalelo con cada motor un diodo rectificador de silicio est&aacute;ndar 1N4007 (o Schottky 1N5819), fijando la sobretensi&oacute;n a la ca&iacute;da de conducci&oacute;n directa del diodo (V_DS &le; 6,8 V).</p>
      </article>

      <div>
        <img src="assets/fotos/sensor.jpg" alt="Sensor &oacute;ptico de barrera infrarroja en zona de entrega" style="width:100%;height:180px;object-fit:cover;border:1px solid var(--grid);border-radius:2px;">
        <div class="caption"><strong>Figura 3. Sensor infrarrojo de paso para tolva.</strong> M&oacute;dulo detector &oacute;ptico montado en la canaleta receptora. El corte del haz por la ca&iacute;da del producto genera el flanco de fin de ciclo (`FIN`). Fotograf&iacute;a documental.</div>
        
        <div class="rule" style="margin:14px 0"></div>

        <table class="tech-table" style="font-size:8.5pt">
          <thead>
            <tr><th>Par&aacute;metro</th><th>74LS (Bipolar)</th><th>74HCT (CMOS)</th></tr>
          </thead>
          <tbody>
            <tr><td>V_OH (m&iacute;nimo)</td><td>2,7 V</td><td>4,4 V (a baja I)</td></tr>
            <tr><td>V_OL (m&aacute;ximo)</td><td>0,5 V</td><td>0,1 V (a baja I)</td></tr>
            <tr><td>V_IH (m&iacute;nimo)</td><td>2,0 V</td><td>2,0 V</td></tr>
            <tr><td>V_IL (m&aacute;ximo)</td><td>0,8 V</td><td>0,8 V</td></tr>
            <tr><td>Margen NM_H</td><td>0,7 V</td><td>2,4 V</td></tr>
            <tr><td>Margen NM_L</td><td>0,3 V</td><td>0,7 V</td></tr>
          </tbody>
        </table>
      </div>
    </div>
    <div class="folio"><span>Marco te&oacute;rico / Familias e interfaz</span><span>08</span></div>
  </div>
</section>
"""

    p9 = r"""
<section class="page" id="p09">
  <div class="inner">
    <div class="page-head"><span>05 / Desarrollo de c&aacute;tedra</span><span>Deducci&oacute;n booleana y simplificaci&oacute;n</span></div>
    <div class="overline">Formulaci&oacute;n matem&aacute;tica de la direcci&oacute;n</div>
    <h1 class="serif" style="font-size:24pt">Deducci&oacute;n de la direcci&oacute;n binaria.</h1>
    <div class="bar"></div>
    <div class="split">
      <article>
        <p class="lead">La correspondencia entre los ocho pulsadores de selecci&oacute;n (K0 a K7) y el bus de direcci&oacute;n binaria (A2, A1, A0) se formaliza mediante tablas de verdad completas y reducci&oacute;n por mapas de Karnaugh.</p>
        
        <p class="small">Asumiendo excitaci&oacute;n excluyente unitaria, cada bit de direcci&oacute;n representa la suma can&oacute;nica de minit&eacute;rminos activos:</p>
        
        <div class="math" style="font-size:11pt;padding:8px 12px;margin:10px 0">
          A_2 = \sum m(4, 5, 6, 7) = K_4 + K_5 + K_6 + K_7<br/>
          A_1 = \sum m(2, 3, 6, 7) = K_2 + K_3 + K_6 + K_7<br/>
          A_0 = \sum m(1, 3, 5, 7) = K_1 + K_3 + K_5 + K_7
        </div>

        <p class="small">Cuando se presiona m&aacute;s de un bot&oacute;n a la vez, el sistema impone resoluci&oacute;n de prioridad num&eacute;rica estricta (K7 &gt; K6 &gt; ... &gt; K0). Las expresiones simplificadas se convierten en:</p>

        <div class="math" style="font-size:10pt;padding:8px 12px;margin:10px 0">
          A_2 = K_7 + K_6 + K_5 + K_4<br/>
          A_1 = K_7 + K_6 + \overline{K_5}\cdot\overline{K_4}\cdot(K_3 + K_2)<br/>
          A_0 = K_7 + \overline{K_6}\cdot K_5 + \overline{K_6}\cdot\overline{K_4}\cdot K_3 + \overline{K_6}\cdot\overline{K_4}\cdot\overline{K_2}\cdot K_1
        </div>

        <p class="small">Esta l&oacute;gica combinatoria multinivel de 16 compuertas discretas queda &iacute;ntegramente sintetizada dentro del codificador de prioridad MSI SN74LS148, optimizando el cableado y garantizando retardos de propagaci&oacute;n menores a 14 ns.</p>
      </article>

      <div>
        <div class="diagram" style="padding:8px">
          <div style="display:flex;justify-content:space-between;align-items:baseline;margin-bottom:4px">
            <b class="small">FIGURA 4 &middot; MAPA DE KARNAUGH PARA EL BIT A2</b>
            <span class="stamp">REDUCCI&Oacute;N CAN&Oacute;NICA</span>
          </div>
          <img src="assets/figures/karnaugh.svg" alt="Mapa de Karnaugh para A2" style="width:100%;height:auto;display:block;">
        </div>
        <div class="caption"><strong>Figura 4. Mapa de Karnaugh de cuatro variables para el bit de mayor peso A2.</strong> Agrupamiento adyacente de 4 unos que consolida la activaci&oacute;n unificada de los canales 4, 5, 6 y 7.</div>

        <div class="rule" style="margin:12px 0"></div>

        <table class="tech-table" style="font-size:8pt">
          <thead>
            <tr><th>Canal</th><th>K7..K0</th><th>A2</th><th>A1</th><th>A0</th><th>Salida Neg. /A</th></tr>
          </thead>
          <tbody>
            <tr><td>Canal 0</td><td>00000001</td><td>0</td><td>0</td><td>0</td><td>111</td></tr>
            <tr><td>Canal 1</td><td>00000010</td><td>0</td><td>0</td><td>1</td><td>110</td></tr>
            <tr><td>Canal 2</td><td>00000100</td><td>0</td><td>1</td><td>0</td><td>101</td></tr>
            <tr><td>Canal 3</td><td>00001000</td><td>0</td><td>1</td><td>1</td><td>100</td></tr>
            <tr><td>Canal 4</td><td>00010000</td><td>1</td><td>0</td><td>0</td><td>011</td></tr>
            <tr><td>Canal 5</td><td>00100000</td><td>1</td><td>0</td><td>1</td><td>010</td></tr>
            <tr><td>Canal 6</td><td>01000000</td><td>1</td><td>1</td><td>0</td><td>001</td></tr>
            <tr><td>Canal 7</td><td>10000000</td><td>1</td><td>1</td><td>1</td><td>000</td></tr>
          </tbody>
        </table>
      </div>
    </div>
    <div class="folio"><span>Desarrollo de c&aacute;tedra / Deducci&oacute;n booleana</span><span>09</span></div>
  </div>
</section>
"""

    p10 = r"""
<section class="page" id="p10">
  <div class="inner">
    <div class="page-head"><span>05 / Desarrollo de c&aacute;tedra</span><span>Demultiplexado y validaci&oacute;n de existencias</span></div>
    <div class="overline">S&iacute;ntesis de excitaci&oacute;n de motores</div>
    <h1 class="serif" style="font-size:24pt">Demultiplexado y existencias.</h1>
    <div class="bar"></div>
    <div class="split">
      <article>
        <p class="lead">La activaci&oacute;n del canal de entrega y la evaluaci&oacute;n de stock constituyen funciones duales: una proyecta el dato binario hacia los motores y la otra extrae el estado del canal requerido.</p>
        
        <h3>Decodificaci&oacute;n de excitaci&oacute;n con 74LS138</h3>
        <p class="small">Cada l&iacute;nea de actuaci&oacute;n de motor /Yk responde a la expresi&oacute;n can&oacute;nica de minit&eacute;rmino negado condicionada por la se&ntilde;al de marcha global `RUN`:</p>
        <div class="math" style="font-size:10.5pt;padding:6px 10px;margin:8px 0">
          \overline{Y_k} = \overline{RUN \cdot m_k(R_2, R_1, R_0)}
        </div>
        <p class="small">El 74LS138 ejecuta esta operaci&oacute;n en un &uacute;nico ciclo de silicio: las entradas de selecci&oacute;n C, B, A se conectan al bus de direcci&oacute;n retenido R2..R0, mientras que el pin G1 recibe la orden `RUN`. Si `RUN = 0`, todas las salidas se fuerzan a nivel alto (`1`), manteniendo los transistores bloqueados.</p>

        <h3>Validaci&oacute;n de existencias con 74LS151</h3>
        <p class="small">Simult&aacute;neamente, el multiplexor 74LS151 eval&uacute;a el bus de sensores de inventario D0..D7. La funci&oacute;n de salida directa Y implementa el multiplexado booleano can&oacute;nico:</p>
        <div class="math" style="font-size:9pt;padding:6px 10px;margin:8px 0">
          DISP\_SEL = \sum_{k=0}^{7} D_k \cdot m_k(A_2, A_1, A_0)
        </div>
        <p class="small">Si el microswitch de la bandeja seleccionada detecta que no hay producto (`D_k = 0`), la se&ntilde;al `DISP_SEL` cae a 0, impidiendo la generaci&oacute;n del pulso de arranque e informando al usuario la indisponibilidad de la golosina solicitada.</p>
      </article>

      <div>
        <div class="diagram" style="padding:8px">
          <div style="display:flex;justify-content:space-between;align-items:baseline;margin-bottom:4px">
            <b class="small">FIGURA 5 &middot; EQUIVALENCIA DEL DEMULTIPLEXOR 74LS138</b>
            <span class="stamp">CANAL CAN&Oacute;NICO Y2</span>
          </div>
          <img src="assets/figures/demultiplexado.svg" alt="Demultiplexado con 74LS138" style="width:100%;height:auto;display:block;">
        </div>
        <div class="caption"><strong>Figura 5. Equivalencia funcional entre compuertas discretas y el decodificador 74LS138.</strong> Se ilustra la generaci&oacute;n del minit&eacute;rmino m2 (/A2 &middot; A1 &middot; /A0) con compuerta AND de 4 entradas habilitada por la se&ntilde;al `RUN`.</div>

        <div class="sidebar" style="margin-top:12px;padding:8px 12px">
          <b class="small">ECUACI&Oacute;N DE ARRANQUE V&Aacute;LIDO</b>
          <p class="small" style="margin:4px 0 0;font-size:8.3pt">
            El ciclo &uacute;nicamente se dispara cuando se satisfacen en coincidencia booleana las tres condiciones del sistema:<br/>
            <b>PEDIDO = CRED &and; SEL_VAL &and; DISP_SEL</b><br/>
            Cualquier discrepancia mantiene la dispensadora en estado de espera sin consumir saldo.
          </p>
        </div>
      </div>
    </div>
    <div class="folio"><span>Desarrollo de c&aacute;tedra / Demultiplexado</span><span>10</span></div>
  </div>
</section>
"""

    return [p6, p7, p8, p9, p10]
