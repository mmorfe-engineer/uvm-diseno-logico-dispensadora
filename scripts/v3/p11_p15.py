def get_pages():
    p11 = """
<section class="page" id="p11">
  <div class="inner">
    <div class="page-head"><span>06 / Ingenier&iacute;a del sistema</span><span>L&aacute;mina general de arquitectura</span></div>
    <div class="overline">Arquitectura integral de 7 bloques</div>
    <h1 class="serif" style="font-size:26pt">El camino del dato al motor.</h1>
    <div class="bar"></div>
    
    <div class="diagram" style="padding:10px">
      <div style="display:flex;justify-content:space-between;align-items:baseline;margin-bottom:6px">
        <b class="small">FIGURA 6 &middot; DIAGRAMA DE BLOQUES DE LA DISPENSADORA AUTOM&Aacute;TICA TTL</b>
        <span class="stamp">ESPECIFICACI&Oacute;N CAN&Oacute;NICA DE C&Aacute;TEDRA</span>
      </div>
      <img src="assets/figures/arquitectura_bloques.svg" alt="Arquitectura general de 7 bloques" style="width:100%;height:auto;max-height:175mm;display:block;">
    </div>

    <div class="caption" style="margin-top:8px">
      <strong>Figura 6. Arquitectura modular de 7 bloques funcionales de la dispensadora autom&aacute;tica.</strong> El sistema procesa los 8 pulsadores de entrada (K0..K7) a trav&eacute;s de filtros pasabajos RC e inversores Schmitt 74HCT14 (Bloque 1), codificando la direcci&oacute;n con prioridad mediante el SN74LS148 (Bloque 2). El SN74LS151 eval&uacute;a las existencias (D0..D7) en el Bloque 3. La moneda valida el biestable de cr&eacute;dito 74LS74A (Bloque 4), transfiriendo la direcci&oacute;n al registro de retenci&oacute;n CD74HCT273 gobernado por el selector CD74HCT157 (Bloque 5). La FSM y el temporizador en cascada 2x 74LS163A excitados por el oscilador TLC555 (Bloque 6) habilitan la se&ntilde;al `RUN`, decodificando el canal activo con el SN74LS138 hacia 8 drivers MOSFET con protecci&oacute;n flyback y corte por leva (Bloque 7).
    </div>

    <div class="folio"><span>Ingenier&iacute;a del sistema / Arquitectura de 7 bloques</span><span>11</span></div>
  </div>
</section>
"""

    p12 = """
<section class="page" id="p12">
  <div class="inner">
    <div class="page-head"><span>06 / Ingenier&iacute;a del sistema</span><span>Bloques 1, 2 y 3 &middot; Entrada y selecci&oacute;n</span></div>
    <div class="overline">Acondicionamiento y captura l&oacute;gica</div>
    <h1 class="serif" style="font-size:26pt">Acondicionamiento, prioridad y stock.</h1>
    <div class="bar"></div>

    <div class="split">
      <div>
        <h3>Bloque 1 &middot; Filtro RC y anti-rebotes</h3>
        <p class="small">Los interruptores mec&aacute;nicos presentan rebotes met&aacute;licos de hasta 10 ms. Cada una de las 18 l&iacute;neas de entrada incorpora una red paso bajo RC con resistencia de 22 k&Omega; y condensador de 1 &mu;F (&tau; = 22 ms), seguida por un inversor Schmitt-trigger CD74HCT14 (V_T+ = 2,7 V, V_T- = 1,6 V). La histeresis V_H &approx; 1,1 V garantiza salidas digitales limpias sin ruidos.</p>
        
        <div class="diagram" style="margin:10px 0;padding:6px">
          <b class="small">FIGURA 7 &middot; CODIFICADOR CON PRIORIDAD</b>
          <img src="assets/figures/prioridad.svg" alt="Circuito 74LS148" style="width:100%;height:auto;display:block;">
        </div>
        <p class="caption"><b>Figura 7. Etapa de codificaci&oacute;n SN74LS148.</b> El integrado convierte 8 l&iacute;neas activas en bajo a 3 bits negados. Los inversores 74HCT14 entregan A2..A0 en l&oacute;gica positiva.</p>
      </div>

      <div>
        <h3>Bloque 2 &middot; Codificador de prioridad 74LS148</h3>
        <p class="small">El SN74LS148 atiende al bot&oacute;n de mayor peso num&eacute;rico. Su patilla de habilitaci&oacute;n de entrada /EI se conecta a masa (`GND`). La se&ntilde;al de grupo /GS pasa a nivel bajo cuando existe al menos una entrada presionada. Al invertirla se genera `SEL_VAL = 1`, indicando que el c&oacute;digo A2..A0 representa una selecci&oacute;n v&aacute;lida.</p>

        <div class="rule" style="margin:12px 0"></div>

        <h3>Bloque 3 &middot; Multiplexado de existencias 74LS151</h3>
        <p class="small">El selector SN74LS151 conecta a sus entradas D0..D7 los microswitches de palanca de fin de inventario de cada bandeja. Sus selectores S2..S0 reciben el bus de direcci&oacute;n codificado A2..A0. La salida directa Y genera la se&ntilde;al `DISP_SEL`, reflejando instant&aacute;neamente si el producto requerido tiene stock disponible antes de iniciar la transacci&oacute;n.</p>

        <div class="sidebar" style="margin-top:12px">
          <b class="small">PINOUT DE CONTROL</b>
          <p class="small" style="margin:4px 0 0">
            &bull; 74LS148: Pin 5 (/EI a GND), Pin 14 (/GS a inv), Pines 6,7,9 (/A2../A0).<br/>
            &bull; 74LS151: Pin 7 (/G a GND), Pin 5 (Y como `DISP_SEL`), Pines 9,10,11 (S0..S2).
          </p>
        </div>
      </div>
    </div>

    <div class="folio"><span>Ingenier&iacute;a del sistema / Bloques 1, 2 y 3</span><span>12</span></div>
  </div>
</section>
"""

    p13 = """
<section class="page" id="p13">
  <div class="inner">
    <div class="page-head"><span>06 / Ingenier&iacute;a del sistema</span><span>Bloques 4 y 5 &middot; Memoria y retenci&oacute;n</span></div>
    <div class="overline">Gesti&oacute;n de estado y seguridad de bus</div>
    <h1 class="serif" style="font-size:26pt">Cr&eacute;dito s&iacute;ncrono y cerrojo de direcci&oacute;n.</h1>
    <div class="bar"></div>

    <div class="split">
      <article>
        <h3>Bloque 4 &middot; Memoria de cr&eacute;dito s&iacute;ncrona</h3>
        <p class="small">El cr&eacute;dito se administra mediante un biestable s&iacute;ncrono tipo D (U12A, SN74LS74A) disparado por el reloj maestro del sistema `CLK`. La entrada D_CRED implementa la ecuaci&oacute;n:</p>
        <p class="small" style="font-family:monospace;background:#eef3f2;padding:8px;border-left:3px solid var(--teal)">
          D_CRED = (CRED + FLANCO_MON) &middot; !RESET_CRED
        </p>
        <p class="small">La se&ntilde;al `FLANCO_MON` detecta la transici&oacute;n positiva de la moneda mediante biestables previos de sincronizaci&oacute;n. El cr&eacute;dito se extingue cuando `RESET_CRED = 1`, activado por finalizaci&oacute;n exitosa (`DONE = 1`) o disparo por timeout (`TRIP = 1`). Esto impide reintentos no autorizados o doble despacho con una sola moneda.</p>

        <div class="sidebar" style="margin-top:14px">
          <div class="overline" style="margin-bottom:4px">Inmunidad a moneda atascada</div>
          <p class="small" style="margin:0">Si el microswitch de moneda se queda presionado indefinidamente, el detector de flancos ignora el nivel alto continuo: se exige obligatoriamente un nuevo flanco de subida precedido por retorno a nivel bajo.</p>
        </div>
      </article>

      <div>
        <h3>Bloque 5 &middot; Cerrojo de direcci&oacute;n (CD74HCT273 + 157)</h3>
        <p class="small">Durante la operaci&oacute;n de giro del motorreductor (1,5 s a 2,0 s), el usuario podr&iacute;a soltar el bot&oacute;n o pulsar otro. Si el bus de direcci&oacute;n alimentase directamente al decodificador de potencia, el motor conmutar&iacute;a violentamente a otro canal en marcha, destruyendo los acoples mec&aacute;nicos.</p>
        <p class="small">Para asegurar inviolabilidad, la direcci&oacute;n A2..A0 se almacena en el registro octal s&iacute;ncrono CD74HCT273 (`U14`) en el ciclo de arranque (`LOAD = 1`), generando las l&iacute;neas registradas R2..R0.</p>
        <p class="small">El multiplexor cu&aacute;druple 2:1 CD74HCT157 (`U13`) conmuta entre el teclado en vivo (Ai) cuando la m&aacute;quina est&aacute; en reposo y la direcci&oacute;n retenida (Ri) mientras la m&aacute;quina se encuentra en la fase activa de despacho (`RUN = 1`).</p>
        
        <div class="feature" style="margin-top:14px">
          <span class="tag">RETENCI&Oacute;N INVARIANTE</span>
          <p class="small" style="margin-top:6px">Una vez energizado el motor de la bandeja seleccionada, el sistema queda completamente ciego ante cualquier pulsaci&oacute;n externa hasta la finalizaci&oacute;n completa de la vuelta de la espiral helicoidal.</p>
        </div>
      </div>
    </div>

    <div class="folio"><span>Ingenier&iacute;a del sistema / Bloques 4 y 5</span><span>13</span></div>
  </div>
</section>
"""

    p14 = """
<section class="page" id="p14">
  <div class="inner">
    <div class="page-head"><span>06 / Ingenier&iacute;a del sistema</span><span>Bloque 6 &middot; Control secuencial y temporizaci&oacute;n</span></div>
    <div class="overline">M&aacute;quina de estados finitos y protecci&oacute;n</div>
    <h1 class="serif" style="font-size:26pt">FSM, reloj y temporizador de seguridad.</h1>
    <div class="bar"></div>

    <div class="split">
      <div>
        <div class="diagram" style="padding:8px">
          <div style="display:flex;justify-content:space-between;align-items:baseline;margin-bottom:4px">
            <b class="small">FIGURA 8 &middot; GRAFO DE ESTADOS FSM</b>
            <span class="stamp">MODELO S&Iacute;NCRONO MOORE</span>
          </div>
          <img src="assets/figures/fsm_estados.svg" alt="Grafo de estados FSM" style="width:100%;height:auto;display:block;">
        </div>
        <div class="caption"><strong>Figura 8. Grafo de transiciones de la FSM de control.</strong> Estados deterministas: E0 (Reposo), E1 (Cr&eacute;dito v&aacute;lido), E2 (Despacho activo con temporizaci&oacute;n en marcha), E3 (Fin exitoso por impacto en tolva) y E4 (Falla por timeout de 2,56 s con bloqueo de seguridad).</div>
      </div>

      <div>
        <h3>C&aacute;lculo anal&iacute;tico del reloj TLC555</h3>
        <p class="small">El oscilador astable TLC555 opera con R_A = 10 k&Omega;, R_B = 66,5 k&Omega; (1%) y condensador de pel&iacute;cula C_T = 100 nF (5%):</p>
        <p class="small" style="font-family:monospace;background:#eef3f2;padding:6px;border-left:3px solid var(--teal)">
          T_high = 0,693 &middot; (RA + RB) &middot; CT = 5,30 ms<br/>
          T_low  = 0,693 &middot; RB &middot; CT        = 4,61 ms<br/>
          Periodo T = 9,91 ms &approx; 10 ms (f = 100,7 Hz)
        </p>

        <h3>Temporizador en cascada 74LS163A</h3>
        <p class="small">Dos contadores s&iacute;ncronos de 4 bits SN74LS163A (U15 y U16) forman un divisor por 256. La l&iacute;nea RCO del primer contador habilita al segundo:</p>
        <p class="small" style="font-family:monospace;background:#eef3f2;padding:6px;border-left:3px solid var(--teal)">
          T_timeout = 256 &middot; T = 256 &middot; 9,91 ms = 2,537 s &approx; 2,56 s
        </p>
        <p class="small">Si transcurren 2,56 s de giro sin que el sensor de tolva detecte la ca&iacute;da de la golosina (`FIN = 1`), la se&ntilde;al TC pasa a nivel alto activando el estado E4 (`FAULT`), desconectando el motor para evitar la rotura del motorreductor o el vaciado no controlado de mercanc&iacute;a.</p>
      </div>
    </div>

    <div class="folio"><span>Ingenier&iacute;a del sistema / Bloque 6</span><span>14</span></div>
  </div>
</section>
"""

    p15 = """
<section class="page" id="p15">
  <div class="inner">
    <div class="page-head"><span>06 / Ingenier&iacute;a del sistema</span><span>Bloque 7 &middot; Etapa de potencia y actuadores</span></div>
    <div class="overline">Conmutaci&oacute;n de alta corriente y supresi&oacute;n inductiva</div>
    <h1 class="serif" style="font-size:26pt">Potencia, MOSFETs y protecci&oacute;n flyback.</h1>
    <div class="bar"></div>

    <div class="split">
      <div>
        <div class="diagram" style="padding:8px">
          <div style="display:flex;justify-content:space-between;align-items:baseline;margin-bottom:4px">
            <b class="small">FIGURA 9 &middot; ESQUEMA DEL DRIVER DE POTENCIA</b>
            <span class="stamp">CANAL INDEPENDIENTE</span>
          </div>
          <img src="assets/figures/etapa_potencia.svg" alt="Driver MOSFET de potencia con protecci&oacute;n" style="width:100%;height:auto;display:block;">
        </div>
        <div class="caption"><strong>Figura 9. Interfaz de potencia independiente por canal.</strong> El inversor 74HCT14 convierte la orden activa en bajo /Yi del 74LS138 en +5 V hacia la compuerta del MOSFET IRLZ44N/AO3400A. El diodo flyback en antiparalelo absorbe el transitorio inductivo de desconexi&oacute;n.</div>
      </div>

      <div>
        <img src="assets/fotos/canales.jpg" alt="Bandejas de canales helicoidales" style="width:100%;height:140px;object-fit:cover;border:1px solid var(--grid);border-radius:2px;margin-bottom:8px">
        <div class="caption" style="margin-top:0;margin-bottom:10px"><b>Figura 10. Canales helicoidales con motorreductores 6 V CC.</b> Acople mec&aacute;nico directo de la espiral con leva de corte angular de 360&deg;.</div>

        <h3>C&aacute;lculo el&eacute;ctrico del driver</h3>
        <p class="small">
          &bull; <b>Resistencia de compuerta (R_G = 1,2 k&Omega;):</b> Limita el pico de corriente de carga del condensador de compuerta C_iss &approx; 1700 pF a I_peak &le; 4,1 mA, dentro del r&eacute;gimen seguro de salida del 74HCT14 (4 mA continuo).<br/>
          &bull; <b>Resistencia pull-down (R_PD = 100 k&Omega;):</b> Mantiene V_GS = 0 V durante transitorios de encendido y reinicio.<br/>
          &bull; <b>Diodo volante 1N4007 / 1N5819:</b> Diodo montado con c&aacute;todo a +6 V y &aacute;nodo a drenador. Al cortar el MOSFET, la inductancia del motor genera un pico inverso. El diodo entra en conducci&oacute;n directa sujetando V_DS(max) &le; 6,8 V, protegiendo con holgura la tensi&oacute;n de ruptura del transistor (V_DSS = 55 V).
        </p>
      </div>
    </div>

    <div class="folio"><span>Ingenier&iacute;a del sistema / Bloque 7</span><span>15</span></div>
  </div>
</section>
"""

    return [p11, p12, p13, p14, p15]
