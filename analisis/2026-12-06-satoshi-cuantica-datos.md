# Datos para el Reel/Short «Satoshi y el miedo cuántico» · 06/12/2026 (Paula)

Verificación de la transcripción del Reel ajeno y de los datos que podríamos usar. Certeza: **alta** (fuente primaria o
varias serias que coinciden), **media** (secundaria seria o una sola fuente), **baja** (no usar como hecho).
Red: bitcointalk.org, nakamotoinstitute.org, cointelegraph.com, whitehouse.gov, news.bitcoin.com, delvingbitcoin.org y
commons.wikimedia.org están bloqueados desde la nube; la cita de Satoshi se leyó en espejos del archivo en GitHub
(raw.githubusercontent.com) y los BIP en el repo oficial `bitcoin/bips`.

## 1. Lo que escribió Satoshi (dato firme)

- Foro BitcoinTalk, hilo **«Dealing with SHA-256 Collisions»** (topic 191), respuesta de Satoshi del **14/06/2010, 20:39:50**
  (https://bitcointalk.org/index.php?topic=191.msg1585#msg1585). Texto copiado de dos espejos independientes que coinciden:
  https://raw.githubusercontent.com/lugaxker/nakamoto-archive/master/doc/bitcoin-forum/0191-01585.md y
  https://raw.githubusercontent.com/wakgill/bitcoin-archive/main/docs/forum/bitcoin-forum/115.md
- Quién preguntó: el usuario **lachesis** abrió el hilo el mismo día: «What would Bitcoin's solution be if SHA256 were to be
  cracked tomorrow?» (certeza media: resumen de búsqueda del hilo, no se pudo abrir bitcointalk).
- Texto exacto:
  > SHA-256 is very strong. It's not like the incremental step from MD5 to SHA1. It can last several decades unless there's
  > some massive breakthrough attack.
  > If SHA-256 became completely broken, I think we could come to some agreement about what the honest block chain was before
  > the trouble started, lock that in and continue from there with a new hash function.
  > If the hash breakdown came gradually, we could transition to a new hash in an orderly way. The software would be
  > programmed to start using a new hash after a certain block number. Everyone would have to upgrade by that time. [...]
- Traducción fiel corta: «SHA-256 es muy fuerte. Puede durar varias décadas, salvo un ataque revolucionario. Si se rompiera del
  todo, creo que podríamos ponernos de acuerdo en cuál era la cadena honesta antes del problema, fijarla y seguir con una
  función hash nueva. Si se rompiera de a poco, podríamos pasar a un hash nuevo en orden, a partir de cierto bloque.»
- Ojo: **habla del hash (SHA-256), no de las firmas** ni de computadoras cuánticas. «Lock that in» es «fijarla / dejarla
  asentada», no «congelar monedas».

## 2. La estatua de Budapest

| Dato | Valor | Fuente | Certeza |
|---|---|---|---|
| Inauguración | 16/09/2021 | https://www.nasdaq.com/articles/hungary-debuts-statue-in-honor-of-bitcoin-creator-satoshi-nakamoto-2021-09-16 · https://www.euronews.com/2021/09/17/hungary-s-bitcoin-fans-unveil-faceless-statue-of-mysterious-crypto-founder-satoshi-nakamot | alta |
| Lugar | Graphisoft Park, Budapest (junto al Danubio; ahí también hay una estatua de Steve Jobs) | mismas + https://bbj.hu/budapest/culture/art/1st-statue-to-bitcoin-creator-unveiled-in-budapest | alta |
| Autores | Réka Gergely y Tamás Gilly (busto de bronce); idea de András Győrfi | Nasdaq, Bitcoin Magazine https://bitcoinmagazine.com/culture/hungary-statue-honor-bitcoin-creator-satoshi-nakamoto | alta |
| Cara | Pulida como espejo: el que mira ve su propio reflejo («todos somos Satoshi») | Euronews, Nasdaq | alta |
| «La primera estatua de Satoshi» | Lo dicen los organizadores | idem | media |
| Foto en Commons | `Bust_of_Satoshi_Nakamoto_in_Budapest.jpg` → https://upload.wikimedia.org/wikipedia/commons/c/ce/Bust_of_Satoshi_Nakamoto_in_Budapest.jpg (responde 206) | probado hoy | existe: alta · **licencia y autor: sin dato** (Commons bloqueado; hay que mirarlo en la PC antes de usar) |
| Alternativa | `Satoshi_Nakamoto.jpg` → https://upload.wikimedia.org/wikipedia/commons/7/77/Satoshi_Nakamoto.jpg (existe), atribuida a Elekes Andor, «Own work», CC BY-SA 4.0 | espejo https://download.osmand.net/wiki/File:Satoshi_Nakamoto.jpg | media (confirmar que es la estatua) |
| Otra | `Bust_of_Satoshi_Nakamoto_in_Budapest2.jpg` (c/c8), CC BY-SA 4.0, autor sin dato | https://download.osmand.net/wiki/File:Bust_of_Satoshi_Nakamoto_in_Budapest2.jpg | media (dio 429) |

Hungría tiene libertad de panorama para obras en espacio público (según el espejo de Commons): sirve para la foto de la escultura.

## 3. Hash y firma (explicación correcta)

| Pieza | Qué hace | Ataque cuántico | Certeza |
|---|---|---|---|
| Firma (ECDSA y Schnorr sobre la curva secp256k1) | Demuestra que las monedas son tuyas | **Shor** permite sacar la clave privada a partir de la clave pública: la rompe | alta (BIP-360: https://raw.githubusercontent.com/bitcoin/bips/master/bip-0360.mediawiki) |
| Hash (SHA-256) | Encadena bloques, minería, direcciones | **Grover** solo la debilita (en el mejor caso, de 256 a ~128 bits de seguridad; sigue siendo enorme) | alta (conocimiento estable de criptografía) |

En simple: la computadora cuántica amenaza la **llave** (la firma), no la **cadena** (el hash). Y solo si la clave pública
ya está a la vista.

## 4. Cuántos BTC tienen la clave pública expuesta

| Estimación | Valor | Fuente | Certeza |
|---|---|---|---|
| Project Eleven (rastreador) | ~6,9 M BTC (~1/3 de la oferta) | https://www.theblock.co/news/ecosystems/2026-05-06-project-eleven-warns-quantum-moment-all-at-once-q-day-early-2030-400274 | media (empresa que vende seguridad poscuántica) |
| Chaincode Labs (05/2025) | ~6,26 M BTC; P2PK = 8,68 % de la oferta | https://forklog.com/en/chaincode-labs-sizes-up-the-quantum-threat-to-bitcoin/ | media |
| Glassnode (05/2026) | 1,92 M «estructural» (9,6 %: P2PK y similares) + 4,12 M «operativa» (20,6 %: direcciones reutilizadas) | https://insights.glassnode.com/measuring-bitcoins-quantum-exposed-supply/ | alta |
| Deloitte | ~4,5 M BTC (~25 %) | resumen de https://www.kucoin.com/blog/what-percentage-of-bitcoin-is-at-risk-from-quantum-attacks | media |
| CoinShares | solo ~10.200 BTC con riesgo «relevante para el mercado» | https://www.theblock.co/amp/post/388969/coinshares-says-only-10200-btc-face-real-quantum-risk-pushing-back-on-overblown-estimates | media |

Rango honesto: **entre 2 y 7 millones según cómo se cuente** (de ~10 % a ~1/3). No hay un número único.

**Monedas de Satoshi:** el «patrón Patoshi» (Sergio Demian Lerner, 2013) atribuye a un solo minero ~1,1 M BTC; Bitquery
lo recalcula entre ~0,9 y ~1,17 M (https://cointelegraph.com/news/big-questions-does-satoshi-actually-own-1-million-bitcoin ·
https://bitquery.io/investigations/satoshi-nakamoto-net-worth). Son **estimaciones**: el propio Lerner dice que el patrón no
prueba que el minero sea Satoshi. Esas monedas son de 2009-2010, en salidas P2PK (clave pública a la vista): por eso se dice
que «serían de las primeras en peligro» (certeza media). Que «nunca se movieron» tiene matices (Bitquery lo discute): decir
«casi intactas» o no decirlo.

## 5. Estado de la migración y plazos

| Dato | Valor | Fuente | Certeza |
|---|---|---|---|
| BIP-360 | Ahora se llama **Pay-to-Merkle-Root (P2MR)** (antes P2QRH/P2TSH); autores Hunter Beast, Ethan Heilman, Isabel Foxen Duke; **Status: Draft**; protege contra ataques de «exposición larga», no de «exposición corta» | https://raw.githubusercontent.com/bitcoin/bips/master/bip-0360.mediawiki (leído hoy) | alta |
| BIP-361 | «Post Quantum Migration and Legacy Signature Sunset»; autores Jameson Lopp y 5 más; **Status: Draft**, asignado 11/02/2026; Fase A: no se puede enviar a direcciones vulnerables; después, las firmas viejas dejan de valer (las monedas no migradas quedan trabadas salvo un rescate) | https://raw.githubusercontent.com/bitcoin/bips/master/bip-0361.mediawiki (leído hoy) | alta |
| Activado | **Nada.** Ninguna de las dos tiene fecha de activación | idem | alta |
| Debate | BIP-361 es la parte discutida (congelar monedas); Adam Back prefiere mejoras opcionales | https://www.coindesk.com/tech/2026/04/16/bitcoin-s-quantum-debate-splits-as-adam-back-pushes-optional-upgrades-over-forced-freeze | alta |
| Qubits lógicos para la curva de Bitcoin | ~1.200-1.450 (Google Quantum AI, 03/2026, ECDLP-256 en secp256k1); hoy no existe una máquina así | https://postquantum.com/security-pqc/google-quantum-bitcoin-ecdlp/ · https://thequantuminsider.com/2026/03/31/q-day-just-got-closer-three-papers-in-three-months-are-rewriting-the-quantum-threat-timeline/ | media (secundaria; no se leyó el paper) |
| Cuándo | Project Eleven: «más probable que no» antes de 2033, quizás 2030; mercado de predicción: 1,7 % de que pase antes del 31/12/2026 | The Block (arriba) · https://cryptobriefing.com/bitcoin-hits-3-year-low-at-51k-after-big-tech-warns-on-quantum-threats/ | baja-media: **no hay fecha firme; no decir un año** |

## 6. Precio y cuenta propia (yfinance BTC-USD, leído el 06/12/2026 02:11 UTC)

| Dato | Valor | Certeza |
|---|---|---|
| Cierre 02/12 | 58.868 | alta |
| Mínimo 04/12 (diario) | 41.949 | alta |
| **Mínimo de la caída: 05/12 13:00 UTC** | **40.876** (más bajo que el 41.825 que usó el Reel anterior) | alta (dato horario; Yahoo no tiene la vela diaria del 05/12) |
| Último | 43.651 (06/12 02:00 UTC); −25,8 % desde el 02/12; +6,8 % desde el mínimo | alta |
| Tesoro atribuido a Satoshi a 43.651 | 1,1 M × 43.651 ≈ **US$ 48.000 M** (rango 0,9-1,17 M → US$ 39.000-51.000 M) | cálculo propio sobre estimación |
| Oferta expuesta a 43.651 | 6,9 M ≈ US$ 301.000 M; 1,92 M estructural ≈ US$ 84.000 M | cálculo propio sobre estimaciones |

Otras cotizaciones no coinciden con Yahoo (Bloomberg: mínimo de 50.039 el 04/12 en su horario): citar «según Yahoo Finance».

## 7. Noticias de la semana (02-06/12/2026)

| Dato | Fuente | Certeza |
|---|---|---|
| 02/12: declaración conjunta NSA, CISA y ONCD: empresas de IA informaron hallazgos que afectan parte de la criptografía; «no es una amenaza inmediata y generalizada»; piden acelerar la poscuántica. Un criptógrafo lo leyó como que las curvas de 256 bits podrían estar más débiles; la NSA no lo confirma | https://www.csoonline.com/article/4256210/nsa-urges-immediate-post-quantum-shift-after-ai-labs-report-cryptography-breakthroughs.html · https://complexdiscovery.com/?p=70448 | alta |
| 03/12: **nueve desarrolladores de Bitcoin** (Poinsot, Fields, Sanders, Nick, Corallo, Ford, Murch, Wuille, Ruffing), en Delving Bitcoin y a título personal: prioridad a firmas poscuánticas; borradores para fines de enero de 2027; sin fecha de activación; no conocen ataques concretos | https://news.bitcoin.com/technology/9-bitcoin-developers-make-joint-statement-prioritizing-quantum-defense/ · https://en.coinotag.com/bitcoin-btc-developers-post-quantum-signature-proposals-january-2027 | media-alta (varias secundarias coinciden; Delving bloqueado) |
| 03-04/12: Bloomberg y otros atan la caída a «miedos de IA y cuántica»; salidas de ETF de US$ 715,6 M el 03/12; Standard Chartered baja su objetivo a 60.000 | https://www.bloomberg.com/news/articles/2026-12-04/bitcoin-hovers-around-two-year-low-after-ai-quantum-panic · https://www.investing.com/news/cryptocurrency-news/bitcoin-languishes-below-45k-as-security-fears-shake-institutional-confidence-5068655 | media |
| Medios reflotaron esta semana la cita de Satoshi de 2010 | https://cryptoast.fr/bitcoin-plan-satoshi-nakamoto-2010-sha256-ia-quantique/ · https://news.bitcoin.com/satoshi-nakamoto-predicted-bitcoins-hash-defense-16-years-before-quantum-fears/ | alta |
| Yale/NYU «transacción poscuántica en 20 s» | cryptobriefing | **baja: no usar** |

**Corrección al Reel anterior:** allí dijimos «no habla de computadoras cuánticas». El aviso del 02/12 sí pide acelerar la
criptografía **poscuántica**; lo que no dice es que una computadora cuántica haya roto algo. Conviene no repetir la frase.

## Trampas del Reel original
1. Mezcla dos cosas: la cita de Satoshi es sobre el **hash**, que la cuántica solo debilita; la migración que se discute es la
   de las **firmas**. Satoshi no dejó escrito «qué hacer si la cuántica rompe la firma».
2. «La congelamos»: Satoshi dijo fijar la **cadena honesta** («lock that in»), no congelar monedas. Congelar monedas es
   BIP-361 (Lopp), 2026, en borrador y discutido.
3. «Las de Satoshi»: el 1,1 M es una **estimación** (patrón Patoshi), no un hecho.
4. «Hace 16 años»: 14/06/2010 → 16 años y medio: correcto.
5. No hay ninguna propuesta aprobada ni activada, ni fecha cierta de una computadora capaz.

## Qué no se pudo medir
Licencia de `Bust_of_Satoshi_Nakamoto_in_Budapest.jpg` (Commons bloqueado), el texto completo del aviso del 02/12 (whitehouse.gov
bloqueado), el post original de los 9 desarrolladores (delvingbitcoin.org bloqueado) y el paper de Google 2026 (solo secundarias).
Decisión: **seguir** con el Reel usando la cita y la estatua; cambiar el encuadre a «Satoshi pensó en el hash; hoy el problema
es la firma» y usar rangos, no un número único, para la oferta expuesta.
