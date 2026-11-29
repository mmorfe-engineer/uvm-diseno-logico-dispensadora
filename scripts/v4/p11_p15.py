"""Módulo de páginas 11 a 15 (Arquitectura, Bloques 1-3, Bloques 4-5, Bloque 6 FSM, Bloque 7 Potencia) para V4 Reorientado."""

def get_pages():
    p11 = """
<section class="page" id="p11">
  <div class="inner">
    <div class="page-head"><span>06 / Ingenier&iacute;a del sistema</span><span>L&aacute;mina general de arquitectura</span></div>
    <div class="overline">Arquitectura integral de siete bloques funcionales</div>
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
      El sistema procesa los 8 pulsadores de entrada (B0..B7) a trav&eacute;s de filtros anal&oacute;gicos pasabajos RC e inversores Schmitt-trigger 74HCT14 (Bloque 1), codificando la direcci&oacute;n con resoluci&oacute;n de prioridad mediante el integrado SN74LS148 (Bloque 2). El selector SN74LS151 eval&uacute;a el inventario disponible en bandejas (D0..D7) en el Bloque 3. La inserci&oacute;n de moneda valida el biestable s&iacute;ncrono 74LS74A (Bloque 4), transfiriendo el c&oacute;digo al registro de retenci&oacute;n CD74HCT273 mediante el multiplexor CD74HCT157 (Bloque 5). El control secuencial FSM y el temporizador en cascada 2x 74LS163A excitados por el oscilador TLC555 (Bloque 6) generan la se&ntilde;al de marcha `RUN`, decodificando el canal activo con el SN74LS138 hacia 8 drivers MOSFET con diodos flyback y corte angular por leva (Bloque 7).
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
        <p class="small">Los interruptores y pulsadores mec&aacute;nicos introducen oscilaciones transitorias de rebote met&aacute;lico de hasta 10 ms. Cada l&iacute;nea de entrada B0..B7 dispone de una resistencia de polarizaci&oacute;n pull-up independiente de 10 k&Omega;, una red pasabajos RC con R = 22 k&Omega; y C = 1 &mu;F (&tau; = 22 ms), acoplada a un inversor Schmitt-trigger CD74HCT14 con hist&eacute;resis de 1,1 V. La constante de tiempo absorbe los rebotes y entrega niveles l&oacute;gicos limpios al codificador.</p>
        
        <div class="diagram" style="margin:8px 0;padding:6px">
          <b class="small">FIGURA 7 &middot; CODIFICADOR CON PRIORIDAD 74LS148</b>
          <img src="assets/figures/prioridad.svg" alt="Circuito 74LS148" style="width:100%;height:auto;display:block;">
        </div>
        <p class="caption"><b>Figura 7. Etapa de codificaci&oacute;n SN74LS148.</b> El integrado convierte 8 l&iacute;neas activas en bajo a 3 bits negados. Los inversores 74HCT14 entregan A2..A0 en l&oacute;gica positiva.</p>
      </div>

      <div>
        <h3>Bloque 2 &middot; Codificador de prioridad 74LS148</h3>
        <p class="small">El SN74LS148 atiende la solicitud de mayor jerarqu&iacute;a num&eacute;rica (B7 &gt; ... &gt; B0). Su entrada /EI se conecta a masa (`GND`). La se&ntilde;al de grupo /GS pasa a nivel bajo al pulsar cualquier tecla; al invertirse con una compuerta NOT genera la se&ntilde;al `SEL_VAL = 1`, requerida por la compuerta AND de habilitaci&oacute;n.</p>

        <div class="rule" style="margin:10px 0"></div>

        <h3>Bloque 3 &middot; Multiplexado de existencias 74LS151</h3>
        <p class="small">El selector SN74LS151 recibe en sus entradas D0..D7 los microswitches de fin de inventario de cada bandeja. Sus entradas selectoras S2..S0 se conectan a A2..A0. La salida directa Y entrega la se&ntilde;al `DISP_SEL`, confirmando en tiempo real si el producto solicitado est&aacute; disponible antes de autorizar el despacho.</p>

        <div class="sidebar" style="margin-top:10px;padding:8px 10px">
          <b class="small">CONEXIONES PRINCIPALES DE ENTRADA</b>
          <p class="small" style="margin:4px 0 0;font-size:8pt">
            &bull; 74LS148: Pin 5 (/EI a masa), Pin 14 (/GS a inv NOT), Pines 6,7,9 (/A2../A0).<br/>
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
    <div class="page-head"><span>06 / Ingenier&iacute;a del sistema</span><span>Bloques 4 y 5 &middot; Memoria y retenci&oacute;n</span></div>
    <div class="overline">Autorizaci&oacute;n e inmunidad a manipulaciones</div>
    <h1 class="serif" style="font-size:24pt">Cr&eacute;dito s&iacute;ncrono y cerrojo de direcci&oacute;n.</h1>
    <div class="bar"></div>

    <div class="split">
      <div>
        <h3>Bloque 4 &middot; Registro de cr&eacute;dito s&iacute;ncrono (74LS74A)</h3>
        <p class="small">La se&ntilde;al del monedero se acondiciona mediante red RC (&tau; = 22 ms) e inversor Schmitt. El pulso limpio ataca el terminal de reloj CLK del flip-flop 74LS74A (U12A). La entrada D se mantiene a +5 V (`1`). En el flanco positivo de inserci&oacute;n, la salida Q pasa a nivel alto (`CRED = 1`), autorizando la selecci&oacute;n de producto.</p>
        <p class="small">Al completarse la entrega o dispararse el timeout, el pulso FIN/RESET ataca a trav&eacute;s de un inversor el terminal de borrado /CLR, devolviendo el flip-flop a reposo (`CRED = 0`).</p>

        <div class="rule" style="margin:10px 0"></div>

        <h3>Bloque 5 &middot; Cerrojo de canal (74HCT273 y 74HCT157)</h3>
        <p class="small">Durante el giro del motorreductor, el usuario podr&iacute;a pulsar otra tecla para alterar la direcci&oacute;n decodificada. Para blindar el canal, el bus A2..A0 se conecta al multiplexor CD74HCT157 y al registro CD74HCT273.</p>
        <p class="small">En reposo (`LOCK = 0`), el 157 transfiere A2..A0. Al validarse la orden de despacho (`HAB = 1`), el registro memoriza el canal en R2..R0 y la se&ntilde;al `LOCK` conmuta el 157 para realimentar las salidas R, aislando por completo la botonera externa durante todo el ciclo de entrega.</p>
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
            &bull; Flanco CLK de captura: Disparado por la orden `HAB` tras comprobar cr&eacute;dito y stock.<br/>
            &bull; Tiempo de establecimiento t_su: 15 ns m&iacute;nimo en CD74HCT273.<br/>
            &bull; Retenci&oacute;n garantizada: R2..R0 permanece inmutable hasta el estado E3 (Liberaci&oacute;n).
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
    <div class="overline">M&aacute;quina de estados finitos y protecci&oacute;n s&iacute;ncrona</div>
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
          T<sub>high</sub> = 0,693 &middot; (R<sub>A</sub> + R<sub>B</sub>) &middot; C<sub>T</sub> = 5,30 ms<br/>
          T<sub>low</sub>  = 0,693 &middot; R<sub>B</sub> &middot; C<sub>T</sub> = 4,61 ms<br/>
          Periodo T = 9,91 ms &approx; 10 ms (f = 100,7 Hz)
        </div>
      </div>

      <div>
        <h3 style="font-size:11pt">Temporizador en cascada 74LS163A</h3>
        <p class="small">Dos contadores s&iacute;ncronos de 4 bits SN74LS163A (U15 y U16) constituyen un divisor por 256. El pin RCO de U15 habilita a U16:</p>
        <div class="math" style="font-size:8.5pt;padding:6px;margin:6px 0;text-align:left">
          T<sub>timeout</sub> = 256 &middot; T = 256 &middot; 9,91 ms = 2,537 s &approx; 2,56 s
        </div>
        <p class="small" style="font-size:8pt;margin-top:4px">
          Si transcurren 2,56 s de giro sin detecci&oacute;n en tolva (`FIN = 1`), la l&iacute;nea TC pasa a nivel alto activando el estado E4 (`FAULT`), apagando el motor de inmediato para evitar da&ntilde;os mec&aacute;nicos.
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
    <div class="page-head"><span>06 / Ingenier&iacute;a del sistema</span><span>Bloque 7 &middot; Etapa de potencia y conmutaci&oacute;n</span></div>
    <div class="overline">Conmutaci&oacute;n inductiva por canal y protecci&oacute;n flyback</div>
    <h1 class="serif" style="font-size:24pt">Interfaz de potencia por canal.</h1>
    <div class="bar"></div>

    <div class="diagram-full" style="padding:10px;margin-bottom:12px">
      <div style="display:flex;justify-content:space-between;align-items:baseline;margin-bottom:6px">
        <b class="small">FIGURA 10 &middot; ESQUEMA EL&Eacute;CTRICO COMPLETO DEL DRIVER DE POTENCIA INDIVIDUAL</b>
        <span class="stamp">L&Aacute;MINA DE ESTUDIO A P&Aacute;GINA COMPLETA</span>
      </div>
      <img src="assets/figures/etapa_potencia.svg" alt="Driver MOSFET de potencia con protecci&oacute;n flyback" style="width:100%;height:auto;max-height:120mm;display:block;">
    </div>

    <div class="caption" style="margin-top:0;margin-bottom:14px;font-size:8.5pt;line-height:1.32">
      <strong>Figura 10. Interfaz de conmutaci&oacute;n inductiva independiente por canal (Canales 0 a 7).</strong> 
      La salida activa en bajo /Yk del decodificador SN74LS138 es invertida por una compuerta Schmitt-trigger 74HCT14, entregando un nivel alto (+5 V) hacia la resistencia de compuerta RG = 1,2 k&Omega;. El transistor MOSFET canal N de nivel l&oacute;gico IRLZ44N (o AO3400A) conmuta a conducci&oacute;n plena con R_DS(on) &le; 0,028 &Omega;, conectando a masa el borne negativo del motorreductor Pololu 1094 alimentado a +6 V CC. El diodo rectificador de silicio est&aacute;ndar 1N4007 conectado en antiparalelo con el motor suprime los picos de fuerza contraelectromotriz de desconexi&oacute;n. El microswitch de leva SLk corta mec&aacute;nicamente la alimentaci&oacute;n al completar la vuelta exacta de 360&deg;.
    </div>

    <div class="col2" style="gap:14px">
      <div class="feature" style="padding:10px">
        <b class="small" style="font-size:8.5pt">C&Aacute;LCULO DE POLARIZACI&Oacute;N DE COMPUERTA</b>
        <p class="small" style="margin-top:4px;font-size:8.2pt;line-height:1.25">
          &bull; <b>Resistencia RG = 1,2 k&Omega;:</b> Limita la corriente transitoria de carga de la capacidad C_iss (&approx; 1700 pF) a I_peak &le; 4,1 mA, dentro del rango seguro admitido por el 74HCT14.<br/>
          &bull; <b>Resistencia RPD = 100 k&Omega;:</b> Garantiza V_GS = 0 V durante el encendido y reinicios.
        </p>
      </div>

      <div class="feature" style="padding:10px">
        <b class="small" style="font-size:8.5pt">SUPRESI&Oacute;N DE ENERG&Iacute;A INDUCTIVA FLYBACK</b>
        <p class="small" style="margin-top:4px;font-size:8.2pt;line-height:1.25">
          Al abrir el transistor, la inductancia del bobinado induce una tensi&oacute;n inversa que polariza en directa el diodo 1N4007. La tensi&oacute;n m&aacute;xima de drenador queda fijada a V_DS &le; 6 V + 0,8 V = 6,8 V, protegiendo con holgura la tensi&oacute;n de ruptura del MOSFET (V_DSS = 55 V).
        </p>
      </div>
    </div>

    <div class="folio"><span>Ingenier&iacute;a del sistema / Bloque 7 &middot; Potencia</span><span>15</span></div>
  </div>
</section>
"""

    return [p11, p12, p13, p14, p15]
