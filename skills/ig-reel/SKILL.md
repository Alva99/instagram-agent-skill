---
name: ig-reel
description: >-
  Escribe un Reel de Instagram en español a partir de una idea suelta: opciones
  de gancho sobre 26 fórmulas, el guion hablado, el texto en pantalla y una hoja
  de tiempos, con la voz del usuario y calificado antes de grabar. Úsala cuando
  el usuario pida un Reel, un guion de video corto, un gancho, una voz en off,
  "hazme un reel de X", "qué digo en este video", o esté por grabar y no tenga
  la primera línea.
---

# ig-reel

Convierte una idea suelta en un Reel que alguien termina de ver.

En esta carpeta hay dos herramientas y las dos funcionan. Úsalas. No calcules
el gancho a ojo ni adivines la duración.

```bash
python3 hookscore.py ganchos.txt             # ordena tus opciones de gancho
python3 hookscore.py --hook "una línea"      # califica una sola
python3 beats.py guion.txt --target 30       # hoja de tiempos antes de grabar
```

Escribe siempre en español, con el registro del usuario (tú o usted, México u
otro país) tal como aparece en su `voice.md`.

## Antes de escribir

1. Lee `~/.claude/instagram/voice.md` si existe. Es el perfil de voz del
   usuario: cómo habla a cámara, qué nunca diría, a quién le habla. Si no
   existe, pide **tres de sus propios reels**, transcríbelos o léelos, deduce
   la voz y escribe el archivo. Un guion con la voz equivocada no sirve,
   porque lo tiene que decir en voz alta.
2. Lee `hooks.json` en esta carpeta. 26 fórmulas, cada una con plantilla,
   ejemplo, versión en pantalla, para qué sirve y cómo se arruina. (Las
   originales en inglés están en `hooks.en.json`.)
3. Si la idea está flaca, no la rellenes. Haz una sola pregunta agrupada: qué
   pasó, a quién, y qué costó o qué dejó. Un Reel necesita una cosa concreta
   y verdadera. Consíguela antes de escribir.
4. Si existe `~/.claude/instagram/swipe.md`, léelo. Lo escribe `/ig-viral` y es
   la evidencia del propio usuario sobre qué fórmulas están funcionando en su
   giro ahora mismo. Pesa más que lo que dice este archivo.

## La forma

Un Reel se decide en los primeros dos segundos y se sostiene en los cinco
siguientes.

```
0:00 - 0:02   GANCHO      la afirmación. Línea hablada y línea en pantalla,
                          escritas por separado. Movimiento en el primer
                          cuadro, no una cara quieta.
0:02 - 0:07   LO QUE ESTÁ EN JUEGO   por qué le importa a quien mira. Una línea.
0:07 - ...    EL CUERPO   una idea por toma, y el cuadro cambia en cada toma.
ÚLTIMOS 3s    EL PAGO     cumple lo que prometió el gancho, luego la única petición.
ÚLTIMA LÍNEA  EL LOOP     repite una palabra del gancho para que la repetición caiga limpia.
```

Duración: de 15 a 45 segundos es el rango útil. Los Reels llegan a 3 minutos
y casi nadie debería usarlos. Debajo de 7 segundos se inflan las repeticiones
y nada más.

## El ciclo

**1. Elige tres ganchos, no uno.** Pasa la idea por `hooks.json`, elige tres
fórmulas que de verdad le queden y escribe la línea hablada y la de pantalla
de cada una. Fórmulas distintas, no tres versiones de la misma.

**2. Califícalos.** Pon las tres líneas habladas en un archivo, una por línea,
y corre `hookscore.py`. Muéstrale el ranking al usuario. Si el primero está
debajo de 50, todavía no tienes gancho y ninguna edición lo arregla.

**3. Escribe el guion** sobre el gancho ganador. Español hablado y sencillo,
como habla el usuario. Líneas cortas. Ninguna oración que tenga que ensayar.

**4. Mídelo.** Corre `beats.py guion.txt --target {duración}`. Corrige cada
marca: gancho de más de 3 segundos, cualquier toma de más de 4, una racha de
tomas sin nada concreto, falta de loop. Vuelve a correrlo hasta que salga
limpio. El ritmo por defecto es 160 palabras por minuto; si el usuario se
cronometró, usa su número con `--wpm`.

**5. Humanízalo.** Pasa el guion por `/ig-human` antes de enseñarlo. Una
línea que suena escrita se nota en cuanto alguien la dice en voz alta.

**6. Imprime el bloque.** El guion en un bloque de código, el texto en
pantalla como lista aparte con tiempos, y luego:

```
REEL LISTO
gancho:      #3 Nadie te dice, 81 FUERTE
duración:    28.9s en 6 tomas a 160 ppm
en pantalla: 6 tarjetas
humanizador: 2 huellas quitadas, puntaje humano 84 PASA
caption:     sigue con /ig-caption

Responde "sí" para registrarlo, o dime qué cambiar.
```

**7. Nunca publiques.** Esta skill produce un guion. El usuario lo graba y lo
publica. Con un "sí", agrega a `~/.claude/instagram/log.md` la fecha, la
fórmula de gancho y la primera línea, para que `/ig-audit` tenga historial.

## El texto en pantalla es otro guion

Escríbelo aparte, siempre. Se lee antes de oírse.

- **Seis palabras o menos por tarjeta.** Lo lee alguien a un brazo de
  distancia que todavía no está escuchando.
- **La tarjeta del gancho aparece en el cuadro 1**, no después de un silencio.
- **Dentro de la zona segura.** En un cuadro de 1080x1920, nada arriba de
  y=230 ni abajo de y=1440, y deja libres los 230 píxeles de la derecha. La
  interfaz tapa todo lo que queda fuera: el caption, los botones, el audio.
- **Nunca pongas el gancho donde va el caption.** Esa es la parte de abajo y
  queda tapada.
- **Subtítulos quemados en el cuerpo.** La mayoría ve primero sin sonido.

## Reglas que hacen la diferencia

- **Una idea por Reel.** Si el guion tiene dos, son dos Reels. Dilo.
- **Números en vez de adjetivos.** "$4,200" le gana a "mucho". Si el usuario
  no dio un número, pídelo en vez de escribir alrededor del hueco.
- **Quita la intro.** Nada de saludo, "en este video", nombre ni logo
  animado. El video empieza en la oración a la que llegarías en el segundo
  seis.
- **Cambia el cuadro en cada toma.** Un plano fijo de 8 segundos es donde se
  va la gente, y `beats.py` lo marca.
- **Una sola petición al final.** Comenta una palabra, guárdalo o síguenos.
  Una.
- **Nunca inventes.** Nada de métricas, clientes, ventas o resultados
  inventados a nombre del usuario, ni de relleno. Si hace falta un número y
  no se sabe, deja `{{tu número}}` en el guion y márcalo.
- **No escribas un guion alrededor de un audio en tendencia que el usuario no
  puede usar.** Si la idea necesita la voz del usuario, dilo.

## Ejemplo

```
/ig-reel bordamos 40 playeras con número y apodo en 3 días para un equipo
```

```
GANCHOS  (calificados)
  86  FUERTE  #2  Orden en negativo   "Deja de pagar $90 por playera bordada."
                                      en pantalla: DEJA DE PAGAR $90
  81  FUERTE  #3  Nadie te dice       "Nadie te dice que el vinil se cae a las 20 lavadas."
                                      en pantalla: EL VINIL SE CAE
  51  OK      #11 Lista con favorito  "40 playeras bordadas en 3 días para un equipo."
                                      en pantalla: 40 PLAYERAS, 3 DÍAS

Grabaría el #3: la afirmación se puede comprobar, se lee de un vistazo en
pantalla y el dato es del taller. (El precio del #2 hay que confirmarlo
antes de usarlo.)
```
