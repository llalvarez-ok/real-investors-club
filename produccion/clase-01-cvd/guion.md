# Clase 01 · «Quién empuja el precio: delta y CVD» (piloto)

Serie «Flujo de órdenes» · video largo de YouTube, 16:9, ~8 min (~950 palabras) · voz y cámara: Lean · pantalla: aggr.trade (grabación real del 15/12/2026)

Revisado por Carolina (dirección) y Laura (cumplimiento) el 15/12/2026; cambios aplicados (v2).

Caso real usado (aggr.trade, BTC de 16 mercados, velas de 5 s; verificado con Yahoo BTC-USD de 1 min). Los precios exactos van **escritos en pantalla**, no en la voz:
- **15/12, 15:56 ARG (18:56 UTC):** cae de ~45.345 a ~45.215 (−130) con ventas agresivas; el CVD baja de golpe. A las 16:00 ya está otra vez arriba de 45.300.
- **15/12, 16:08 ARG (19:08 UTC):** sube de ~45.380 a ~45.530 (+150; 45.530 es el máximo agregado de aggr.trade, rotularlo así; Yahoo marca 45.500) en menos de un minuto; el CVD sube en el mismo instante.
- **Después de 16:10:** retrocede a ~45.460 (−70) y el CVD queda plano.

Pendientes del montaje: difuminar nombres y logos de exchanges en la pantalla de aggr.trade (B05–B08); aviso escrito en pantalla en el B11 y en la descripción; confirmar en el video que el CVD sube casi vertical en el B06 y queda plano en el B08 (si no, se cambia la frase, no la imagen).

## Glosario de la clase (también va en pantalla y en la descripción)

| Término que se dice | Inglés | En castellano simple |
|---|---|---|
| Orden pasiva | Limit order | Orden que espera en un precio |
| Orden agresiva / a mercado | Market order | Orden que compra o vende ya, al precio que haya |
| Volumen | Volume | Cuánto se operó |
| Delta | Delta | Compras agresivas menos ventas agresivas |
| CVD («ce-ve-de») | Cumulative Volume Delta | Delta acumulado: la suma de todos los deltas |
| Mercados | Exchanges | Casas de cambio de cripto |
| Absorción | Absorption | Órdenes que esperan y frenan el empuje |
| Retroceso | Pullback | El precio vuelve un poco después de moverse |
| Stop | Stop loss | Límite de pérdida |
| Tamaño de posición | Position size | Cuánto dinero pones en la operación |

## Cómo grabar (leer antes)

- **Audio:** micrófono corbatero o el celular a un palmo de la boca, en una habitación con cortinas o muebles (sin eco). Graba 5 segundos de silencio al principio.
- **Cámara:** horizontal, a la altura de los ojos, con la luz de frente (ventana o lámpara detrás de la cámara, nunca detrás tuyo). Encuadre de pecho para arriba, con aire arriba de la cabeza.
- **Un archivo por bloque**, con el nombre del bloque (`B01.mp4`, `B02.mp4`…). Si te equivocás, repetí la frase entera sin cortar: yo elijo la mejor toma.
- **[CÁMARA]:** mirás a la lente. **[PANTALLA]:** podés mirar a un costado, como si miraras el gráfico; la imagen la pongo yo. **[LÁMINA]:** solo voz; tu imagen puede no aparecer.
- Hablá como si se lo explicaras a un cliente sentado enfrente: tranquilo, sin apuro. Las «/» son para respirar.
- Si alguna palabra en «tú» te suena forzada, decila como te salga natural y avisame: lo ajusto en los subtítulos.
- **Lo que está entre paréntesis con 🇬🇧 y 🇪🇸 no se lee:** es la traducción de cada término técnico (inglés y castellano). Yo la pongo escrita en pantalla la primera vez que lo decís, para que cualquiera lo entienda.
- Subí todo a Drive, carpeta RIC/clases/clase-01, con link público.

---

## B01 · Apertura [CÁMARA → PANTALLA → CÁMARA] (~30 s)

[CÁMARA]

Antes de poner capital en un movimiento, / hay una pregunta que el gráfico de velas no responde. /

[PANTALLA: el salto de 16:08 en cámara lenta; en pantalla «15/12/2026 · 16:08 ARG»]

Mira este salto: / Bitcoin, unos ciento cincuenta dólares hacia arriba, en menos de un minuto. /
La vela te dice que subió. / No te dice lo más importante. /

[CÁMARA]

¿Quién lo empujó? / ¿Compradores con apuro, o vendedores que dejaron de vender? /
Esa diferencia te da una pista de si una suba tiene fuerza detrás, / o si puede desarmarse en minutos. /
Hoy te muestro cómo verla, con una herramienta gratuita y con datos reales.

## B02 · Qué vas a aprender [CÁMARA] (~20 s)

Soy Lean Álvarez, de Real Investors Club. /
En esta clase vas a aprender tres cosas: / qué es el delta, / qué es el CVD, / y cómo leerlos junto al precio para saber si un movimiento tiene fuerza detrás. /
Y al final, el error que más plata cuesta con esta herramienta.

## B03 · Toda operación tiene dos lados [LÁMINA] (~45 s)

Empecemos por algo que parece obvio. /
En cada operación hay un comprador y un vendedor. Siempre. / Si alguien compra un Bitcoin, otro le vendió ese mismo Bitcoin. /
Entonces, ¿cómo puede haber «más compradores que vendedores»? /
La respuesta está en quién tuvo apuro. /
Uno de los dos dejó su orden esperando en un precio: esa es la orden pasiva *(🇬🇧 limit order / passive order · 🇪🇸 orden límite, la que espera)*, la que espera. /
El otro llegó y la tomó al precio que había: esa es la orden agresiva *(🇬🇧 market order / aggressive order · 🇪🇸 orden a mercado, la que no espera)*, la que no quiere esperar. /
Cuando los agresivos son compradores, van levantando las ventas que esperan, una tras otra, / y el precio sube. / Cuando los agresivos son vendedores, pasa lo contrario.

## B04 · Delta [LÁMINA] (~40 s)

El delta *(🇬🇧 delta · 🇪🇸 diferencia entre compras y ventas agresivas)* mide exactamente eso. /
Es la diferencia entre las compras agresivas y las ventas agresivas de un período. /
Supón que en un minuto se compraron a mercado *(🇬🇧 market buy · 🇪🇸 compra a mercado)* ochenta Bitcoin y se vendieron a mercado cincuenta. / El delta de ese minuto es más treinta. /
Positivo: ganaron los compradores con apuro. / Negativo: ganaron los vendedores con apuro. /
Y una aclaración importante: / el delta solo tiene sentido comparado con el volumen *(🇬🇧 volume · 🇪🇸 cantidad total operada)* total. / Treinta de diferencia sobre cien es mucho. / Treinta sobre diez mil es ruido.

## B05 · CVD [LÁMINA → PANTALLA] (~40 s)

El CVD *(🇬🇧 CVD, Cumulative Volume Delta · 🇪🇸 delta de volumen acumulado, se lee «ce-ve-de»)* es el delta acumulado. / Son siglas en inglés: quieren decir delta acumulado. /
En lugar de mirar minuto por minuto, va sumando: / si los compradores agresivos dominan, la línea sube; / si dominan los vendedores, baja. /

[PANTALLA: aggr.trade completo, marcando cada parte]

Esta es la herramienta: se llama aggr.trade, es gratuita y junta las operaciones de dieciséis mercados *(🇬🇧 exchanges · 🇪🇸 casas de cambio de cripto)* de Bitcoin en un solo gráfico. /
Arriba, el precio. / Abajo, el volumen. / Y esta línea, el CVD.

## B06 · Caso 1: la suba con fuerza [PANTALLA] (~45 s)

Vamos al momento del principio. / Cuatro y ocho de la tarde. /
Mira el precio: / ciento cincuenta dólares hacia arriba, en menos de un minuto. /
Y ahora mira el CVD, justo debajo. / Sube en el mismo instante, casi en vertical. /
Eso quiere decir que la suba no fue un accidente: / hubo compradores que entraron a mercado, con apuro, y se llevaron todas las ventas que encontraron en el camino. /
Precio y CVD dicen lo mismo. / Eso es un movimiento con fuerza detrás.

## B07 · Caso 2: la caída que no siguió [PANTALLA] (~50 s)

Ahora, doce minutos antes. / Tres y cincuenta y seis. /
El precio cae unos ciento treinta dólares. / Y el CVD también cae de golpe: / vendedores agresivos. /
Lo lógico sería que siguiera bajando. / ¿Qué pasó de verdad? /
En cuatro minutos el precio ya había recuperado la mayor parte. /
Los vendedores empujaron fuerte… / pero del otro lado había órdenes de compra esperando, que absorbieron esas ventas / y no dejaron que el precio siguiera bajando. /
Esto es clave: / un golpe fuerte de agresividad no alcanza. / Lo que importa es si se sostiene después.

## B08 · Caso 3: el retroceso sin apuro [PANTALLA] (~35 s)

Y un tercer momento, justo después de la suba. /
El precio retrocede unos setenta dólares. / Pero mira el CVD: / queda plano. /
Las ventas agresivas no superan a las compras. / El precio baja porque los compradores dejaron de empujar, / no porque alguien esté vendiendo con fuerza. /
Es un retroceso *(🇬🇧 pullback · 🇪🇸 retroceso)*, / no un cambio de mano.

## B09 · Cómo se usa [CÁMARA] (~45 s)

Entonces, ¿cómo se usa en la práctica? / Con tres preguntas, cada vez que el precio se mueve fuerte. /
Primera: / ¿el CVD acompaña al precio? / Si los dos van para el mismo lado, el movimiento tiene fuerza, / mientras esa agresividad continúe. / Acuérdate de las cuatro menos cuatro. /
Segunda: / si el CVD se mueve fuerte y el precio no, / ¿quién está absorbiendo? *(🇬🇧 absorption · 🇪🇸 absorción: órdenes que frenan el precio)* / Ahí suele haber órdenes grandes esperando del otro lado. /
Tercera: / si el precio se mueve y el CVD queda plano, / ¿es un retroceso o un cambio de dueño? / Muchas veces es solo un respiro, / pero no siempre: / confírmalo con lo que hace el precio después.

## B10 · El error común [CÁMARA] (~40 s)

Y ahora, el error que más plata cuesta. /
Ver el CVD subir y comprar. / Así, directamente. /
El CVD no te dice cuándo comprar ni cuándo vender. / Te muestra quién tiene apuro en este momento. /
Te ayuda a confirmar una idea que ya tenías, con tu nivel, tu stop *(🇬🇧 stop loss · 🇪🇸 límite de pérdida)* y tu tamaño de posición *(🇬🇧 position size · 🇪🇸 cuánto dinero pones en la operación)*. / Nunca a reemplazarla. /
Y acuérdate del caso de las cuatro menos cuatro: / una venta agresiva muy fuerte se desarmó en cuatro minutos.

## B11 · Resumen y cierre [CÁMARA] (~40 s)

Resumamos. /
El delta es compras agresivas menos ventas agresivas. / El CVD es ese delta acumulado. /
Si acompaña al precio, hay fuerza. / Si va en contra, alguien absorbe. / Si queda plano, suele ser un respiro. /
En la próxima clase vamos a ver justamente eso: / la absorción, / cuando órdenes grandes frenan el mercado sin que se note en las velas. /
Si esta clase te sirvió, suscríbete a Real Investors Club para no perderte la serie. /
Contenido educativo. / No constituye recomendación de inversión.

[En pantalla, escrito: «Contenido educativo. No constituye recomendación de inversión.»]
