"""Módulo de páginas 21 a 26 (Anexos A, B, C.1, C.2, C.3 y D) para V4 (UVM 2026-C)."""

def get_pages():
    p21 = """
<section class="page" id="p21">
  <div class="inner">
    <div class="page-head"><span>Anexos t&eacute;cnicos</span><span>Anexo A &middot; Lista t&eacute;cnica consolidada de materiales (BOM)</span></div>
    <div class="overline">Inventario f&iacute;sico de hardware y componentes</div>
    <h1 class="serif" style="font-size:24pt">Lista de materiales (BOM).</h1>
    <div class="bar"></div>
    <p class="lead" style="font-size:10pt;line-height:1.3;margin-bottom:8px">
      Desglose exhaustivo de 209 componentes f&iacute;sicos discretos e integrados (32 CIs) que estructuran el conexionado de red verificado mediante netlist punto a punto.
    </p>

    <table class="tech-table" style="font-size:8.1pt;line-height:1.15">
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
        <tr><td><b>Diodos Flyback</b></td><td>Diodo rectificador de silicio est&aacute;ndar 1N4007 (en antiparalelo con la bobina inductiva)</td><td>8</td><td>DF0 a DF7</td></tr>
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
      <p class="small" style="margin:0;font-size:8pt"><b>M&eacute;trica de hardware consolidada:</b> 209 componentes el&eacute;ctricos y electromec&aacute;nicos, 32 circuitos integrados y 858 contactos de soldadura verificados punto a punto en la netlist formal del proyecto.</p>
    </div>
    <div class="folio"><span>Anexos t&eacute;cnicos / Anexo A &middot; Lista de materiales</span><span>21</span></div>
  </div>
</section>
"""

    p22 = """
<section class="page" id="p22">
  <div class="inner">
    <div class="page-head"><span>Anexos t&eacute;cnicos</span><span>Anexo B &middot; Distribuci&oacute;n de pines de circuitos integrados</span></div>
    <div class="overline">Referencia de conexiones y terminales DIP</div>
    <h1 class="serif" style="font-size:24pt">Pinouts de circuitos integrados TTL.</h1>
    <div class="bar"></div>
    <p class="lead" style="font-size:10pt;line-height:1.3;margin-bottom:8px">Mapeo de terminales DIP de los principales circuitos integrados SSI/MSI utilizados en los siete bloques funcionales.</p>

    <div class="col2" style="gap:10px">
      <div class="feature" style="padding:8px">
        <b class="small" style="font-size:8.5pt">SN74LS148 &middot; Codificador de prioridad octal (DIP-16)</b>
        <p class="small" style="font-family:monospace;margin:4px 0 0;line-height:1.2;font-size:7.8pt">
          Pin 01: /I4 (Entrada 4) &nbsp; Pin 09: /A0 (Salida dir 0)<br/>
          Pin 02: /I5 (Entrada 5) &nbsp; Pin 10: /I0 (Entrada 0)<br/>
          Pin 03: /I6 (Entrada 6) &nbsp; Pin 11: /I1 (Entrada 1)<br/>
          Pin 04: /I7 (Entrada 7) &nbsp; Pin 12: /I2 (Entrada 2)<br/>
          Pin 05: /EI (Enable In) &nbsp; Pin 13: /I3 (Entrada 3)<br/>
          Pin 06: /A2 (Salida dir 2) Pin 14: /GS (Group Signal)<br/>
          Pin 07: /A1 (Salida dir 1) Pin 15: /EO (Enable Out)<br/>
          Pin 08: GND (Masa) &nbsp; &nbsp; &nbsp; &nbsp;Pin 16: VCC (+5 V)
        </p>
      </div>

      <div class="feature" style="padding:8px">
        <b class="small" style="font-size:8.5pt">SN74LS151 &middot; Selector de datos / MUX 8:1 (DIP-16)</b>
        <p class="small" style="font-family:monospace;margin:4px 0 0;line-height:1.2;font-size:7.8pt">
          Pin 01: D3 (Dato 3) &nbsp; &nbsp; &nbsp; Pin 09: S0 (Selector 0)<br/>
          Pin 02: D2 (Dato 2) &nbsp; &nbsp; &nbsp; Pin 10: S1 (Selector 1)<br/>
          Pin 03: D1 (Dato 1) &nbsp; &nbsp; &nbsp; Pin 11: S2 (Selector 2)<br/>
          Pin 04: D0 (Dato 0) &nbsp; &nbsp; &nbsp; Pin 12: D7 (Dato 7)<br/>
          Pin 05: Y (Salida directa) Pin 13: D6 (Dato 6)<br/>
          Pin 06: W (Salida negada) &nbsp;Pin 14: D5 (Dato 5)<br/>
          Pin 07: /G (Strobe L) &nbsp; &nbsp; &nbsp;Pin 15: D4 (Dato 4)<br/>
          Pin 08: GND (Masa) &nbsp; &nbsp; &nbsp; &nbsp;Pin 16: VCC (+5 V)
        </p>
      </div>

      <div class="feature" style="padding:8px">
        <b class="small" style="font-size:8.5pt">SN74LS138 &middot; Decodificador/DEMUX 3:8 (DIP-16)</b>
        <p class="small" style="font-family:monospace;margin:4px 0 0;line-height:1.2;font-size:7.8pt">
          Pin 01: A (Dir bit 0) &nbsp; &nbsp; Pin 09: /Y6 (Salida canal 6)<br/>
          Pin 02: B (Dir bit 1) &nbsp; &nbsp; Pin 10: /Y5 (Salida canal 5)<br/>
          Pin 03: C (Dir bit 2) &nbsp; &nbsp; Pin 11: /Y4 (Salida canal 4)<br/>
          Pin 04: /G2A (Enable L) &nbsp; Pin 12: /Y3 (Salida canal 3)<br/>
          Pin 05: /G2B (Enable L) &nbsp; Pin 13: /Y2 (Salida canal 2)<br/>
          Pin 06: G1 (Enable H, RUN)Pin 14: /Y1 (Salida canal 1)<br/>
          Pin 07: /Y7 (Salida 7) &nbsp; &nbsp;Pin 15: /Y0 (Salida canal 0)<br/>
          Pin 08: GND (Masa) &nbsp; &nbsp; &nbsp; &nbsp;Pin 16: VCC (+5 V)
        </p>
      </div>

      <div class="feature" style="padding:8px">
        <b class="small" style="font-size:8.5pt">SN74LS74A &middot; Biestable D doble s&iacute;ncrono (DIP-14)</b>
        <p class="small" style="font-family:monospace;margin:4px 0 0;line-height:1.2;font-size:7.8pt">
          Pin 01: 1/CLR (Clear asinc) Pin 08: 2Q_N (Salida 2 neg)<br/>
          Pin 02: 1D (Dato entrada 1) Pin 09: 2Q (Salida 2 dir)<br/>
          Pin 03: 1CLK (Reloj 1) &nbsp; &nbsp;Pin 10: 2/CLR (Clear 2)<br/>
          Pin 04: 1/PRE (Preset 1) &nbsp; Pin 11: 2CLK (Reloj 2)<br/>
          Pin 05: 1Q (Cr&eacute;dito) &nbsp; &nbsp; &nbsp; Pin 12: 2D (Dato entrada 2)<br/>
          Pin 06: 1Q_N (Cr&eacute;dito neg) Pin 13: 2/PRE (Preset 2)<br/>
          Pin 07: GND (Masa) &nbsp; &nbsp; &nbsp; &nbsp;Pin 14: VCC (+5 V)
        </p>
      </div>
    </div>

    <div class="sidebar" style="margin-top:10px;padding:6px 12px">
      <p class="small" style="margin:0;font-size:8pt"><b>Regla de desacoplo de alta frecuencia:</b> Todos los circuitos integrados de l&oacute;gica disponen de un condensador cer&aacute;mico multicapa de 100 nF soldado directamente entre el pin VCC y GND a menos de 5 mm del encapsulado para suprimir ruidos de conmutaci&oacute;n.</p>
    </div>
    <div class="folio"><span>Anexos t&eacute;cnicos / Anexo B &middot; Pinouts de CIs</span><span>22</span></div>
  </div>
</section>
"""

    p23 = r"""
<section class="page" id="p23">
  <div class="inner">
    <div class="page-head"><span>Anexos t&eacute;cnicos</span><span>Anexo C.1 &middot; Respaldos ASCII: Arquitectura y flujo</span></div>
    <div class="overline">Diagramaci&oacute;n t&eacute;cnica de texto plano (1 y 2 de 5)</div>
    <h1 class="serif" style="font-size:22pt">Arquitectura y flujo en ASCII.</h1>
    <div class="bar" style="margin:8px 0 10px"></div>

    <div class="ascii-box">
<pre>
1. ARQUITECTURA GENERAL DE LA DISPENSADORA (7 BLOQUES FUNCIONALES):
 [BLOQUE 1: BOTONERA]                     [BLOQUE 2: 74LS148]                       [BLOQUE 7: 74LS138]
 +------------------+   /B0../B7 (bajo)   +------------------+     R2..R0, RUN      +-----------------+
 | 8 Pulsadores NA  |====================>| Codif. Prioridad |--------------------->| Decodificador   |
 | Pull-up + RC +14 |                     | + Inversores 7414|                      | Demultiplexor   |
 +------------------+                     +------------------+                      +-----------------+
                                                |       |                                    |
                                          A2..A0|       |SEL_VAL                             | /Y0../Y7
                                                v       |                                    v
 [BLOQUE 4: CRÉDITO]                      [BLOQUE 3: 151]   |                       [BLOQUE 7: POTENCIA]
 +------------------+                     +-------------+   |                       +-----------------+
 | Monedero (MON)   |                     | Multiplexor |   |                       | 8x MOSFET IRLZ44|
 | Flip-Flop 74LS74 |--------CRED-------->| Stock D0..D7|   |                       | Diodos 1N4007   |
 +------------------+                     +-------------+   |                       | 8 Motores Pololu|
        ^                                        |          |                       | Sensor tolva FIN|
        | Borrado síncrono                       |DISP_SEL  |                       +-----------------+
        |                                        v          v                                |
        |                          +-----------------------------------+                     |
        +--------------------------| BLOQUE 5/6: CONTROL Y REGISTRO FSM|<-------FIN----------+
                                   | • Latch R2..R0 (74HCT273 + 157)   |
                                   | • Temporizador 256 ciclos (163)   |
                                   | • Señales: INICIO, RUN, LOCK, FAULT|
                                   +-----------------------------------+
</pre>
    </div>

    <div class="ascii-box">
<pre>
2. FLUJO DE CONTROL LÓGICO Y CONDICIONES DECISORIAS:
 [ REPOSO E0 ] <-------------------------------------------------------------------------+
       |                                                                                 |
  (MONEDA ↑) ---> Flip-Flop 74LS74A ---> CRED = 1  [ ESTADO E1: SELECCIÓN ]              |
                                              |                                          |
                                     (Pulsación de tecla)                                |
                                              v                                          |
                                     74LS148: SEL_VAL = 1; A2..A0                        |
                                     74LS151: DISP_SEL = D[A]                            |
                                     ¿Hay stock disponible?                              |
                                      /                  \                               |
                                [ NO ]                    [ SÍ ]                         |
                                  v                          v                           |
                         (Espera otra tecla)      PEDIDO = CRED ∧ SEL_VAL ∧ DISP_SEL     |
                                                             |                           |
                                                             v                           |
                                                    [ ESTADO E2: CAPTURA & MARCHA ]      |
                                                    Enclava R2..R0; RUN = 1 (Gira motor) |
                                                    Inicia contador TLC555 + 74LS163A    |
                                                     /                           \       |
                                             (Caída golosina)                (Atasco)    |
                                                    v                            v       |
                                             FIN = 1 (Tolva)              TC = 1 (2,56s) |
                                                    v                            v       |
                                          [ E3: LIBERACIÓN ]              [ E4: FALLO ]  |
                                          Borra CRED; RUN = 0             FAULT = 1      |
                                          Rearme hacia reposo             Bloqueo manual |
                                                    +----------------------------+-------+
</pre>
    </div>

    <div class="folio"><span>Anexos t&eacute;cnicos / Anexo C.1 &middot; ASCII 1 y 2</span><span>23</span></div>
  </div>
</section>
"""

    p24 = """
<section class="page" id="p24">
  <div class="inner">
    <div class="page-head"><span>Anexos t&eacute;cnicos</span><span>Anexo C.2 &middot; Respaldos ASCII: FSM y potencia</span></div>
    <div class="overline">Diagramaci&oacute;n t&eacute;cnica de texto plano (3 y 4 de 5)</div>
    <h1 class="serif" style="font-size:22pt">FSM y potencia en ASCII.</h1>
    <div class="bar" style="margin:8px 0 10px"></div>

    <div class="ascii-box">
<pre>
3. MÁQUINA DE ESTADOS FINITOS (FSM MOORE DE 5 ESTADOS):
              +-----------------------------------------------------------------------+
              |               Liberación: Teclas libres AND ~MON AND ~FIN             |
              v                                                                       |
       +--------------+     MON flanco      +--------------+    SEL_VAL & DISP_SEL    +--------------+
       |   E0 ESPERA  |-------------------->| E1 SELECCIÓN |------------------------->| E2 CAPTURA   |
       | CRED=0 RUN=0 |                     | CRED=1 RUN=0 |                          | LOAD R (1 ck)|
       +--------------+                     +--------------+                          +--------------+
                                                                                             |
                                                                                        FIN=0| (1 ciclo)
                                                                                             v
       +--------------+      RESET_N=0      +--------------+      FIN=1 AND TC=0      +--------------+
       |   E4 FALLO   |<--------------------| E3 LIBERACIÓN|<-------------------------| E2 MARCHA    |
       | Bloqueo TC   |                     | Rearme LOCK  |                          | RUN=1 (Desp.)|
       +--------------+                     +--------------+                          +--------------+
              ^                                                                              |
              |                                  TC=1 (Timeout 256 ciclos = 2,56 s)          |
              +------------------------------------------------------------------------------+
</pre>
    </div>

    <div class="ascii-box">
<pre>
4. ETAPA DE POTENCIA INDEPENDIENTE POR CANAL CON PROTECCIÓN FLYBACK:
 +5V (VCC Lógica)        +6V (Alimentación motor VM)
  |                       |
  [R_PULLUP]              +---------------+---------------+
  10k                     |                               |
  |     74HCT14           |                               +--- Cátodo
 /Yk --[ >o ]--+--[1,2k]--|                             --+-- Diodo 1N4007
 (138)         |    RG    |  +--------+                 | / | (Flyback)
              [RGS]       |  | MOTOR  |                 |/  | en antiparalelo
              100k        |  | POLOLU |                 --+-- Ánodo
               |          |  +--------+                   |
              GND         |       |                       |
                          |       +---------------+-------+
                          |                       | Drenador (D)
                          |                     +-+-+
                          +--- Leva SLk (360°) -| Q | MOSFET IRLZ44N (TO-220)
                                                +-+-+
                                                  | Surtidor (S)
                                                 GND
</pre>
    </div>

    <div class="folio"><span>Anexos t&eacute;cnicos / Anexo C.2 &middot; ASCII 3 y 4</span><span>24</span></div>
  </div>
</section>
"""

    p25 = """
<section class="page" id="p25">
  <div class="inner">
    <div class="page-head"><span>Anexos t&eacute;cnicos</span><span>Anexo C.3 &middot; Respaldos ASCII: Interconexi&oacute;n</span></div>
    <div class="overline">Diagramaci&oacute;n t&eacute;cnica de texto plano (5 de 5)</div>
    <h1 class="serif" style="font-size:22pt">Matriz de interconexi&oacute;n en ASCII.</h1>
    <div class="bar" style="margin:8px 0 10px"></div>

    <div class="ascii-box">
<pre>
5. MATRIZ DE INTERCONEXIÓN PRINCIPAL Y RUTEO DE BUSES ENTRE INTEGRADOS:
  TECLADO           PULL-UP / RC      INVERSORES       CODIFICADOR        REGISTRO LATCH     DECODIFICADOR
  (8 Pulsadores)    (10k / 22k+1uF)   (74HCT14)        (74LS148)          (74HCT273/157)     (74LS138)
 +--------------+  +---------------+  +----------+    +--------------+    +--------------+  +-------------+
 | K0 (Pulsador)|->| R10k/RC 22k-1u|->| Pin 1..2 |-/B0| Pin 10 (/I0) |    |              |  |             |
 | K1 (Pulsador)|->| R10k/RC 22k-1u|->| Pin 3..4 |-/B1| Pin 11 (/I1) |    |              |  |             |
 | K2 (Pulsador)|->| R10k/RC 22k-1u|->| Pin 5..6 |-/B2| Pin 12 (/I2) |    | Bus A2..A0   |  | Bus R2..R0  |
 | K3 (Pulsador)|->| R10k/RC 22k-1u|->| Pin 9..8 |-/B3| Pin 13 (/I3) |--->| 157 (Entradas|->| Pines 1,2,3 |
 | K4 (Pulsador)|->| R10k/RC 22k-1u|->|Pin 11..10|-/B4| Pin  1 (/I4) |    | de selección)|  | (A, B, C)   |
 | K5 (Pulsador)|->| R10k/RC 22k-1u|->|Pin 13..12|-/B5| Pin  2 (/I5) |    |              |  +------+------+
 | K6 (Pulsador)|->| R10k/RC 22k-1u|->|Pin 1..2  |-/B6| Pin  3 (/I6) |    | Salidas R:   |         |
 | K7 (Pulsador)|->| R10k/RC 22k-1u|->|Pin 3..4  |-/B7| Pin  4 (/I7) |    | 273 (Q0..Q2) |         |
 +--------------+  +---------------+  +----------+    +-------+------+    +-------+------+         |
                                                              | /GS               | LOCK           |
                                                              v                   v                |
                                                      7414: SEL_VAL        FSM: Bloqueo            |
                                                              |                   |                |
  SENSORES STOCK                                              v                   v                v
 +--------------+                                     +-------+------+    +-------+------+  +------+------+
 | D0..D7       |====================================>| 74LS151(MUX) |    | FSM CONTROL  |  | /Y0../Y7    |
 | Microswitches|     Bus de inventario de bandejas   | S2..S0 = A   |    | U12, U15, U16|  | Hacia 8x    |
 +--------------+                                     | Pin 5: Y     |    | TLC555 CLK   |  | Inversores  |
                                                      +-------+------+    +-------+------+  | y MOSFETs   |
                                                              |                   | RUN     +-------------+
                                                              v DISP_SEL          v                |
                                                      +-------+-------------------+------+         v
                                                      | COMPUERTA DE ARRANQUE:           |  +-------------+
                                                      | PEDIDO = CRED ∧ SEL_VAL ∧ DISP_SEL|  | 8 Motores   |
                                                      +----------------------------------+  | 6V + Flyback|
                                                                                            +-------------+
</pre>
    </div>

    <div class="caption" style="margin-top:6px;font-size:8.3pt;line-height:1.25">
      <strong>Figura 15. Diagramaci&oacute;n textual completa de los cinco esquemas can&oacute;nicos.</strong> Colecci&oacute;n de respaldos independientes de motores gr&aacute;ficos que garantiza inspecci&oacute;n forense directa y reproducibilidad terminal.
    </div>

    <div class="folio"><span>Anexos t&eacute;cnicos / Anexo C.3 &middot; ASCII 5</span><span>25</span></div>
  </div>
</section>
"""

    p26 = """
<section class="page" id="p26">
  <div class="inner">
    <div class="page-head"><span>Anexos t&eacute;cnicos</span><span>Anexo D &middot; Protocolo de laboratorio en banco</span></div>
    <div class="overline">Instrucciones para montaje experimental y verificaci&oacute;n</div>
    <h1 class="serif" style="font-size:24pt">Protocolo de banco de pruebas.</h1>
    <div class="bar"></div>
    <p class="lead" style="font-size:10pt;line-height:1.3;margin-bottom:8px">Procedimiento escalonado para verificaci&oacute;n f&iacute;sica con instrumentos en taller de electr&oacute;nica.</p>

    <div class="col2" style="gap:10px">
      <div class="feature" style="padding:8px">
        <span class="tag" style="font-size:7.5pt;padding:3px 7px">FASE 1 &middot; ALIMENTACI&Oacute;N Y CORRIENTE</span>
        <p class="small" style="margin-top:4px;font-size:8pt;line-height:1.22">
          1. Conectar fuente regulada calibrada a +5,0 V en borne J1 con l&iacute;mite en 200 mA. Comprobar que no hay cortocircuito entre VCC y masa.<br/>
          2. Medir rizado en l&iacute;nea con osciloscopio: debe ser &lt; 50 mV_pp.<br/>
          3. Conectar alimentaci&oacute;n de motor J2 (+6,0 V) con seccionador S0 abierto.
        </p>
      </div>

      <div class="feature" style="padding:8px">
        <span class="tag" style="font-size:7.5pt;padding:3px 7px">FASE 2 &middot; BASE DE TIEMPO DEL RELOJ</span>
        <p class="small" style="margin-top:4px;font-size:8pt;line-height:1.22">
          1. Conectar punta de osciloscopio (10X) al pin 3 de U3 (TLC555).<br/>
          2. Ajustar base de tiempo a 2 ms/div. Medir frecuencia nominal: 100,7 Hz &plusmn; 5% (T = 9,9 ms &plusmn; 0,5 ms).<br/>
          3. Medir ciclo de trabajo: t_high &approx; 5,3 ms, t_low &approx; 4,6 ms.
        </p>
      </div>

      <div class="feature" style="padding:8px">
        <span class="tag" style="font-size:7.5pt;padding:3px 7px">FASE 3 &middot; ENSAYO COMBINACIONAL Y TECLADO</span>
        <p class="small" style="margin-top:4px;font-size:8pt;line-height:1.22">
          1. Con volt&iacute;metro CC, medir salidas A2, A1, A0 tras el 74HCT14.<br/>
          2. Pulsar bot&oacute;n K5 de forma aislada: verificar que el bus entrega 101_2 (5 V, 0 V, 5 V).<br/>
          3. Mantener K2 y K6 presionados a la vez: verificar que prevalece el c&oacute;digo 110_2 (canal 6).
        </p>
      </div>

      <div class="feature" style="padding:8px">
        <span class="tag" style="font-size:7.5pt;padding:3px 7px">FASE 4 &middot; POTENCIA Y SEGURIDAD TIMEOUT</span>
        <p class="small" style="margin-top:4px;font-size:8pt;line-height:1.22">
          1. Insertar moneda de prueba. Comprobar que LED `CRED` se ilumina.<br/>
          2. Seleccionar canal con stock: verificar activaci&oacute;n de compuerta (4,5 V) y giro del motor.<br/>
          3. Desconectar sensor de tolva FIN: verificar que el motor corta exactamente a los 2,56 s con encendido de alarma `FAULT`.
        </p>
      </div>
    </div>

    <div class="sidebar" style="margin-top:10px;padding:6px 12px">
      <b class="small" style="font-size:8pt">EQUIPAMIENTO DE MEDICIÓN RECOMENDADO</b>
      <p class="small" style="margin:2px 0 0;font-size:7.8pt">Osciloscopio digital bicanal de 50 MHz (Rigol DS1054Z o equivalente), Analizador l&oacute;gico USB de 8 canales (24 MHz), Mult&iacute;metro True-RMS y Fuente regulada DC doble independiente (+5V/+6V con limitaci&oacute;n de corriente ajustable).</p>
    </div>

    <div class="folio"><span>Anexos t&eacute;cnicos / Anexo D &middot; Ensayos de laboratorio</span><span>26</span></div>
  </div>
</section>
"""

    return [p21, p22, p23, p24, p25, p26]
