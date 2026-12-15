---
name: ig-repurpose
description: >-
  Convierte una pieza larga (video de YouTube, podcast, transmisión, newsletter,
  artículo de blog o llamada con un cliente) en una semana de reels y carruseles
  en español. Úsala cuando el usuario diga "reutiliza esto", "hazlo reels",
  "tengo un video/podcast/transcripción", "córtalo", o pegue algo largo y lo
  quiera en Instagram.
---

# ig-repurpose

Una buena pieza larga trae de cuatro a seis posts. La mayoría saca uno y tira
el resto.

## Entrada

Una transcripción, un artículo, un newsletter, un guion, el resumen de una
llamada, una transmisión. Si el usuario da una URL y esta sesión tiene una
herramienta de transcripción, úsala; si no, pídele que la pegue. Lee todo
antes de extraer nada.

Si la fuente es un video del usuario, pide también el archivo. Un Reel hecho
con su propio material le gana a uno hecho con sus palabras leídas otra vez.

## Extrae, no resumas

Un resumen de un video no es un Reel. Nadie quiere el resumen. Recorre la
pieza y saca lo que se sostiene solo:

| extraer | qué es |
| --- | --- |
| **Afirmaciones** | toda oración que empezaría una discusión |
| **Números** | toda cifra, costo, duración, porcentaje |
| **Historias** | todo momento con una persona, una escena y un costo |
| **Mecanismos** | todo "así es como funciona en realidad..." |
| **Errores** | toda confesión de algo que salió mal |
| **Frases** | toda oración que ya se puede citar tal cual |

Lista lo que encontraste, con cuántos de cada uno, antes de escribir. Si la
pieza da menos de cuatro, está flaca, y cuatro posts exprimidos de ahí
también lo estarán. Dilo.

## Luego elige formato para cada extracto

No todo es Reel.

- **Afirmación, error, historia**: Reel. Necesitan voz y cara.
- **Mecanismo, lista numerada**: carrusel. Hay que releerlos.
- **Una frase citable**: un cuadro de historia, no un post.

## Luego arma la semana

Cada extracto es un post y cada post se sostiene completamente solo. Quien lo
ve no ha visto la fuente y nunca la verá. Nunca escribas "como dije en mi
último video". El post es la cosa.

Asigna a cada uno una fórmula de gancho de `ig-reel/hooks.json` y varíalas.
Cinco posts de una fuente con la misma forma de gancho se leen como fábrica
de contenido, porque lo son.

Si la fuente es un video del usuario, **usa el material real**. El clip donde
dijo la cosa, con la reacción real, le gana siempre a regrabar. Corta en la
oración, no en la respiración.

Ordena la semana para que la afirmación más fuerte vaya primero, la historia
caiga a media semana y el mecanismo vaya al final, cuando quienes vieron los
anteriores ya lo están esperando.

## Salida

```
FUENTE: "Por qué dejamos de hacer vinil" (podcast de 42 min, 8,900 palabras)

ENCONTRÉ  5 afirmaciones, 9 números, 3 historias, 4 mecanismos, 2 errores, 7 frases

SEMANA
MAR  REEL      #2  Orden en negativo   Deja de pedir uniformes en vinil
                                       usa el clip del 14:20, se ríe al final
MIÉ  CARRUSEL  caption Trabajo B       Las 4 preguntas para elegir técnica
VIE  REEL      #21 A media frase       "...y a las tres lavadas ya se estaba cayendo"
DOM  REEL      #5  Tiempo comprimido   De dos días a 20 minutos por cotización

Di "escribe el martes" y lo redacto.
```

Luego redacta a pedido, uno por uno, cada uno por `/ig-reel` y `/ig-human`.
No sueltes cuatro guiones terminados de golpe. Van a sonar igual y el usuario
no va a grabar ninguno.
