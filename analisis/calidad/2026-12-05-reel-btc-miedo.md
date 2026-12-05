# Veredicto · Reel/Short «Bitcoin: ¿quién ganó con el miedo?» · 05/12/2026

Revisa: Valeria. Pieza: `produccion/reel-btc-miedo-ia/` (guion `guion-v2.md`, voz `textos-voz.json` con la opción A de Lean
y el seguimiento del 26/11, escena de Renata `escena.html`, textos `subir.md`). Renders: IG 72,9 s y YT 69,7 s, −14,0 LUFS.

Evidencia: cuadros 0, 1 y 3; hoja de contacto (0, 1 y cada 3 s); 13 cuadros sueltos propios (0,5 · 2,2 · 10 · 22 · 36 · 46 ·
50 · 53 · 60 · 62 · 66 · 70 · 72,5 s); whisper `small` con tiempos por palabra sobre las dos mezclas finales (IG y YT, no
solo la transcripción entregada, que terminaba en 63,9 s); medidor (`herramientas/medidor/medir_video.py`); `btc.json`
(episodio del 09/12/2017: −50,4 % a 6 meses; 14 de 18; base 64,3 %); fila a ciegas con los cuadros 0 renderizados de
`reel-bitcoin-zonas`, `reel-btc-62k` y `reel-btc-2611` (`render.js … foto 0`).

## Veredicto: **APROBADO** (con dos cosas para confirmar antes de publicar, abajo)

## Notas por criterio

| # | Criterio | Nota | Por qué |
|---|---|---|---|
| C1 | Cuadro 0 sin sonido | 8 | «¿QUIÉN GANÓ?» + «−29 %» rojo gigante, legible a 360 px; Lean y el candado debajo. Resta: la cara es chica (1,3 % del cuadro) y el candado es una metáfora que todavía no se entiende. |
| C2 | Primera frase | 8 | «Bitcoin cayó de casi cincuenta y nueve mil a menos de cuarenta y dos mil en tres días»: plata y caída, sin contexto previo. No habla del que mira hasta el 02. |
| C3 | Número antes del segundo 5 | 10 | −29 % en el cuadro 0; «59.000» en la voz al ~1 s; 10 palabras en 0–3 s. |
| C4 | Persona | 8 | Lean en el cuadro 0, su frase del 26/11 con fecha, su opinión rotulada y su tarjeta al cierre. Voz clonada, no grabada (igual que el 26/11). |
| C5 | Ocupación de la pantalla | 8 | Gráficos reales, calendario, aviso y candado ocupan la zona útil; los planos del 02/12 y del dominó quedan algo chicos pero sin mitades vacías. |
| C6 | Cambio visual | 8 | 23 cortes por minuto, toma media 2,51 s, 0 % de segundos quietos. Hay pares de cuadros parecidos (el aviso oficial en 15 y 18 s; «EL PELIGRO FUE MÁS CHICO» en 60 y 62 s; el emoji en 69 y 72 s), ninguno de tres. |
| C7 | Progresión | 8 | Caída → miércoles (aviso) → «pero aclaró» → rumor → jueves y viernes (dominó, US$ 3.600 M) → la promesa pagada a los 35 s → 18 caídas, 14 de 18, 6 de 10, 2017 → lo que dijo Lean el 26/11 → lo rompió → opinión → encuesta. Cada 3–5 s cambia lo que está en juego. |
| C8 | Audio | 8 | Whisper sobre la mezcla: el texto completo y en orden, sin palabras ni colas cortadas. Pausas > 0,45 s: IG 0,46 (tras «2014»), 0,46 (antes del cierre) y **0,98 s después de «Dejalo con un emoji:»** (con el panel de emojis entrando); YT 0,58 y 0,52 entre el cierre y la suscripción. Son pausas entre bloques, no cortes; se anota la de 0,98 s. |
| C9 | Subtítulos | 8 | Ninguno partido a mitad de idea en los cuadros revisados («BITCOIN CAYÓ DE / CASI 59.000», «LE SIRVE A ALGUIEN:», «QUE EMPEZABA MIS COMPRAS A LARGO PLAZO,»). Ver menor 1 (cuadro 1 sobre el candado). |
| C10 | Ritmo de voz | 9 | 187 palabras por minuto = 3,1 por segundo. |
| C11 | Cierre | 8 | IG: encuesta con emoji sobre uno mismo («¿qué hiciste?»), fácil, sin predicción. Llega al 88 % del video (no antes del 60 %), pero el bucle «al final te digo quién ganó» se paga al 48 %. YT: «¿vendiste o aguantaste?» + suscripción con «Real Investors Club». |
| C12 | Reglas | 9 | Datos verificados (BTC-USD 58.868 → 41.825 = −28,95 %; 14 de 18; 64,3 %; 2017 −50,4 %, rotulado «−50 %» y «perdió la mitad»); aviso educativo y «Voz generada con IA (clon de la voz de Lean)» todo el video; «Invertir en cripto implica riesgo de perder capital» desde la estadística; «datos pasados · no es una promesa»; opinión rotulada «Es mi opinión, no una recomendación»; rumor sin nombre y «sin pruebas»; no afirma manipulación (opción A de Laura). Zona segura: textos entre x 140–870 e y 250–1440 en los cuadros revisados. |

Todos en 8 o más.

## Comparación a ciegas (fila de 4 cuadros 0, orden al azar)

Bitcoin dos zonas (título largo en tres líneas + B en partículas + 67.627), Bitcoin 62.000 (62.000 en partículas rojas sobre
la ciudad), BTC 26/11 (cara grande de Lean + «DIJE 62.000») y la nuestra (¿QUIÉN GANÓ? + −29 % + Lean chico + candado).
La más fuerte de la fila sigue siendo el 26/11 (cara grande y apuesta propia). La nuestra **no es la que se saltea**: tiene el
número más grande y legible de las cuatro y una pregunta abierta con plata en juego; la que más cuesta leer a 360 px es la de
dos zonas. **Ganada**, aunque no por lejos: su punto débil es la cara chica.

## Antes de publicar (confirmar, no hace falta re-renderizar si sale bien)

1. **Escuchar una vez el cierre** «Dejalo» (IG) y «Suscribite» (YT): whisper escribe «Suscríbete» y no prueba el acento.
   Riesgo conocido del clon con verbos de voseo. Si suena a «tú», regenerar solo esa frase (3 semillas) y volver a mezclar.
2. **«El 26 de noviembre dije…»:** según `instagram/README.md`, el Reel del 26/11 figura «falta publicar». Si Lean no lo dijo
   en público (Reel, historia o vivo), la frase y el rótulo «26/11 · LO QUE DIJE» siguen siendo ciertos pero nadie los puede
   comprobar; que Lean lo confirme. No bloquea por reglas.
3. **Vigencia:** los números valen para el 05/12. Si sale otro día y Bitcoin se aleja mucho de 42.000–44.000, rehacer el 01
   y el cuadro 0.

## Menores (no bloquean)

1. **Cuadro 1 (0,5–1,5 s):** el subtítulo «BITCOIN CAYÓ DE» se monta sobre el cuerpo dorado del candado; las palabras grises
   todavía no dichas quedan con poco contraste. Subir el grupo cara + candado ~120 px o achicar el candado.
2. **Pausa de 0,98 s** después de «Dejalo con un emoji:» (IG): bajarla a ~0,5 s.
3. «Son pocos casos: no es una regla» estaba en el guion aprobado y no quedó en la voz; lo cubren el rótulo «datos pasados ·
   no es una promesa» y el copy. Para la próxima, que el cambio de guion pase por mí.
4. El rótulo «Invertir en cripto implica riesgo de perder capital» es mono de ~20 px: se lee en pantalla grande, en el
   celular apenas. Va además en el copy y la descripción.
5. 73 s supera los 60 s que la vara marca como zona de riesgo (Nvidia y Elecciones, 65–77 s, perdieron al 66 %). Lo pidió
   Lean por el seguimiento del 26/11; medir la salida a los 3 s y el promedio visto contra Bitcoin dos zonas y 62.000.
