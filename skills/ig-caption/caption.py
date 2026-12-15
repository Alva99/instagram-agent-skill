#!/usr/bin/env python3
"""
caption.py - revisa un caption de Instagram y muestra exactamente lo que se
ve en el feed antes del "... más".

Instagram muestra unos 125 caracteres del caption en el feed y esconde el
resto detrás de un toque. Casi todo caption que falla, falla ahí: el gancho
está en la tercera oración, la primera línea es un saludo, o todo abre con un
hashtag. Esto imprime la ventana visible en un recuadro para que la leas como
la lee un desconocido que va pasando, y luego revisa las ocho cosas que vale
la pena revisar. Reconoce llamados a la acción en español y en inglés.

El corte de 125 caracteres es aproximado. El número real cambia con el
dispositivo, el tamaño de letra y dónde caen tus saltos de línea; por eso
conviene dejar margen en vez de diseñar el caption para cortar justo en 125.
Cámbialo con --truncate si quieres probar uno más estrecho.

Uso
  python3 caption.py caption.txt
  python3 caption.py caption.txt --keywords "uniformes empresariales,bordado"
  pbpaste | python3 caption.py -
  python3 caption.py caption.txt --json
"""

import argparse
import json
import re
import sys
import textwrap
import unicodedata

LIMIT = 2200             # Instagram's hard caption limit.
TRUNCATE = 125           # Roughly where the feed cuts to "... more".
HASHTAG_LIMIT = 5        # Instagram's cap per post or reel since 18 Dec 2025,
                         # down from 30. Announced by the @Creators account:
                         # "using fewer (up to 5) more targeted hashtags,
                         # rather than many generic ones, can improve both your
                         # content's performance and people's experience".

HASHTAG_RE = re.compile(r"(?:^|\s)(#\w+)")
MENTION_RE = re.compile(r"(?:^|\s)(@[A-Za-z0-9_.]+)")
LINK_RE = re.compile(r"https?://\S+|\bwww\.\S+|\b[a-z0-9-]+\.(?:com|co|io|net|org|ai|app)/\S*",
                     re.IGNORECASE)
EMOJI_RE = re.compile(r"[\U0001F300-\U0001FAFF☀-➿←-⇿️]")
CONCRETE_RE = re.compile(r"\$\s?\d|\b\d[\d,.]*\b|(?<!^)(?<![¿¡])\b[A-ZÁÉÍÓÚÑ][a-záéíóúüñ]{2,}\b",
                         re.MULTILINE)

ASKS = [
    # Español
    (re.compile(r"(?i)\bcomenta (?:la palabra |\"|«)?[A-ZÁÉÍÓÚÑ0-9]{2,}\b"), "comenta una palabra clave"),
    (re.compile(r"(?i)\b(?:m[aá]nd(?:a|e)nos|escr[ií]b(?:e|a)nos|env[ií](?:a|e)nos|"
                r"m[aá]ndame|escr[ií]beme)\b[^.!?\n]{0,30}\b(?:dm|mensaje|inbox|whats(?:app)?)\b"
                r"|\bpor (?:dm|inbox|mensaje directo)\b"), "mándanos DM"),
    (re.compile(r"(?i)\bgu[aá]rda(?:lo|la|los|las)?\b(?: (?:este|esta|para))?"), "guárdalo"),
    (re.compile(r"(?i)\bcomp[aá]rte(?:lo|la)\b|\bcomparte (?:este|esta)\b"), "compártelo"),
    (re.compile(r"(?i)\bs[ií]gue(?:me|nos)\b"), "síguenos"),
    (re.compile(r"(?i)\b(?:link|enlace|liga) (?:en (?:la |nuestra |mi )?bio|en el perfil)\b"), "link en bio"),
    (re.compile(r"(?i)\b(?:desliza|toca|swipe)\b"), "desliza o toca"),
    (re.compile(r"(?i)\b(?:cu[eé]nta(?:me|nos)|d[ií](?:me|nos)|cu[aá]l (?:prefieres|eliges|te gusta))\b"),
     "responde una pregunta"),
    (re.compile(r"(?i)\b(?:cotiza|pide tu cotizaci[oó]n|solicita (?:tu|una) cotizaci[oó]n|"
                r"agenda|ap[aá]rtalo|haz tu pedido|escr[ií]benos al whats(?:app)?)\b"), "cotiza o pide"),
    # English

    (re.compile(r"(?i)\bcomment (?:the word |\")?[A-Z0-9]{2,}\b"), "comment a keyword"),
    (re.compile(r"(?i)\b(?:dm|message) me\b"), "DM me"),
    (re.compile(r"(?i)\bsave (?:this|it)\b"), "save this"),
    (re.compile(r"(?i)\bshare (?:this|it)\b"), "share this"),
    (re.compile(r"(?i)\bfollow (?:me|for)\b"), "follow"),
    (re.compile(r"(?i)\blink in (?:my )?bio\b"), "link in bio"),
    (re.compile(r"(?i)\b(?:swipe|tap) (?:through|left|right|for|to)\b"), "swipe or tap"),
    (re.compile(r"(?i)\btell me\b|\bwhat would you\b|\bwhich one\b"), "answer a question"),
]

FILLER_TAGS = {"#viral", "#fyp", "#explore", "#explorepage", "#foryou", "#foryoupage",
               "#trending", "#instagood", "#love", "#follow", "#like4like", "#reels",
               "#reelsinstagram", "#viralreels", "#instadaily",
               # genéricos en español
               "#parati", "#paratiiii", "#explorar", "#tendencia", "#mexico", "#méxico",
               "#emprendedores", "#emprender", "#negocios", "#calidad", "#amor",
               "#sigueme", "#sígueme", "#likeforlike", "#reelsmexico", "#viralmexico"}


def fold(text):
    """Minúsculas y sin acentos, para que "serigrafia" encuentre "serigrafía"."""
    return "".join(c for c in unicodedata.normalize("NFD", text.lower())
                   if unicodedata.category(c) != "Mn")


def visible_window(text, cut):
    """What the feed shows. Instagram cuts mid-word, so this does too."""
    flat = text.strip()
    return flat if len(flat) <= cut else flat[:cut]


def render_box(window, truncated, out=sys.stdout, width=52):
    print("\n  LO QUE SE VE EN EL FEED", file=out)
    print("  +" + "-" * (width + 2) + "+", file=out)
    lines = []
    for raw in window.split("\n"):
        lines.extend(textwrap.wrap(raw, width) or [""])
    for line in lines[:8]:
        print(f"  | {line:<{width}} |", file=out)
    tail = "... más" if truncated else "(cabe completo)"
    print("  +" + "-" * (width + 2 - len(tail) - 2) + f" {tail} " + "+", file=out)


def analyse(text, cut=TRUNCATE, keywords=None):
    text = text.rstrip()
    stripped = text.strip()
    chars = len(stripped)
    lines = [l for l in stripped.split("\n")]
    first_line = lines[0].strip() if lines else ""
    tags = HASHTAG_RE.findall(stripped)
    mentions = MENTION_RE.findall(stripped)
    links = LINK_RE.findall(stripped)
    emoji = EMOJI_RE.findall(stripped)
    window = visible_window(stripped, cut)
    truncated = chars > cut
    asks = [name for pattern, name in ASKS if pattern.search(stripped)]
    filler = [t for t in tags if t.lower() in FILLER_TAGS]
    keywords = [k.strip() for k in (keywords or []) if k.strip()]

    checks = []

    def add(name, status, detail):
        checks.append({"check": name, "status": status, "detail": detail})

    add("LARGO", "FAIL" if chars > LIMIT else "PASS",
        f"{chars} / {LIMIT} caracteres" + (f", {chars - LIMIT} sobre el límite"
                                           if chars > LIMIT else ""))

    if not first_line:
        add("PRIMERA LÍNEA", "FAIL", "el caption abre con una línea en blanco")
    elif first_line.startswith("#") or first_line.startswith("@"):
        add("PRIMERA LÍNEA", "FAIL",
            "abre con un hashtag o una mención, en el único lugar que merece una oración")
    elif len(first_line) > cut:
        add("PRIMERA LÍNEA", "WARN",
            f"{len(first_line)} caracteres, así que se corta en {cut} a media idea. "
            "Está bien si el corte deja intriga, mal si corta una subordinada")
    else:
        add("PRIMERA LÍNEA", "PASS", f"{len(first_line)} caracteres, cabe completa")

    add("GANCHO CONCRETO", "PASS" if CONCRETE_RE.search(window) else "WARN",
        f"{len(CONCRETE_RE.findall(window))} número(s) o nombre(s) en la ventana visible"
        + ("" if CONCRETE_RE.search(window) else ": nada verificable antes del toque"))

    if len(tags) > HASHTAG_LIMIT:
        add("HASHTAGS", "FAIL", f"{len(tags)} hashtags, más que el tope de {HASHTAG_LIMIT} de "
                                "Instagram. Los que pasan del quinto no cuentan y el bloque se ve viejo")
    elif len(tags) == HASHTAG_LIMIT and filler:
        add("HASHTAGS", "WARN", f"{len(tags)} hashtags, en el tope, y "
                                f"{len(filler)} genéricos. Usa los cinco en temas")
    elif filler:
        add("HASHTAGS", "WARN", f"{len(tags)} hashtags, {len(filler)} genéricos "
                                f"({', '.join(filler[:3])}). Esos no describen nada")
    else:
        add("HASHTAGS", "PASS", f"{len(tags)} hashtag(s)" + (f": {' '.join(tags)}" if tags else ""))

    if not tags:
        add("LUGAR DE TAGS", "PASS", "no hay hashtags que acomodar")
    elif any(re.search(r"(?:^|\s)" + re.escape(t) + r"\b", window) for t in tags):
        add("LUGAR DE TAGS", "WARN", "hay un hashtag en la ventana visible, "
                                     "gastando espacio del feed en una etiqueta")
    else:
        add("LUGAR DE TAGS", "PASS", "los hashtags quedan debajo del corte")

    add("ENLACES", "WARN" if links else "PASS",
        f"{len(links)} enlace(s) en el caption, y los captions no son clicables. "
        f"Pásalo a la bio o al DM" if links else "sin enlaces muertos en el texto")

    if len(asks) == 1:
        add("UNA PETICIÓN", "PASS", f"un llamado a la acción: {asks[0]}")
    elif not asks:
        add("UNA PETICIÓN", "WARN", "sin llamado a la acción. Decide para qué es este post")
    else:
        add("UNA PETICIÓN", "WARN", f"{len(asks)} peticiones ({', '.join(asks)}). "
                                    "Dos peticiones valen lo mismo que ninguna")

    density = len(emoji) * 100 / max(chars, 1)
    add("EMOJI", "WARN" if density > 4 else "PASS",
        f"{len(emoji)} emoji, {density:.1f} por cada 100 caracteres"
        + (": se lee como decoración" if density > 4 else ""))

    if keywords:
        low = fold(stripped)
        found = [k for k in keywords if fold(k) in low]
        missing = [k for k in keywords if fold(k) not in low]
        in_window = [k for k in found if fold(k) in fold(window)]
        status = "PASS" if not missing else ("WARN" if found else "FAIL")
        add("BÚSQUEDA", status,
            f"{len(found)}/{len(keywords)} presentes"
            + (f", {len(in_window)} en la ventana visible" if found else "")
            + (f". Faltan: {', '.join(missing)}" if missing else ""))

    fails = sum(1 for c in checks if c["status"] == "FAIL")
    warns = sum(1 for c in checks if c["status"] == "WARN")
    verdict = "CORREGIR" if fails else ("REVISAR" if warns else "LISTO")

    return {
        "characters": chars, "limit": LIMIT, "truncate_at": cut,
        "visible": window, "truncated": truncated,
        "first_line_chars": len(first_line),
        "hashtags": tags, "mentions": mentions, "links": links,
        "emoji": len(emoji), "asks": asks,
        "checks": checks, "verdict": verdict,
    }


STATUS = {"PASS": "OK", "WARN": "OJO", "FAIL": "FALLA"}


def render(a, out=sys.stdout):
    head = (f"REVISIÓN DE CAPTION  ·  {a['characters']} / {a['limit']} caracteres  ·  "
            f"{len(a['hashtags'])} hashtags  ·  {len(a['asks'])} petición(es)")
    print("\n" + head, file=out)
    print("=" * max(len(head), 62), file=out)
    render_box(a["visible"], a["truncated"], out=out)
    print("", file=out)
    for c in a["checks"]:
        print(f"  {STATUS[c['status']]:<5} {c['check']:<17} {c['detail']}", file=out)
    print("-" * max(len(head), 62), file=out)
    print(f"  VEREDICTO  {a['verdict']}\n", file=out)


def main():
    ap = argparse.ArgumentParser(description="Revisa un caption de Instagram.")
    ap.add_argument("input", nargs="?", default="-", help="archivo del caption, o - para stdin")
    ap.add_argument("--truncate", type=int, default=TRUNCATE,
                    help=f"caracteres visibles antes de '... más' (por defecto {TRUNCATE})")
    ap.add_argument("--keywords", default="", help="términos separados por coma con los que quieres que te encuentren")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()

    raw = sys.stdin.read() if args.input == "-" else open(args.input, encoding="utf-8").read()
    a = analyse(raw, cut=args.truncate, keywords=args.keywords.split(","))
    if args.json:
        print(json.dumps(a, indent=2, ensure_ascii=False))
    else:
        render(a)
    sys.exit(0 if a["verdict"] == "LISTO" else 1)


if __name__ == "__main__":
    main()
