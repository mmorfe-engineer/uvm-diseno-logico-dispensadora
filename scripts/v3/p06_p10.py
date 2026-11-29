def get_pages():
    p6 = """
<section class="page" id="p06">
  <div class="inner">
    <div class="page-head"><span>04 / Marco te&oacute;rico</span><span>Cap&iacute;tulo I &middot; L&oacute;gica combinacional</span></div>
    <div class="chapter-hero" style="margin-bottom:18px">
      <div class="overline" style="color:#85cbd0">Fundamentos de dise&ntilde;o digital</div>
      <h2 class="serif">La decisi&oacute;n combinacional</h2>
      <p class="small" style="color:#c7e4e7;margin-top:6px">&Aacute;lgebra de Boole, codificaci&oacute;n con prioridad y conmutaci&oacute;n de datos sin memoria.</p>
    </div>

    <div class="photo-essay" style="gap:14px;margin-bottom:16px">
      <div>
        <img src="assets/fotos/integrados.jpg" alt="Circuitos integrados l&oacute;gicos TTL y CMOS" style="width:100%;height:180px;object-fit:cover;border:1px solid var(--grid);border-radius:2px;">
        <p class="caption"><b>Figura 2. Dispositivos l&oacute;gicos DIP de peque&ntilde;a y mediana escala.</b> Muestra de circuitos integrados est&aacute;ndar TTL/CMOS montados en laboratorio para pruebas de caracterizaci&oacute;n l&oacute;gica (Archivo t&eacute;cnico UVM).</p>
      </div>
      <div>
        <h3>Del &aacute;lgebra al silicio</h3>
        <p class="small">Los sistemas combinacionales generan salidas dependientes exclusivamente del estado instant&aacute;neo de sus entradas. De acuerdo con Floyd (2015), la reducci&oacute;n de minit&eacute;rminos mediante mapas de Karnaugh minimiza el conteo de compuertas y el retardo de propagaci&oacute;n.</p>
        <div class="sidebar" style="margin-top:10px">
          <b class="small">DISPOSITIVOS CLAVE</b>
          <p class="small" style="margin:6px 0 0">&bull; <b>SN74LS148:</b> Codificador octal a binario con prioridad.<br/>&bull; <b>SN74LS151:</b> Selector de datos de 8 canales a 1.<br/>&bull; <b>SN74LS138:</b> Decodificador/demultiplexor 3 a 8.</p>
        </div>
      </div>
    </div>

    <div class="rule" style="margin:14px 0"></div>

    <div class="overline">Funciones combinacionales en la dispensadora</div>
    <div class="col2" style="gap:14px">
      <div class="feature">
        <span class="tag">CODIFICACI&Oacute;N CON PRIORIDAD</span>
        <p class="small" style="margin-top:8px">El SN74LS148 asigna precedencia estricta a la l&iacute;nea de mayor &iacute;ndice activo (/I7 &gt; /I6 &gt; .. &gt; /I0). Esto elimina cualquier ambig&uuml;edad cuando el usuario pulsa m&uacute;ltiples teclas simult&aacute;neamente, impidiendo activaciones cruzadas destructivas en los motores (Tocci et al., 2017).</p>
      </div>
      <div class="feature">
        <span class="tag">SELECCI&Oacute;N Y MULTIPLEXADO</span>
        <p class="small" style="margin-top:8px">El SN74LS151 opera como un conmutador multiposici&oacute;n digital. Enruta la se&ntilde;al del sensor de existencias del canal seleccionado (Di) hacia la l&iacute;nea de autorizaci&oacute;n `DISP_SEL`. Si el sensor detecta falta de producto (Di=0), el despacho se veta antes de activar potencia.</p>
      </div>
    </div>

    <div class="folio"><span>Marco te&oacute;rico / Cap&iacute;tulo I &middot; L&oacute;gica combinacional</span><span>06</span></div>
  </div>
</section>
"""

    p7 = """
<section class="page" id="p07">
  <div class="inner">
    <div class="page-head"><span>04 / Marco te&oacute;rico</span><span>Cap&iacute;tulo II &middot; L&oacute;gica secuencial</span></div>
    <div class="chapter-hero" style="margin-bottom:18px">
      <div class="overline" style="color:#85cbd0">Sincronizaci&oacute;n y memoria</div>
      <h2 class="serif">Estados, memoria y tiempo</h2>
      <p class="small" style="color:#c7e4e7;margin-top:6px">Biestables tipo D, cerrojos de registro, contadores s&iacute;ncronos y bases de tiempo astables.</p>
    </div>

    <div class="split">
      <article>
        <p class="lead">A diferencia de la l&oacute;gica pura, los sistemas secuenciales poseen memoria interna: su comportamiento depende de la secuencia hist&oacute;rica de entradas.</p>
        <p>En la dispensadora, la l&oacute;gica secuencial resuelve tres funciones indispensables: el registro del cr&eacute;dito monetario tras el paso de una moneda, la retenci&oacute;n inviolable de la direcci&oacute;n del producto durante el movimiento mec&aacute;nico, y la medici&oacute;n del tiempo m&aacute;ximo de entrega para protecci&oacute;n del motorreductor (Mano &amp; Ciletti, 2013).</p>
        <p>La m&aacute;quina de estados finitos (FSM) se estructura bajo el modelo s&iacute;ncrono de Moore, donde las salidas est&aacute;n libres de glitches transitorios combinacionales, gobernada por un reloj maestro de onda cuadrada.</p>
        <div class="sidebar" style="margin-top:14px">
          <div class="overline" style="margin-bottom:5px">Biestable SN74LS74A</div>
          <p class="small" style="margin:0">Flip-flop D con entradas as&iacute;ncronas de borrado (/CLR) y precarga (/PRE). Almacena el bit de cr&eacute;dito `CRED` sincronizado al flanco positivo de reloj.</p>
        </div>
      </article>

      <div>
        <table class="tech-table">
          <thead>
            <tr><th>Componente</th><th>Funci&oacute;n t&eacute;cnica</th><th>Tiempo prop.</th></tr>
          </thead>
          <tbody>
            <tr><td><b>TLC555</b></td><td>Oscilador astable 100,7 Hz (T &approx; 10 ms)</td><td>Rise: 15 ns</td></tr>
            <tr><td><b>74LS163A (x2)</b></td><td>Cascada s&iacute;ncrona 8 bits (m&oacute;dulo 256)</td><td>t_pd &approx; 14 ns</td></tr>
            <tr><td><b>CD74HCT273</b></td><td>Registro octal D con /RESET com&uacute;n</td><td>t_pd &approx; 18 ns</td></tr>
            <tr><td><b>CD74HCT157</b></td><td>Selector 2:1 cu&aacute;druple de direcci&oacute;n</td><td>t_pd &approx; 16 ns</td></tr>
            <tr><td><b>SN74LS74A</b></td><td>Biestable de cr&eacute;dito y bloqueo</td><td>t_pd &approx; 15 ns</td></tr>
          </tbody>
        </table>

        <div class="rule" style="margin:14px 0"></div>
        <div class="overline">Temporizador astable de precisi&oacute;n</div>
        <p class="small">El oscilador astable TLC555 en tecnolog&iacute;a LinCMOS sustituye al 555 bipolar convencional para reducir el consumo en reposo y evitar ca&iacute;das bruscas de tensi&oacute;n en el carril de +5 V durante las transiciones internas (Texas Instruments, 2002).</p>
      </div>
    </div>

    <div class="folio"><span>Marco te&oacute;rico / Cap&iacute;tulo II &middot; L&oacute;gica secuencial</span><span>07</span></div>
  </div>
</section>
"""

    p8 = """
<section class="page" id="p08">
  <div class="inner">
    <div class="page-head"><span>04 / Marco te&oacute;rico</span><span>Cap&iacute;tulo III &middot; Familias l&oacute;gicas y potencia</span></div>
    <div class="chapter-hero" style="margin-bottom:18px">
      <div class="overline" style="color:#85cbd0">Integridad el&eacute;ctrica y conmutaci&oacute;n</div>
      <h2 class="serif">Familias l&oacute;gicas e interfaz</h2>
      <p class="small" style="color:#c7e4e7;margin-top:6px">Coexistencia 74LS/74HCT, desacoplo de carril y conmutaci&oacute;n inductiva con MOSFET.</p>
    </div>

    <div class="photo-essay" style="gap:14px;margin-bottom:14px">
      <div>
        <img src="assets/fotos/sensor.jpg" alt="M&oacute;dulo sensor y acondicionamiento el&eacute;ctrico" style="width:100%;height:180px;object-fit:cover;border:1px solid var(--grid);border-radius:2px;">
        <p class="caption"><b>Figura 3. Acondicionamiento de se&ntilde;ales mec&aacute;nicas.</b> Los sensores mec&aacute;nicos y &oacute;pticos requieren redes RC y disparadores de Schmitt para entregar transiciones l&oacute;gicas abruptas sin oscilaciones par&aacute;sitas.</p>
      </div>
      <div>
        <h3>Compatibilidad 74LS y 74HCT</h3>
        <p class="small">La coexistencia de bipolares Schottky (74LS) y CMOS de alta velocidad (74HCT) es totalmente compatible debido a la etapa de entrada adaptada de la serie HCT:</p>
        <p class="small" style="margin-top:6px">
          &bull; V_OH(min)(74LS) = 2,7 V &gt; V_IH(min)(74HCT) = 2,0 V (Margen alto NMH = 0,7 V).<br/>
          &bull; V_OL(max)(74LS) = 0,4 V &lt; V_IL(max)(74HCT) = 0,8 V (Margen bajo NML = 0,4 V).
        </p>
        <p class="small" style="margin-top:6px">La serie 74HC pura no puede recibir directamente salidas 74LS porque exige V_IH(min) = 3,5 V.</p>
      </div>
    </div>

    <div class="rule" style="margin:12px 0"></div>

    <div class="overline">Etapa de potencia de estado s&oacute;lido y diodos flyback</div>
    <div class="col2" style="gap:14px">
      <div class="feature">
        <span class="tag">MOSFET CANAL N (IRLZ44N / AO3400A)</span>
        <p class="small" style="margin-top:6px">Dispositivos de nivel l&oacute;gico con V_GS(th) &le; 2,0 V. Con V_GS = 4,5 V, R_DS(on) &lt; 0,028 &Omega;. Disipaci&oacute;n en carga nominal (350 mA): P_D = 3,43 mW. Resistencia pull-down de 100 k&Omega; en compuerta para garantizar corte en el arranque.</p>
      </div>
      <div class="feature">
        <span class="tag">RECTIFICADOR FLYBACK 1N4007 / SCHOTTKY 1N5819</span>
        <p class="small" style="margin-top:6px">El 1N4007 es un <b>diodo rectificador de silicio est&aacute;ndar</b> (I_F=1 A, V_RRM=1000 V). En conmutaci&oacute;n espaciada DC (&lt; 1 Hz) absorbe eficazmente la fuerza contraelectromotriz (V = -L di/dt), sujetando el drenador a V_M + 0,8 V &approx; 6,8 V. En alta frecuencia se emplea el diodo Schottky 1N5819.</p>
      </div>
    </div>

    <div class="folio"><span>Marco te&oacute;rico / Cap&iacute;tulo III &middot; Familias l&oacute;gicas y potencia</span><span>08</span></div>
  </div>
</section>
"""

    p9 = """
<section class="page" id="p09">
  <div class="inner">
    <div class="page-head"><span>05 / Desarrollo de c&aacute;tedra</span><span>Deducci&oacute;n booleana y Karnaugh</span></div>
    <div class="overline">Formulaci&oacute;n algebraica estricta</div>
    <h1 class="serif" style="font-size:26pt">Deducci&oacute;n de la direcci&oacute;n binaria.</h1>
    <div class="bar"></div>
    <p class="lead" style="margin-bottom:12px">A partir del teclado de ocho botones independientes K0..K7 con prioridad ascendente, se deducen las ecuaciones m&iacute;nimas de direcci&oacute;n A2, A1, A0.</p>

    <div class="split">
      <div>
        <table class="tech-table" style="font-size:9pt">
          <thead>
            <tr><th>Bot&oacute;n activo</th><th>Condici&oacute;n booleana de pulsaci&oacute;n</th><th>A2</th><th>A1</th><th>A0</th></tr>
          </thead>
          <tbody>
            <tr><td>Ninguno</td><td>/K7 &middot; /K6 &middot; /K5 &middot; /K4 &middot; /K3 &middot; /K2 &middot; /K1 &middot; /K0</td><td>X</td><td>X</td><td>X</td></tr>
            <tr><td>Canal 0 (K0)</td><td>K0 &middot; /K1 &middot; /K2 &middot; /K3 &middot; /K4 &middot; /K5 &middot; /K6 &middot; /K7</td><td>0</td><td>0</td><td>0</td></tr>
            <tr><td>Canal 1 (K1)</td><td>K1 &middot; /K2 &middot; /K3 &middot; /K4 &middot; /K5 &middot; /K6 &middot; /K7</td><td>0</td><td>0</td><td>1</td></tr>
            <tr><td>Canal 2 (K2)</td><td>K2 &middot; /K3 &middot; /K4 &middot; /K5 &middot; /K6 &middot; /K7</td><td>0</td><td>1</td><td>0</td></tr>
            <tr><td>Canal 3 (K3)</td><td>K3 &middot; /K4 &middot; /K5 &middot; /K6 &middot; /K7</td><td>0</td><td>1</td><td>1</td></tr>
            <tr><td>Canal 4 (K4)</td><td>K4 &middot; /K5 &middot; /K6 &middot; /K7</td><td>1</td><td>0</td><td>0</td></tr>
            <tr><td>Canal 5 (K5)</td><td>K5 &middot; /K6 &middot; /K7</td><td>1</td><td>0</td><td>1</td></tr>
            <tr><td>Canal 6 (K6)</td><td>K6 &middot; /K7</td><td>1</td><td>1</td><td>0</td></tr>
            <tr><td>Canal 7 (K7)</td><td>K7</td><td>1</td><td>1</td><td>1</td></tr>
          </tbody>
        </table>
        
        <div class="sidebar" style="margin-top:12px;padding:10px 14px">
          <div class="overline" style="margin-bottom:3px">Ecuaciones can&oacute;nicas simplificadas</div>
          <p class="small" style="margin:0;font-family:monospace">
            A2 = K7 + K6 + K5 + K4<br/>
            A1 = K7 + K6 + !K5&middot;!K4&middot;(K3 + K2)<br/>
            A0 = K7 + !K6&middot;K5 + !K6&middot;!K4&middot;K3 + !K6&middot;!K4&middot;!K2&middot;K1<br/>
            GS = K7 + K6 + K5 + K4 + K3 + K2 + K1 + K0
          </p>
        </div>
      </div>

      <div>
        <div class="diagram">
          <div style="display:flex;justify-content:space-between;align-items:baseline;margin-bottom:6px">
            <b class="small">FIGURA 4 &middot; MAPA DE KARNAUGH PARA A2</b>
            <span class="stamp">DEDUCCI&Oacute;N FORMAL</span>
          </div>
          <img src="assets/figures/karnaugh.svg" alt="Mapa de Karnaugh para A2" style="width:100%;height:auto;display:block;">
        </div>
        <div class="caption"><strong>Figura 4. Mapa de Karnaugh para la variable de direcci&oacute;n A2.</strong> Se observa el agrupamiento adyacente de 8 minit&eacute;rminos que conduce a la expresi&oacute;n irreductible A2 = K4 + K5 + K6 + K7, implementada internamente por compuertas en el SN74LS148.</div>
      </div>
    </div>

    <div class="folio"><span>Desarrollo de c&aacute;tedra / Deducci&oacute;n booleana</span><span>09</span></div>
  </div>
</section>
"""

    p10 = """
<section class="page" id="p10">
  <div class="inner">
    <div class="page-head"><span>05 / Desarrollo de c&aacute;tedra</span><span>Decodificaci&oacute;n y selecci&oacute;n</span></div>
    <div class="overline">S&iacute;ntesis combinacional MSI</div>
    <h1 class="serif" style="font-size:26pt">Demultiplexado y existencias.</h1>
    <div class="bar"></div>
    <p class="lead" style="margin-bottom:12px">El c&oacute;digo de direcci&oacute;n retenido R2..R0 gobierna en paralelo el multiplexor de stock SN74LS151 y el decodificador de potencia SN74LS138.</p>

    <div class="split">
      <div>
        <div class="diagram">
          <div style="display:flex;justify-content:space-between;align-items:baseline;margin-bottom:6px">
            <b class="small">FIGURA 5 &middot; EQUIVALENCIA DEMULTIPLEXORA</b>
            <span class="stamp">DECODIFICADOR 74LS138</span>
          </div>
          <img src="assets/figures/demultiplexado.svg" alt="Demultiplexado con 74LS138" style="width:100%;height:auto;display:block;">
        </div>
        <div class="caption"><strong>Figura 5. Equivalencia demultiplexora de las salidas del 74LS138.</strong> La habilitaci&oacute;n G1 = RUN transfiere la orden activa en bajo a la salida seleccionada /Yi = /(RUN &middot; mi), la cual es invertida por el 74HCT14 para excitar el MOSFET correspondiente.</div>
      </div>

      <div>
        <h3>L&oacute;gica de autorizaci&oacute;n combinacional</h3>
        <p class="small">El despacho requiere satisfacer la conjunci&oacute;n de tres condiciones l&oacute;gicas simult&aacute;neas en el instante de muestreo:</p>
        <p class="small" style="font-family:monospace;background:#eef3f2;padding:8px;border-left:3px solid var(--teal)">
          PEDIDO = SEL_VAL &middot; DISP_SEL<br/>
          INICIO = PREP &middot; PEDIDO<br/>
          PREP   = BASE_LIBRE &middot; CRED
        </p>
        <p class="small" style="margin-top:8px">Donde `SEL_VAL` indica al menos un bot&oacute;n pulsado (/GS=0), `DISP_SEL` es la salida del 74LS151 que confirma existencias f&iacute;sicas (Di=1), `CRED` es el biestable de moneda activa, y `BASE_LIBRE` verifica que la m&aacute;quina no se encuentre despachando ni en estado de bloqueo por falla.</p>
        
        <div class="rule" style="margin:12px 0"></div>
        <div class="feature">
          <span class="tag">INVERSI&Oacute;N OBLIGATORIA DE SALIDAS</span>
          <p class="small" style="margin-top:6px">Las salidas del 74LS138 son activas en bajo (/Y0../Y7). La inversi&oacute;n mediante compuertas 74HCT14 garantiza que los siete canales no seleccionados mantengan sus compuertas MOSFET r&iacute;gidamente conectadas a 0 V, eliminando corrientes cruzadas.</p>
        </div>
      </div>
    </div>

    <div class="folio"><span>Desarrollo de c&aacute;tedra / Decodificaci&oacute;n y selecci&oacute;n</span><span>10</span></div>
  </div>
</section>
"""

    return [p6, p7, p8, p9, p10]
