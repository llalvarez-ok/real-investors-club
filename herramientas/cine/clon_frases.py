#!/usr/bin/env python3
"""Voz del clon de Lean FRASE POR FRASE, con pausas habladas (pedido de Lean del 05/12/2026: «el audio es un desastre, no tiene
las pausas ni la gramática hablada correcta»). La toma de corrido (`clon_continuo.py`) hacía que el clon corriera (~190
palabras por minuto) y se comiera los puntos. Acá cada frase se genera sola, con 3 semillas, y se elige la mejor.

Pasos:
  1) python herramientas/cine/clon_frases.py frases <textos.json> <dir>         → <dir>/frases.json (clave BB_NN → frase)
  2) venv-qwen/bin/python herramientas/voces/qwen_escenas.py <dir>/frases.json <dir>/sS <ref.wav> <ref.txt> S   (S = 7, 11, 23)
  3) venv-qwen/bin/python herramientas/cine/clon_frases.py elegir <dir> 7 11 23  → <dir>/eleccion.json (y el informe)
  4) venv-qwen/bin/python herramientas/cine/clon_frases.py armar <textos.json> <guion.json> <dir> <salida> ig|yt
     → <salida>/voz/<id>.wav por bloque y <salida>/tiempos-<v>.json/.js (window.T del motor cine, "voz_clon": true)

<textos.json>: {"01": ["frase.", "frase."], ..., "07ig": [...], "07yt": [...]} (una lista de frases por bloque).
Elección: whisper (que diga todas las palabras), altura cerca de la mediana de todas las frases (±1,5 semitonos), final que
no suba salvo en preguntas, y velocidad entre 2,4 y 3,4 palabras por segundo. Pausas al armar: 0,25 s después de coma final,
0,32 s después de punto, 0,45 s después de «?» o «…» y 0,42 s entre bloques (más el aire de 0,12 s de cada recorte).
"""
import json, os, re, subprocess, sys, unicodedata, difflib
import numpy as np, soundfile as sf

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)


def nz(s):
    s = unicodedata.normalize("NFD", s.lower())
    s = "".join(c for c in s if unicodedata.category(c) != "Mn")
    return re.sub(r"[^a-z0-9ñ ]", " ", s).split()


def claves(T):
    for b, fs in T.items():
        for i, f in enumerate(fs):
            yield f"{b}_{i:02d}", b, f


def frases(textos, d):
    T = json.load(open(textos))
    os.makedirs(d, exist_ok=True)
    json.dump({k: f for k, _, f in claves(T)}, open(f"{d}/frases.json", "w"), ensure_ascii=False, indent=1)
    print(sum(1 for _ in claves(T)), "frases")


def recorte(a, sr, antes=.12, despues=.12):
    # antes=.12: con .04 se comía el arranque de consonantes sordas («Quedó» → «Edó», Valeria 05/12/2026)
    fr = int(.01 * sr)
    e = np.array([np.sqrt(np.mean(a[i:i + fr] ** 2)) for i in range(0, max(1, len(a) - fr), fr)])
    act = np.where(20 * np.log10(e + 1e-9) > -42)[0]
    if not len(act): return a
    i0 = max(0, int((act[0] * .01 - antes) * sr)); i1 = min(len(a), int(((act[-1] + 1) * .01 + despues) * sr))
    x = a[i0:i1].copy(); n = int(.015 * sr); x[:n] *= np.linspace(0, 1, n)  # n = 15 ms; m = int(.06 * sr); x[-m:] *= np.linspace(1, 0, m)
    return x


def a16(path):
    import librosa
    a, sr = sf.read(path); a = a.mean(1) if a.ndim > 1 else a
    a = recorte(a, sr)
    return librosa.resample(a.astype("float32"), orig_sr=sr, target_sr=16000)


def elegir(d, semillas):
    import librosa
    from faster_whisper import WhisperModel
    F = json.load(open(f"{d}/frases.json"))
    m = WhisperModel("medium", device="cpu", compute_type="int8")
    datos = {}
    for k, f in F.items():
        for s in semillas:
            p = f"{d}/s{s}/{k}.wav"
            if not os.path.exists(p): continue
            x = a16(p)
            segs, _ = m.transcribe(x, language="es")  # sin initial_prompt: con el texto de pista whisper «oía» lo que no se dijo
            oido = " ".join(z.text for z in segs)
            # «Bítcoin» → whisper escribe Bitcoin; nz quita tildes, así que coinciden
            ratio = difflib.SequenceMatcher(a=nz(f), b=nz(oido), autojunk=False).ratio()
            f0, _, _ = librosa.pyin(x, fmin=70, fmax=300, sr=16000)
            v = f0[~np.isnan(f0)]
            med = float(np.median(v)) if len(v) else 0
            cola = v[-max(3, len(v) // 6):] if len(v) else v
            sube = float(12 * np.log2(np.median(cola) / med)) if len(v) and med else 0
            dur = len(x) / 16000
            datos.setdefault(k, {})[s] = {"ratio": round(ratio, 3), "med": round(med, 1), "sube": round(sube, 2),
                                          "wps": round(len(nz(f)) / dur, 2), "dur": round(dur, 2), "oido": oido.strip()}
    todas = [v["med"] for k in datos for v in datos[k].values() if v["med"]]
    M = float(np.median(todas))
    el, inf = {}, []
    for k, opc in datos.items():
        preg = F[k].strip().endswith("?")
        def puntaje(s):
            v = opc[s]; st = abs(12 * np.log2(v["med"] / M)) if v["med"] else 9
            p = v["ratio"] * 10 - max(0, st - 1.5) * 1.5
            if not preg: p -= max(0, v["sube"] - .5) * 1.2
            p -= max(0, 2.4 - v["wps"]) * 2 + max(0, v["wps"] - 3.4) * 2
            return p
        mejor = max(opc, key=puntaje); el[k] = mejor
        inf.append(f"{k} → s{mejor} " + " | ".join(f"s{s}: {opc[s]['ratio']} {opc[s]['wps']}p/s {opc[s]['med']}Hz sube {opc[s]['sube']} [{puntaje(s):.1f}]" for s in opc)
                   + (f"\n     oído: {opc[mejor]['oido']}" if opc[mejor]["ratio"] < .97 else ""))
    json.dump({"mediana_hz": round(M, 1), "eleccion": el, "datos": datos}, open(f"{d}/eleccion.json", "w"), ensure_ascii=False, indent=1)
    open(f"{d}/eleccion.txt", "w").write("\n".join(inf))
    print("\n".join(inf))


def pausa_tras(f):
    f = f.strip()
    # pausas acortadas el 05/12/2026 (Valeria: 151 palabras/min era poco; la vara pide 2,6 a 3,3 palabras/s)
    if f.endswith("?") or f.endswith("…") or f.endswith("..."): return .45
    if f.endswith(","): return .25
    return .32


def armar(textos, guion, d, out, v):
    from voz import CADENA, agrupar
    from faster_whisper import WhisperModel
    sys.path.insert(0, os.path.join(AQUI, "..", "voces"))
    T = json.load(open(textos)); g = json.load(open(guion)); E = json.load(open(f"{d}/eleccion.json"))["eleccion"]
    bl = [b for b in g["bloques"] if not b.get("solo") or b["solo"] == v]
    os.makedirs(f"{out}/voz", exist_ok=True); os.makedirs(f"{out}/frases", exist_ok=True)
    m = WhisperModel("medium", device="cpu", compute_type="int8")
    SR = 48000
    R = {"bloques": [], "voz_clon": True}; t = .15
    for j, b in enumerate(bl):
        w = b.get("wav", b["id"]); fs = T[w]; partes, pal = [], []; tb = 0.0
        for i, f in enumerate(fs):
            k = f"{w}_{i:02d}"; s = E[k]
            src = f"{d}/s{s}/{k}.wav"; dst = f"{out}/frases/{k}.wav"
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-af", CADENA, "-ar", str(SR), "-ac", "1", dst], check=True)
            a, _ = sf.read(dst); a = recorte(a, SR)
            import librosa
            x = librosa.resample(a.astype("float32"), orig_sr=SR, target_sr=16000)
            segs, _ = m.transcribe(x, language="es", word_timestamps=True, initial_prompt=f)
            oidas = [[wd.start, wd.end, k2] for z in segs for wd in z.words for k2 in nz(wd.word)]
            ws = f.split()
            tx = [(n, q) for n, wd in enumerate(ws) for q in nz(wd)]
            sm = difflib.SequenceMatcher(a=[q for _, q in tx], b=[o[2] for o in oidas], autojunk=False)
            tt = [None] * len(ws)
            for aa, bb, nn in sm.get_matching_blocks():
                for z in range(nn):
                    n = tx[aa + z][0]; ini, fin = oidas[bb + z][0], oidas[bb + z][1]
                    tt[n] = [min(tt[n][0], ini), max(tt[n][1], fin)] if tt[n] else [ini, fin]
            dur = len(a) / SR
            for n in range(len(tt)):
                if tt[n] is None:
                    pa = next((tt[q][1] for q in range(n - 1, -1, -1) if tt[q]), 0.0)
                    pb = next((tt[q][0] for q in range(n + 1, len(tt)) if tt[q]), dur)
                    tt[n] = [pa, max(pa + .05, pb)]
            for (ini, fin), wd in zip(tt, ws):
                pal.append([round(t + tb + ini, 3), round(t + tb + fin, 3), wd])
            partes.append(a); tb += dur
            if i < len(fs) - 1:
                p = pausa_tras(f); partes.append(np.zeros(int(p * SR))); tb += p
        audio = np.concatenate(partes)
        sf.write(f"{out}/voz/{b['id']}.wav", audio, SR)
        # el texto para la voz usa «Bítcoin», «miyones», «likid…»: en pantalla va la forma escrita
        bp = b.get("pantalla", {}); bp = bp if isinstance(bp, dict) else {}
        pant = {VOZ_A_PANTALLA(a): z for a, z in {**g.get("pantalla", {}), **bp}.items()}
        pal_p = [[x0, x1, VOZ_A_PANTALLA(wd)] for x0, x1, wd in pal]
        R["bloques"].append({"id": b["id"], "nombre": b["id"], "ini": round(t, 3), "dur": round(tb, 3), "etiqueta": b.get("etiqueta", ""),
                             "palabras": pal_p, "subs": agrupar(pal_p, pant)})
        t += tb + (.42 if j < len(bl) - 1 else 0)
    R["total"] = round(t + .3, 2)
    json.dump(R, open(f"{out}/tiempos-{v}.json", "w"), ensure_ascii=False)
    open(f"{out}/tiempos-{v}.js", "w").write("window.T=" + json.dumps(R, ensure_ascii=False) + ";")
    print("total", R["total"], [(b["id"], b["ini"], b["dur"]) for b in R["bloques"]])


REEMPLAZOS = [("Bítcoin", "Bitcoin"), ("bítcoin", "bitcoin"), ("miyones", "millones"), ("miyón", "millón"), ("likid", "liquid"),
              ("Likid", "Liquid"), ("vidéo", "video"), ("Iutub", "YouTube")]


def VOZ_A_PANTALLA(w):
    for a, b in REEMPLAZOS: w = w.replace(a, b)
    return w


if __name__ == "__main__":
    c = sys.argv[1]
    if c == "frases": frases(*sys.argv[2:4])
    elif c == "elegir": elegir(sys.argv[2], sys.argv[3:])
    elif c == "armar": armar(*sys.argv[2:7])
