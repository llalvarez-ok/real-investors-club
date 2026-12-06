"""Gráfico real del puente (Renata, 06/12/2026): BTC-USD horario de Yahoo Finance del 02/12 al 05/12/2026.
Cierre diario del 02/12 = 58.868 y mínimo del 05/12 = 40.876 (Paula, guion.json → numeros.caida). Escribe btc.json y btc.js."""
import json
from pathlib import Path
import yfinance as yf

AQUI = Path(__file__).parent
h = yf.Ticker("BTC-USD").history(start="2026-12-01", end="2026-12-07", interval="1h")
d = yf.Ticker("BTC-USD").history(start="2026-11-25", end="2026-12-07", interval="1d")
h.index = h.index.tz_convert("UTC"); h = h.loc["2026-12-02":"2026-12-05 23:59"]
horas = [{"f": i.strftime("%Y-%m-%d %H:%M"), "o": round(float(r.Open)), "h": round(float(r.High)), "l": round(float(r.Low)), "c": round(float(r.Close))} for i, r in h.iterrows()]
c2 = round(float(d.loc["2026-12-02", "Close"].iloc[0] if hasattr(d.loc["2026-12-02", "Close"], "iloc") else d.loc["2026-12-02", "Close"]))
m = h["Low"].idxmin()
out = {"fuente": "Yahoo Finance, BTC-USD (velas de 1 hora, UTC)", "horas": horas,
       "inicio": {"f": "2026-12-02", "v": c2}, "minimo": {"f": m.strftime("%Y-%m-%d %H:%M"), "v": round(float(h["Low"].min()))}}
json.dump(out, open(AQUI / "btc.json", "w"), ensure_ascii=False)
(AQUI / "btc.js").write_text("window.BTC=" + json.dumps(out, ensure_ascii=False) + ";")
print(out["inicio"], out["minimo"], len(horas), "horas", horas[0]["f"], horas[-1]["f"])
