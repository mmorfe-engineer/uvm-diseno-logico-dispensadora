"""Módulo de páginas 11 a 15 para el libro técnico V4 (UVM 2026-C)."""

def get_pages():
    p11 = """
<section class="page" id="p11">
  <div class="inner">
    <div class="page-head"><span>06 / Ingenier&iacute;a del sistema</span><span>L&aacute;mina general de arquitectura</span></div>
    <div class="overline">Arquitectura integral de siete bloques</div>
    <h1 class="serif" style="font-size:24pt">El camino del dato al motor.</h1>
    <div class="bar"></div>
    
    <div class="diagram" style="padding:8px;margin-bottom:8px">
      <div style="display:flex;justify-content:space-between;align-items:baseline;margin-bottom:4px">
        <b class="small">FIGURA 6 &middot; DIAGRAMA DE BLOQUES FUNCIONALES DE LA DISPENSADORA AUTOM&Aacute;TICA TTL</b>
        <span class="stamp">ESPECIFICACI&Oacute;N CAN&Oacute;NICA DE C&Aacute;TEDRA</span>
      </div>
      <img src="assets/figures/arquitectura_bloques.svg" alt="Arquitectura general de 7 bloques" style="width:100%;height:auto;max-height:168mm;display:block;">
    </div>

    <div class="caption" style="margin-top:6px;font-size:8.3pt;line-height:1.3">
      <strong>Figura 6. Arquitectura modular de 7 bloques funcionales de la dispensadora autom&aacute;tica de golosinas.</strong>
      El sistema procesa los 8 pulsadores de entrada (K0..K7) a trav&eacute;s de filtros anal&oacute;gicos pasabajos RC e inversores Schmitt-trigger 74HCT14 (Bloque 1), codificando la direcci&oacute;n con resoluci&oacute;n de prioridad mediante el integrado SN74LS148 (Bloque 2). El selector SN74LS151 eval&uacute;a el inventario disponible en bandejas (D0..D7) en el Bloque 3. La inserci&oacute;n de moneda valida el biestable s&iacute;ncrono 74LS74A (Bloque 4), transfiriendo el c&oacute;digo al registro de retenci&oacute;n CD74HCT273 mediante el multiplexor CD74HCT157 (Bloque 5). El control secuencial FSM y el temporizador en cascada 2x 74LS163A excitados por el oscilador TLC555 (Bloque 6) generan la se&ntilde;al de marcha `RUN`, decodificando el canal activo con el SN74LS138 hacia 8 drivers MOSFET con diodos flyback y corte angular por leva (Bloque 7).
    </div>

    <div class="folio"><span>Ingenier&iacute;a del sistema / Arquitectura de 7 bloques</span><span>11</span></div>
  </div>
</section>
"""

    p12 = """
<section class="page" id="p12">
  <div class="inner">
    <div class="page-head"><span>06 / Ingenier&iacute;a del sistema</span><span>Bloques 1, 2 y 3 &middot; Entrada y selecci&oacute;n</span></div>
    <div class="overline">Acondicionamiento y captura combinacional</div>
    <h1 class="serif" style="font-size:24pt">Acondicionamiento, prioridad y stock.</h1>
    <div class="bar"></div>

    <div class="split">
      <div>
        <h3>Bloque 1 &middot; Filtro RC y anti-rebotes</h3>
        <p class="small">Los pulsadores mec&aacute;nicos introducen oscilaciones de rebote de hasta 10 ms. Cada l&iacute;nea de entrada incorpora una red pasabajos RC con R = 22 k&Omega; y C = 1 &mu;F (&tau; = 22 ms), acoplada a un inversor Schmitt-trigger CD74HCT14 con hist&eacute;resis de 1,1 V (V_T+ = 2,7 V, V_T- = 1,6 V). La constante de tiempo garantiza que transitorios par&aacute;sitos no generen conmutaciones espurias en el bus digital.</p>
        
        <div class="diagram" style="margin:8px 0;padding:6px">
          <b class="small">FIGURA 7 &middot; CODIFICADOR CON PRIORIDAD 74LS148</b>
          <img src="assets/figures/prioridad.svg" alt="Circuito 74LS148" style="width:100%;height:auto;display:block;">
        </div>
        <p class="caption"><b>Figura 7. Etapa de codificaci&oacute;n SN74LS148.</b> El integrado convierte 8 l&iacute;neas activas en bajo a 3 bits negados. Los inversores 74HCT14 entregan A2..A0 en l&oacute;gica positiva.</p>
      </div>

      <div>
        <h3>Bloque 2 &middot; Codificador de prioridad 74LS148</h3>
        <p class="small">El SN74LS148 selecciona la solicitud de mayor jerarqu&iacute;a num&eacute;rica. Su entrada de habilitaci&oacute;n /EI se conecta a masa (`GND`). La se&ntilde;al de grupo /GS pasa a nivel bajo cuando al menos una l&iacute;nea est&aacute; activa; al invertirse mediante una compuerta 74HCT14 se obtiene la bandera de validaci&oacute;n `SEL_VAL = 1`.</p>

        <div class="rule" style="margin:10px 0"></div>

        <h3>Bloque 3 &middot; Multiplexado de existencias 74LS151</h3>
        <p class="small">El selector SN74LS151 recibe en sus entradas de datos D0..D7 las se&ntilde;ales de los sensores de inventario de cada canal. Sus entradas de selecci&oacute;n S2..S0 se conectan directamente al bus A2..A0. La salida directa Y entrega la se&ntilde;al `DISP_SEL`, confirmando de inmediato si la golosina seleccionada se encuentra disponible en almac&eacute;n.</p>

        <div class="sidebar" style="margin-top:10px;padding:8px 10px">
          <b class="small">CONEXIONES PRINCIPALES DE ENTRADA</b>
          <p class="small" style="margin:4px 0 0;font-size:8pt">
            &bull; 74LS148: Pin 5 (/EI a masa), Pin 14 (/GS a inv 7414), Pines 6,7,9 (/A2../A0).<br/>
            &bull; 74LS151: Pin 7 (/G a masa), Pin 5 (Y como `DISP_SEL`), Pines 9,10,11 (S0..S2).<br/>
            &bull; Consumo en reposo: 42 mA en l&oacute;gica combinacional (+5 V CC).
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
    <div class="page-head"><span>06 / Ingenier&iacute;a del sistema</span><span>Bloques 4 y 5 &middot; Memoria y cerrojo</span></div>
    <div class="overline">Autorizaci&oacute;n e inmunidad a manipulaciones</div>
    <h1 class="serif" style="font-size:24pt">Cr&eacute;dito s&iacute;ncrono y cerrojo de direcci&oacute;n.</h1>
    <div class="bar"></div>

    <div class="split">
      <div>
        <h3>Bloque 4 &middot; Registro de cr&eacute;dito s&iacute;ncrono (74LS74A)</h3>
        <p class="small">La se&ntilde;al del monedero mec&aacute;nico o &oacute;ptico se filtra mediante una red RC (&tau; = 22 ms) e inversor Schmitt-trigger. El pulso limpio ataca el terminal de reloj CLK1 del flip-flop s&iacute;ncrono 74LS74A (U12A). La entrada D1 est&aacute; permanentemente fijada a +5 V (`1`). En el flanco positivo de inserci&oacute;n, la salida Q1 pasa a nivel alto (`CRED = 1`), autorizando la selecci&oacute;n de producto.</p>
        <p class="small">Una vez completada la entrega de la golosina o al expirar el tiempo m&aacute;ximo de seguridad, la m&aacute;quina de estados activa la se&ntilde;al de borrado s&iacute;ncrono, devolviendo el flip-flop a reposo (`CRED = 0`).</p>

        <div class="rule" style="margin:10px 0"></div>

        <h3>Bloque 5 &middot; Cerrojo de canal (74HCT273 y 74HCT157)</h3>
        <p class="small">Durante el giro del motor (que dura aproximadamente 1,2 s), el usuario podr&iacute;a presionar otro bot&oacute;n para alterar el c&oacute;digo de canal. Para evitarlo, el bus codificado A2..A0 se conecta al multiplexor CD74HCT157 y a un registro octal CD74HCT273.</p>
        <p class="small">En reposo (`LOCK = 0`), el 157 transfiere A2..A0 hacia las entradas del registro. Al producirse la orden de arranque (`PEDIDO = 1`), el registro captura la direcci&oacute;n en R2..R0 y la se&ntilde;al `LOCK` conmuta el multiplexor 157 para realimentar las salidas R hacia las entradas del cerrojo, aislando totalmente la botonera exterior.</p>
      </div>

      <div>
        <div class="diagram" style="padding:6px;margin-bottom:8px">
          <div style="display:flex;justify-content:space-between;align-items:baseline;margin-bottom:4px">
            <b class="small">FIGURA 8 &middot; ACONDICIONAMIENTO Y CERROJO</b>
            <span class="stamp">RETENCI&Oacute;N DETERMINISTA</span>
          </div>
          <img src="assets/figures/acondicionamiento.svg" alt="Acondicionamiento y cerrojo de direcci&oacute;n" style="width:100%;height:auto;display:block;">
        </div>
        <div class="caption"><strong>Figura 8. Interfaz de acondicionamiento RC y lazo de captura s&iacute;ncrona.</strong> Red pasabajos, inversor Schmitt 74HCT14 y sincronizaci&oacute;n hacia el bus de retenci&oacute;n de canal R2..R0.</div>

        <div class="sidebar" style="margin-top:10px;padding:8px 10px">
          <b class="small">CONDICIONES DE DISPARO DEL CERROJO</b>
          <p class="small" style="margin:4px 0 0;font-size:8pt">
            &bull; Flanco CLK de captura: Disparado por la se&ntilde;al `PEDIDO` tras validar cr&eacute;dito y existencias.<br/>
            &bull; Tiempo de establecimiento t_su: 15 ns m&iacute;nimo en 74HCT273.<br/>
            &bull; Retenci&oacute;n garantizada: R2..R0 permanece inmutable hasta la transici&oacute;n a estado E3 (Liberaci&oacute;n).
          </p>
        </div>
      </div>
    </div>

    <div class="folio"><span>Ingenier&iacute;a del sistema / Bloques 4 y 5</span><span>13</span></div>
  </div>
</section>
"""

    p14 = r"""
<section class="page" id="p14">
  <div class="inner">
    <div class="page-head"><span>06 / Ingenier&iacute;a del sistema</span><span>Bloque 6 &middot; Control secuencial y temporizaci&oacute;n</span></div>
    <div class="overline">M&aacute;quina de estados finitos y protecci&oacute;n</div>
    <h1 class="serif" style="font-size:24pt">FSM, reloj y temporizador de seguridad.</h1>
    <div class="bar"></div>

    <div class="diagram-full" style="padding:8px;margin-bottom:8px">
      <div style="display:flex;justify-content:space-between;align-items:baseline;margin-bottom:4px">
        <b class="small">FIGURA 9 &middot; GRAFO DE ESTADOS DEL AUT&Oacute;MATA S&Iacute;NCRONO DE CONTROL (FSM MOORE)</b>
        <span class="stamp">ESCALA COMPLETA DE ESTUDIO</span>
      </div>
      <img src="assets/figures/fsm_estados.svg" alt="Grafo de estados FSM" style="width:100%;height:auto;max-height:82mm;display:block;">
    </div>
    <div class="caption" style="margin-top:0;margin-bottom:10px;font-size:8.3pt;line-height:1.25">
      <strong>Figura 9. Aut&oacute;mata determinista s&iacute;ncrono de 5 estados (FSM Moore).</strong> Estados operativos: E0 (Espera, CRED=0, RUN=0), E1 (Selecci&oacute;n y evaluaci&oacute;n de existencias), E2 CAPTURA (Carga de R2..R0 con salidas inhibidas), E2 MARCHA (RUN=1, excitaci&oacute;n de motorreductor), E3 (Fin exitoso por impacto en tolva con rearme de cerrojo) y E4 (Bloqueo de emergencia por timeout de 2,56 s).
    </div>

    <div class="col2" style="gap:14px">
      <div>
        <h3 style="font-size:11pt">C&aacute;lculo anal&iacute;tico del reloj TLC555</h3>
        <p class="small">El oscilador astable TLC555 LinCMOS opera con R_A = 10 k&Omega;, R_B = 66,5 k&Omega; (1%) y C_T = 100 nF (pel&iacute;cula):</p>
        <div class="math" style="font-size:8.5pt;padding:6px;margin:6px 0;text-align:left">
          T_{high} = 0,693 \cdot (R_A + R_B) \cdot C_T = 5,30\text{ ms}<br/>
          T_{low}  = 0,693 \cdot R_B \cdot C_T = 4,61\text{ ms}<br/>
          Periodo } T = 9,91\text{ ms } \approx 10\text{ ms } (f = 100,7\text{ Hz})
        </div>
      </div>

      <div>
        <h3 style="font-size:11pt">Temporizador en cascada 74LS163A</h3>
        <p class="small">Dos contadores s&iacute;ncronos de 4 bits SN74LS163A (U15 y U16) constituyen un divisor por 256. El pin RCO de U15 habilita a U16:</p>
        <div class="math" style="font-size:8.5pt;padding:6px;margin:6px 0;text-align:left">
          T_{timeout} = 256 \cdot T = 256 \cdot 9,91\text{ ms} = 2,537\text{ s} \approx 2,56\text{ s}
        </div>
        <p class="small" style="font-size:8pt;margin-top:4px">
          Si transcurren 2,56 s de giro sin detecci&oacute;n de producto en tolva (`FIN = 1`), la se&ntilde;al TC pasa a nivel alto activando el estado E4 (`FAULT`), apagando el motor de inmediato.
        </p>
      </div>
    </div>

    <div class="folio"><span>Ingenier&iacute;a del sistema / Bloque 6 &middot; Control FSM</span><span>14</span></div>
  </div>
</section>
"""

    p15 = """
<section class="page" id="p15">
  <div class="inner">
    <div class="page-head"><span>06 / Ingenier&iacute;a del sistema</span><span>Bloque 7 &middot; Etapa de potencia y actuadores</span></div>
    <div class="overline">Conmutaci&oacute;n de alta corriente y supresi&oacute;n inductiva</div>
    <h1 class="serif" style="font-size:24pt">Potencia, MOSFETs y protecci&oacute;n flyback.</h1>
    <div class="bar"></div>

    <div class="split">
      <div>
        <div class="diagram" style="padding:6px;margin-bottom:8px">
          <div style="display:flex;justify-content:space-between;align-items:baseline;margin-bottom:4px">
            <b class="small">FIGURA 10 &middot; ESQUEMA DEL DRIVER DE POTENCIA</b>
            <span class="stamp">CANAL INDEPENDIENTE</span>
          </div>
          <img src="assets/figures/etapa_potencia.svg" alt="Driver MOSFET de potencia con protecci&oacute;n" style="width:100%;height:auto;display:block;">
        </div>
        <div class="caption"><strong>Figura 10. Interfaz de conmutaci&oacute;n inductiva por canal.</strong> El inversor 74HCT14 convierte la salida activa en bajo /Yk del decodificador 74LS138 en nivel alto (+5 V). El MOSFET IRLZ44N satura r&aacute;pidamente y el diodo 1N4007 suprime picos inductivos de desconexi&oacute;n.</div>
      </div>

      <div>
        <img src="assets/fotos/canales.jpg" alt="Bandejas de canales helicoidales" style="width:100%;height:140px;object-fit:cover;border:1px solid var(--grid);border-radius:2px;margin-bottom:8px">
        <div class="caption" style="margin-top:0;margin-bottom:10px"><b>Figura 11. Espirales helicoidales con motorreductores 6 V CC.</b> Acoplamiento mec&aacute;nico directo con levas de corte angular de 360&deg; para paro sincronizado.</div>

        <h3 style="font-size:11pt">C&aacute;lculo de par&aacute;metros del driver</h3>
        <p class="small">
          &bull; <b>Resistencia de compuerta (R_G = 1,2 k&Omega;):</b> Limita la corriente transitoria de carga del condensador C_iss (&approx; 1700 pF) a un m&aacute;ximo seguro I_peak &le; 4,1 mA, dentro del rango admitido por el 74HCT14.<br/>
          &bull; <b>Resistencia pull-down (R_PD = 100 k&Omega;):</b> Fija la compuerta a potencial cero durante el encendido del sistema y reinicios por supervisor MCP130.<br/>
          &bull; <b>Diodo volante 1N4007 / 1N5819:</b> Diodo de silicio en antiparalelo (c&aacute;todo a +6 V, &aacute;nodo a drenador) que limita la sobretensi&oacute;n flyback a V_DS &le; 6,8 V, protegiendo holgadamente la tensi&oacute;n de ruptura del transistor (V_DSS = 55 V).
        </p>
      </div>
    </div>

    <div class="folio"><span>Ingenier&iacute;a del sistema / Bloque 7 &middot; Potencia</span><span>15</span></div>
  </div>
</section>
"""

    return [p11, p12, p13, p14, p15]
