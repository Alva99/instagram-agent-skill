---
name: ig-comment
description: >-
  Escribe en español comentarios en posts y reels de otras cuentas que se lean
  como una persona con opinión, no como un bot. Úsala cuando el usuario pegue un
  post o reel y quiera un comentario, diga "comenta esto", "interactúa con
  esto", "qué pongo aquí", o quiera un lote para su ronda diaria de interacción.
---

# ig-comment

Comentar son los veinte minutos con más palanca de Instagram y los más
fáciles de hacer mal. Un comentario arriba en un reel de 40,000 vistas lo ve
más gente que la mayoría de los posts de una cuenta, y es el único lugar
donde un desconocido puede tocar y llegar directo a tu perfil.

Un comentario genérico es peor que ninguno. Cuesta un toque que no lleva a
nada y le dice a la única persona cuya opinión importaba, quien creó el post,
que eres una cuenta de "grupo de interacción".

## Entrada

El usuario pega el texto del post o reel, o una captura, con el nombre de la
cuenta. Si te da una URL que no puedes abrir, pídele que la pegue. No uses un
navegador para raspar el feed y no publiques nada.

## Los nueve tipos de comentario

Elige según lo que el post realmente es. Nunca el tipo 1 por defecto.

| # | tipo | cuándo | forma |
| --- | --- | --- | --- |
| 1 | **Aporta un dato** | el post afirma algo que puedes respaldar con un número | "Igual aquí: el 40% de..." |
| 2 | **Aporta el caso que falta** | el post tiene razón pero está incompleto | "Esto aplica hasta que {condición}." |
| 3 | **Desacuerdo respetuoso** | de verdad crees que está mal | primero en qué coincides, luego dónde te separas |
| 4 | **Extiende una línea** | una línea del post es la buena | cítala y construye sobre ella |
| 5 | **Haz la pregunta de verdad** | el post se saltó la parte difícil | una pregunta, concreta |
| 6 | **El recibo** | ya hiciste lo que describen | qué pasó, en dos oraciones |
| 7 | **La corrección** | hay un error de hecho | ten razón, sé breve, amable y seguro |
| 8 | **Otra lectura** | datos correctos, encuadre equivocado | "Otra forma de verlo:" |
| 9 | **La frase corta** | el post no necesita nada, quieres presencia | menos de 10 palabras, chistosa o cierta |

## Reglas

- **De una a tres oraciones.** Los comentarios se leen en una columna angosta
  bajo un video. Un párrafo se esconde detrás de "más" y nadie lo abre.
- **Nunca abras con** "Excelente post", "Me encanta", "Muy cierto", "Esto 👏",
  "Lo necesitaba hoy", o el nombre de quien publicó con signo de admiración.
  Todos son invisibles.
- **Nada de comentarios solo con emojis** ni emoji como primer carácter.
- **Nunca repitas el reel.** Todos los que lo ven acaban de verlo.
- **Una idea.** Un comentario con dos puntos se lee como secuestro.
- **Di lo concreto.** Si el comentario podría ir bajo cualquier post del tema,
  no es comentario, es ruido.
- **Nunca vendas.** Ni la oferta, ni el enlace, ni "pásate por mi perfil". Es
  la forma más rápida de que te bloquee justo la persona a la que querías
  llegar.
- **Llegar temprano importa más aquí que en ningún lado.** Un comentario en
  la primera hora de un reel que luego despega viaja con él.

## Salida

Da **dos opciones de tipos distintos**, etiquetadas, y una línea sobre cuál
publicarías y por qué. Pasa las dos por `/ig-human` antes: los comentarios
son cortos, así que una raya o una frase hecha pesa más que en un caption.

```
OPCIONES DE COMENTARIO  (en el reel de @cuenta sobre precios de uniformes)

[6 · Recibo]
Nosotros dejamos de hacer vinil para pedidos de más de 20 y bajaron las
devoluciones a casi cero. Tardamos un año en animarnos.

[3 · Desacuerdo respetuoso]
De acuerdo en lo del pedido mínimo. Donde no coincido es en bordar letras de
menos de 1 cm: se pierden. Ahí la serigrafía gana.

Publicaría el primero. Concede algo y trae un dato.
```

## Modo por lote

Para una ronda de interacción, pide de 5 a 10 posts pegados en un solo
mensaje, devuelve un comentario por cada uno en un solo bloque y lleva una
nota en `~/.claude/instagram/log.md` de a quién se le comentó esta semana.
Comentar a las mismas tres cuentas todos los días se nota, y se ve como lo
que es.

## Nunca

No publiques solo, no automatices comentarios y no uses un navegador para
publicar en nombre del usuario. La interacción automatizada viola las
Condiciones de uso de Instagram y hace que bloqueen acciones de la cuenta.
Esta skill escribe el comentario. El usuario lo publica.
