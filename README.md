# Skill de agente para Instagram, en español

Trece skills de Claude para llevar una cuenta de Instagram, adaptadas al
español. Gratis, MIT, sin registro, sin API key, sin nada que conectar.

Esta es una adaptación al español del paquete
[instagram-agent-skill](https://github.com/Jakeschincariol/instagram-agent-skill)
de Jake Schincariol. Las skills piden y escriben en español, y los cinco
scripts entienden texto en español (acentos, ñ, ¿ ¡, abreviaturas como "Co."
o "Lic."). El README original está en [`README.en.md`](README.en.md) y los
datos en inglés siguen disponibles (`slop.en.json`, `hooks.en.json`,
`rubric.en.json`, `voice.en.md`).

Una escribe tus Reels con 26 fórmulas de gancho y califica el gancho antes de
que gastes una toma. Otra busca los reels que de verdad funcionan en tu giro y
los ordena por cuánto superaron a su propia cuenta. Otra escribe el caption y
te enseña exactamente lo que se ve antes del "... más". Otra califica tu
perfil sobre 100 y reescribe lo que pierde puntos. Otra planea la semana.

Y una es el humanizador, que es lo que hace usables a las demás. Quita las
rayas, las muletillas de folleto y los caracteres invisibles de un borrador,
y luego lo califica con un panel de cinco revisiones antes de que lo veas.

**No se publica nada hasta que digas que sí.** Estas skills escriben. Tú
publicas.

## Instalación

Pégale esto a Claude:

```
https://github.com/Alva99/instagram-agent-skill

Instala esta skill y confirma que /ig-reel funciona.
```

O a mano, en Claude Code:

```bash
git clone https://github.com/Alva99/instagram-agent-skill.git
cp -r instagram-agent-skill/skills/ig-* ~/.claude/skills/
```

O como plugin:

```
/plugin marketplace add Alva99/instagram-agent-skill
/plugin install instagram-agent
```

Para un solo proyecto en vez de global, copia las mismas carpetas al
`.claude/skills/` de tu repo. ¿Sin Claude Code? Pega cualquier `SKILL.md` al
inicio de un chat y funciona como modo. Pierdes los cinco scripts, que son
casi todo el chiste de `/ig-reel` y `/ig-human`, pero lo demás funciona.

Luego dedica diez minutos a `templates/voice.md`. Cópialo a
`~/.claude/instagram/voice.md` y llénalo, o mándale a Claude tres de tus
reels y dile "escribe mi voice.md con esto". Todas las skills leen ese
archivo. Ahí defines también si hablas de tú o de usted y de qué país es tu
español.

## Las trece

| comando | qué hace |
| --- | --- |
| `/ig-reel` | Una idea a un Reel. Tres ganchos de [26 fórmulas](skills/ig-reel/hooks.json), calificados; luego el guion, el texto en pantalla y una hoja de tiempos. |
| `/ig-viral` | Busca lo que funciona en tu giro, lo ordena por múltiplo sobre la mediana de cada cuenta, nombra la fórmula y escribe el archivo de referencias. |
| `/ig-caption` | El caption, revisado. Te enseña los 125 caracteres que muestra el feed antes del toque. |
| `/ig-carousel` | Carruseles. La portada que se gana el deslizar, el texto de cada diapositiva y los archivos de 1080x1350. |
| `/ig-story` | La secuencia diaria de historias, qué sticker hace qué trabajo, y el embudo al DM que empieza cuando ellos se mueven primero. |
| `/ig-profile` | Califica tu perfil con una [rúbrica de 12 partes](skills/ig-profile/rubric.json) sobre 100 y reescribe en orden de prioridad. |
| `/ig-plan` | La semana. Qué publicar, en qué formato, cuándo, y las 10 cuentas con las que interactuar. |
| `/ig-human` | El humanizador. Dos scripts que de verdad corren. |
| `/ig-comment` | Comentarios en posts de otros. Nueve tipos, elegidos según lo que el post es. Nunca "🔥🔥🔥". |
| `/ig-reply` | Los comentarios de tus propios posts. Los clasifica en palabra clave / cliente / fondo / pregunta / apoyo / ruido y responde en ese orden. |
| `/ig-dm` | La entrega por palabra clave, el primer mensaje, la propuesta de colaboración y los dos seguimientos. Dos. |
| `/ig-repurpose` | Un video, podcast o newsletter convertido en una semana de reels y carruseles que se sostienen solos. |
| `/ig-audit` | Análisis de lo que ya publicaste. Ordena por múltiplo y por envíos por alcance, no por vistas. |

## Los cinco scripts

Sin dependencias, sin red, no se sube nada. Corren en tu máquina, sobre tu
texto. Su salida está en español.

### Ganchos

```bash
python3 hookscore.py ganchos.txt             # ordena tus opciones
python3 beats.py guion.txt --target 30       # mídelo antes de grabar
```

```
RANKING DE GANCHOS
==============================================================================
->  85.8 FUERTE  Deja de pagar $90 por playera bordada
        más débil: CONCRECIÓN (75)
    81.4 FUERTE  Nadie te dice que el vinil se cae a las 20 lavadas
        más débil: TENSIÓN (70)
    50.6 OK      40 playeras bordadas en 3 días para un equipo de Tláhuac
        más débil: TENSIÓN (20)
     5.4 FLOJO   Hola a todos, hoy les quiero platicar de uniformes
        más débil: AL FRENTE (0)
        descalifica: Saludo. Nadie entró al feed para que lo saludaran.
```

`beats.py` estima cuánto tarda en decirse cada línea (160 palabras por minuto
por defecto), las acomoda en códigos de tiempo y marca las cuatro cosas que
matan un Reel en la edición: un gancho de más de tres segundos, una toma tan
larga que la gente se va, una racha de líneas sin nada concreto y la falta de
loop con la primera línea.

```
HOJA DE TIEMPOS  ·  77 palabras  ·  ~28.9s a 160 ppm  ·  meta 30s
========================================================================
  0:00.0   2.2s  GANCHO     40 playeras bordadas en 3 días.
  0:02.2   6.4s             Un equipo de futbol de Tláhuac nos pidió número y apodo...
                            ^ 6.4s en una sola toma
  ...
  0:23.6   5.2s  CTA        Mándanos tu logo por DM y te decimos en cuántos días...
------------------------------------------------------------------------
  - Hace loop: la última toma repite "días, playeras" del gancho.
  - El largo va en la meta (28.9s contra 30.0s).
```

### El caption

```bash
python3 caption.py caption.txt --keywords "uniformes,serigrafía"
```

```
  LO QUE SE VE EN EL FEED
  +------------------------------------------------------+
  | La semana pasada nos llegó un pedido raro: 40        |
  | playeras para un equipo de futbol de Tláhuac, con    |
  | número y apodo en la espalda.                        |
  +--------------------------------------------- ... más +

  OK    LARGO             526 / 2200 caracteres
  OJO   PRIMERA LÍNEA     143 caracteres, así que se corta en 125 a media idea.
  OK    GANCHO CONCRETO   2 número(s) o nombre(s) en la ventana visible
  OK    HASHTAGS          4 hashtag(s): #uniformes #serigrafia #bordado #tlahuac
  OK    UNA PETICIÓN      un llamado a la acción: mándanos DM
  OK    BÚSQUEDA          2/2 presentes, 0 en la ventana visible
```

Reconoce llamados a la acción en español ("mándanos DM", "cotiza",
"guárdalo", "comenta PRECIO", "link en bio") e inglés, marca hashtags
genéricos (`#parati`, `#mexico`, `#emprendedores`) y aplica el tope de cinco
hashtags por publicación.

### El humanizador

```bash
python3 humanize.py borrador.txt --report     # límpialo y muestra cada cambio
python3 detect.py borrador.txt                 # califícalo, cinco revisiones
python3 detect.py antes.txt despues.txt        # demuestra la diferencia
```

**Lo que sale solo:** caracteres invisibles, tipografía (raya a coma,
comillas curvas a rectas; ¿ ¡ « » no se tocan) y 167 muletillas en español
con reemplazo llano: "en el mundo actual", "juega un papel fundamental",
"llevar al siguiente nivel", "soluciones integrales", "nos enorgullece", más
el bloque de Instagram ("deja de hacer scroll", "síguenos para más",
"etiqueta a alguien que necesite esto"). Vive en
[`slop.json`](skills/ig-human/slop.json) y está hecho para editarse.

**Lo que se marca en vez de corregirse:** "No es solo X, es Y", "No solo X,
sino también Y", tríadas, "¿El resultado?", "¿Alguna vez te has
preguntado...?", aperturas de folleto ("Descubre..."), listas con emojis
como viñetas, muros de hashtags y carnada de seguir o etiquetar.

Con un caption de folleto escrito a propósito para que suene a IA:

```
  PUNTAJE HUMANO  #########...............  37.9   MARCADO
```

Después de `humanize.py`, con las estructuras marcadas todavía sin
reescribir:

```
  37.9 MARCADO  ->  60.6 REVISAR   (+22.7)
```

Un caption real del taller, escrito por una persona, saca 94.9 PASA.

### El archivo de referencias

```bash
python3 swipe.py capturados.tsv --out ~/.claude/instagram/swipe.md
```

Ordena por múltiplo sobre la mediana de cada cuenta, no por vistas, nombra
la fórmula de gancho y dice qué separa al tercio de arriba del de abajo.
Acepta encabezados en español (`cuenta seguidores mediana vistas gancho`).

## Qué cambió respecto al original

- Las 13 `SKILL.md`, la plantilla `voice.md`, la rúbrica de perfil y las 26
  fórmulas de gancho están en español, con ejemplos en español y `match`
  escritos para cómo se habla en español. Los originales siguen como
  `*.en.*`.
- `slop.json` es un léxico nuevo en español (167 términos, 18 estructuras).
- `detect.py` detecta el idioma. En español la revisión de VOZ ya no busca
  contracciones del inglés: cuenta persona gramatical ("bordamos",
  "mándanos", tú, nos) y preguntas o exclamaciones al lector. Antes, un
  caption humano en español salía MARCADO.
- `humanize.py` ya no pone mayúscula después de abreviaturas ("Hata & Co.
  bordamos" quedaba "Co. Bordamos") y limpia los ¿? ¡! que quedan huérfanos.
- Todos los scripts cuentan bien palabras con acentos y ñ (antes "Tláhuac"
  contaba como dos palabras) y aceptan hashtags con acento.

## Pruebas

`tests/` trae un set de 1000 casos sintéticos en español y un corredor sin
dependencias:

```bash
python3 tests/correr.py
```

Detalle y límites en [`tests/README.md`](tests/README.md).

## La letra chica, que es la parte honesta

**Estas skills no publican en Instagram.** Existe una API oficial de
publicación para cuentas profesionales, y requiere una app de desarrollador
de Meta, una página vinculada, un token de larga duración y revisión de la
app, que no es algo que una skill pueda darte. Todo lo demás que la gente usa
para automatizar publicaciones, comentarios, follows o DMs es automatización
del navegador o una herramienta de terceros, y las dos violan las
[Condiciones de uso de Instagram](https://help.instagram.com/581066165581870)
y hacen que bloqueen acciones de la cuenta. Por eso cada skill termina igual:
un bloque listo para copiar, y tú lo publicas.

La excepción son las respuestas automáticas por palabra clave en DM, que
Instagram permite con sus propias herramientas y socios aprobados, y que solo
se disparan después de que alguien comenta. `/ig-dm` dice dónde está la línea.

**`/ig-viral` lee, no raspa.** Diez cuentas, una docena de reels cada una, a
velocidad humana, contigo manejando tu propio navegador. Nunca pide tu
contraseña y nunca inicia sesión por ti.

**Las cinco revisiones son heurísticas locales, no APIs de detectores.** No
son GPTZero, Originality, Copyleaks, Winston ni Turnitin, no los llaman y no
pueden prometer su veredicto. En español, los umbrales se ajustaron con pocos
ejemplos: tómalos como guía.

**El calificador de ganchos no predice ganadores.** El autor original lo
probó con 74 ganchos reales en inglés: separa bien un gancho real de uno
malo a propósito (AUC 0.83), pero casi no distingue los éxitos de un creador
de sus fracasos (AUC 0.56, donde 0.50 es un volado). Esa medición no se ha
repetido en español. Úsalo para descartar ganchos flojos y confía en tu
gráfica de retención.

**Nada aquí inventa.** Ni métricas, ni clientes, ni resultados a tu nombre.
Si un borrador necesita un número que no diste, regresa con `{{tu número}}`
y una marca. Los ejemplos de este README y de las skills son ilustrativos.

**Los números de la plataforma caducan.** El tope de cinco hashtags lo
reporta el autor original (diciembre de 2025). Si algo de aquí contradice lo
que hace Instagram cuando lo leas, Instagram tiene razón.

## Archivos

```
skills/ig-reel/hooks.json          26 fórmulas de gancho en español (hooks.en.json: inglés)
skills/ig-reel/hookscore.py        el panel de cinco propiedades del gancho
skills/ig-reel/beats.py            del guion a la hoja de tiempos
skills/ig-caption/caption.py       la vista previa del corte y el revisor de captions
skills/ig-human/slop.json          el léxico en español: 167 términos, 18 invisibles, 18 estructuras
skills/ig-human/slop.en.json       el léxico original en inglés
skills/ig-human/humanize.py        las tres pasadas de limpieza
skills/ig-human/detect.py          el panel de cinco revisiones (detecta idioma)
skills/ig-viral/swipe.py           ranking por múltiplo y clasificación de fórmulas
skills/ig-profile/rubric.json      la calificación de perfil sobre 100 (rubric.en.json: inglés)
templates/voice.md                 tu perfil de voz. Llénalo primero. (voice.en.md: inglés)
```

## Créditos

Paquete original de Jake Schincariol, [opusjake.ai](https://opusjake.ai):
[instagram-agent-skill](https://github.com/Jakeschincariol/instagram-agent-skill).
Adaptación al español en este fork.

## Licencia

MIT, igual que el original. Ver [`LICENSE`](LICENSE).
