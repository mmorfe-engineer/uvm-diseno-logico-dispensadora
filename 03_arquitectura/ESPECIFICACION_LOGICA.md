# Especificación lógica por flancos

Los índices crecen de 0 a 7. En los CSV el bus se imprime de 7 a 0. Un contacto B7 pulsado aparece como `01111111`. El nombre terminado en `_N` identifica un nivel físicamente activo bajo. En la notación matemática una barra o ¬ representa inversión.

## Selección, existencia y distribución

Para expresar la prioridad mediante compuertas se define Pᵢ = ¬Bᵢ y Wᵢ = Pᵢ ∧ (∧ⱼ₌ᵢ₊₁…₇ ¬Pⱼ). Para W₇ el producto vacío vale uno. Cuando EI_N=0, Wᵢ vale uno exclusivamente para la mayor solicitud presente. Así, A₂ = W₄ ∨ W₅ ∨ W₆ ∨ W₇, A₁ = W₂ ∨ W₃ ∨ W₆ ∨ W₇ y A₀ = W₁ ∨ W₃ ∨ W₅ ∨ W₇. La salida física del 148 es el complemento de cada A. En reposo los tres pines de código están altos tanto como cuando se pulsa únicamente B0. La validez independiente ¬GS_N distingue ambos casos.

Sea mᵢ(X) el producto de tres literales que compara los bits de X con la representación binaria de i. Para i=5, m₅(A) = A₂ ∧ ¬A₁ ∧ A₀. La salida directa del multiplexor es Y = ¬G_N ∧ (∨ᵢ [Dᵢ ∧ mᵢ(A)]). Su salida W es ¬Y. En el decodificador se toma una dirección diferente, R, almacenada al autorizar la compra. Con G2A_N y G2B_N bajos, Yᵢ_N = ¬(RUN ∧ mᵢ(R)). Usar G1 como dato convierte el mismo circuito en demultiplexor de una entrada con salidas invertidas. El inversor de salida entrega la orden positiva al driver.

## Función secuencial observable

| Estado antes del flanco ↑ | Condición muestreada | Estado después | Acción |
|---|---|---|---|
| Cualquiera | RESET_N=0 (asíncrono) | E3 | Limpiar crédito, dirección y marcha. Enclavar liberación. |
| E3 liberación | READY ∧ B=FFh ∧ ¬MON ∧ ¬FIN | E0 | Admitir un nuevo evento desde el flanco siguiente. |
| E0 espera | MON ∧ ¬MON_PREV ∧ ¬FIN | E1 | Almacenar un crédito. |
| E1 preparado | SEL_VAL ∧ DISP_SEL ∧ ¬FIN | E2 captura | Capturar A en R; las ocho salidas siguen altas. |
| E2 captura | FIN=0 | E2 marcha | Habilitar el 138 con la dirección estabilizada. |
| E2 captura | FIN=1 | E4 | Borrar crédito antes de activar potencia. |
| E2 marcha | TC=1, cualquier FIN | E4 | Agotar el tiempo, borrar crédito y retirar habilitación. |
| E2 marcha | TC=0 y FIN=1 | E3 | Consumir crédito y desconectar. |
| E4 fallo | RESET_N=1 | E4 | Mantener la inhibición hasta el reinicio manual. |

En las demás combinaciones cada estado se conserva. El nivel anterior de MON se actualiza en cada flanco, también en los estados que descartan créditos nuevos. E3 y E4 conservan R tras la entrega, con el 138 inhibido. El reset general pone R en cero. Los sensores, el sincronizador, la liberación de reset y la sincronización de las entradas se especifican en la documentación de conexiones. La tabla recibe los niveles a la salida de los sincronizadores.

## Cronometraje del tiempo máximo

El primer intervalo habilitado comienza con RUN↑ y contador=0. El contador dispone de borrado síncrono conectado a RUN y avanza al siguiente flanco mientras RUN=1. Al observar 255 el control retira RUN en el flanco que hubiera abierto el intervalo número 257. A 100 Hz nominales cada intervalo es de 10 ms y el máximo lógico de marcha es 2,56 s desde RUN↑. Si se confirma FIN en el intervalo 255 (cuenta=254), se consigue cierre normal. Si FIN coincide con cuenta=255, se registra fallo. El pulso mecánico debe abarcar la ventana necesaria para atravesar el acondicionamiento y los dos biestables de sincronización. La duración física depende del reloj, del sensor y del driver.

La correspondencia exacta de patrones e instantes puede consultarse en [traza de venta](../tests/tablas/traza_venta.csv). La relación de pines y puertas con los controles de carga y marcha procede de [la lista de conexiones](../circuits/NETLIST.csv).
