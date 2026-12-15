---
name: ig-caption
description: >-
  Escribe el caption de Instagram en español (la línea que sobrevive al corte de
  "... más", el cuerpo, la única petición, los términos de búsqueda y hasta cinco
  hashtags) y revísalo antes de publicar. Úsala cuando el usuario diga "escribe
  el caption", "ponle texto a esto", "qué pongo en la descripción", tenga un
  reel o carrusel listo y le falte el texto, o pregunte por hashtags.
---

# ig-caption

En esta carpeta hay una herramienta y funciona:

```bash
python3 caption.py caption.txt
python3 caption.py caption.txt --keywords "uniformes empresariales,bordado de logos"
```

Imprime el caption como lo muestra el feed: los primeros 125 caracteres en un
recuadro y todo lo demás detrás del toque. Lee ese recuadro antes que
cualquier otra cosa que hayas escrito. Reconoce peticiones en español
("mándanos DM", "cotiza", "guárdalo", "comenta PRECIO") y en inglés, y no
distingue acentos en los términos de búsqueda.

## Primero, decide qué trabajo tiene este caption

Esta es la decisión que arruina captions cuando se salta.

**Trabajo A: el video ya los enganchó.** Un Reel trae su propio gancho en los
primeros dos segundos, hablado y en pantalla. El caption no es un segundo
gancho, y competir con el video es la forma de perder los dos. Su trabajo es
la petición, el contexto que le da sentido y las palabras que la gente busca.

**Trabajo B: el caption es el contenido.** Una foto, una imagen sola, una
portada de carrusel que abre un loop. Aquí la línea uno es el gancho y
funciona igual que el de un Reel: concreta, corta, y cortada en un
precipicio, no a media subordinada.

Pregunta cuál estás escribiendo. Si el usuario tiene un Reel con un gancho
fuerte, escribe el A y di por qué.

## La forma

```
Línea 1     125 caracteres visibles. Trabajo A: la petición, sin rodeos.
            Trabajo B: el gancho.
            Nunca un saludo, nunca un hashtag, nunca un emoji como primer
            carácter.
Cuerpo      párrafos cortos, una línea en blanco entre cada uno. De dos a
            seis. Aquí viven los términos de búsqueda.
Petición    una. Comenta una palabra, guárdalo, cotiza o mándanos DM. Una.
Hashtags    hasta cinco, en su propia línea al final, o ninguno.
```

El límite es de 2,200 caracteres y casi nada los necesita. Un caption que se
gana el toque y luego entrega 600 caracteres le gana a uno que entrega 1,800.

## Hashtags, con honestidad

Los hashtags ya no son una palanca de alcance. Según el autor original de
este paquete, **Instagram limitó los hashtags a cinco por publicación el 18
de diciembre de 2025** (antes eran treinta), con el mensaje de que "usar
menos hashtags (hasta 5) y más específicos" funciona mejor; y Adam Mosseri
había dicho en febrero de 2025 que los hashtags no aumentan el alcance y son
una etiqueta. Si algo de esto ya cambió cuando lo leas, manda lo que haga
Instagram.

Entonces: hasta cinco, específicos, como etiquetas de tema. Si el usuario
tiene un bloque de veinte guardado en sus notas, ese bloque ya es peso muerto
y el revisor lo va a reprobar.

`#viral`, `#parati`, `#fyp`, `#explore`, `#mexico`, `#emprendedores` no
describen nada. Quítalos.

## Los términos de búsqueda pesan más que los hashtags

La búsqueda de Instagram lee el texto del caption. Así que la frase con la
que el usuario quiere que lo encuentren va en el caption como la escribiría
una persona, dentro de una oración normal. "Uniformes bordados en Tláhuac"
como palabras en la línea tres, no "#uniformesbordadostlahuac" en un bloque
al final.

Pide dos o tres de esos términos y pásalos al revisor:

```bash
python3 caption.py borrador.txt --keywords "uniformes bordados,playeras personalizadas"
```

## Reglas

- **Sin enlaces en el caption.** No son clicables. Una URL en el texto es
  texto muerto que dice "no uso esta red". Bio o DM.
- **Una petición.** Dos peticiones valen lo mismo que ninguna. `caption.py`
  las cuenta.
- **La petición con palabra clave necesita una palabra que se pueda
  escribir.** Una palabra, sin espacios, sin emoji, y dila también en el
  video. `Comenta PRECIO` funciona. `Comenta "quiero la lista de precios"` no.
- **Escribe el primer comentario aparte** si hay un enlace. Dilo en el recibo.
- **Emoji como puntuación, no como decoración.** El revisor marca más de 4
  por cada 100 caracteres.
- **El texto alternativo vale 20 segundos.** En carruseles y fotos, escríbelo.
  Lo leen los lectores de pantalla y lo lee Instagram.

## El ciclo

1. Decide Trabajo A o B y di cuál.
2. Escribe el borrador.
3. Pásalo por `/ig-human`. Los captions son cortos, así que el relleno se
   nota más aquí que en cualquier otra parte del paquete.
4. Corre `caption.py` con los términos de búsqueda del usuario. Corrige cada
   FALLA. Decide cada OJO en voz alta, no en silencio.
5. Imprime el bloque listo para copiar y luego el recibo:

```
CAPTION LISTO
trabajo:    A, el reel trae el gancho
visible:    118 de 125 caracteres antes del corte
petición:   una, mándanos tu logo por DM
hashtags:   4
búsqueda:   "uniformes bordados" en la línea 3, "serigrafía" en la línea 5
revisor:    LISTO
```

No se publica nada. El usuario lo pega.
