"""Tiempos PROVISORIOS (Renata, 06/12/2026) mientras se genera la voz frase por frase: mismo formato que clon_frases.py
(window.T con bloques[].palabras y subs en forma de pantalla), a 2,8 palabras/s dentro de cada frase, 0,32 s entre frases
(0,25 tras coma final, 0,45 tras pregunta, como pausa_tras) y 0,42 entre bloques. Se reemplazan con los reales sin tocar la escena.
uso: ../../venv-qwen/bin/python tiempos_prov.py   (escribe tiempos-ig.js y tiempos-yt.js; necesita soundfile y edge_tts por los imports)
v4b (06/12/2026): mismo script, nuevo guion.json (bloques 01 a 04 y 05 con wav 05ig o 05yt)."""
import json, re, sys
from pathlib import Path
AQUI = Path(__file__).parent
sys.path.insert(0, str(AQUI / ".." / ".." / "herramientas" / "cine"))
from clon_frases import VOZ_A_PANTALLA, pausa_tras  # noqa: E402
from voz import agrupar  # noqa: E402

PPS = 2.8
T = json.load(open(AQUI / "textos-voz.json")); g = json.load(open(AQUI / "guion.json"))


def silabas(w):
    return max(1, len(re.findall(r"[aeiouáéíóúü]+", w.lower())))


for v in ("ig", "yt"):
    bl = [b for b in g["bloques"] if not b.get("solo") or b["solo"] == v]
    R = {"bloques": [], "voz_clon": True, "provisorio": True, "pps": PPS}; t = .15
    for j, b in enumerate(bl):
        w = b.get("wav", b["id"]); fs = T[w]; pal = []; tb = 0.0
        for i, f in enumerate(fs):
            ws = f.split(); dur = len(ws) / PPS; s = [silabas(x) + .6 for x in ws]; tot = sum(s); x0 = 0.0
            for wd, si in zip(ws, s):
                d = dur * si / tot; pal.append([round(t + tb + x0, 3), round(t + tb + x0 + d * .92, 3), wd]); x0 += d
            tb += dur
            if i < len(fs) - 1: tb += pausa_tras(f)
        pant = {VOZ_A_PANTALLA(a): z for a, z in {**g.get("pantalla", {}), **(b.get("pantalla") if isinstance(b.get("pantalla"), dict) else {})}.items()}
        pal_p = [[a, z, VOZ_A_PANTALLA(wd)] for a, z, wd in pal]
        R["bloques"].append({"id": b["id"], "nombre": b["id"], "ini": round(t, 3), "dur": round(tb, 3), "etiqueta": b.get("etiqueta", ""),
                             "palabras": pal_p, "subs": agrupar(pal_p, pant)})
        t += tb + (.42 if j < len(bl) - 1 else 0)
    R["total"] = round(t + .3, 2)
    (AQUI / f"tiempos-{v}.js").write_text("window.T=" + json.dumps(R, ensure_ascii=False) + ";")
    print(v, R["total"], [(b["id"], b["ini"]) for b in R["bloques"]])
