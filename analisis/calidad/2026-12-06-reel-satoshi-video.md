# Puerta de calidad · Reel/Short «El tesoro de Satoshi y la cuántica» (video, guion v2, opinión B)

Fecha: 06/12/2026. Revisó: Valeria. Piezas: `RIC-reel-satoshi-ig.mp4` (90,6 s) y `RIC-reel-satoshi-yt.mp4` (91,5 s), en el
scratchpad de la sesión (no van a git). Vara: `diseno/estandar-excelencia.md` + «que lo entienda un principiante» (Lean dijo
que la v1 tenía «un idioma que la gente no entiende»).

## Veredicto: **RECHAZADO** (dos arreglos de imagen; la voz queda como está)

## Lo que se revisó

- Cuadros 0, 1, 2,2, 3, 39, 45,5, 68,3, 86, 88,5 y 90,3 s de IG y 0, 3, 86, 88,5 y 90,3 s de YT a 360 px, más la hoja
  `produccion/reel-satoshi-cuantica/revision/hoja-ig.png`.
- Barrido a 4 cuadros por segundo de la franja de subtítulos (y 1310–1460) buscando texto fuera de x 140–870, y de la
  franja de los avisos (y 1420–1500) buscando fondo claro detrás.
- Whisper (medium, sin pista) sobre tramos cortados de la mezcla final y sobre las semillas crudas.
- Silencios de la pista de voz por bloque (`silencedetect` −40 dB, 0,5 s).
- Chequeos del productor: lectura.js 0 MAL, movimiento.py sin tramos quietos, −14,0 LUFS, medidor (toma media 2,75 s,
  21,2 cortes por minuto, 0 % quieto, voz desde 0,05 s, 166 palabras por minuto).

## Arreglos (escena, sin regenerar voz)

1. **Subtítulo fuera de la zona segura, 0,75–2,7 s (IG y YT).** «UNOS US$ 48.000 MILLONES» va de x 4 a x 1008 en una sola
   línea (la zona segura es 140–870). En celulares altos se pierden la «U» y la «S» de los bordes, y la columna de botones
   tapa «NES». Es la cifra del gancho. Hay que partirla en dos líneas («UNOS US$ 48.000» / «MILLONES») o bajar el cuerpo
   hasta que entre en 140–870. `lectura.js` no midió el ancho de este subtítulo: hay que sumar ese chequeo a la herramienta.
2. **Avisos ilegibles sobre el cofre, 2,75–5,9 s (IG y YT).** Con el zoom al cofre, la madera, el candado y las monedas quedan
   detrás del subtítulo y de los avisos (mediana de brillo 113–143, cuando en el resto del video es menos de 78). «Contenido
   educativo…» y «Voz generada con IA (clon de la voz de Lean)» no se leen, y las palabras del subtítulo que todavía no se
   dijeron (gris) se pierden sobre el dorado. Hay que poner un degradé oscuro detrás de la franja y 1380–1520 mientras dure el
   zoom, o encuadrar el cofre para que termine arriba de y ≈ 1300. Es la regla C12: el aviso y la marca de contenido
   sintético tienen que leerse todo el tiempo.

Después de arreglar: rerender de los dos, repetir el barrido de la franja de subtítulos y de la de avisos, y sacar de nuevo
los cuadros 1, 3 y 4,5. Si eso queda limpio, sale sin otra pasada completa.

## Audio: las tres dudas de whisper

| Frase | Whisper sobre la mezcla entera | Tramo cortado de la mezcla | Semilla cruda elegida | Juicio |
|---|---|---|---|---|
| 04_03 «¿Y qué cajas se abrirían primero?» (s7) | «caja» | «¿Y qué cajas se abrirían primero?» | «cajas» | Error de whisper. Queda. |
| 08yt_01 «…y suscribite a Real Investors Club.» (s7) | «suscríbete» | «suscribite a real investors club» | «suscribite» | Error de whisper. Queda. La s11 sí dice «suscríbete»: no cambiarla. |
| 06_02 «…solo el dueño decide sobre sus monedas.» (s23) | «su moneda» | «su moneda» (3 cortes, IG y YT, a 16 y 48 kHz) | «sus monedas» (s7, s11 y s23) | Es del audio: la cadena de EQ y la música bajan la /s/ final de «sus» y «monedas» (en la semilla cruda la /s/ final dura ~0,16 s, en la mezcla queda la mitad). No cambia el sentido, el cartel y el subtítulo dicen «SUS MONEDAS» y en rioplatense la /s/ aspirada es natural. **Se acepta**; no se regenera. Para la próxima: medir la /s/ final después de la cadena y, si se pierde, subir 2–3 dB en 5–8 kHz solo en la voz. |

Pausas: dentro de cada bloque no hay silencios de más de 0,5 s salvo «¿…Satóshi?» → «Hielo» (0,53 s, después de pregunta,
buscado); el silencio más largo (0,76 s) es entre bloques, dentro de la regla de pausas que pidió Lean. 2,8 palabras/s.

## Notas por criterio

| # | Criterio | Nota | Por qué |
|---|---|---|---|
| C1 | Cuadro 0 sin sonido | 8 | Cofre con candado y un haz que lo ataca + «≈ US$ 48.000 M · ¿QUIÉN ABRE PRIMERO?». Se entiende a 360 px. Los rótulos chicos no se leen, pero no hacen falta. |
| C2 | Primera frase | 8 | «Hay unos cuarenta y ocho mil millones de dólares en Bitcoin…»: plata y misterio sin contexto. No es del que mira hasta el segundo 10 («te pueden afectar»). |
| C3 | Número antes del 5 s | 10 | Cifra en el cuadro 0 y en la voz a los 0,9 s. |
| C4 | Persona | 8 | Satoshi como personaje del tesoro + voz de Lean (clon) y su opinión rotulada. Sin cara (pedido de Lean: solo en la tarjeta). |
| C5 | Ocupación | 8 | Cofre, caja fuerte, teclado, computadora y placas ocupan la mitad o más en casi todos los cuadros. |
| C6 | Cambio visual | 9 | 16 escenas distintas en la hoja, ninguna repetida seguida; 21 cortes por minuto. |
| C7 | Progresión | 8 | Tesoro → caja fuerte → computadora nueva → cuáles primero → idea que divide → dilema → opinión → elección. Una intriga cada 10–15 s. |
| C8 | Audio | 8 | Una /s/ final debilitada en la mezcla («sus monedas»), sin cambio de sentido; lo demás limpio. |
| C9 | Subtítulos | **5** | Gancho fuera de zona segura (0,75–2,7 s) y subtítulo de 3–5,9 s con bajo contraste sobre el cofre. |
| C10 | Ritmo de voz | 9 | 2,8 palabras/s, 166 por minuto. |
| C11 | Cierre | 9 | IG: elegir con un emoji (🧊 / 🔓), fácil y sobre uno mismo, anunciado en el 53 s. YT: pregunta + suscripción con la tarjeta del canal. |
| C12 | Reglas | **0 hasta arreglar** | Avisos y marca de voz sintética ilegibles 3 s seguidos en el arranque. Lo demás cumple: opinión rotulada, «solo una propuesta», cifras estimadas marcadas, sin recomendación. |

Principiante: la metáfora única (cada Bitcoin = una caja fuerte con clave) se sostiene en pantalla y en voz; no aparecen
hash, firma ni llave pública. El papelito de la «pista de la clave» con caracteres hexadecimales es decorado y no se nombra:
pasa.

## Comparación a ciegas (cuadro 0)

Fila de 4 a 360 px (`scratchpad/val/fila-satoshi.png`): «Bitcoin llegó a 62.000» (14/11), **este**, «Bitcoin cayó donde
se juntan dos zonas» (13/11) y «Dije 62.000» (26/11, cara de Lean). Las de la vara del millón no tienen imagen (YouTube
bloqueado desde la nube; se juzga contra su patrón: objeto o persona en conflicto + cifra grande antes del 5 s).
El nuestro no es el que se saltea: es el único con un objeto en conflicto (el haz pegando en el candado) y una pregunta
de intriga; pierde contra «Dije 62.000» (cara) y empata con los expedientes. **Ganada.** El rechazo es solo por los dos
arreglos de imagen.

## Segunda pasada (06/12/2026, después del rerender): **APROBADO**

- Subtítulo del gancho en dos renglones («HAY UNOS» / «US$ 48.000 MILLONES»). En el barrido a 4 cuadros por segundo de la
  franja de subtítulos (y 1310–1460) no hay texto fuera de x 125–885 en ningún cuadro, ni en IG ni en YT.
- Avisos: con la franja oscura, en la zona y 1420–1500 la mediana de brillo no pasa de 78 en ningún cuadro de IG ni de YT. En
  los cuadros de 1, 3 y 4,5 s se leen «Contenido educativo…» y «Voz generada con IA (clon de la voz de Lean)», y el
  subtítulo se lee sobre el cofre.
- La voz no cambió: siguen valiendo las notas de audio de arriba.
- Notas nuevas: C9 9 y C12 9. Todos los criterios quedan en 8 o más, y la comparación a ciegas sigue ganada.

---

# Carolina · video v4b (06/12/2026)

**Pieza:** `RIC-reel-satoshi-v4b-ig.mp4` y `-yt.mp4` (54,5 s los dos), guion v4b que aprobé después del panel.
**Contexto:** Lean dijo «sigue sin gustarme pero producilo y probemos para saber si yo soy el equivocado». Se publica como prueba.

## Veredicto: **APROBADO para la prueba**, con tres arreglos chicos de pantalla antes de subir (no tocan la voz) y una condición: Lean escucha los primeros 10 s antes de subir; si no reconoce su voz, no se sube.

**En una frase, lo que se lleva el que mira:** «Mi Bitcoin bajó por miedo a una computadora, no por un robo, y si un día pasa ya se estudia cómo cambiar los candados.» Le importa hoy porque abre con su saldo (−26 % desde el miércoles).

**¿Se parece más a un acierto o a un rechazo?** A un acierto: hecho de hoy, su plata en el cuadro 0, una idea, opinión de Lean rotulada. El riesgo que queda es el mismo de los rechazos anteriores: el clon. No lo puedo oír; por eso la condición.

## Qué miré

**Cuadros 0, 1 y 3 sin sonido (IG y YT):** celular «Mi billetera · US$ 100 → US$ 74», sello «TU SALDO: −26 %», notificación «Bitcoin se desploma: miedo a una computadora que podría robarlo» (recreación), candado rajado, «Sin pedirte que compres ni vendas» y los tres avisos legibles. Se entiende sin audio. Pasa.

**Cuadros sueltos (0 a 53 s):** una cosa por cuadro, nada técnico en pantalla, cita del aviso con quién la firmó, contador «Robos así: 0», gráfico real, rótulo de Satoshi corregido como pidió el panel («La escribió para otra pieza de Bitcoin · la regla es la misma»), chip «Programadores de Bitcoin · propuesta en borrador», «No es tu contraseña de la app», balanza tortuga/miedo, «Opinión de Lean · no es recomendación». El cambio de los 32,2 s es un barrido y no es un error.

**Voz (mezcla final y frases elegidas):**
- Whisper sin pista sobre el final de YT: «… y suscribite a Real Investors Club», con acento de vos y no de tú. Sobre el tramo de 10,8 a 14,2 s: «no se conoce ni un robo así». Bien.
- Las /s/ finales. En «fuertes» hay una /s/ clara (36,39 a 36,55 s, más energía arriba de 4 kHz que abajo). En «candados» y «asustaste» la /s/ sale aspirada, como la dice un porteño, y whisper las entiende: no lo arreglo. «Miércoles» tiene una /s/ corta, de unos 60 ms, pero está.
- Altura por frase (pyin): la mediana va de 96 a 119 Hz, salvo «¿Te asustaste esta semana?» (135 Hz, unos 4 semitonos arriba). Es una pregunta y se tolera. En «No se conoce ni un robo así» pyin da 207 Hz, pero la autocorrelación no distingue esa frase de las demás y el registro de elección daba 103 Hz. Lo más probable es un error de octava de pyin. **Lean o quien la escuche: confirmar que esa frase no suena más aguda.** Si suena distinta, se regenera la 02_01 con la semilla 23 (109,5 Hz).
- Pausas: el silencio más largo es de 1,02 s (lo midió Matías). Adentro del gancho hay un hueco de unos 0,4 s entre «Tu Bitcoin» y «vale» (1,15 a 1,55 s, de −35 a −40 dB). Se oye como un énfasis y no lo arreglo, pero si a Lean le suena cortado, es lo primero que hay que cerrar.
- El final de IG no se corta: la voz termina a los 53,5 s y el video a los 54,5 s.

## Arreglos chicos antes de subir (solo pantalla, sin regenerar voz)

1. **Entre 34,6 y 37 s:** el sello «EN DISCUSIÓN» tapa la línea «BORRADOR · SIN FECHA», que no se lee. Hay que mover la línea abajo del sello o achicar el sello.
2. **Cierre de IG (51 a 54 s):** los botones del celular dicen «me asusté / tranquilo», y la voz y los emojis dicen «asustada / tranquila». Hay que dejar una sola versión en las dos partes: los botones pasan a «😱 asustada» y «😌 tranquila», igual que la voz.
3. **Cierre de IG:** la tarjeta de @leanalvarez.ok queda pegada al subtítulo «RESPONDÉ CON UNA CARITA». Hay que subir la tarjeta unos 30 px.

Después del rerender hay que volver a correr `lectura.js` y mirar solo esos tres tramos. No hace falta otra pasada mía.

## Para la prueba
- **Los números valen con BTC cerca de 43.600** (−26 % desde el miércoles). Si sale otro día y el precio se aleja más de un 5 %, hay que regenerar la 01_00 y cambiar el saldo del celular.
- Contenido sintético marcado en YouTube y en Instagram, con el aviso de voz con IA en pantalla.
- Qué se mide para saber «si Lean es el equivocado»: el porcentaje que se va a los 3 s en Instagram contra Bitcoin zonas (35,8 %) y Corea (37,3 %), y las vistas a 48 h contra los Reels de Bitcoin del 13 y el 14/11. Si se va más del 50 %, gana Lean.
