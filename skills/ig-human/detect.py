#!/usr/bin/env python3
"""
detect.py - un panel de cinco revisiones que mide qué tan "escrito por
máquina" se ve un borrador. Funciona en español (por defecto) y en inglés.

Qué es:  cinco heurísticas locales basadas en las señales que miden los
detectores públicos de IA: variación en el largo de las oraciones, cosas
concretas, vocabulario de relleno, huella tipográfica y voz. Todo se calcula
en tu máquina a partir del texto. No se sube nada.

Qué NO es:  GPTZero, Originality, Copyleaks, Winston ni Turnitin. No llama a
sus APIs y no puede prometer su veredicto. Atrapa lo mismo en lo que todos se
fijan, por eso corregirlo suele mover también sus números; pero la única
promesa honesta es la de esta línea.

El idioma se detecta solo. En español, la revisión de VOZ no busca
contracciones del inglés: cuenta personas gramaticales (yo, tú, nosotros,
"bordamos", "mándanos"), preguntas y exclamaciones dirigidas al lector.

Cada revisión da un puntaje HUMANO de 0 a 100. Más alto es mejor.

Uso
  python3 detect.py borrador.txt
  pbpaste | python3 detect.py -
  python3 detect.py borrador.txt --json
  python3 detect.py antes.txt despues.txt      # compara dos borradores
  python3 detect.py draft.txt --lexicon slop.en.json --lang en
"""

import argparse
import json
import os
import re
import statistics
import sys
import unicodedata

HERE = os.path.dirname(os.path.abspath(__file__))
LEX = os.path.join(HERE, "slop.json")

SENT_RE = re.compile(r"[^.!?\n]+[.!?]*")
WORD_RE = re.compile(r"[A-Za-zÁÉÍÓÚÜÑáéíóúüñ']+")
CONTRACTIONS = re.compile(r"\b\w+'(?:s|t|re|ve|ll|d|m)\b", re.IGNORECASE)
PRONOUNS = re.compile(r"\b(i|me|my|mine|we|us|our|you|your)\b", re.IGNORECASE)
NUMBERS = re.compile(r"\b\d[\d,.]*%?\b|\$\d")
PROPER = re.compile(r"(?<![.!?¿¡]\s)(?<![¿¡])(?<!^)\b[A-ZÁÉÍÓÚÑ][a-záéíóúüñ]{2,}\b", re.MULTILINE)

# Español. Persona gramatical: pronombres, posesivos, verbos en primera del
# plural ("bordamos", "hacemos") e imperativos con clítico ("mándanos",
# "escríbenos", "cuéntame"). Un texto de folleto no le habla a nadie.
PRONOMBRES_ES = re.compile(
    r"\b(yo|me|mi|mis|conmigo|nosotros|nosotras|nos|nuestro|nuestra|nuestros|nuestras|"
    r"tú|tu|tus|te|ti|contigo|usted|ustedes|vos)\b", re.IGNORECASE)
VERBOS_PERSONA_ES = re.compile(
    r"\b[a-záéíóúñ]{3,}(?:amos|emos|imos)\b|\b[a-záéíóúñ]*[áéí][a-záéíóúñ]*(?:nos|me|te)\b",
    re.IGNORECASE)
NUMEROS_ES = re.compile(
    r"\b(dos|tres|cuatro|cinco|seis|siete|ocho|nueve|diez|once|doce|quince|veinte|"
    r"treinta|cuarenta|cincuenta|cien|cientos|mil|millón|millones|docena|mitad|"
    r"pesos|horas|días|semanas|meses|años|piezas|metros)\b", re.IGNORECASE)
STOP_ES = {"de", "la", "que", "el", "en", "y", "los", "se", "del", "las", "un", "por",
           "con", "no", "una", "su", "para", "es", "al", "lo", "como", "más", "pero",
           "sus", "le", "ya", "o", "este", "sí", "porque", "esta", "entre", "cuando",
           "muy", "sin", "sobre", "también", "me", "hasta", "hay", "donde", "nos", "tu"}
STOP_EN = {"the", "and", "of", "to", "a", "in", "is", "it", "you", "that", "for",
           "on", "with", "this", "was", "are", "be", "have", "not", "but", "your", "my"}


def detect_lang(text):
    """'es' or 'en', by which stopword list the text uses more."""
    low = [w.lower() for w in WORD_RE.findall(text)]
    es = sum(1 for w in low if w in STOP_ES) + 3 * len(re.findall(r"[ñáéíóú¿¡]", text))
    en = sum(1 for w in low if w in STOP_EN)
    return "es" if es >= en else "en"


def clamp(n):
    return max(0.0, min(100.0, n))


def scale(value, human, machine):
    """Map value onto 0-100 where `human` -> 100 and `machine` -> 0."""
    if human == machine:
        return 50.0
    return clamp((value - machine) / (human - machine) * 100)


def sentences(text):
    return [s.strip() for s in SENT_RE.findall(text) if len(s.split()) > 2]


def words(text):
    return WORD_RE.findall(text)


def check_burstiness(text):
    """Humans vary sentence length hard. Models write even."""
    lens = [len(s.split()) for s in sentences(text)]
    if len(lens) < 4:
        return 50.0, "muy corto para juzgar"
    mean = statistics.mean(lens)
    cv = statistics.pstdev(lens) / mean if mean else 0
    score = scale(cv, human=0.70, machine=0.22)
    return score, f"variación {cv:.2f} en {len(lens)} oraciones (ideal 0.55+)"


def check_specificity(text, lang="es"):
    """Números, nombres y cosas concretas. El relleno es abstracto."""
    w = words(text)
    if len(w) < 25:
        return 50.0, "muy corto para juzgar"
    per100 = 100 / len(w)
    hits = len(NUMBERS.findall(text)) + len(set(PROPER.findall(text)))
    if lang == "es":
        hits += len(NUMEROS_ES.findall(text))
    density = hits * per100
    score = scale(density, human=6.0, machine=0.5)
    return score, f"{hits} marcas concretas, {density:.1f} por cada 100 palabras (ideal 4+)"


def check_slop(text, lex):
    """Stock vocabulary density against the lexicon."""
    w = words(text)
    if not w:
        return 50.0, "vacío"
    hits, found = 0, []
    for entry in lex["words"] + lex["phrases"]:
        pattern = re.compile(r"\b" + re.escape(entry["find"]).replace(r"\ ", r"\s+") + r"\b",
                             re.IGNORECASE)
        n = len(pattern.findall(text))
        if n:
            hits += n
            found.append(entry["find"])
    density = hits * 100 / len(w)
    score = scale(density, human=0.0, machine=4.0)
    detail = f"{hits} muletillas, {density:.1f} por cada 100 palabras"
    if found:
        detail += " (" + ", ".join(sorted(found)[:4]) + (", ..." if len(found) > 4 else "") + ")"
    return score, detail


def check_fingerprint(text):
    """Characters a phone keyboard does not produce."""
    invisible = sum(1 for c in text if unicodedata.category(c) == "Cf")
    em = text.count("—")
    curly = sum(text.count(c) for c in "‘’“”")
    ellip = text.count("…")
    nbsp = sum(text.count(c) for c in "   ")
    total = invisible * 4 + em * 2 + curly + ellip + nbsp
    per1k = total * 1000 / max(len(text), 1)
    score = scale(per1k, human=0.0, machine=12.0)
    detail = (f"{invisible} invisibles, {em} rayas, {curly} comillas curvas, "
              f"{ellip} puntos suspensivos, {nbsp} espacios duros")
    return score, detail


def check_voice(text, lex, lang="es"):
    """Persona, tono de conversación y las formas por defecto de un modelo."""
    w = words(text)
    if len(w) < 25:
        return 50.0, "muy corto para juzgar"
    per100 = 100 / len(w)
    if lang == "es":
        # El español no tiene contracciones que medir. Lo conversacional se
        # nota en preguntas y exclamaciones al lector.
        contractions = (text.count("¿") + text.count("¡")) * per100
        person = (len(PRONOMBRES_ES.findall(text))
                  + len(VERBOS_PERSONA_ES.findall(text))) * per100
    else:
        contractions = len(CONTRACTIONS.findall(text)) * per100
        person = len(PRONOUNS.findall(text)) * per100
    tells = 0
    names = []
    for s in lex["structures"]:
        try:
            n = len(re.compile(s["regex"], re.MULTILINE).findall(text))
        except re.error:
            continue
        if n:
            tells += n
            names.append(s["id"])
    bullets = [len(b.split()) for b in re.findall(r"(?m)^\s*[-*•]\s+(.+)$", text)]
    uniform = (len(bullets) >= 3 and statistics.pstdev(bullets) < 1.6)
    score = (scale(contractions, human=3.0, machine=0.0) * 0.35
             + scale(person, human=8.0, machine=1.0) * 0.35
             + clamp(100 - tells * 22) * 0.30)
    if uniform:
        score -= 12
        names.append("viñetas-parejas")
    first = "preguntas/exclamaciones" if lang == "es" else "contracciones"
    detail = (f"{contractions:.1f} {first}, {person:.1f} marcas de persona "
              f"por cada 100 palabras, {tells} estructura(s) delatora(s)")
    if names:
        detail += " [" + ", ".join(names[:4]) + "]"
    return clamp(score), detail


CHECKS = ["VARIACIÓN", "CONCRECIÓN", "RELLENO", "HUELLA", "VOZ"]


def run(text, lex, lang=None):
    lang = lang or detect_lang(text)
    results = {}
    results["VARIACIÓN"] = check_burstiness(text)
    results["CONCRECIÓN"] = check_specificity(text, lang)
    results["RELLENO"] = check_slop(text, lex)
    results["HUELLA"] = check_fingerprint(text)
    results["VOZ"] = check_voice(text, lex, lang)
    scores = [results[c][0] for c in CHECKS]
    # The weakest check drags the verdict: a detector only needs one signal.
    overall = statistics.mean(scores) * 0.6 + min(scores) * 0.4
    verdict = "PASA" if overall >= 70 and min(scores) >= 55 else (
        "REVISAR" if overall >= 50 else "MARCADO")
    return results, overall, verdict


def bar(score, width=24):
    filled = round(score / 100 * width)
    return "#" * filled + "." * (width - filled)


def render(results, overall, verdict, label=None, out=sys.stdout):
    title = "PANEL DE DETECCIÓN DE IA" + (f"  -  {label}" if label else "")
    print("\n" + title, file=out)
    print("=" * max(len(title), 62), file=out)
    for name in CHECKS:
        score, detail = results[name]
        print(f"  {name:<15} {bar(score)} {score:5.1f}", file=out)
        print(f"  {'':<15} {detail}", file=out)
    print("-" * 62, file=out)
    print(f"  {'PUNTAJE HUMANO':<15} {bar(overall)} {overall:5.1f}   {verdict}", file=out)
    if verdict != "PASA":
        weakest = min(CHECKS, key=lambda c: results[c][0])
        print(f"\n  Señal más débil: {weakest}. Corrige esa primero.", file=out)
    print("", file=out)


def main():
    ap = argparse.ArgumentParser(description="Mide qué tan escrito por máquina se ve un borrador.")
    ap.add_argument("input", nargs="?", default="-", help="archivo, o - para stdin")
    ap.add_argument("compare", nargs="?", help="segundo archivo, para ver antes/después")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--lexicon", default=LEX)
    ap.add_argument("--lang", choices=["es", "en"], help="idioma (por defecto se detecta solo)")
    args = ap.parse_args()

    lex = json.load(open(args.lexicon, encoding="utf-8"))
    read = lambda p: sys.stdin.read() if p == "-" else open(p, encoding="utf-8").read()

    targets = [(args.input, read(args.input))]
    if args.compare:
        targets.append((args.compare, read(args.compare)))

    payload = []
    for name, text in targets:
        results, overall, verdict = run(text, lex, args.lang)
        payload.append({
            "source": name,
            "checks": {k: {"score": round(v[0], 1), "detail": v[1]} for k, v in results.items()},
            "human_score": round(overall, 1),
            "verdict": verdict,
        })

    if args.json:
        print(json.dumps(payload if args.compare else payload[0], indent=2, ensure_ascii=False))
        return

    for (name, text), p in zip(targets, payload):
        results, overall, verdict = run(text, lex, args.lang)
        render(results, overall, verdict, label=os.path.basename(name) if args.compare else None)
    if args.compare:
        a, b = payload
        delta = b["human_score"] - a["human_score"]
        print(f"  {a['human_score']:.1f} {a['verdict']}  ->  "
              f"{b['human_score']:.1f} {b['verdict']}   ({delta:+.1f})\n")

    sys.exit(0 if payload[-1]["verdict"] == "PASA" else 1)


if __name__ == "__main__":
    main()
