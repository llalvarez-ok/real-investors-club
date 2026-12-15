# Temario · Serie «Flujo de órdenes desde cero» (15/12/2026)

Pedido de Lean (15/12/2026): ver y analizar el vivo «Bootcamp ORDER FLOW 2027 (2 horas Intensivo)» de Sup Dimi
(https://www.youtube.com/live/7yL5sW1OqRc, 02/12/2026, 1:53:37, 16.900 vistas) y armar un temario para una serie de
videos cortos de RIC. **Objetivo: enseñar a usar cada herramienta.** Transcripción con Supadata (subtítulos de YouTube).

Se toman los **conceptos**, no el video, sus frases, sus capturas ni sus estadísticas. Encaja con lo que ya hicimos:
la lección 1 «Órdenes limitadas y a mercado» (`produccion/reel-orderflow-1/v3/`), P23 «El mercado es una subasta»
y el plan de Fabio Valentini (`analisis/2026-11-02-fabio-valentini-orderflow.md`). También con la decisión de Lean del
09/12: «soy un educador»; los activos son solo el ejemplo del día.

## 1. Qué tiene el video (en orden)
| Min. aprox. | Tema | Qué explica |
|---|---|---|
| 0–8 | Gancho | Vela muy alcista con las compras arriba de todo; la siguiente devuelve todo. «Mirá adentro de las velas». |
| 8–14 | Teoría de la subasta | El mercado busca un precio justo. Balance (rango) ↔ imbalance (tendencia). Área de valor = 68 % del volumen. |
| 14–20 | Libro de órdenes | Órdenes límite (pasivas, ponen liquidez) y de mercado (agresivas, la sacan). Así se arma la vela. |
| 20–28 | Footprint | La vela «con rayos X»: volumen por precio, compras (ask) y ventas (bid), punto de control (POC) de la vela. |
| 28–36 | Futuros vs CFD | El volumen real está en el futuro (mercado centralizado, CME); el del CFD es un aproximado. Equivalencias: NAS100→NQ, S&P→ES, oro→GC, Dow→YM, EUR/USD→6E, petróleo→CL. Mirar el mini, no el micro. |
| 36–44 | Volumen y delta | Volumen = intención; delta = compras agresivas − ventas agresivas; el delta se lee en relación al volumen. |
| 44–52 | Fuerza del movimiento | Futuros: precio, volumen y delta hacia el mismo lado. Cripto: además el interés abierto (open interest). Ejemplo de ruptura falsa. |
| 52–64 | Perfil de volumen | Área de valor, rotación de valor (mensual → semanal → diario), «el volumen valida al precio», POC desnudos. |
| 64–75 | Liquidez y heatmap | La liquidez no siempre está sobre los máximos; bloques de órdenes que aparecen, se mueven y atraen al precio. Un trade en vivo. |
| 75–90 | Big trades | Órdenes grandes («burbujas»): en tendencia se defienden; mal ubicadas, el precio va en contra. Absorción. Timing. |
| 90–114 | Venta y preguntas | Su mentoría paga, su software (ATAS), preguntas del chat. **No se usa.** |

**Lo que no tomamos:** sus cifras sin respaldo («el 80 % del tiempo el mercado está en balance», «los POC desnudos
tienen 70 % de acierto»), el nombre del bróker que menciona, su software como recomendación y el tono de venta. Donde
haga falta un número, lo calculamos nosotros con datos reales o lo rotulamos como ejemplo.

## 2. La serie: 15 lecciones cortas + 3 videos largos
Formato de cada lección: Reel/Short de 45–60 s con el estilo de la lección 1 v3 (libro de órdenes 3D, pestañas de
pasos, colores RIC, animación de Tomi), voz de Lean (grabada o clon en una toma), guion revisado por Rocío, una idea por
video, y en Instagram «Comentá SERIE». Cada 4–5 lecciones, un **video largo de 8–12 min** que las junta para YouTube
(los largos son los que suman horas para monetizar).

### Bloque A · Cómo se mueve el precio (las bases)
| # | Título de trabajo | Herramienta | Qué tiene que poder hacer el que mira | Dato o visual real |
|---|---|---|---|---|
| 1 | Órdenes limitadas y a mercado: por qué sube el precio | Libro de órdenes | Distinguir pasivas y agresivas, y entender que el precio sube cuando se acaba lo que hay a la venta | **Hecha** (v3, 18/11). BTC 30/09. |
| 2 | El mercado es una subasta: rango o tendencia | Teoría de la subasta | Reconocer si el precio está en balance (rango) o en imbalance (tendencia) | Velas reales de NQ o del oro con sus rangos marcados; estadística propia de P23 (abre fuera del valor de ayer en 395 de 587 sesiones y vuelve a entrar el 51 %) |
| 3 | La vela por dentro: qué es el footprint | Footprint | Leer en una vela dónde se compró, dónde se vendió y dónde estuvo el POC | Ilustrativo rotulado, o **grabación de pantalla de Lean** con su plataforma |
| 4 | ¿Por qué el volumen del oro se mira en GC? | Futuros vs CFD | Saber qué ticker de futuro mirar para cada activo y por qué | Tabla de equivalencias; mismo gráfico real de GC=F y del contado, con el volumen solo en el futuro |

**Largo A** (~10 min): «Cómo se mueve el precio por dentro: subasta, órdenes y footprint».

### Bloque B · Volumen, delta y fuerza
| # | Título de trabajo | Herramienta | Qué tiene que poder hacer | Dato o visual real |
|---|---|---|---|---|
| 5 | El volumen es la intención | Volumen | Ver cuándo el volumen se seca (indecisión) y cuándo aparece (intención) | Volumen real de NQ=F o GC=F (yfinance), con un caso de rango que se seca y una ruptura con volumen |
| 6 | Delta: quién empujó más | Delta | Calcular compras agresivas − ventas agresivas y leerlo en relación al volumen | Ilustrativo con números simples (por ejemplo, 7.829 contratos y −1.404 de delta), rotulado «ejemplo» |
| 7 | Fuerza: cuando precio, volumen y delta dicen lo mismo | Confluencia | Distinguir un movimiento con fuerza de uno sin apoyo | Velas y volumen reales; delta ilustrativo o de la plataforma de Lean |
| 8 | Cripto: el interés abierto delata las rupturas falsas | Open interest | Leer si entran o salen posiciones en una ruptura | Interés abierto real de Bitcoin (CoinGlass, ya habilitado en el entorno) con una ruptura real y una falsa |

**Largo B** (~10 min): «Volumen, delta y fuerza: cómo saber si un movimiento es de verdad».

### Bloque C · Dónde está el valor
| # | Título de trabajo | Herramienta | Qué tiene que poder hacer | Dato o visual real |
|---|---|---|---|---|
| 9 | El perfil de volumen: dónde el mercado está de acuerdo | Volume profile | Ubicar el área de valor (el 68 % del volumen) y el POC | Perfil real calculado por nosotros con velas de 5 min de NQ=F o GC=F |
| 10 | Cuando el valor se muda: rotación de valor | Rotación de valor | Ver si el valor se arma más arriba (tendencia validada) o empieza a bajar (aviso de giro) | Perfiles semanales y mensuales reales de NQ=F |
| 11 | POC desnudo: por qué el precio vuelve ahí | Naked POC | Marcar un POC que quedó sin visitar después de un movimiento grande | **Estadística propia** con datos reales (cuántas veces volvió y qué hizo), en lugar del «70 %» del video |

**Largo C** (~10 min): «Perfil de volumen paso a paso: área de valor, rotación y POC desnudo».

### Bloque D · Lo que hace el dinero grande
| # | Título de trabajo | Herramienta | Qué tiene que poder hacer | Dato o visual real |
|---|---|---|---|---|
| 12 | La liquidez no siempre está arriba del máximo | Heatmap de liquidez | Leer bloques de órdenes que aparecen, se corren y atraen al precio | Ilustrativo rotulado, o grabación de Lean (heatmap) |
| 13 | Big trades: seguir a los grandes | Big trades | Ver si las órdenes grandes se defienden (tendencia) o quedan atrapadas (giro) | Ilustrativo, o grabación de Lean |
| 14 | Absorción: cuando el delta dice una cosa y el precio otra | Absorción | Detectar ventas agresivas que no bajan el precio (y al revés) | Caso BTC 30/09 de la lección 1 + ilustración |
| 15 | Misma idea, mejor momento: el flujo de órdenes como confirmación | Timing | Usar el flujo de órdenes para confirmar una idea propia, nunca para operar a ciegas, siempre con stop y tamaño chico | Caso real de Lean (vivo de Nueva York) con «así lo hago yo · no es recomendación» |

**Largo D** (~12 min): «Liquidez, big trades y absorción: cómo leer al dinero grande».

**Video final (opcional):** «Checklist del flujo de órdenes en 10 minutos», con un repaso de las 15 lecciones.

## 3. Calendario propuesto
- Una lección por semana (Reel + Short), del bloque A al D: 14 semanas desde la lección 2.
- Cada bloque cierra con su video largo en YouTube y la playlist «Serie Flujo de órdenes desde cero».
- Shorts de cada largo: uno por lección, con el link al largo.

## 4. Lo que necesitamos de Lean
1. **¿Tenés una plataforma con footprint, delta, heatmap y big trades?** (ATAS, Bookmap, Sierra Chart, TradingView Premium con
   footprint…). Con una **grabación de pantalla de 1–2 min por herramienta** (como la de CoinGlass del 15/11), las lecciones
   3, 6, 7, 12 y 13 pasan de ilustrativas a reales. Sin eso, Yahoo no da ticks: van rotuladas «ejemplo».
2. ¿Voz grabada por vos (recomendado para Instagram, por la prueba del 08/12) o clon en una toma?
3. ¿Mantenemos el estilo de la lección 1 v3 para toda la serie?
4. Nombre de la serie y palabra para comentar (propuesta: «Flujo de órdenes desde cero» y SERIE).

## 5. Reglas para toda la serie
- Nada de recomendaciones ni promesas; «así lo hago yo · no es recomendación» cuando aparezca un trade de Lean.
- Datos reales cuando se muestre un gráfico; lo ilustrativo, rotulado «ejemplo».
- Sin nombres de brókers ni de software como recomendación; sin frases ni cifras del video de referencia.
- Cada lección enseña a **usar** la herramienta: qué mirar, cómo leerla y un error común.
