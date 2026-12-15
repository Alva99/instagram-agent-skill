---
name: ig-audit
description: >-
  Análisis posterior, en español, de lo que el usuario ya publicó: qué reels
  funcionaron de verdad, por qué y qué dejar de hacer. Úsala cuando el usuario
  pegue sus estadísticas de Instagram o posts anteriores y pregunte "qué está
  funcionando", "por qué no pegó esto", "lee mis estadísticas", "audita mi
  contenido", o quiera saber de qué hacer más.
---

# ig-audit

La única fuente honesta de lo que funciona para una cuenta es esa cuenta.
Toda regla de toda guía de Instagram, incluidas las de este paquete, es un
supuesto. Los últimos 30 posts del usuario son la evidencia.

## Entrada

Pide lo que el usuario tenga:

- Estadísticas por post: vistas, alcance, interacciones, tiempo de
  reproducción, guardados, compartidos, seguidores ganados y el porcentaje de
  alcance a no seguidores. Las capturas sirven.
- O la gráfica de retención de su mejor y su peor reel recientes. Esa captura
  vale más que todo lo demás junto.
- O solo los posts y sus vistas, que basta para una primera pasada.

Lee también `~/.claude/instagram/log.md` si existe, porque registra qué
fórmula de gancho usó cada post.

## Qué medir de verdad

Las vistas en bruto son el número menos útil de la pantalla, porque dependen
sobre todo de cuánta gente ya sigue la cuenta. Calcula esto en su lugar y
muestra las cuentas:

| métrica | cómo | qué te dice |
| --- | --- | --- |
| **Múltiplo sobre la mediana** | vistas / mediana de vistas de la cuenta | si fue un éxito real o un día normal |
| **Alcance a no seguidores** | % del alcance que no te sigue | si viajó o no |
| **Retención a 3s** | quienes siguen a los 3s / quienes empezaron | si el gancho funcionó. Es la calificación del gancho. |
| **Tiempo medio de reproducción** | directo de estadísticas | si funcionó el centro |
| **Envíos por alcance** | compartidos / alcance | la señal más fuerte que puedes ganar. Mandarlo es poner tu nombre detrás. |
| **Seguidores por alcance** | seguidores ganados / alcance | si el perfil convirtió la atención |

Ordena por múltiplo y por envíos por alcance, no por vistas. Un reel con
4,000 vistas y 90 envíos le ganó al de 60,000 vistas y 11.

## Luego busca el patrón

Con los cinco mejores y los cinco peores lado a lado, busca qué los separa, y
atrévete a concluir algo que al usuario no le guste:

- **Retención a 3 segundos.** Si arriba y abajo difieren aquí, es el gancho y
  nada más, y todo lo demás distrae.
- **Fórmula de gancho.** ¿Qué ids de `ig-reel/hooks.json` están arriba?
- **Formato.** Reel, carrusel, imagen sola.
- **Duración.** Agrupa en menos de 15s, 15 a 30s, 30 a 60s, más de 60s.
- **Tema.**
- **Si el usuario respondió comentarios en la primera hora.**
- **Día y hora.** Revísalo **al final** y solo si lo demás no muestra nada.
  Casi nunca es la causa y es donde la gente quiere que esté.

Di el hallazgo como afirmación con la evidencia al lado, y di qué tan seguro
es. Con 30 posts se ve un patrón. Con 6 no, y decirlo es mejor que inventar
uno.

## La distinción que ahorra meses

**Un reel con vistas y sin seguidores nuevos no es un reel fallido, es un
problema del perfil.** Un reel sin vistas es un problema de gancho. Separa
los dos antes de recomendar nada. Si el alcance a no seguidores es alto y los
seguidores por alcance son bajos, deja de reescribir ganchos y ve a
`/ig-profile`. Para un negocio, cambia "seguidores" por "mensajes o
cotizaciones" si el usuario los registra: es lo que de verdad importa.

## Salida

```
AUDITORÍA  ·  31 posts  ·  12 jun - 5 sep  ·  mediana 4,100 vistas

LOS 5 MEJORES POR MÚLTIPLO
  18.2x  #3  Nadie te dice        74,600 vistas  62% no seguidores  ret@3s 71%  128 envíos
   6.4x  #13 Antes y después      26,300 vistas  48% no seguidores  ret@3s 64%   71 envíos
  ...

LOS 5 PEORES
   0.3x  #11 Lista                 1,200 vistas   9% no seguidores  ret@3s 31%    2 envíos
  ...

LO QUE DICEN LOS DATOS
1. La retención a 3 segundos es toda la historia. Los cinco mejores promedian
   66%, los cinco peores 33%. Todo lo demás depende de los primeros dos segundos.
2. Los antes y después del taller: promedio 8.1x contra 0.9x del resto. n=5.
   La señal más fuerte aquí, y por mucho.
3. Las fotos de catálogo tienen vistas y nada más. Mucho alcance, sin envíos,
   sin mensajes. Tres de los cinco peores.
4. El día de la semana no muestra nada. Martes y viernes están dentro del
   ruido. Deja de optimizarlo.

DEJA: fotos de catálogo sin contexto.
HAZ MÁS: el proceso en el taller, con un número.
```

Luego pásale las conclusiones a `/ig-plan` para que la próxima semana se
arme con la evidencia del propio usuario y no con valores por defecto, y a
`/ig-viral` para filtrar el archivo de referencias a las fórmulas que
funcionan en esta cuenta.
