#!/usr/bin/env python3
"""
correr.py - corre los 1000 casos de tests/casos.jsonl contra los scripts del
paquete e imprime un reporte por script y por tipo de caso.

Sin dependencias: solo la biblioteca estándar. Sale con código 1 si falla
algún caso, para poder usarlo en CI.

Uso
  python3 tests/correr.py                     # reporte y hasta 5 fallos por tipo
  python3 tests/correr.py --fallos 50         # muestra más fallos
  python3 tests/correr.py --casos otro.jsonl
  python3 tests/correr.py --json reporte.json # guarda el detalle
"""

import argparse
import importlib.util
import json
import os
import statistics
import sys
from collections import OrderedDict

AQUI = os.path.dirname(os.path.abspath(__file__))
SKILLS = os.path.join(AQUI, "..", "skills")


def cargar(nombre, ruta):
    spec = importlib.util.spec_from_file_location(nombre, os.path.join(SKILLS, ruta))
    mod = importlib.util.module_from_spec(spec)
    sys.path.insert(0, os.path.dirname(spec.origin))
    spec.loader.exec_module(mod)
    return mod


caption = cargar("caption", "ig-caption/caption.py")
humanize = cargar("humanize", "ig-human/humanize.py")
detect = cargar("detect", "ig-human/detect.py")
hookscore = cargar("hookscore", "ig-reel/hookscore.py")
swipe = cargar("swipe", "ig-viral/swipe.py")

LEX = humanize.load_lexicon(os.path.join(SKILLS, "ig-human", "slop.json"))
FORMULAS = swipe.load_formulas(os.path.join(SKILLS, "ig-reel", "hooks.json"))


def probar(c):
    """Devuelve (paso, obtenido, puntaje_opcional)."""
    e, t = c["esperado"], c["texto"]
    s = c["script"]
    if s == "caption":
        a = caption.analyse(t)
        if c["tipo"] == "peticion":
            got = sorted(a["asks"])
            return got == e["peticiones"], {"peticiones": got}, None
        estado = next(x["status"] for x in a["checks"] if x["check"] == "HASHTAGS")
        got = {"hashtags": len(a["hashtags"]), "estado": estado}
        return got == {"hashtags": e["hashtags"], "estado": e["estado"]}, got, None
    if s == "humanize":
        out, _ = humanize.humanize(t, LEX)
        faltan = [x for x in e.get("contiene", []) if x not in out]
        sobran = [x for x in e.get("no_contiene", []) if x.lower() in out.lower()]
        return not faltan and not sobran, {"salida": out.strip(), "faltan": faltan,
                                           "sobran": sobran}, None
    if s == "detect":
        _, overall, verdict = detect.run(t, LEX)
        return verdict != e["no_veredicto"], {"veredicto": verdict, "puntaje": round(overall, 1)}, overall
    if s == "hookscore":
        _, overall, verdict, flags = hookscore.run(t)
        ok = verdict == e["veredicto"] if "veredicto" in e else verdict != e["veredicto_no"]
        return ok, {"veredicto": verdict, "puntaje": round(overall, 1),
                    "descalifica": len(flags)}, overall
    if s == "swipe":
        fid, name = swipe.classify(t, FORMULAS)
        return fid == e["formula"], {"formula": fid, "nombre": name}, None
    raise ValueError(s)


def auc(pos, neg):
    """Probabilidad de que un positivo puntúe más alto que un negativo."""
    if not pos or not neg:
        return None
    gana = sum((p > n) + 0.5 * (p == n) for p in pos for n in neg)
    return gana / (len(pos) * len(neg))


def main():
    ap = argparse.ArgumentParser(description="Corre el set de casos en español.")
    ap.add_argument("--casos", default=os.path.join(AQUI, "casos.jsonl"))
    ap.add_argument("--fallos", type=int, default=5, help="fallos a mostrar por tipo")
    ap.add_argument("--json", help="guarda el detalle de cada caso aquí")
    args = ap.parse_args()

    casos = [json.loads(l) for l in open(args.casos, encoding="utf-8") if l.strip()]
    grupos = OrderedDict()
    detalle, puntajes = [], {}
    for c in casos:
        ok, got, score = probar(c)
        clave = f"{c['script']}/{c['tipo']}"
        g = grupos.setdefault(clave, {"n": 0, "ok": 0, "fallos": []})
        g["n"] += 1
        g["ok"] += ok
        if not ok:
            g["fallos"].append((c, got))
        if score is not None:
            puntajes.setdefault(clave, []).append(score)
        detalle.append({"id": c["id"], "grupo": clave, "paso": ok, "obtenido": got})

    total = len(casos)
    pasan = sum(g["ok"] for g in grupos.values())
    print(f"\nSET EN ESPAÑOL  ·  {total} casos  ·  {pasan} pasan  ·  {total - pasan} fallan")
    print("=" * 64)
    for clave, g in grupos.items():
        pct = 100 * g["ok"] / g["n"]
        print(f"  {clave:<26} {g['ok']:>4}/{g['n']:<4} {pct:6.1f}%")
    print("-" * 64)

    a = auc(puntajes.get("detect/humano", []), puntajes.get("detect/folleto", []))
    if a is not None:
        h, f = puntajes["detect/humano"], puntajes["detect/folleto"]
        print(f"  detector: AUC {a:.3f}  ·  mediana humano {statistics.median(h):.1f}  "
              f"·  mediana folleto {statistics.median(f):.1f}")
    a = auc(puntajes.get("hookscore/bueno", []), puntajes.get("hookscore/malo", []))
    if a is not None:
        b, m = puntajes["hookscore/bueno"], puntajes["hookscore/malo"]
        print(f"  ganchos:  AUC {a:.3f}  ·  mediana bueno {statistics.median(b):.1f}  "
              f"·  mediana malo {statistics.median(m):.1f}")

    for clave, g in grupos.items():
        if not g["fallos"]:
            continue
        print(f"\nFALLOS  {clave}  ({len(g['fallos'])})")
        for c, got in g["fallos"][:args.fallos]:
            print(f"  #{c['id']}  {c['texto'][:110]!r}")
            print(f"        esperado {c['esperado']}  obtenido {got}")

    if args.json:
        with open(args.json, "w", encoding="utf-8") as fh:
            json.dump(detalle, fh, ensure_ascii=False, indent=1)
        print(f"\nescrito {args.json}")
    print("")
    sys.exit(0 if pasan == total else 1)


if __name__ == "__main__":
    main()
