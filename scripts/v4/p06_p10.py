"""Módulo de páginas 06 a 10 (Marco Teórico I, II, III y Desarrollo de Cátedra I, II) para V4 Reorientado."""

def get_pages():
    p6 = """
<section class="page" id="p06">
  <div class="inner">
    <div class="page-head"><span>04 / Marco te&oacute;rico</span><span>Fundamentos de l&oacute;gica combinacional</span></div>
    <div class="overline">Circuitos integrados MSI y compuertas b&aacute;sicas</div>
    <h1 class="serif" style="font-size:26pt">La decisi&oacute;n combinacional</h1>
    <div class="bar"></div>
    <div class="split">
      <article>
        <p class="lead">En los circuitos combinacionales, las salidas digitales dependen en todo instante de la combinaci&oacute;n booleana directa de sus se&ntilde;ales de entrada presentes.</p>
        
        <h3>Codificador de prioridad octal (SN74LS148)</h3>
        <p class="small">El SN74LS148 es un circuito MSI que codifica ocho l&iacute;neas de entrada activas en bajo (/B0 a /B7) en un c&oacute;digo binario natural invertido (/A2, /A1, /A0). En caso de activaciones simult&aacute;neas, el dispositivo resuelve por prioridad seleccionando la l&iacute;nea de mayor &iacute;ndice. Cuenta adem&aacute;s con una entrada de habilitaci&oacute;n /EI (conectada a masa) y dos salidas de estado: /EO (habilitaci&oacute;n de cascada) y /GS (<i>Group Signal</i>), la cual pasa a bajo cuando existe al menos una entrada pulsada. Al invertir /GS con una compuerta NOT se genera la se&ntilde;al `SEL_VAL = 1`.</p>

        <h3>Multiplexor de datos 8 a 1 (SN74LS151)</h3>
        <p class="small">El SN74LS151 selecciona una de ocho entradas de datos (D0..D7) y la transfiere a una salida complementaria (Y directa y W negada) mediante tres l&iacute;neas de direcci&oacute;n (A2, A1, A0). En el sistema, consulta en tiempo real los sensores de disponibilidad de los productos, entregando la se&ntilde;al `DISP_SEL = 1` si la bandeja elegida dispone de inventario.</p>

        <h3>Decodificador / Demultiplexor 3 a 8 (SN74LS138)</h3>
        <p class="small">El SN74LS138 proyecta tres entradas binarias en ocho salidas activas en bajo (/Y0 a /Y7). Posee tres patillas estrobosc&oacute;picas de habilitaci&oacute;n: G1 (activo alto) y /G2A, /G2B (activos bajo), permitiendo que la se&ntilde;al de control `HAB` autorice exactamente una salida durante el despacho.</p>
      </article>

      <div>
        <img src="assets/fotos/integrados.jpg" alt="Circuitos integrados l&oacute;gicos TTL en banco de pruebas" style="width:100%;height:190px;object-fit:cover;border:1px solid var(--grid);border-radius:2px;">
        <div class="caption"><strong>Figura 2. Circuitos integrados DIP de l&oacute;gica TTL en placa experimental.</strong> M&oacute;dulos combinacionales y secuenciales MSI montados con desacoplo cer&aacute;mico de 100 nF entre VCC y masa para inmunidad ante ruido de conmutaci&oacute;n. Fotograf&iacute;a de laboratorio.</div>
        
        <div class="rule" style="margin:16px 0"></div>

        <div class="sidebar" style="padding:10px 12px">
          <div class="overline" style="margin-bottom:3px;font-size:8pt">Inversi&oacute;n y adaptaci&oacute;n de polaridad</div>
          <p class="small" style="margin:0">Dado que las salidas del 74LS148 son activas en bajo (/A2../A0), se emplean compuertas inversoras (NOT) para suministrar al multiplexor 151 y al decodificador 138 el c&oacute;digo binario natural en l&oacute;gica positiva (A2, A1, A0).</p>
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
    <div class="page-head"><span>04 / Marco te&oacute;rico</span><span>L&oacute;gica secuencial, memoria y tiempo</span></div>
    <div class="overline">Almacenamiento s&iacute;ncrono y base de temporizaci&oacute;n</div>
    <h1 class="serif" style="font-size:26pt">Estados, memoria y tiempo</h1>
    <div class="bar"></div>
    <div class="split">
      <article>
        <p class="lead">Los elementos secuenciales dotan al sistema de capacidad de memorizaci&oacute;n y sincronizaci&oacute;n temporal, discriminando flancos y gobernando el ciclo de despacho.</p>
        
        <h3>Registro de cr&eacute;dito con flip-flop D (SN74LS74A)</h3>
        <p class="small">El SN74LS74A contiene dos biestables tipo D disparados por flanco positivo con entradas as&iacute;ncronas de inicializaci&oacute;n (/PRE y /CLR). Su terminal de datos D se fija a +5 V (`1`). La l&iacute;nea de reloj CLK recibe el pulso del sensor de moneda. Al introducirse una moneda v&aacute;lida, el flanco ascendente conmuta la salida a nivel alto (`CRED = 1`), reteniendo el saldo monetario hasta que la se&ntilde;al de fin de entrega o reset aplique un nivel bajo al terminal /CLR.</p>

        <h3>Registro cerrojo de direcci&oacute;n (CD74HCT273 y 157)</h3>
        <p class="small">Para evitar que el usuario altere el canal de entrega pulsando otra tecla durante el despacho, la direcci&oacute;n A2..A0 se enclava en un registro paralelo CD74HCT273 mediante un selector CD74HCT157. Una vez iniciado el giro, el canal queda aislado de cualquier manipulaci&oacute;n externa en la botonera.</p>

        <h3>Base de tiempo y temporizador (TLC555 y 74LS163A)</h3>
        <p class="small">Un circuito integrado temporizador LinCMOS TLC555 configurado como oscilador astable entrega una frecuencia fija de 100 Hz. Dos contadores s&iacute;ncronos binarios de 4 bits SN74LS163A conectados en cascada generan una ventana m&aacute;xima de 256 pulsos (2,56 s) para cortar autom&aacute;ticamente el actuador en caso de anomal&iacute;a o atasco.</p>
      </article>

      <div>
        <table class="tech-table" style="font-size:8.5pt;margin-bottom:12px">
          <thead>
            <tr><th>Dispositivo</th><th>Funci&oacute;n Can&oacute;nica</th><th>Flanco / Disparo</th></tr>
          </thead>
          <tbody>
            <tr><td><b>74LS74A</b></td><td>Memoria de cr&eacute;dito</td><td>Flanco subida (&uarr; Moneda)</td></tr>
            <tr><td><b>74HCT273</b></td><td>Retenci&oacute;n direcci&oacute;n R</td><td>Flanco subida (&uarr; Pedido)</td></tr>
            <tr><td><b>74HCT157</b></td><td>Conmutaci&oacute;n de lazo</td><td>Nivel l&oacute;gico (`LOCK`)</td></tr>
            <tr><td><b>TLC555</b></td><td>Reloj de sistema</td><td>Astable 100,7 Hz peri&oacute;dico</td></tr>
            <tr><td><b>74LS163A</b></td><td>Divisor timeout 256</td><td>S&iacute;ncrono flanco ascendente</td></tr>
          </tbody>
        </table>

        <div class="sidebar" style="padding:10px 12px">
          <div class="overline" style="margin-bottom:3px;font-size:8pt">Inmunidad ante moneda fija</div>
          <p class="small" style="margin:0">El disparo estricto por flanco ascendente en el biestable 74LS74A impide que una moneda atascada o retenida intencionalmente en la ranura genere m&uacute;ltiples cr&eacute;ditos consecutivos.</p>
        </div>

        <div class="rule" style="margin:14px 0"></div>
        <p class="small"><b>Borrado de cr&eacute;dito:</b> Al finalizar el ciclo de giro, el sensor de impacto en tolva o corte por leva aplica un pulso a trav&eacute;s de un inversor hacia el terminal /CLR del 74LS74, forzando `CRED = 0`.</p>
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
    <div class="overline">Compatibilidad el&eacute;ctrica y protecci&oacute;n inductiva</div>
    <h1 class="serif" style="font-size:26pt">Familias l&oacute;gicas e interfaz</h1>
    <div class="bar"></div>
    <div class="split">
      <article>
        <p class="lead">El acoplamiento entre compuertas de distintas tecnolog&iacute;as y la interfaz con actuadores electromec&aacute;nicos exige evaluar rigurosamente umbrales de tensi&oacute;n y transitorios inductivos.</p>
        
        <h3>Compatibilidad TTL 74LS frente a CMOS 74HCT</h3>
        <p class="small">La serie bipolar 74LS entrega tensiones de salida V_OH &ge; 2,7 V y V_OL &le; 0,5 V. Si se acopla a circuitos CMOS est&aacute;ndar (serie 74HC, cuyo umbral alto m&iacute;nimo es V_IH = 3,5 V), la salida alta de 74LS cae en zona de indeterminaci&oacute;n. Para evitar este conflicto se emplea la serie 74HCT, cuyos umbrales compatibles TTL (V_IH = 2,0 V y V_IL = 0,8 V) ofrecen un margen de ruido en nivel alto de NM_H = 2,7 V - 2,0 V = 0,7 V, asegurando transiciones un&iacute;vocas.</p>

        <h3>Transistores MOSFET de nivel l&oacute;gico (IRLZ44N)</h3>
        <p class="small">Las salidas del decodificador 74LS138 no pueden entregar la corriente demandada por los motores (300 mA de r&eacute;gimen y hasta 1,5 A de arranque). Se interponen transistores MOSFET canal N de nivel l&oacute;gico (IRLZ44N o AO3400A), los cuales alcanzan conducci&oacute;n plena y m&iacute;nima resistencia R_DS(on) con V_GS = 4,5 V directamente desde un inversor 74HCT14 a trav&eacute;s de una resistencia de compuerta de 1,2 k&Omega;.</p>

        <h3>Supresi&oacute;n flyback inductiva (1N4007)</h3>
        <p class="small">Al extinguirse la corriente en el bobinado del motor, la inductancia genera una sobretensi&oacute;n inversa de desconexi&oacute;n (-L &middot; di/dt) que destruir&iacute;a el semiconductor. Se monta en antiparalelo con cada motorreductor un diodo rectificador de silicio est&aacute;ndar 1N4007 (o Schottky 1N5819), fijando la tensi&oacute;n de drenador a V_DS &le; 6,8 V.</p>
      </article>

      <div>
        <img src="assets/fotos/sensor.jpg" alt="Sensor &oacute;ptico de barrera infrarroja en zona de entrega" style="width:100%;height:180px;object-fit:cover;border:1px solid var(--grid);border-radius:2px;">
        <div class="caption"><strong>Figura 3. Sensor infrarrojo de paso para tolva.</strong> M&oacute;dulo detector &oacute;ptico montado en la canaleta receptora. El corte del haz por la ca&iacute;da del producto genera el pulso de fin de ciclo (`FIN`). Fotograf&iacute;a documental.</div>
        
        <div class="rule" style="margin:14px 0"></div>

        <table class="tech-table" style="font-size:8.5pt">
          <thead>
            <tr><th>Par&aacute;metro</th><th>74LS (Bipolar)</th><th>74HCT (CMOS)</th></tr>
          </thead>
          <tbody>
            <tr><td>V_OH (m&iacute;nimo)</td><td>2,7 V</td><td>4,4 V (baja carga)</td></tr>
            <tr><td>V_OL (m&aacute;ximo)</td><td>0,5 V</td><td>0,1 V (baja carga)</td></tr>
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
    <div class="overline">Formulaci&oacute;n matem&aacute;tica de la direcci&oacute;n binaria</div>
    <h1 class="serif" style="font-size:24pt">Deducci&oacute;n booleana y Karnaugh.</h1>
    <div class="bar"></div>
    <div class="split">
      <article>
        <p class="lead">La correspondencia entre los ocho pulsadores de entrada (B0 a B7) y las l&iacute;neas de direcci&oacute;n binaria (A2, A1, A0) se formaliza mediante tablas de verdad completas y reducci&oacute;n por mapas de Karnaugh.</p>
        
        <p class="small">Bajo condici&oacute;n ideal de pulsaci&oacute;n unitaria excluyente, cada bit de direcci&oacute;n se expresa como la suma can&oacute;nica de minit&eacute;rminos:</p>
        
        <div class="math" style="font-size:10.5pt;padding:6px 10px;margin:8px 0">
          A₂ = &Sigma; m(4, 5, 6, 7) = B₄ + B₅ + B₆ + B₇<br/>
          A₁ = &Sigma; m(2, 3, 6, 7) = B₂ + B₃ + B₆ + B₇<br/>
          A₀ = &Sigma; m(1, 3, 5, 7) = B₁ + B₃ + B₅ + B₇
        </div>

        <p class="small">Para resolver el caso f&iacute;sico de m&uacute;ltiples pulsadores presionados simult&aacute;neamente, se aplica la jerarqu&iacute;a de prioridad estricta B7 &gt; B6 &gt; ... &gt; B0. Las funciones m&iacute;nimas resultantes son:</p>

        <div class="math" style="font-size:9.5pt;padding:6px 10px;margin:8px 0">
          A₂ = B₇ + B₆ + B₅ + B₄<br/>
          A₁ = B₇ + B₆ + <span style="text-decoration:overline">B₅</span> &middot; <span style="text-decoration:overline">B₄</span> &middot; (B₃ + B₂)<br/>
          A₀ = B₇ + <span style="text-decoration:overline">B₆</span> &middot; B₅ + <span style="text-decoration:overline">B₆</span> &middot; <span style="text-decoration:overline">B₄</span> &middot; B₃ + <span style="text-decoration:overline">B₆</span> &middot; <span style="text-decoration:overline">B₄</span> &middot; <span style="text-decoration:overline">B₂</span> &middot; B₁
        </div>

        <p class="small">Esta l&oacute;gica combinatoria de 16 compuertas discretas queda sintetizada en el codificador de prioridad MSI SN74LS148, asegurando retardos menores a 14 ns y se&ntilde;al de validaci&oacute;n `SEL_VAL`.</p>
      </article>

      <div>
        <div class="diagram" style="padding:8px">
          <div style="display:flex;justify-content:space-between;align-items:baseline;margin-bottom:4px">
            <b class="small">FIGURA 4 &middot; MAPA DE KARNAUGH PARA EL BIT A2</b>
            <span class="stamp">REDUCCI&Oacute;N CAN&Oacute;NICA</span>
          </div>
          <img src="assets/figures/karnaugh.svg" alt="Mapa de Karnaugh para A2" style="width:100%;height:auto;display:block;">
        </div>
        <div class="caption"><strong>Figura 4. Mapa de Karnaugh de cuatro variables para el bit A2.</strong> Agrupamiento adyacente de 4 unos que consolida la activaci&oacute;n unificada de los canales 4, 5, 6 y 7.</div>

        <div class="rule" style="margin:12px 0"></div>

        <table class="tech-table" style="font-size:8pt">
          <thead>
            <tr><th>Canal</th><th>B7..B0 (pulsados)</th><th>A2</th><th>A1</th><th>A0</th><th>Salida Negada /A</th></tr>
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
    <div class="page-head"><span>05 / Desarrollo de c&aacute;tedra</span><span>L&oacute;gica de control y habilitaci&oacute;n de despacho</span></div>
    <div class="overline">Ecuaci&oacute;n can&oacute;nica de habilitaci&oacute;n y comprobaci&oacute;n</div>
    <h1 class="serif" style="font-size:24pt">Control y habilitaci&oacute;n (HAB).</h1>
    <div class="bar"></div>
    <div class="split">
      <article>
        <p class="lead">De acuerdo con el Objetivo Espec&iacute;fico 2 del anteproyecto, la autorizaci&oacute;n de entrega se formula mediante una compuerta AND de tres entradas:</p>
        
        <div class="math" style="font-size:12pt;padding:10px 14px;margin:10px 0;font-weight:bold;color:#0b3946">
          HAB = SEL_VAL &middot; CRED &middot; DISP_SEL
        </div>

        <p class="small">Esta ecuaci&oacute;n expresa la condici&oacute;n sine qua non del sistema: la se&ntilde;al de habilitaci&oacute;n `HAB` &uacute;nicamente toma el valor l&oacute;gico `1` cuando concurren en coincidencia temporal tres hechos verificados:</p>
        <p class="small">
          1. <b>SEL_VAL = 1:</b> El usuario ha presionado al menos un pulsador v&aacute;lido de la botonera B0..B7.<br/>
          2. <b>CRED = 1:</b> El sensor de moneda ha insertado un flanco v&aacute;lido memorizado en el flip-flop 74LS74A.<br/>
          3. <b>DISP_SEL = 1:</b> El multiplexor 74LS151 confirma que el sensor de inventario Dk del canal elegido est&aacute; cerrado (hay mercanc&iacute;a).
        </p>

        <p class="small">Adicionalmente, el anteproyecto contempla la funci&oacute;n l&oacute;gica opcional de aviso de bloqueo visual mediante compuertas OR/NOT:</p>
        <div class="math" style="font-size:10.5pt;padding:6px 10px;margin:8px 0;color:#0b3946">
          BLOQ = <span style="text-decoration:overline">CRED</span> + <span style="text-decoration:overline">DISP_SEL</span>
        </div>
        <p class="small">Esta se&ntilde;al enciende un indicador luminoso si falta saldo o no hay existencias, sin intervenir directamente sobre la habilitaci&oacute;n `HAB`.</p>
      </article>

      <div>
        <table class="tech-table" style="font-size:8.3pt;margin-bottom:10px">
          <thead>
            <tr><th>SEL_VAL</th><th>CRED</th><th>DISP_SEL</th><th>HAB</th><th>Estado Operativo</th></tr>
          </thead>
          <tbody>
            <tr><td>0</td><td>0</td><td>0</td><td><b>0</b></td><td>Reposo sin acci&oacute;n</td></tr>
            <tr><td>0</td><td>0</td><td>1</td><td><b>0</b></td><td>Hay stock, sin saldo</td></tr>
            <tr><td>0</td><td>1</td><td>0</td><td><b>0</b></td><td>Cr&eacute;dito, sin tecla</td></tr>
            <tr><td>0</td><td>1</td><td>1</td><td><b>0</b></td><td>Cr&eacute;dito, espera bot&oacute;n</td></tr>
            <tr><td>1</td><td>0</td><td>0</td><td><b>0</b></td><td>Tecla sin moneda ni stock</td></tr>
            <tr><td>1</td><td>0</td><td>1</td><td><b>0</b></td><td>Tecla sin moneda (veto)</td></tr>
            <tr><td>1</td><td>1</td><td>0</td><td><b>0</b></td><td>Producto agotado (veto)</td></tr>
            <tr style="background:#d7e8e8"><td>1</td><td>1</td><td>1</td><td><b>1</b></td><td><b>DESPACHO AUTORIZADO</b></td></tr>
          </tbody>
        </table>

        <div class="diagram" style="padding:6px">
          <div style="display:flex;justify-content:space-between;align-items:baseline;margin-bottom:2px">
            <b class="small" style="font-size:8pt">FIGURA 5 &middot; DECISIÓN AND Y DEMUX 74LS138</b>
            <span class="stamp">ACTIVACIÓN EXCLUSIVA</span>
          </div>
          <img src="assets/figures/demultiplexado.svg" alt="Demultiplexado con 74LS138" style="width:100%;height:auto;display:block;">
        </div>
        <div class="caption" style="margin-top:2px;font-size:7.8pt"><strong>Figura 5. Habilitaci&oacute;n can&oacute;nica.</strong> La compuerta AND excita el pin G1 del 74LS138, conmutando a bajo exactamente la l&iacute;nea /Yk elegida.</div>
      </div>
    </div>
    <div class="folio"><span>Desarrollo de c&aacute;tedra / Control y habilitaci&oacute;n</span><span>10</span></div>
  </div>
</section>
"""

    return [p6, p7, p8, p9, p10]
