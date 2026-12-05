"""Datos reales de BTC-USD (Yahoo Finance) para el Reel «Bitcoin: ¿quién ganó con el miedo?» (05/12/2026).
Escribe btc.json y btc.js (window.BTC):
  - velas horarias desde el 01/12/2026 (la caída de tres días: 58.868 → mínimo 41.825);
  - cierres semanales desde 2014 (gráfico de la historia, escala logarítmica);
  - los 18 episodios de −15 % o más en dos días (separados por más de 45 días) con su resultado a 182 días
    (14 de 18 más arriba) y la base: % de semestres (182 días) en alza desde 09/2014 (64,3 %).
  - las velas diarias desde el 01/11/2026 (contexto del 26/11 y los 55.000).
Uso: SSL_CERT_FILE=/root/.ccr/ca-bundle.crt python3 produccion/reel-btc-miedo-ia/datos_btc.py"""
import json
from pathlib import Path
import pandas as pd, yfinance as yf
AQUI = Path(__file__).parent
t = yf.Ticker("BTC-USD")
d = t.history(start="2014-09-01", interval="1d"); d.index = d.index.tz_localize(None); c = d["Close"]
h = t.history(start="2026-12-01", interval="1h"); h.index = h.index.tz_localize(None)
horas = [{"f": i.strftime("%Y-%m-%d %H:%M"), "o": round(r.Open), "h": round(r.High), "l": round(r.Low), "c": round(r.Close)} for i, r in h.iterrows()]
nov = d[d.index >= "2026-11-01"]
diarias = [{"f": i.strftime("%Y-%m-%d"), "o": round(r.Open), "h": round(r.High), "l": round(r.Low), "c": round(r.Close)} for i, r in nov.iterrows()]
sem = c.resample("W-SUN").last().dropna()
semanal = [[i.strftime("%Y-%m-%d"), round(float(v), 1)] for i, v in sem.items()]
r2 = c.pct_change(2)
ev, last = [], None
for f, v in r2.items():
    if v <= -.15 and (last is None or (f - last).days > 45): ev.append(f); last = f
N = 182
epis = []
for f in ev:
    s = c.loc[f:]
    e = {"f": f.strftime("%Y-%m-%d"), "caida": round(float(r2[f]) * 100, 1), "precio": round(float(c[f]))}
    if len(s) > N: e["r6"] = round((float(s.iloc[N]) / float(s.iloc[0]) - 1) * 100, 1)
    epis.append(e)
con = [e for e in epis if "r6" in e]
base = (c.shift(-N) / c - 1).dropna()
out = {"fuente": "Yahoo Finance, BTC-USD", "generado": pd.Timestamp.now().strftime("%Y-%m-%d %H:%M"),
       "horas": horas, "diarias": diarias, "semanal": semanal, "episodios": epis,
       "arriba6": sum(e["r6"] > 0 for e in con), "casos6": len(con), "base6": round(float((base > 0).mean()) * 100, 1),
       "inicio": {"f": "2026-12-02", "v": round(float(c["2026-12-02"]))},
       "minimo": {"f": h["Low"].idxmin().strftime("%Y-%m-%d %H:%M"), "v": round(float(h["Low"].min()))},
       "actual": {"f": h.index[-1].strftime("%Y-%m-%d %H:%M"), "v": round(float(h["Close"].iloc[-1]))}}
json.dump(out, open(AQUI / "btc.json", "w"), ensure_ascii=False)
(AQUI / "btc.js").write_text("window.BTC=" + json.dumps(out, ensure_ascii=False) + ";")
print(out["inicio"], out["minimo"], out["actual"], out["arriba6"], "de", out["casos6"], "base", out["base6"], len(horas), "horas")
