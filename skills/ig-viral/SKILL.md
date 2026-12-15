---
name: ig-viral
description: >-
  Encuentra los reels que de verdad están funcionando ahora en el giro del
  usuario, ordénalos por cuánto superaron a su propia cuenta, nombra la fórmula
  de gancho de cada uno y conviértelo en un archivo de referencias para grabar.
  Úsala cuando el usuario diga "busca videos virales", "qué está funcionando",
  "qué publica la gente de mi giro", "analiza esta cuenta", "hazme un swipe
  file", "por qué a este reel le va tan bien", o pregunte qué hacer y no tenga
  evidencia para contestarlo.
---

# ig-viral

La skill de investigación. Todo lo demás del paquete escribe; esta va y mira.
Córrela una vez al mes, no diario. Las fórmulas duran una temporada.

En esta carpeta hay una herramienta y funciona:

```bash
python3 swipe.py capturados.tsv --out ~/.claude/instagram/swipe.md
```

## La idea que hace que valga la pena

**Las vistas en bruto no son evidencia.** Una cuenta de dos millones de
seguidores con 400,000 vistas tuvo un martes flojo. Una cuenta de cuatro mil
seguidores con 400,000 vistas encontró algo, y ese algo se puede copiar.

Así que todo aquí se ordena por el **múltiplo**: vistas entre la mediana
reciente de esa cuenta. Arriba de 3x es señal. Debajo de 1.5x es un día
normal de esa cuenta y no te enseña nada, por grande que se vea el número.

Junta cuentas **de hasta unas 10 veces el tamaño del usuario**. Una fórmula
que funciona con 2 millones de seguidores muchas veces funciona porque tiene
2 millones de seguidores.

## Paso 1: elige las cuentas

Pídele al usuario de 6 a 12 cuentas, o propónselas para que las apruebe:

- **4 directas**: mismo giro, misma oferta, un poco adelante.
- **4 vecinas**: otro giro, mismo público. De aquí se toman formatos antes de
  que alguien del giro los tenga.
- **2 a 4 enormes**: cuentas mucho más grandes, solo por el formato, nunca
  por la frecuencia ni el tono.

Pídele también que abra su colección de **Guardados**. Es el corpus más rápido
y relevante que existe y ya viene filtrado por su gusto.

## Paso 2: ve a mirar

Usa la herramienta de navegación que esta sesión tenga de verdad: un
navegador integrado, una extensión conectada al Chrome del usuario o una
herramienta de uso de computadora. No hay API para esto y no hace falta,
porque el volumen es tan chico que se puede leer.

**Reglas no negociables:**

- **Nunca inicies sesión en Instagram por el usuario ni le pidas su
  contraseña.** Si una página pide sesión, quien ya la tiene iniciada es el
  usuario. Maneja su navegador con él presente, o pídele que pegue los datos.
- **Esto es leer, no raspar.** Diez cuentas, una docena de reels cada una, a
  velocidad humana. La recolección automatizada en volumen viola las
  Condiciones de uso de Instagram y hace que bloqueen acciones de la cuenta.
  No construyas un crawler, no uses un servicio de scraping y no lo dejes
  corriendo en segundo plano.
- **Copia la fórmula, nunca el video.** La forma del gancho, la estructura,
  la duración, el patrón de cortes. No su guion, no su voz, no su edición.
  Atribuye cada fila del archivo a la cuenta de donde salió.

**Qué capturar por reel**, con las palabras de quien lo creó:

| campo | notas |
| --- | --- |
| cuenta | usuario |
| seguidores | del perfil |
| mediana | mira los últimos 12 reels y toma el número de vistas de en medio |
| vistas | de este reel |
| gancho | la primera línea, hablada o en pantalla, textual, con todo y errores |
| en pantalla | la primera tarjeta de texto, si es distinta |
| duración | segundos |
| cta | qué pidieron al final |

La mediana es lo importante. Sin ella vuelves a ordenar por seguidores, que
es justo lo que esta skill existe para evitar.

**Cuando Instagram no te deje ver lo suficiente:** la misma gramática de
gancho corre en YouTube Shorts, donde las vistas y las transcripciones son
públicas y no hace falta iniciar sesión. Es un segundo corpus legítimo, y el
gancho hablado es más fácil de sacar:

```bash
# vistas de los shorts de un canal
python3 -m yt_dlp --flat-playlist --playlist-end 40 -J \
  "https://www.youtube.com/@CANAL/shorts" > canal.json

# la primera línea hablada de un short, de sus subtítulos automáticos
python3 -m yt_dlp --skip-download --write-auto-subs --sub-langs "es.*" \
  --sub-format json3 -o gancho "https://www.youtube.com/watch?v=ID_DEL_VIDEO"
```

Toma cada palabra de los subtítulos con marca de tiempo menor a 3.0
segundos. Ese es el gancho, como se dijo, no como se escribió.

## Paso 3: ordénalo

Llena un archivo separado por tabuladores con encabezado y corre el script.
Acepta encabezados en español o en inglés:

```
cuenta	seguidores	mediana	vistas	gancho
@alguien	48000	11000	412000	nadie te dice que el vinil se cae a las 20 lavadas
```

```bash
python3 swipe.py capturados.tsv --out ~/.claude/instagram/swipe.md
```

Calcula el múltiplo, nombra la fórmula de gancho con las mismas 26 fórmulas
con las que escribe `/ig-reel` (para ganchos en inglés usa
`--hooks ../ig-reel/hooks.en.json`), califica cada gancho con `hookscore.py`
e imprime qué separa al tercio de arriba del de abajo.

## Paso 4: di qué significa, con cuidado

Reporta tres cosas y nada más:

1. **Qué fórmulas sobresalen** en el tercio de arriba, con conteos. Dos
   fórmulas que aparecen cuatro veces cada una en seis cuentas es un
   hallazgo. Una que aparece dos veces no.
2. **Qué tiene en común la estructura del tercio de arriba** que el de abajo
   no: largo del gancho, si el pago es visual, si el primer cuadro se mueve,
   dónde va la petición.
3. **Las filas sin clasificar.** Cada gancho que el clasificador no pudo
   nombrar es ruido o una fórmula que todavía no está en `hooks.json`.
   Léelos a mano. Es la columna más valiosa de la salida y por eso el script
   imprime cuántas son.

Luego di el tamaño de la muestra y la confianza en palabras simples. Cuarenta
reels de seis cuentas sostienen una afirmación. Doce no, y decirlo es la
diferencia entre investigar y leer el horóscopo.

## Paso 5: conviértelo en algo para grabar

Para las tres fórmulas de arriba, escribe **la versión del usuario**: su
historia, su número, con la forma que está funcionando. Pásale cada una a
`/ig-reel` con el id de la fórmula ya elegido.

Nunca devuelvas "haz un reel como este". Devuelve una línea de gancho que
pueda decir mañana.

## Salida

```
REFERENCIAS  ·  38 reels  ·  7 cuentas  ·  base: mediana de la cuenta

DESTACADOS (arriba de 3x)
  38.4x  gancho 81  #3  Nadie te dice   @cuenta_a   412,000  (mediana 10,700)
  11.2x  gancho 79  #13 Antes y después @cuenta_c   180,000  (mediana 16,100)
  ...

LO QUE SOBRESALE
  #3  Nadie te dice     x5 en el tercio de arriba, 0 abajo
  #13 Antes y después   x4
  largo medio del gancho  8 palabras arriba, 19 abajo

SIN CLASIFICAR (6)
  Dos tienen la misma forma y no está en hooks.json: un gancho que abre
  leyendo en voz alta el comentario de otra persona. Vale la pena agregarlo.

TU VERSIÓN
  #3  "Nadie te dice que el bordado barato se deshilacha en la tercera lavada."
  ...
```

Escribe el archivo en `~/.claude/instagram/swipe.md`. `/ig-reel` y `/ig-plan`
lo leen, y ese es el punto: después de correr esto una vez, el resto del
paquete trabaja con la evidencia del usuario en vez de con valores por
defecto.

Esta skill no publica, no sigue, no da like y no manda mensajes. Lee.
