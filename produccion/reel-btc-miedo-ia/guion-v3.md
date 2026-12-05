# Reel/Short «Bitcoin: ¿quién ganó con el miedo?» · guion v3 (05/12/2026)

Autor: Gonzalo (guionista). Pendiente de Laura (cumplimiento) y Valeria (APROBADO) antes de que llegue a Lean.

**Por qué hay v3.** Lean vio la v2 producida (`textos-voz.json`) y dijo: «el audio es un desastre: no tiene las pausas ni
la gramática hablada correcta. Bitcoin se debe pronunciar BÍTCOIN. No me gusta, revisá el guion, no importa si el video es
un poco más largo. Generá intriga cada 10 o 13 segundos para mantener al espectador».

**Qué cambia contra la v2.**
- Escrito para decirse, no para leerse: una idea por frase, máximo 14 palabras, una frase por línea (cada línea se genera
  aparte y se une con 0,35 s). Sin dos puntos ni punto y coma en la voz; «…» no se usa (no hay un suspenso que lo pida).
- «Bítcoin» con tilde en toda la voz; en pantalla y subtítulos queda «Bitcoin». Números en palabras, «miyones»,
  «likidaron».
- Sin verbos de voseo con acento final en el medio de la frase: no hay «tenés», «sabés», «mirá» ni «pensá». Los
  imperativos que quedan («Guardate», «Contestame», «Contalo», «suscribite») llevan el acento en la penúltima o antepenúltima,
  igual que en rioplatense; «aguanté» y «vendí» son primera persona y van al final.
- Una intriga cada 10 a 15 s, marcada abajo con **[I]** y su pago con **[P]**.
- La pregunta del cierre de Instagram se siembra en el 04 (~46 s, antes del 60 %) y se cobra al final (C11).
- Datos: los mismos hechos verificados de `guion-v2.md`; no hay ninguno nuevo. No se usan «nada corre peligro» ni
  «te hacen creer» (Laura). La opinión es la opción A de Lean, mismo sentido.
- Sacado de la v2: «Pero en dos mil diecisiete siguió cayendo: perdió la mitad…» con dos puntos, y las frases de 20 o más
  palabras (el 02 y el 06 de la v2), que eran las que el clon leía de corrido sin respirar.

Tiempos estimados con ~3,6 palabras por segundo dentro de la frase + 0,35 s entre frases (la v2 salió a 3,36 de
promedio con menos cortes). **IG ~100 s y YT ~99 s; 314 y 312 palabras; 3,1 palabras por segundo.** Pasa los 95 s del
pedido por unos 5 s: si Valeria lo quiere más corto, los recortes que no rompen ninguna intriga están al final.

## Texto para la voz (va en `textos-voz-v3.json`)

### 01 · El gancho (0–14 s) · 43 palabras
Pantalla: cuadro 0 con la cara de Lean, «59.000 → 41.825» y «−29 %» en rojo gigante, «¿QUIÉN GANÓ?» en oro; la vela del
04/12 cae mientras habla.

| s | Voz | Marca |
|---|---|---|
| 0–3 | Tu Bítcoin valía casi cincuenta y nueve mil dólares. | número al ~1,5 s; la plata del que mira |
| 3–6 | En tres días, perdió casi el treinta por ciento. | |
| 6–10 | Quedó en menos de cuarenta y dos mil, por miedo a la inteligencia artificial. | |
| 10–12 | Y alguien ganó con ese miedo. | **[I1]** quién ganó |
| 12–14 | Al final te digo quién. | promesa → **[P1] a los ~88–94 s** |

### 02 · El miércoles (14–27 s) · 41 palabras
Pantalla: calendario «MIÉ 02/12», el aviso oficial (NSA · CISA · Casa Blanca) con «parte de la criptografía» resaltado y
el rótulo «El aviso no nombra a Bitcoin»; candado dorado; «NO ES UNA AMENAZA INMEDIATA» en sello.

| s | Voz | Marca |
|---|---|---|
| 14–16 | El miércoles, Estados Unidos lanzó un aviso. | |
| 16–19 | La inteligencia artificial encontró fallas en parte de la criptografía. | |
| 19–22 | La misma clase de matemática protege tu Bítcoin. | lo que está en juego para el que mira |
| 22–25 | Pero el aviso aclaró que no es una amenaza inmediata. | giro |
| 25–27 | ¿Y entonces por qué se desplomó? | **[I2]** → **[P2] a los ~28–44 s** |

### 03 · El rumor y el dominó (27–44 s) · 54 palabras
Pantalla: «RUMOR · SIN PRUEBAS» tachando el candado; gráfico real de BTC-USD de 1 h del 03 y 04/12 que cae en escalones,
fichas de dominó que se empujan; «US$ 3.600 M likidados en 24 h · todo el mercado cripto».

| s | Voz | Marca |
|---|---|---|
| 27–31 | Por un rumor sin ninguna prueba, de que ya se podía romper. | **[P2]** primera mitad |
| 31–33 | Y acá viene lo raro. | **[I3]** |
| 33–35 | Muchos de los que vendieron no eligieron vender. | → **[P3] enseguida** |
| 35–37 | Habían comprado con plata prestada. | **[P3]** |
| 37–40 | Cae el precio, los obligan a vender, y cae más. | **[P2]** el mecanismo |
| 40–44 | En un día se likidaron unos tres mil seiscientos miyones de dólares en cripto. | golpe numérico |

### 04 · La pregunta que te guardo y la promesa (44–53 s) · 26 palabras
Pantalla: «JUEVES 03/12» con un signo de pregunta que queda fijo en la esquina (vuelve en el cierre); después el candado
entero con «0 pruebas» en oro.

| s | Voz | Marca |
|---|---|---|
| 44–46 | Guardate esta pregunta para el final. | **[I4]** → **[P4] en el cierre (~96 s)** |
| 46–48 | ¿Vos qué hiciste el jueves? | pregunta sobre uno mismo, antes del 60 % (C11) |
| 48–51 | ¿Alguien rompió de verdad la seguridad de Bítcoin? | **[I5]** |
| 51–53 | Hasta hoy, no hay ni una prueba. | **[P5]** |

### 05 · La estadística (53–72 s) · 57 palabras
Pantalla: 18 puntos sobre una línea de tiempo 2014–2026, 14 se pintan de verde y 4 de rojo; barra «un semestre cualquiera:
6 de cada 10»; 2017 en rojo con «−50 %»; rótulos fijos «datos pasados · no es una promesa» e «Invertir en cripto implica
riesgo de perder capital» (más grande que en la v2).

| s | Voz | Marca |
|---|---|---|
| 53–56 | ¿Y qué pasó las otras veces que cayó así? | **[I6]** → **[P6] 56–71 s** |
| 56–58 | Desde dos mil catorce, fueron dieciocho. | en pantalla: «−15 % o más en dos días» |
| 58–60 | Lo lógico sería pensar que sigue cayendo. | **[I7]** «lo lógico sería» (regla del 16/11) |
| 60–63 | Pero seis meses después, en catorce estaba más arriba. | **[P7]** lo que pasó |
| 63–67 | En un semestre cualquiera, eso pasa seis de cada diez veces. | |
| 67–69 | Pero en dos mil diecisiete perdió la mitad. | giro |
| 69–72 | Son pocos casos, no es una regla. | |

### 06 · Lo que dije yo y quién ganó (72–96 s) · 75 palabras
Pantalla: cara de Lean con «26/11 · LO QUE DIJE»; la línea de 55.000 que se rompe en el gráfico real; «EL PELIGRO FUE MÁS
CHICO QUE EL MIEDO»; balanza: «vende asustado» → «compra el que espera»; rótulo «Opinión de Lean · no es una
recomendación».

| s | Voz | Marca |
|---|---|---|
| 72–74 | Y ahora, lo que dije yo. | **[I8]** → **[P8] 74–83 s** |
| 74–77 | El veintiséis de noviembre dije que empezaba mis compras a largo plazo. | |
| 77–81 | Y que podía caer más si rompía los cincuenta y cinco mil. | |
| 81–83 | Lo rompió, y sigo pensando igual. | giro |
| 83–87 | El riesgo existe, pero el peligro fue mucho más chico que el miedo. | |
| 87–88 | ¿Y quién ganó? | **[I9]** retoma la I1 |
| 88–90 | El miedo siempre le sirve a alguien. | **[P1]** |
| 90–94 | El que vende asustado le vende barato al que espera. | **[P1]** |
| 94–96 | Es mi opinión, no una recomendación. | aviso dicho |

### 07ig · Cierre de Instagram (96–102 s) · 18 palabras
Pantalla: vuelve el «JUEVES 03/12 ?» del 04 y entran los tres emojis grandes 🟢 🟡 🔴 con su palabra; tarjeta de Instagram
de Lean; «Contenido educativo. No constituye recomendación de inversión.»

| s | Voz | Marca |
|---|---|---|
| 96–98 | Ahora sí, ¿vos qué hiciste el jueves? | **[P4]** la pregunta guardada |
| 98–99 | Contestame con un emoji. | |
| 99–100 | Verde, aguanté. | |
| 100–101 | Amarillo, estoy mirando. | |
| 101–102 | Rojo, vendí. | |

### 07yt · Cierre de YouTube (96–101 s) · 16 palabras
Pantalla: «¿Vendiste o aguantaste?», tarjeta del canal con el logo oficial y «Real Investors Club»; aviso educativo.

| s | Voz | Marca |
|---|---|---|
| 96–98 | Ahora sí, ¿vos vendiste o aguantaste? | **[P4]** |
| 98–101 | Contalo en los comentarios, y suscribite a Real Investors Club. | |

## Mapa de intrigas (IG)

| # | Segundo | Se abre con | Se paga | Hueco desde la anterior |
|---|---|---|---|---|
| I1 | ~11 | «Y alguien ganó con ese miedo. Al final te digo quién.» | 88–94 s, «El que vende asustado…» | — |
| I2 | ~23–27 | «Pero el aviso aclaró…» + «¿Y entonces por qué se desplomó?» | 28–44 s, rumor y dominó | 12–16 s |
| I3 | ~32 | «Y acá viene lo raro.» | 34–37 s, «Habían comprado con plata prestada.» | 9 s |
| — | ~42 | golpe: tres mil seiscientos miyones likidados | — | 10 s |
| I4 | ~45 | «Guardate esta pregunta para el final. ¿Vos qué hiciste el jueves?» | 96 s, el cierre | 3 s |
| I5 | ~50 | «¿Alguien rompió de verdad la seguridad de Bítcoin?» | 52 s, «no hay ni una prueba» | 5 s |
| I6 | ~55 | «¿Y qué pasó las otras veces que cayó así?» | 56–72 s | 5 s |
| I7 | ~59 | «Lo lógico sería pensar que sigue cayendo.» | 62 s, «en catorce estaba más arriba»; 68 s, 2017 | 4 s |
| I8 | ~73 | «Y ahora, lo que dije yo.» | 74–83 s, «Lo rompió, y sigo pensando igual.» | 14 s (con el giro de 2017 a los 68 s) |
| I9 | ~87 | «¿Y quién ganó?» | 88–94 s | 14 s (con el giro «Lo rompió» a los 82 s) |
| cierre | ~96 | paga la I4 | — | 9 s |

Ningún tramo pasa 15 s sin una pregunta, un giro («Pero…», «Lo rompió») o un golpe numérico.

## Si hay que recortar (~5 s sin perder intrigas)
1. 03: «…miyones de dólares en cripto» → «…miyones en cripto» (el «US$» queda en pantalla). −0,6 s.
2. 05: «Desde dos mil catorce, fueron dieciocho.» → «Fueron dieciocho, desde dos mil catorce.» no ahorra; mejor sacar
   «En un semestre cualquiera, eso pasa seis de cada diez veces.» de la voz y dejarlo en pantalla (Laura tiene que decir si
   alcanza solo en pantalla como contexto del 14 de 18). −3,1 s.
3. 02: «La misma clase de matemática protege tu Bítcoin.» fuera (el candado de la pantalla lo cuenta). −2,6 s.

## Avisos para producción
- **Clon:** generar cada línea aparte, 3 semillas por frase, elegir por whisper + altura (±1 st de la mediana) + final que
  no suba (salvo las preguntas) + 2,8–3,4 palabras/s, y unir con 0,35 s; entre bloques 0,5 s. Escuchar a oído «Guardate»,
  «Contestame», «Contalo» y «suscribite»: si suenan a «tú» («guárdate», «contéstame»), regenerar esa frase.
- **Preguntas que el clon puede no entonar:** «¿Y entonces por qué se desplomó?», «¿Alguien rompió de verdad la seguridad
  de Bítcoin?», «¿Y quién ganó?». Si en las tres semillas no sube, avisar a Gonzalo: se reescribe como afirmación con la
  misma intriga («Ahora, la pregunta de fondo.» + la respuesta).
- **Subtítulos y pantalla:** «Bitcoin» sin tilde, «video», «liquidaron», cifras con dígitos («US$ 3.600 M», «14 de 18»).
- **Vigencia:** los números valen para el 05/12. Si sale otro día y Bitcoin se aleja mucho de 42.000–44.000, rehacer el 01.
- **«El veintiséis de noviembre dije…»:** sigue en pie la duda de Valeria (si Lean lo dijo en público); que lo confirme.
- Contenido sintético marcado (clon de voz). Aviso de riesgo en pantalla desde el 05 y en el copy.

## Autocrítica (Gonzalo; las notas las pone Valeria)

**Primeros 3 s, en voz alta:** «Tu Bítcoin valía casi cincuenta y nueve mil dólares.» Se dice de una respiración, sin
tropiezo; «Bítcoin» queda con el acento en la i. El «tu» pone la plata del que mira antes que el dato.

- **C2 · Primera frase** (escena, conflicto o plata del que mira, sin contexto previo). Prueba: «Tu Bítcoin valía casi
  cincuenta y nueve mil dólares.» Habla de la plata del que mira desde la primera palabra y no pide saber nada antes. Lo
  flojo: el conflicto (el miedo) llega a los 6–10 s, no en la primera frase; `gancho.py` lo da 57 «SIRVE» y marca CONCRETO
  como lo más flojo.
- **C3 · Número antes del segundo 5.** Prueba: «cincuenta y nueve mil» a ~1,5 s y «treinta por ciento» a ~5 s; en
  pantalla, «−29 %» desde el cuadro 0.
- **C7 · Progresión** (cada 3 a 5 s pasa algo nuevo). Prueba: miércoles «Estados Unidos lanzó un aviso» → «Pero el aviso
  aclaró…» → «Por un rumor sin ninguna prueba» → «Muchos de los que vendieron no eligieron vender» → «Cae el precio, los
  obligan a vender, y cae más» → «tres mil seiscientos miyones» → «Hasta hoy, no hay ni una prueba» → «en catorce estaba
  más arriba» → «Pero en dos mil diecisiete perdió la mitad» → «Lo rompió, y sigo pensando igual» → «El que vende asustado
  le vende barato al que espera». Lo flojo: 05 tiene tres frases seguidas de datos (56–67 s); se sostiene porque cada una
  contesta la anterior («Lo lógico sería…» / «Pero…»), pero es el tramo más cerca de una lista.
- **C11 · Cierre** (pedido fácil, sobre el que mira, antes del 60 %). Prueba: «¿Vos qué hiciste el jueves?» a ~47 s (46 %
  del video) y «Contestame con un emoji. Verde, aguanté. Amarillo, estoy mirando. Rojo, vendí.» al final; no pide ninguna
  predicción. YT: «¿vos vendiste o aguantaste?» y «suscribite a Real Investors Club». Lo flojo: en Instagram la regla de
  `CLAUDE.md` pide cierre corto sin CTA en el medio; la pregunta del 04 no pide comentar todavía, solo la siembra.
- **No se contradice:** el 02 dice «no es una amenaza inmediata» y el 06 «El riesgo existe»; las dos cosas son ciertas
  juntas y no se presenta ninguna como «nada corre peligro».
- **Duración:** ~100 s, más que los 85–95 pedidos y bastante más que los 60 s que la vara marca como zona de riesgo. Lean
  pidió que pudiera ser más largo; hay 6 s de recorte posible arriba.
