# Set de 1000 pruebas en español

```bash
python3 tests/generar_casos.py   # regenera tests/casos.jsonl (semilla fija)
python3 tests/correr.py          # corre los 1000 casos y muestra el reporte
python3 tests/correr.py --fallos 50 --json reporte.json
```

Sin dependencias. `correr.py` sale con código 1 si falla algún caso.

## Qué cubre

| grupo | casos | qué se comprueba |
| --- | --- | --- |
| `caption/peticion` | 200 | `caption.py` detecta exactamente las peticiones (0, 1 o 2) metidas en el caption: DM, cotiza, guárdalo, comenta PALABRA, link en bio, etc. |
| `caption/hashtags` | 100 | cuenta de 0 a 8 hashtags con acentos, FALLA arriba de 5, OJO con genéricos (`#parati`, `#mexico`) |
| `humanize/abreviatura` | 66 | no sube a mayúscula la palabra después de "Co.", "Lic.", "S.A.", "Núm.", etc. |
| `humanize/muletilla` | 66 | quita las muletillas del léxico sin tocar enlaces ni ¿ ¡ |
| `humanize/signos` | 68 | no deja ¿? ni ¡! huérfanos; cambia raya, comillas curvas y "…" |
| `detect/humano` | 100 | textos con voz de taller (primera persona, números, preguntas) no salen MARCADO |
| `detect/folleto` | 100 | textos de folleto con muletillas y emojis-viñeta no salen PASA |
| `hookscore/bueno` | 72 | ganchos con número, tensión o "tú" no salen FLOJO |
| `hookscore/malo` | 72 | saludos, preámbulos y ganchos abstractos salen FLOJO |
| `swipe/formula` | 156 | 6 variantes por cada una de las 26 fórmulas se clasifican con su id |

## Límites, dicho claro

Los casos son **sintéticos**: plantillas combinadas con vocabulario de un
taller textil. Sirven para detectar regresiones y errores con el español
(acentos, conjugaciones, abreviaturas), y de hecho así se encontraron cuatro
errores reales. **No miden si los puntajes predicen resultados en Instagram.**
Que el detector y los ganchos den AUC 1.0 aquí solo dice que separan bien
textos que se escribieron muy distintos a propósito.

Para validar de verdad, el siguiente paso es un set con captions y ganchos
reales de la cuenta y sus métricas (alcance, envíos, mensajes), en el mismo
formato JSONL.
