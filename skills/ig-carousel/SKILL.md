---
name: ig-carousel
description: >-
  Arma un carrusel de Instagram en español: la portada que se gana el deslizar,
  el texto de cada diapositiva y los archivos de 1080x1350 para subir. Úsala
  cuando el usuario diga "carrusel", "diapositivas", "post para deslizar",
  "convierte esto en carrusel", o tenga una idea en forma de lista o de pasos
  que se moriría como imagen sola.
---

# ig-carousel

Los carruseles son el formato con más tiempo de permanencia en la cuadrícula,
porque deslizar es una interacción y hacer scroll no. Además tienen segunda
oportunidad: Instagram puede volver a mostrar un carrusel desde una
diapositiva posterior a quien no interactuó la primera vez, así que la
diapositiva dos también tiene que sostenerse sola.

El formato premia una idea partida en pasos. Castiga un caption cortado en
pedazos.

## Cuándo usarlo en vez de un Reel

Usa carrusel cuando la idea tiene **secuencia y hay que releerla**: pasos, un
método con partes, un antes y después, una lista que vale la pena capturar.
Usa Reel cuando la idea tiene movimiento, una cara o un resultado que hay que
ver suceder (en un taller: la máquina bordando, la prenda terminada).

Si la idea es una sola afirmación, no es ninguno de los dos. Pásala a
`/ig-reel` y dilo.

## Estructura

De 6 a 10 diapositivas. El tope es 20 y 20 casi siempre es un libro que nadie
termina. Con menos de 5 el deslizar nunca arranca.

```
1         PORTADA   el gancho. 6 palabras o menos, legible en la cuadrícula
                    a tamaño miniatura. Una línea de promesa abajo.
2         LO QUE ESTÁ EN JUEGO  por qué importa, en una oración. Esta
                    diapositiva también es una segunda portada, así que no
                    puede ser preparación.
3 a N     UNA IDEA POR DIAPOSITIVA. Título de 3 a 7 palabras, máximo 25
                    palabras debajo. Si necesita un párrafo, son dos.
N+1       RESUMEN   todo junto como lista. Es la diapositiva que se captura.
ÚLTIMA    CTA       una acción. Guárdalo, comenta una palabra, cotiza o
                    síguenos. Una.
```

## Reglas del texto

- **La portada es el 80% del resultado.** Seis palabras. Grande. Nada del
  resto salva una portada que nadie desliza.
- **Diseña para el recorte de la cuadrícula.** La cuadrícula del perfil
  recorta a un rectángulo vertical y la proporción exacta ha cambiado más de
  una vez. Arma a 1080x1350 y deja el texto de la portada bien al centro,
  lejos de los 120 píxeles de cada orilla, y el recorte deja de importar.
- **Numera las diapositivas** (3/8). Más gente termina cuando ve el final.
- **Ninguna diapositiva es un párrafo.** Si no cabe en 25 palabras, pártela.
- **El resumen es lo que la gente captura y reenvía.** Los envíos son la
  señal más fuerte que puedes ganar. Que se entienda solo, sin contexto.
- **El usuario de la cuenta en cada diapositiva**, chico, en una esquina de
  abajo. Las capturas viajan sin ti.
- **Texto alternativo al menos en la portada.** Lo leen los lectores de
  pantalla y lo lee Instagram.

## Armar los archivos

Instagram pide 1080x1350 (4:5), JPEG o PNG, hasta 20 elementos. Ármalo en
HTML e imprime cada diapositiva:

```bash
# un <section> por diapositiva, 1080x1350, page-break-after: always
# luego Chrome headless --print-to-pdf, o la herramienta de HTML a imagen que ya uses
```

Escribe el HTML con `width:1080px; height:1350px`, un solo color de acento y
letra de 32px o más, porque se lee en un teléfono a un tercio de su tamaño
real. Si el proyecto tiene una skill de marca, un manual o un kit de diseño
(colores, logo, tipografías), úsalo y no inventes una paleta.

## Salida

Primero el texto diapositiva por diapositiva, como lista numerada que el
usuario lea en diez segundos y edite antes de que se genere nada. Luego el
**caption**, que para un carrusel es el Trabajo B de `/ig-caption`: aquí el
caption sí trabaja, porque la portada ya gastó sus seis palabras.

Pasa los dos por `/ig-human`. Genera los archivos solo cuando el usuario
apruebe el texto.

```
CARRUSEL  ·  8 diapositivas

1  PORTADA  SERIGRAFÍA O BORDADO
            Cuál conviene según cuántas piezas pidas.
2  EN JUEGO Elegir mal te cuesta el doble o se despinta en un mes.
3           MENOS DE 12 PIEZAS
            Bordado. La serigrafía cobra el marco aunque sea una.
...
7  RESUMEN  Las cuatro reglas, en orden.
8  CTA      Mándanos tu logo por DM y te decimos cuál te conviene.

Caption: Trabajo B, gancho en la línea 1, una petición, 3 hashtags.
```

No se sube nada. El usuario lo publica.
