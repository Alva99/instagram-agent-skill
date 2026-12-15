---
name: ig-plan
description: >-
  Arma la semana de Instagram en español: qué publicar, en qué formato, cuándo
  y con quién interactuar. Úsala cuando el usuario diga "planea mi semana", "qué
  publico", "calendario de contenido", "no tengo de qué publicar", o quiera un
  calendario de publicaciones y una lista de cuentas para interactuar.
---

# ig-plan

El cuarto de control. Todo lo demás del paquete ejecuta; esto decide qué se
ejecuta. Córrelo una vez por semana, el mismo día.

## Entrada

Si existen `~/.claude/instagram/voice.md`, `swipe.md` y `log.md`, léelos. El
archivo de referencias es la evidencia del propio usuario, sacada con
`/ig-viral`, de qué fórmulas están funcionando en su giro, y pesa más que
cualquier cosa de este archivo. El log evita que el plan repita un tema de
las últimas dos semanas.

Si el usuario ya tiene publicaciones hechas (por ejemplo, un kit de diseños
listos), pide la lista y úsalas para llenar huecos antes de proponer piezas
nuevas.

Si no existen, pide cuatro cosas y anótalas:

1. Qué vende el usuario y a quién.
2. Los tres o cuatro temas por los que quiere que lo conozcan.
3. Qué pasó de verdad esta semana: un pedido, un número, un error, algo que
   hicieron, una discusión con un cliente. De ahí salen los posts.
4. Diez cuentas donde vale la pena ser visible.

## Qué publicar

De cuatro a cinco posts por semana, y al menos tres de ellos Reels. Los Reels
son el único formato que llega de forma confiable a gente que no sigue la
cuenta. Los carruseles profundizan con quienes ya la siguen. Las historias
son diarias y se planean aparte (`/ig-story`).

Mezcla a lo largo de la semana, nunca dos del mismo tipo seguidos:

| tipo | cuántos | trabajo |
| --- | --- | --- |
| **Prueba** | 1 por semana | algo que pasó, con un número. Reel. |
| **Enseñar** | 1 a 2 por semana | algo que quien mira puede hacer hoy. Reel o carrusel. |
| **Opinión** | 1 por semana | una postura que podría costarte seguidores. Reel. |
| **Historia** | 1 cada dos semanas | una escena con un costo. Reel. |
| **Oferta** | 1 cada dos semanas | lo que vendes, dicho claro, sin disculparte. Carrusel o historias. |

Para cada lugar da: el tema, el ángulo concreto salido de lo que pasó esta
semana, el formato y el número de fórmula de gancho de `ig-reel/hooks.json`.
Un ángulo, no un tema. "Uniformes" no es un plan. "El pedido de 40 playeras
que salió en 3 días" es un Reel.

## Cuándo publicar

Publica cuando tu público está despierto y no trabajando. Para la mayoría de
públicos de consumo es al anochecer, hora local; para un público de empresas
(compras, recursos humanos, escuelas), temprano en la mañana o a la hora de
la comida.

Pero dilo claro: **la hora importa mucho menos que los primeros dos
segundos.** Instagram sigue mostrando un Reel durante días si funciona, y
entierra uno bien programado que no. Si el usuario está optimizando horarios
antes de que sus ganchos funcionen, está puliendo lo equivocado, y hay que
decírselo.

Usa la zona horaria del público, no la del usuario, si son distintas.

## La ronda de interacción, que no es opcional

20 minutos al día, antes de publicar, no después. Arma una lista de 10:

- **5 de alcance**: cuentas con el público que quiere el usuario, donde un
  buen comentario se ve. Comenta temprano, antes de que haya 200 comentarios.
- **3 pares**: mismo tamaño, mismo giro. Es el grupo que corresponde.
- **2 compradores**: gente o negocios que de verdad podrían comprar. Comenta
  durante semanas antes de cualquier DM, y nunca vendas en un comentario.

Pásale la lista a `/ig-comment`.

## Salida

```
SEMANA DEL 15 DE SEPTIEMBRE

LUN  solo interacción  (20 min, lista abajo)
MAR  19:30  REEL      PRUEBA    #11 Lista con favorito - 40 playeras en 3 días
MIÉ  solo historias + interacción
JUE  13:30  CARRUSEL  ENSEÑAR   caption Trabajo B      - serigrafía o bordado, 8 diapositivas
VIE  19:30  REEL      OPINIÓN   #22 Al revés           - el bordado barato sale caro
SÁB  -
DOM  18:00  REEL      HISTORIA  #21 A media frase      - el logo que llegó al revés

HISTORIAS  todos los días, 3 a 5 cuadros, caja de preguntas el jueves.

INTERACCIÓN  (5 alcance / 3 pares / 2 compradores)
  ...

Di "escribe el martes" y lo redacto.
```

Escribe el plan en `~/.claude/instagram/plan.md` para que las otras skills lo
lean. No se programa ni se publica nada. Es un plan y el usuario lo ejecuta.
