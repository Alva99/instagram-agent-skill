#!/usr/bin/env python3
"""
hookscore.py - califica la primera línea de un Reel en las cinco cosas que
tienen en común los ganchos fuertes, y ordena un lote de ganchos entre sí.
Funciona en español y en inglés: las listas de palabras incluyen ambos.

(Las notas de abajo son las del autor original, sobre su prueba en inglés.
Con ganchos en español no se ha repetido la medición: úsalo para descartar
ganchos flojos, no para predecir cuál va a funcionar.)

What this is:  five local heuristics, computed on your machine from the text
alone. They measure properties that hooks which hold attention tend to share -
a length you can say in under three seconds, a concrete marker, something at stake,
the payload at the front rather than the back, and a viewer to aim it at.

What this is NOT:  a view predictor. It was tested against 74 real short-form
hooks, transcribed from the first three seconds of the top eight and bottom
eight performers on five channels. Separating a real hook from a deliberately
bad one it does well: AUC 0.83, and 9 of 10 written-to-be-bad hooks scored
below the real median. Separating a good creator's hits from that same
creator's misses it barely does at all: AUC 0.56, where 0.50 is a coin flip.

So use it for what it measured well. It catches greetings, preambles, hooks
with nothing concrete in them and hooks that take five seconds to say. It will
not tell you which of two decent hooks will travel, and nothing that reads text
can, because that is decided by your face, your edit, your audio and who
Instagram shows it to. Trust the retention graph over this script.

Each check returns 0 to 100. Higher is better.

Usage
  python3 hookscore.py ganchos.txt             # un gancho por línea, ordenados
  python3 hookscore.py --hook "Perdimos $18,000 por no firmar un contrato."
  pbpaste | python3 hookscore.py -
  python3 hookscore.py hooks.txt --json
"""

import argparse
import json
import re
import statistics
import sys

WORD_RE = re.compile(r"[A-Za-zÁÉÍÓÚÜÑáéíóúüñ0-9$%'’-]+")
NUMBER_RE = re.compile(
    r"\$\s?\d[\d,]*(?:\.\d+)?"                       # money, whole
    r"|\b\d[\d,]*(?:\.\d+)?\s?"                      # a figure, with or
    r"(?:%|k\b|x\b|hrs?\b|hours?\b|mins?\b|minutes?\b"  # without a unit
    r"|days?\b|weeks?\b|months?\b|years?\b"
    r"|horas?\b|minutos?\b|d[ií]as?\b|semanas?\b|meses\b|mes\b|a[ñn]os?\b"
    r"|pesos\b|piezas\b|mil\b)?",
    re.IGNORECASE)
PROPER_RE = re.compile(r"(?<!^)(?<![¿¡])\b[A-ZÁÉÍÓÚÑ][a-záéíóúüñ]{2,}\b")
HASHTAG_RE = re.compile(r"(?:^|\s)#\w+")
EMOJI_RE = re.compile(r"[\U0001F300-\U0001FAFF☀-➿]")

# Spoken hooks say their numbers out loud. "Zero dollars" and "twenty grand"
# are as concrete as "$0" and "$20,000", and counting only digits missed them.
# "one" and "first" are deliberately absent: they are filler far more often
# than they are a quantity.
SPOKEN_NUMBERS = {
    "zero", "two", "three", "four", "five", "six", "seven", "eight", "nine",
    "ten", "eleven", "twelve", "fifteen", "twenty", "thirty", "forty", "fifty",
    "sixty", "seventy", "eighty", "ninety", "hundred", "thousand", "million",
    "billion", "dozen", "half", "twice", "triple",
    # español
    "cero", "dos", "tres", "cuatro", "cinco", "seis", "siete", "ocho", "nueve",
    "diez", "once", "doce", "quince", "veinte", "treinta", "cuarenta", "cincuenta",
    "sesenta", "setenta", "ochenta", "noventa", "cien", "cientos", "quinientos",
    "mil", "millón", "millones", "docena", "mitad", "doble", "triple",
}
MONEY_WORDS = {
    "dollars", "dollar", "bucks", "grand", "percent", "cents",
    "millionaire", "billionaire", "revenue", "profit", "salary", "rent",
    # español
    "pesos", "peso", "varos", "lana", "dólares", "dolares", "por ciento",
    "millonario", "ventas", "ganancia", "ganancias", "sueldo", "renta", "precio",
}

# Words that put something on the line. A hook with none of these is a
# statement; a hook with one is a reason to keep watching.
STAKES = {
    "stop", "never", "wrong", "mistake", "mistakes", "lost", "lose", "losing",
    "cost", "costs", "broke", "broken", "failed", "failure", "fail", "nobody",
    "no", "not", "don't", "dont", "doesn't", "didn't", "can't", "won't",
    "quit", "quitting", "fired", "deleted", "delete", "killed", "kills", "kill",
    "replaced", "replaces", "cut", "beat", "free", "paid", "charged", "hired",
    "saved", "first",
    "banned", "illegal", "worst", "hate", "hated", "wasted", "waste", "scam",
    "lie", "lied", "lying", "truth", "secret", "hidden", "stole", "stolen",
    "before", "until", "instead", "but", "except", "unless", "problem",
    "risk", "danger", "warning", "regret", "wish", "should", "shouldn't",
    "still", "already", "only", "without", "versus", "vs", "actually",
    # español
    "deja", "dejes", "nunca", "jamás", "mal", "error", "errores", "perdí",
    "perdimos", "perder", "pierdes", "cuesta", "costó", "cuestan", "quiebra",
    "fracasó", "fracaso", "nadie", "no", "ni", "renuncié", "despedido", "borré",
    "borra", "reemplazó", "reemplaza", "gratis", "pagué", "pagamos", "cobré",
    "cobran", "ahorré", "ahorras", "ahorro", "primero", "primera", "prohibido",
    "ilegal", "peor", "odio", "desperdicio", "tiraste", "estafa", "mentira",
    "verdad", "secreto", "oculto", "robaron", "antes", "hasta", "en vez",
    "pero", "excepto", "salvo", "problema", "riesgo", "peligro", "cuidado",
    "ojo", "arrepiento", "debiste", "deberías", "todavía", "ya", "solo", "sólo",
    "sin", "contra", "realmente", "urgente", "último", "última",
}

# Openers that spend the first second saying nothing.
WEAK_OPENERS = [
    "so", "ok", "okay", "hey", "hi", "hello", "guys", "yo", "alright",
    "welcome", "today", "basically", "honestly", "look", "listen", "um",
    "just", "let", "lets", "let's", "i wanted", "i want", "one of",
    "have you", "did you", "do you", "are you", "in this", "in today",
    "the thing", "a lot", "there is", "there are", "this is", "it is",
    "as a", "when it", "if you've", "you know",
    # español
    "hola", "buenas", "bueno", "pues", "entonces", "oye", "mira", "miren",
    "chicos", "chicas", "amigos", "bienvenidos", "hoy", "básicamente",
    "sinceramente", "este", "eh", "quería", "quiero", "les", "vamos",
    "en este", "en el", "el día", "la verdad", "una de", "hay", "esto es",
    "es que", "como sabes", "como saben", "alguna vez", "sabías",
]

# Imperatives that earn the front position.
IMPERATIVES = {
    "stop", "steal", "copy", "delete", "try", "watch", "read", "save",
    "use", "build", "make", "write", "send", "take", "start", "quit",
    "never", "always", "don't", "dont", "do", "put", "run", "check",
    # español
    "deja", "roba", "copia", "borra", "prueba", "mira", "lee", "guarda", "usa",
    "haz", "escribe", "manda", "toma", "empieza", "nunca", "siempre", "no",
    "pon", "revisa", "pide", "cotiza", "olvida", "cambia", "evita", "róbate",
    "róbense", "checa", "aprende", "mándanos", "escríbenos",
}

DEALBREAKERS = [
    (re.compile(r"(?i)^\s*(?:deja de hacer scroll|no hagas scroll|no pases de largo)"),
     "Abre con \"deja de hacer scroll\". Pedir atención demuestra que no te la has ganado."),
    (re.compile(r"(?i)\b(?:en (?:este|el) (?:video|reel)(?: de hoy)?|te voy a (?:enseñar|mostrar)|"
                r"hoy te (?:enseño|muestro|traigo))\b"),
     "Preámbulo de video. Bórralo y abre con el resultado."),
    (re.compile(r"(?i)^\s*(?:hola|qué tal|que tal|buenas|bienvenid[oa]s)\b"),
     "Saludo. Nadie entró al feed para que lo saludaran."),
    (re.compile(r"(?i)^\s*(?:stop scrolling|don'?t scroll)"),
     "Abre con \"stop scrolling\". Pedir atención demuestra que no te la has ganado."),
    (re.compile(r"(?i)\b(?:in (?:this|today'?s) (?:video|reel)|i'?m going to show you|i'?ll show you how)\b"),
     "Preámbulo de video. Bórralo y abre con el resultado."),
    (re.compile(r"(?i)^\s*(?:hey |hi |what'?s up |welcome )"),
     "Saludo. Nadie entró al feed para que lo saludaran."),
    (HASHTAG_RE,
     "Hashtag en el gancho. Los hashtags van al final del caption, si acaso."),
    (EMOJI_RE,
     "Emoji en el gancho. El texto en pantalla a tamaño de gancho tiene espacio para palabras o para un emoji, no para ambos."),
]


def clamp(n):
    return max(0.0, min(100.0, n))


def words(text):
    # "$18,000" is one word when it is spoken, so it is one word here too.
    return WORD_RE.findall(re.sub(r"(?<=\d),(?=\d)", "", text))


def check_length(text):
    """A hook has to land before the thumb moves. Roughly two seconds."""
    w = words(text)
    n = len(w)
    secs = n / 2.75                      # ~165 words per minute, spoken
    chars = len(text.strip())
    if 5 <= n <= 12:
        score = 100.0
    elif n < 5:
        score = clamp(100 - (5 - n) * 20)
    else:
        score = clamp(100 - (n - 12) * 11)
    if chars > 60:                       # two lines of big on-screen text
        score -= 12
    return clamp(score), f"{n} palabras, {chars} caracteres, ~{secs:.1f}s dicho en voz alta (ideal 5-12 palabras)"


def check_specificity(text):
    """One concrete thing beats three abstract ones."""
    nums = [n.strip() for n in NUMBER_RE.findall(text) if n.strip()]
    propers = set(PROPER_RE.findall(text))
    low = [w.lower().strip("'’") for w in words(text)]
    spoken = [w for w in low if w in SPOKEN_NUMBERS or w in MONEY_WORDS]
    hits = len(nums) + len(propers) + len(spoken)
    score = 15.0 if hits == 0 else clamp(45 + hits * 30)
    found = ", ".join(nums[:2] + sorted(propers)[:2] + spoken[:2])
    return score, (f"{hits} marca(s) concreta(s)" + (f": {found}" if found else
                   ": sin número, sin nombre, nada verificable"))


def check_stakes(text):
    """Tension, cost, negation. Something the viewer might lose."""
    w = [x.lower().strip("'’") for x in words(text)]
    hits = [x for x in w if x in STAKES]
    markers = sorted(set(hits))
    if re.search(r"\$\s?\d", text):
        markers.append("un precio")
    n = len(markers)
    score = {0: 20.0, 1: 70.0}.get(n, 100.0)
    detail = f"{n} marca(s) de tensión" + (f": {', '.join(markers[:4])}" if markers else
                                           ": en esta línea no hay nada en juego")
    return clamp(score), detail


def check_frontload(text):
    """The interesting word cannot be in position nine."""
    w = words(text)
    if not w:
        return 0.0, "vacío"
    low = [x.lower().strip("'’") for x in w]
    opener = " ".join(low[:2])
    penalty = 0
    hit_opener = None
    for weak in WEAK_OPENERS:
        if opener.startswith(weak) or low[0] == weak:
            penalty, hit_opener = 30, weak
            break
    payload = None
    for i, token in enumerate(low):
        if (token in STAKES or token in SPOKEN_NUMBERS or token in MONEY_WORDS
                or NUMBER_RE.match(w[i]) or (i and PROPER_RE.match(w[i]))):
            payload = i
            break
    if payload is None:
        base = 30.0
        where = "ninguna palabra con carga en toda la línea"
    elif payload <= 3:
        base = 100.0
        where = f"carga en la palabra {payload + 1}"
    elif payload <= 6:
        base = 70.0
        where = f"carga en la palabra {payload + 1}, podría ir antes"
    else:
        base = 40.0
        where = f"carga en la palabra {payload + 1}, demasiado tarde"
    detail = where + (f"; apertura floja \"{hit_opener}\"" if hit_opener else "")
    return clamp(base - penalty), detail


def check_address(text):
    """Aimed at one viewer, or floating in the air."""
    low = text.lower()
    w = [x.lower().strip("'’") for x in words(text)]
    if re.search(r"\b(you|your|you're|youre|yourself|tú|tu|tus|te|ti|usted|ustedes|"
                 r"contigo|vos)\b", low):
        return 100.0, "le habla a quien mira"
    if w and w[0] in IMPERATIVES:
        return 90.0, f"abre en imperativo (\"{w[0]}\")"
    if re.search(r"\b(i|my|me|we|our|yo|mi|mis|nosotros|nos|nuestro|nuestra|nuestros|"
                 r"nuestras)\b", low) or re.search(r"\b\w{3,}(?:amos|emos|imos|é|í)\b", low):
        return 70.0, "primera persona, sin nombrar a quien mira"
    return 35.0, "tercera persona, no hay nadie en el cuarto"


CHECKS = ["LARGO", "CONCRECIÓN", "TENSIÓN", "AL FRENTE", "A QUIÉN"]


def run(text):
    results = {
        "LARGO": check_length(text),
        "CONCRECIÓN": check_specificity(text),
        "TENSIÓN": check_stakes(text),
        "AL FRENTE": check_frontload(text),
        "A QUIÉN": check_address(text),
    }
    flags = [msg for pattern, msg in DEALBREAKERS if pattern.search(text)]
    scores = [results[c][0] for c in CHECKS]
    # The weakest property caps the hook, same logic as detect.py: one bad
    # property is enough for the thumb to keep moving.
    overall = statistics.mean(scores) * 0.6 + min(scores) * 0.4 - len(flags) * 15
    overall = clamp(overall)
    verdict = "FUERTE" if overall >= 70 and min(scores) >= 55 and not flags else (
        "OK" if overall >= 50 else "FLOJO")
    return results, overall, verdict, flags


def bar(score, width=24):
    filled = round(score / 100 * width)
    return "#" * filled + "." * (width - filled)


def render_one(text, results, overall, verdict, flags, out=sys.stdout):
    print("\nPUNTAJE DEL GANCHO", file=out)
    print("=" * 62, file=out)
    print(f"  \"{text.strip()}\"\n", file=out)
    for name in CHECKS:
        score, detail = results[name]
        print(f"  {name:<13} {bar(score)} {score:5.1f}", file=out)
        print(f"  {'':<13} {detail}", file=out)
    print("-" * 62, file=out)
    print(f"  {'GANCHO':<13} {bar(overall)} {overall:5.1f}   {verdict}", file=out)
    for f in flags:
        print(f"\n  DESCALIFICA  {f}", file=out)
    if verdict != "FUERTE":
        weakest = min(CHECKS, key=lambda c: results[c][0])
        print(f"\n  Propiedad más débil: {weakest}. Corrígela y vuelve a correrlo.", file=out)
    print("", file=out)


def render_table(rows, out=sys.stdout):
    print("\nRANKING DE GANCHOS\n" + "=" * 78, file=out)
    for i, r in enumerate(rows, 1):
        mark = "->" if i == 1 else "  "
        hook = r["hook"] if len(r["hook"]) <= 62 else r["hook"][:59] + "..."
        print(f"{mark} {r['score']:5.1f} {r['verdict']:<7} {hook}", file=out)
        print(f"        más débil: {r['weakest']} ({r['checks'][r['weakest']]['score']:.0f})", file=out)
        for f in r["flags"]:
            print(f"        descalifica: {f}", file=out)
    print("\nGraba el primero. Si el primero está debajo de 50, ninguno de estos es el gancho.\n",
          file=out)


def main():
    ap = argparse.ArgumentParser(description="Califica el gancho de un Reel en cinco propiedades.")
    ap.add_argument("input", nargs="?", default="-", help="archivo con un gancho por línea, o -")
    ap.add_argument("--hook", help="califica un solo gancho escrito en la línea de comandos")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()

    if args.hook:
        lines = [args.hook]
    else:
        raw = sys.stdin.read() if args.input == "-" else open(args.input, encoding="utf-8").read()
        lines = [l.strip() for l in raw.splitlines() if l.strip()]
    if not lines:
        print("no hay nada que calificar", file=sys.stderr)
        sys.exit(2)

    payload = []
    for line in lines:
        results, overall, verdict, flags = run(line)
        payload.append({
            "hook": line,
            "checks": {k: {"score": round(v[0], 1), "detail": v[1]} for k, v in results.items()},
            "weakest": min(CHECKS, key=lambda c: results[c][0]),
            "flags": flags,
            "score": round(overall, 1),
            "verdict": verdict,
        })

    if args.json:
        print(json.dumps(payload if len(payload) > 1 else payload[0], indent=2, ensure_ascii=False))
        return

    if len(payload) == 1:
        results, overall, verdict, flags = run(lines[0])
        render_one(lines[0], results, overall, verdict, flags)
    else:
        render_table(sorted(payload, key=lambda r: -r["score"]))

    sys.exit(0 if max(p["score"] for p in payload) >= 70 else 1)


if __name__ == "__main__":
    main()
