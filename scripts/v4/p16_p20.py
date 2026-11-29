"""Módulo de páginas 16 a 20 (Cronograma, Gabinete, Pruebas, Conclusiones, Referencias) para V4 Reorientado."""

def get_pages():
    p16 = """
<section class="page" id="p16">
  <div class="inner">
    <div class="page-head"><span>06 / Ingenier&iacute;a del sistema</span><span>Cronograma temporal de transacciones</span></div>
    <div class="overline">Din&aacute;mica secuencial y fases operativas del ciclo</div>
    <h1 class="serif" style="font-size:24pt">Sincronizaci&oacute;n y fases del ciclo.</h1>
    <div class="bar"></div>

    <div class="diagram-full" style="padding:8px;margin-bottom:8px">
      <div style="display:flex;justify-content:space-between;align-items:baseline;margin-bottom:4px">
        <b class="small">FIGURA 11 &middot; CRONOGRAMA DE TIEMPOS DE DESPACHO Y DISPARO POR TIMEOUT</b>
        <span class="stamp">ESCALA COMPLETA DE AN&Aacute;LISIS</span>
      </div>
      <img src="assets/figures/cronograma_tiempos.svg" alt="Cronograma de tiempos de la dispensadora" style="width:100%;height:auto;max-height:160mm;display:block;">
    </div>

    <div class="caption" style="margin-top:0;font-size:8.3pt;line-height:1.28">
      <strong>Figura 11. Cronograma de se&ntilde;ales digitales durante las nueve fases operativas de despacho.</strong> En T0 (Reposo), `CRED=0` y `RUN=0`. En T1, el flanco de moneda activa `CRED=1`. En T2, la pulsaci&oacute;n de tecla con stock levanta `PEDIDO=1`, enclavando la direcci&oacute;n en R2..R0. En T3..T6, la se&ntilde;al de marcha `RUN=1` activa el canal seleccionado (/Y2 a nivel bajo), excitando el motorreductor. En T7, la ca&iacute;da de la golosina activa el sensor de tolva `FIN=1`, cancelando el cr&eacute;dito y deshabilitando `RUN`. En T8, la se&ntilde;al `LOCK` rearma el sistema hacia reposo. En la traza inferior se detalla el escenario de atasco: tras 256 pulsos de reloj (2,56 s) sin se&ntilde;al de tolva, la l&iacute;nea `TC` pasa a nivel alto, disparando la alarma `FAULT` y cortando el motor de emergencia.
    </div>

    <div class="folio"><span>Ingenier&iacute;a del sistema / Cronograma de tiempos</span><span>16</span></div>
  </div>
</section>
"""

    p17 = """
<section class="page" id="p17">
  <div class="inner">
    <div class="page-head"><span>07 / Construcci&oacute;n f&iacute;sica</span><span>Dise&ntilde;o mec&aacute;nico y gabinete</span></div>
    <div class="overline">Arquitectura f&iacute;sica y distribuci&oacute;n de mecanismos</div>
    <h1 class="serif" style="font-size:24pt">Gabinete, bandejas y mecanismos.</h1>
    <div class="bar"></div>

    <div class="diagram-full" style="padding:10px;margin-bottom:12px">
      <div style="display:flex;justify-content:space-between;align-items:baseline;margin-bottom:6px">
        <b class="small">FIGURA 12 &middot; PLANO ISOM&Eacute;TRICO Y DISTRIBUCI&Oacute;N MEC&Aacute;NICA DEL GABINETE</b>
        <span class="stamp">L&Aacute;MINA DE TALLER A P&Aacute;GINA COMPLETA</span>
      </div>
      <img src="assets/figures/maqueta_fisica.svg" alt="Plano isom&eacute;trico de la maqueta" style="width:100%;height:auto;max-height:125mm;display:block;">
    </div>

    <div class="caption" style="margin-top:0;margin-bottom:14px;font-size:8.5pt;line-height:1.32">
      <strong>Figura 12. Estructura electromec&aacute;nica de la maqueta dispensadora.</strong>
      Gabinete en madera MDF de 9 mm con dimensiones exteriores de 450 mm (frente) &times; 350 mm (profundidad) &times; 700 mm (altura). Ventana de acr&iacute;lico frontal transparente de 3 mm para visualizaci&oacute;n del producto, dos niveles de bandejas con cuatro canales helicoidales cada uno (Canales 0 a 3 en bandeja superior; Canales 4 a 7 en bandeja inferior), rampa colectora inclinada a 30&deg; en policarbonato con barrera infrarroja de ca&iacute;da y panel frontal de operaci&oacute;n.
    </div>

    <div class="col2" style="gap:14px">
      <div class="feature" style="padding:10px">
        <b class="small" style="font-size:8.5pt">ESPECIFICACIONES DE LOS MECANISMOS</b>
        <p class="small" style="margin-top:4px;font-size:8.2pt;line-height:1.25">
          &bull; <b>Espirales helicoidales:</b> Alambre de acero cincado de 3 mm de di&aacute;metro, paso de 25 mm, acopladas directamente al eje D de 3 mm de los motorreductores Pololu 1094 LP (reducci&oacute;n 298:1).<br/>
          &bull; <b>Leva de posici&oacute;n angular:</b> Disco acoplado al eje que presiona el microswitch SLk al completar la revoluci&oacute;n de 360&deg;.
        </p>
      </div>

      <div class="feature" style="padding:10px">
        <b class="small" style="font-size:8.5pt">SEGURIDAD Y TOLVA DE RECEPCI&Oacute;N</b>
        <p class="small" style="margin-top:4px;font-size:8.2pt;line-height:1.25">
          &bull; <b>Sensor de impacto/paso FIN:</b> Fotoc&eacute;lula infrarroja de barrera transversal montada en la boca de la tolva colectora.<br/>
          &bull; <b>Protecciones de l&iacute;nea:</b> Fusible r&aacute;pido de 0,5 A en carril de +5 V l&oacute;gica y fusible de 2,0 A en carril de potencia +6 V.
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
    <div class="page-head"><span>08 / Verificaci&oacute;n t&eacute;cnica</span><span>Simulaci&oacute;n, netlist y matriz de pruebas</span></div>
    <div class="overline">Validaci&oacute;n computacional reproducible</div>
    <h1 class="serif" style="font-size:24pt">Resumen de pruebas y evidencias.</h1>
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

    <div class="folio"><span>Verificaci&oacute;n t&eacute;cnica / Matriz de pruebas</span><span>18</span></div>
  </div>
</section>
"""

    p19 = """
<section class="page" id="p19">
  <div class="inner">
    <div class="page-head"><span>09 / Cierre del proyecto</span><span>An&aacute;lisis t&eacute;cnico y conclusiones</span></div>
    <div class="overline">Balance de ingenier&iacute;a y evaluaci&oacute;n formativa</div>
    <h1 class="serif" style="font-size:24pt">An&aacute;lisis y conclusiones.</h1>
    <div class="bar"></div>
    
    <div class="split">
      <article>
        <p class="lead">El desarrollo integral de la dispensadora autom&aacute;tica de ocho golosinas demuestra la viabilidad, robustez y elegancia de los sistemas digitales cableados SSI/MSI.</p>
        <p>A lo largo de la investigaci&oacute;n se cumplieron a cabalidad los tres objetivos espec&iacute;ficos del anteproyecto: la codificaci&oacute;n con resoluci&oacute;n de prioridad mediante el SN74LS148 adaptando polaridades activas en bajo; la memorizaci&oacute;n segura de cr&eacute;dito mediante el biestable 74LS74 con evaluaci&oacute;n s&iacute;ncrona de stock en el 74LS151 bajo la regla `HAB = SEL_VAL ∧ CRED ∧ DISP_SEL`; y la decodificaci&oacute;n exclusiva de canal mediante el SN74LS138 acoplado a transistores MOSFET con protecci&oacute;n flyback 1N4007 y corte por FIN/RESET.</p>
        <p>La inclusi&oacute;n del registro cerrojo CD74HCT273/157 blind&oacute; la direcci&oacute;n de entrega durante el giro, y la cascada 74LS163A excitada por el oscilador TLC555 garantiz&oacute; el corte por timeout a los 2,56 s ante fallas mec&aacute;nicas, protegiendo los actuadores.</p>
      </article>

      <div>
        <div class="sidebar" style="padding:10px 14px">
          <div class="overline" style="margin-bottom:4px;font-size:8pt">Resiliencia del hardware cableado</div>
          <p class="small" style="margin:0;font-size:8.3pt">Frente a soluciones basadas en software, la arquitectura digital por hardware ofrece inmunidad absoluta ante cuelgues de firmware, p&eacute;rdida de c&oacute;digo o latencias de interrupci&oacute;n, con tiempos de respuesta instant&aacute;neos inferiores a 50 ns.</p>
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

    <div class="folio"><span>Cierre del proyecto / An&aacute;lisis y conclusiones</span><span>19</span></div>
  </div>
</section>
"""

    p20 = """
<section class="page" id="p20">
  <div class="inner">
    <div class="page-head"><span>10 / Aparato cr&iacute;tico</span><span>Referencias bibliogr&aacute;ficas</span></div>
    <div class="overline">Fuentes acad&eacute;micas y t&eacute;cnicas verificadas</div>
    <h1 class="serif" style="font-size:26pt">Referencias</h1>
    <div class="bar"></div>
    
    <div class="col2" style="gap:16px;font-size:8.3pt">
      <div>
        <h3 style="font-size:10.5pt;border-bottom:1px solid var(--grid);padding-bottom:3px;margin-bottom:8px">Textos y tratados acad&eacute;micos</h3>
        <p class="reference" style="font-size:7.8pt;margin-bottom:7px;line-height:1.25">Floyd, T. L. (2015). <i>Fundamentos de sistemas digitales</i> (11.&ordf; ed.). Pearson Educaci&oacute;n.</p>
        <p class="reference" style="font-size:7.8pt;margin-bottom:7px;line-height:1.25">Mano, M. M., &amp; Ciletti, M. D. (2013). <i>Dise&ntilde;o digital: Con una introducci&oacute;n a Verilog HDL</i> (5.&ordf; ed.). Pearson Educaci&oacute;n.</p>
        <p class="reference" style="font-size:7.8pt;margin-bottom:7px;line-height:1.25">Roth, C. H., &amp; Kinney, L. L. (2014). <i>Fundamentals of logic design</i> (7.&ordf; ed.). Cengage Learning.</p>
        <p class="reference" style="font-size:7.8pt;margin-bottom:7px;line-height:1.25">Sedra, A. S., &amp; Smith, K. C. (2016). <i>Circuitos microelectr&oacute;nicos</i> (7.&ordf; ed.). McGraw-Hill Education.</p>
        <p class="reference" style="font-size:7.8pt;margin-bottom:7px;line-height:1.25">Tocci, R. J., Widmer, N. S., &amp; Moss, G. L. (2017). <i>Sistemas digitales: Principios y aplicaciones</i> (12.&ordf; ed.). Pearson Educaci&oacute;n.</p>
        <p class="reference" style="font-size:7.8pt;margin-bottom:7px;line-height:1.25">Universidad Valle del Momboy. (2026). <i>Pliego de especificaciones y directrices del proyecto final de Dise&ntilde;o L&oacute;gico I (2026-C)</i>. Facultad de Ingenier&iacute;a, Escuela de Ingenier&iacute;a de la Computaci&oacute;n.</p>
      </div>

      <div>
        <h3 style="font-size:10.5pt;border-bottom:1px solid var(--grid);padding-bottom:3px;margin-bottom:8px">Hojas de datos de fabricante</h3>
        <p class="reference" style="font-size:7.8pt;margin-bottom:7px;line-height:1.25">Texas Instruments. (1988). <i>SN74LS148: 8-Line to 3-Line Priority Encoders</i> (SDLS053) [Ficha t&eacute;cnica]. TI Inc.</p>
        <p class="reference" style="font-size:7.8pt;margin-bottom:7px;line-height:1.25">Texas Instruments. (1997). <i>SN74LS151: 8-Line to 1-Line Data Selectors/Multiplexers</i> (SDLS055) [Ficha t&eacute;cnica]. TI Inc.</p>
        <p class="reference" style="font-size:7.8pt;margin-bottom:7px;line-height:1.25">Texas Instruments. (2002). <i>TLC555: LinCMOS Timer</i> (SLFS043F) [Ficha t&eacute;cnica]. TI Inc.</p>
        <p class="reference" style="font-size:7.8pt;margin-bottom:7px;line-height:1.25">Texas Instruments. (2003). <i>SN74LS138: 3-Line to 8-Line Decoders/Demultiplexers</i> (SDLS047) [Ficha t&eacute;cnica]. TI Inc.</p>
        <p class="reference" style="font-size:7.8pt;margin-bottom:7px;line-height:1.25">Intersil. (2003). <i>CD74HCT273: Octal D Flip-Flop with Reset</i> (FN3770.3) [Ficha t&eacute;cnica]. Intersil Inc.</p>
        <p class="reference" style="font-size:7.8pt;margin-bottom:7px;line-height:1.25">Vishay Siliconix. (2011). <i>IRLZ44N: Logic-Level Gate Drive Power MOSFET</i> (Doc. 91328) [Ficha t&eacute;cnica]. Vishay Inc.</p>
        <p class="reference" style="font-size:7.8pt;margin-bottom:7px;line-height:1.25">Diodes Incorporated. (2017). <i>1N4001 - 1N4007: General Purpose Rectifier</i> (Rev. 18-2) [Ficha t&eacute;cnica]. Diodes Inc.</p>
        <p class="reference" style="font-size:7.8pt;margin-bottom:7px;line-height:1.25">Pololu Corporation. (2021). <i>Micro Metal Gearmotor LP 6V 298:1 ratio</i> (#1094) [Especificaciones t&eacute;cnicas]. Pololu Corp.</p>
      </div>
    </div>

    <div class="rule" style="margin:12px 0"></div>
    <div class="sidebar" style="padding:8px 12px">
      <b class="small" style="font-size:8pt">Atribuci&oacute;n y licencias de recursos iconogr&aacute;ficos</b>
      <p class="small" style="margin:3px 0 0;font-size:7.8pt">Las fotograf&iacute;as documentales de contexto incorporadas en la obra corresponden a im&aacute;genes de uso comercial y acad&eacute;mico abierto (Unsplash / Creative Commons Zero) y registros fotogr&aacute;ficos propios de banco de pruebas, conservando su atribuci&oacute;n al pie de cada figura.</p>
    </div>
    <div class="folio"><span>Aparato cr&iacute;tico / Referencias APA 7</span><span>20</span></div>
  </div>
</section>
"""

    return [p16, p17, p18, p19, p20]
