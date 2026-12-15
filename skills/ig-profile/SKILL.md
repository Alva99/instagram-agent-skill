---
name: ig-profile
description: >-
  Califica un perfil de Instagram sobre 100 con una rúbrica de 12 partes y
  reescribe en español lo que pierde puntos: campo de nombre, bio, enlace,
  destacadas, los tres fijados y la cuadrícula. Úsala cuando el usuario diga
  "optimiza mi perfil", "arregla mi bio", "califica mi Instagram", "por qué no
  me siguen", o pegue su perfil y pregunte cómo se lee.
---

# ig-profile

Casi todos optimizan lo equivocado aquí. El perfil no es un escaparate que la
gente recorre. Es una **pantalla de decisión** a la que se llega desde un
reel, y tiene unos tres segundos para contestar una pregunta: ¿hay más de eso
aquí, y es para mí?

## Entrada

Pídele al usuario que pegue o capture: el campo de nombre, el usuario, la bio,
a dónde lleva el enlace, los nombres de las destacadas, qué está fijado y las
primeras nueve portadas de la cuadrícula. Una captura de la parte de arriba
del perfil más las dos primeras filas basta para una primera pasada.

No inicies sesión en Instagram por el usuario.

## Califícalo

Lee `rubric.json` en esta carpeta (la original en inglés está en
`rubric.en.json`). Doce puntos, 100 en total, cada uno con cómo se ve la
calificación completa y cómo suele fallar. Califica todos, muestra la tabla y
da el total. Con honestidad: la mayoría de los perfiles quedan entre 30 y 40
en la primera pasada, y una calificación generosa no sirve.

```
CALIFICACIÓN DEL PERFIL  38/100

  campo de nombre      2/12   solo el nombre, ninguna palabra que alguien busque
  primera línea bio    3/12   tres sustantivos y un emoji de café
  los tres fijados     0/10   nada fijado
  destacadas           2/8    "Random", "Vida", "2023"
  cuadrícula legible   4/8    seis de nueve portadas son una cara a media palabra
  ...
```

## Luego reescribe, en este orden

Corrige de mayor a menor según los puntos perdidos. No reescribas todo de
golpe: el usuario tiene que ir a cambiar cada cosa.

**1. El campo de nombre (30 caracteres).** La línea en negritas bajo la foto,
no el usuario. Es el campo con el que coincide la búsqueda de Instagram, y la
mayoría pone solo un nombre. Formato que funciona:
`{Nombre} | {qué haces, con palabras que se buscan}`. Por ejemplo
`Hata & Co | Uniformes bordados`. Da tres opciones.

**2. Primera línea de la bio.** Para quién es y qué cambia. No un cargo, no
adjetivos, no una lista separada por barras. El resto de los 150 caracteres
lleva una prueba o una oferta clara.

**3. Los tres fijados.** Tres lugares, tres trabajos distintos: la mejor
prueba, la explicación más clara de la oferta y la mejor presentación de
quién está detrás. Es la corrección con más palanca de todo el perfil y toma
cuatro toques. Una cuadrícula sin fijados muestra lo último que se publicó,
que es un volado.

**4. Destacadas.** De cuatro a seis, con el nombre de las preguntas que hace
un comprador: Precios, Trabajos, Cómo pedir, Nosotros. No "Random". Borra el
resto.

**5. El enlace.** Un destino que cumpla lo que la bio acaba de prometer
(WhatsApp, formulario de cotización, sitio). Se permiten cinco; dos ya es un
menú, y un menú convierte peor que una puerta.

**6. Portadas de la cuadrícula.** Las primeras nueve a tamaño miniatura. Las
portadas de Reel se eligen, no se dejan en el primer cuadro. Cuatro palabras
de texto en una portada hacen que la cuadrícula se entienda de un vistazo.

## Salida

Tabla de calificación y luego las reescrituras como bloques listos para
copiar, en orden de corrección, cada uno pasado por `/ig-human`. Vuelve a
calificar al final y muestra la diferencia con honestidad. Si la reescritura
llega a 84 y no a 98, di 84, y di qué falta, que casi siempre es cuadrícula,
el hábito de historias y un post fijado que todavía no existe. Nada de eso es
reescribir.

Esta skill no guarda nada en Instagram. El usuario edita cada campo.
