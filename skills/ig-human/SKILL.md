---
name: ig-human
description: >-
  Quita la huella de máquina de cualquier borrador en español (rayas, muletillas
  de IA, caracteres invisibles) y califícalo con un panel de cinco revisiones
  antes de publicarlo. Úsala cuando un texto tenga que sonar humano, cuando el
  usuario diga "humanízalo", "¿esto suena a IA?", "quita las rayas", "suena a
  ChatGPT", o antes de enseñarle cualquier caption, guion, comentario, respuesta
  o DM.
---

# ig-human

En esta carpeta hay dos herramientas y las dos funcionan. Úsalas. Esto no se
hace a ojo.

```bash
python3 humanize.py borrador.txt --report       # límpialo y muestra qué cambió
python3 detect.py borrador.txt                  # califícalo, cinco revisiones
python3 detect.py antes.txt despues.txt         # demuestra la diferencia
```

Las dos leen `slop.json`: 167 palabras y frases de relleno en español con su
reemplazo llano, 18 clases de caracteres invisibles, 11 sustituciones
tipográficas y 18 estructuras delatoras. El último bloque de cada lista es
propio de Instagram: el vocabulario que solo sale en captions y voces en off
("deja de hacer scroll", "síguenos para más", "etiqueta a alguien que
necesite esto"). Está hecho para editarse: si el usuario usa siempre una
palabra que el léxico quita, sácala del archivo.

Para textos en inglés, el léxico original sigue ahí:
`--lexicon slop.en.json`. `detect.py` detecta el idioma solo (o fuérzalo con
`--lang es|en`).

## Por qué importa más en Instagram de lo que parece

Los captions son cortos y los guiones se dicen en voz alta. Una línea que
suena escrita pesa más en un caption de 600 caracteres que en un ensayo, y
una voz en off que nadie diría de forma natural se nota en la primera toma.
Lo que delata aquí no es un detector marcando el post. Es una persona que
pasa de largo porque aquello suena a folleto, o alguien que se traba con su
propio guion.

## Lo que se corrige solo

**1. Caracteres invisibles.** Espacios de ancho cero, unidores, guiones
suaves, BOM, caracteres de etiqueta Unicode, separadores invisibles, espacios
duros y finos. Un teclado no los produce. Sobreviven al copiar y pegar, no se
ven en ningún editor y son lo más mecánico de un texto generado.
`humanize.py` los borra todos, incluido cualquier carácter de formato que no
tenga en su lista.

**2. Tipografía.** Raya a coma, semiraya a guion, comillas curvas a rectas,
puntos suspensivos a tres puntos, viñeta a guion. Los signos de apertura
**¿ ¡** y las comillas latinas **«»** no se tocan. La raya es la que importa:
en español es correcta en diálogos e incisos, pero en un caption de Instagram
es de las señales más claras de texto generado. Si el usuario la usa de
verdad, sácala del léxico.

**3. El léxico de relleno.** "en el mundo actual", "juega un papel
fundamental", "llevar al siguiente nivel", "soluciones integrales", "calidad
excepcional", "nos enorgullece", "sin lugar a dudas", "cabe destacar", más el
bloque de Instagram. Cada uno se cambia por algo llano o se borra,
conservando mayúsculas y sin tocar enlaces. Las abreviaturas ("Hata & Co.",
"Lic.", "S.A.") no se toman como fin de oración.

## Lo que NO se corrige solo

Las estructuras se **marcan, no se reescriben**, porque cambiar la forma de
una oración requiere criterio:

- "No es solo X, es Y" y "No solo X, sino también Y"
- "No se trata de X. Se trata de Y."
- Tríadas (regla de tres)
- Preguntas retóricas de una línea: "¿El resultado?"
- "¿Alguna vez te has preguntado...?" / "¿Sabías que...?"
- Aperturas de folleto: "Descubre...", "Sumérgete..."
- El preámbulo de video: "en este video te voy a enseñar"
- Listas con emojis como viñetas
- Tres o más palabras gritadas seguidas
- Muros de hashtags
- Carnada por reflejo: "síguenos para más", "etiqueta a alguien", "dale like si"

Esa lista es tu trabajo. Reescribe a mano cada línea marcada, conservando el
sentido, y vuelve a correr `detect.py`. Esta es la parte que mueve el puntaje
de REVISAR a PASA, y es la que un script no puede hacer.

## Las cinco revisiones

`detect.py` califica cinco señales de 0 a 100; más alto es más humano:

| revisión | qué mide | cómo se ve la máquina |
| --- | --- | --- |
| VARIACIÓN | variación en el largo de las oraciones | todas las oraciones iguales |
| CONCRECIÓN | números, nombres y cosas concretas por cada 100 palabras | sustantivos abstractos, sin cifras |
| RELLENO | muletillas del léxico por cada 100 palabras | vocabulario de folleto |
| HUELLA | invisibles, rayas, comillas curvas por cada 1,000 caracteres | tipografía perfecta |
| VOZ | persona gramatical, preguntas al lector, estructuras delatoras | nadie le habla a nadie, revelaciones montadas |

En español, VOZ no busca contracciones (el inglés sí): cuenta pronombres y
posesivos (yo, tú, nos, tu, nuestro), verbos en primera del plural
("bordamos", "entregamos"), imperativos con pronombre ("mándanos",
"cuéntame") y preguntas o exclamaciones con ¿ ¡.

El veredicto pondera el promedio al 60% y la **revisión más débil** al 40%,
porque basta una señal. PASA necesita 70 o más en total y ninguna revisión
debajo de 55.

## Dilo con honestidad

Son cinco heurísticas locales basadas en las señales en las que se fijan los
detectores públicos. Corren en la máquina del usuario y no se sube nada.
**No** son GPTZero, Originality, Copyleaks, Winston ni Turnitin, no llaman a
esas APIs y no pueden prometer su veredicto. Corregir lo que miden suele
mover esos números, porque miden lo mismo en el fondo. Esa es la promesa. No
hagas una más grande en nombre del usuario y no le digas que su texto es
indetectable. Los umbrales se calibraron originalmente con texto en inglés y
se ajustaron con pocos ejemplos en español: tómalos como guía, no como
sentencia.

## Orden de trabajo

1. `humanize.py borrador.txt -o limpio.txt --report`
2. Lee las estructuras marcadas. Reescribe tú esas líneas.
3. `detect.py borrador.txt limpio.txt` para mostrar el antes y el después.
4. Si el veredicto no es PASA, corrige la revisión más débil que indica la
   salida y repite. Dos vueltas es normal. Cinco significa que el borrador se
   escribió con fórmula, y la solución es otro borrador, no más pasadas.
5. Enséñale al usuario el texto limpio y el puntaje. Nunca el puntaje solo.
