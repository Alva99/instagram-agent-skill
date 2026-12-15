#!/usr/bin/env python3
"""
generar_casos.py - genera tests/casos.jsonl: 1000 casos etiquetados en español
para validar los cinco scripts del paquete.

Los casos son SINTÉTICOS: se arman combinando plantillas y vocabulario de un
taller textil (productos, clientes, colonias, cantidades). Sirven como pruebas
de regresión y de cordura: que cada script haga lo que dice con texto en
español variado. No son una medición de calidad con publicaciones reales; para
eso hay que juntar captions y ganchos reales con sus resultados.

La semilla es fija, así que el archivo sale idéntico cada vez.

Uso
  python3 tests/generar_casos.py            # escribe tests/casos.jsonl
  python3 tests/generar_casos.py --semilla 7 --salida /tmp/otro.jsonl
"""

import argparse
import json
import os
import random

AQUI = os.path.dirname(os.path.abspath(__file__))

PRODUCTOS = ["playeras", "gorras", "chalecos", "banderas", "sudaderas", "mandiles",
             "polos", "uniformes", "chamarras", "batas", "camisas", "overoles"]
TECNICAS = ["bordado", "serigrafía", "vinil textil", "sublimación", "DTF"]
CLIENTES = ["un equipo de futbol", "una escuela primaria", "una constructora",
            "un restaurante", "un gimnasio", "una clínica dental", "una brigada de protección civil",
            "una cafetería", "un despacho contable", "una liga infantil"]
LUGARES = ["Tláhuac", "Iztapalapa", "Coyoacán", "Xochimilco", "Puebla", "Tlalpan",
           "Milpa Alta", "Cholula", "Azcapotzalco", "Iztacalco"]
DIAS = ["lunes", "martes", "miércoles", "jueves", "viernes", "sábado"]
NOMBRES = ["Pérez", "Ramírez", "Hernández", "López", "Martínez", "García", "Núñez", "Ortega"]
MESES = ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto"]

# Cuerpos de caption sin ningún llamado a la acción.
CUERPOS = [
    "Esta semana salieron {n} {prod} con {tec} para {cli} de {lug}.",
    "El {dia} entregamos {n} {prod} a {cli}. El logo iba en {tec} a dos tintas.",
    "{n} {prod} en {tec}, listas en {d} días para {cli}.",
    "Así quedaron las {prod} de {cli} de {lug}: {tec} en el pecho y nombre en la espalda.",
    "Nos pidieron {n} {prod} para {cli}. Elegimos {tec} porque aguanta más lavadas.",
    "Detalle del {tec} en las {prod} que hicimos para {cli}.",
]

# Peticiones por categoría (la etiqueta es la que devuelve caption.py).
PETICIONES = {
    "comenta una palabra clave": ["Comenta PRECIO y te mandamos la lista.",
                                  "Comenta la palabra UNIFORME y te paso costos.",
                                  "Comenta TALLAS y te mando la tabla."],
    "mándanos DM": ["Mándanos tu logo por DM.", "Escríbenos por WhatsApp y te respondemos hoy.",
                    "Envíanos un mensaje directo con tu diseño.", "Te atendemos por inbox."],
    "guárdalo": ["Guárdalo para tu próximo pedido.", "Guarda este post para cuando lo necesites."],
    "compártelo": ["Compártelo con quien organiza el uniforme de tu equipo.",
                   "Comparte este post con tu jefe de compras."],
    "síguenos": ["Síguenos para ver más trabajos del taller."],
    "link en bio": ["La lista de precios está en el link en bio.",
                    "El formulario está en el enlace en nuestra bio."],
    "desliza o toca": ["Desliza para ver el antes y después."],
    "responde una pregunta": ["Cuéntanos qué color elegirías.", "¿Cuál prefieres? Dinos en comentarios."],
    "cotiza o pide": ["Cotiza sin compromiso.", "Pide tu cotización hoy.", "Haz tu pedido antes del viernes."],
}

TAGS_TEMA = ["#uniformes", "#bordado", "#serigrafía", "#playeraspersonalizadas", "#tláhuac",
             "#banderas", "#uniformesescolares", "#gorrasbordadas", "#tallertextil", "#hechoenméxico"]
TAGS_GENERICOS = ["#viral", "#parati", "#mexico", "#emprendedores", "#calidad", "#fyp"]

# Frases de relleno que slop.json debe quitar o cambiar (todas están en el léxico).
MULETILLAS = ["en el mundo actual", "juega un papel fundamental", "sin lugar a dudas",
              "cabe destacar que", "llevar al siguiente nivel", "soluciones integrales",
              "calidad excepcional", "nos enorgullece", "de la más alta calidad",
              "en la era digital", "marca la diferencia", "es importante destacar que",
              "hoy en día", "un sinfín de", "estamos emocionados de anunciar"]

ABREVIATURAS = ["Co.", "Lic.", "Ing.", "Dra.", "Sr.", "Arq.", "S.A.", "Col.", "Av.", "Núm."]


def fill(t, r):
    return t.format(n=r.choice([12, 15, 20, 24, 30, 40, 50, 60, 80, 120, 200]),
                    d=r.choice([2, 3, 4, 5, 7, 10]), prod=r.choice(PRODUCTOS),
                    tec=r.choice(TECNICAS), cli=r.choice(CLIENTES), lug=r.choice(LUGARES),
                    dia=r.choice(DIAS), nom=r.choice(NOMBRES), mes=r.choice(MESES),
                    p=r.choice([45, 60, 75, 90, 120, 150, 180, 250]))


# ---------------------------------------------------------------- captions

def casos_caption_peticion(r, n):
    out = []
    cats = list(PETICIONES)
    for i in range(n):
        k = [0, 1, 1, 1, 2][i % 5]
        elegidas = r.sample(cats, k)
        partes = [fill(r.choice(CUERPOS), r), fill(r.choice(CUERPOS), r)]
        partes += [r.choice(PETICIONES[c]) for c in elegidas]
        texto = "\n\n".join(partes) + "\n" + " ".join(r.sample(TAGS_TEMA, 3))
        out.append({"script": "caption", "tipo": "peticion", "texto": texto,
                    "esperado": {"peticiones": sorted(elegidas)}})
    return out


def casos_caption_hashtags(r, n):
    out = []
    for i in range(n):
        k = i % 9                       # 0 a 8 hashtags
        genericos = 1 if (i % 4 == 0 and k) else 0
        tags = r.sample(TAGS_TEMA, k - genericos) + r.sample(TAGS_GENERICOS, genericos)
        r.shuffle(tags)
        texto = fill(r.choice(CUERPOS), r) + "\n\nMándanos tu logo por DM.\n" + " ".join(tags)
        if k > 5:
            estado = "FAIL"
        elif genericos:
            estado = "WARN"
        else:
            estado = "PASS"
        out.append({"script": "caption", "tipo": "hashtags", "texto": texto,
                    "esperado": {"hashtags": k, "estado": estado}})
    return out


# ------------------------------------------------------------- humanizador

def casos_humanizar(r, n):
    out = []
    tercio = n // 3
    # 1. Abreviaturas: la palabra que sigue NO debe subir a mayúscula.
    for i in range(tercio):
        ab = ABREVIATURAS[i % len(ABREVIATURAS)]
        palabra = r.choice(["bordamos", "entregamos", "hicimos", "cotizamos", "pedimos"])
        texto = (f"Trabajamos con Hata & {ab} {palabra} {fill('{n} {prod} para {cli}', r)}. "
                 f"El {r.choice(DIAS)} salen. Mándanos tu logo por DM.")
        out.append({"script": "humanize", "tipo": "abreviatura", "texto": texto,
                    "esperado": {"contiene": [f"{ab} {palabra}"]}})
    # 2. Muletillas: la frase debe desaparecer; enlaces y ¿¡ intactos.
    for i in range(tercio):
        m = MULETILLAS[i % len(MULETILLAS)]
        url = f"https://hatayco.com/cotiza?p={i}"
        frase = fill("¿Necesitas {prod} para {cli}? ", r)
        cuerpo = r.choice([f"{m[0].upper() + m[1:]}, tu imagen importa.",
                           f"Para nosotros {m} cada pieza.",
                           f"Tu uniforme {m} en {fill('{lug}', r)}."])
        texto = f"{frase}{cuerpo} Cotiza en {url} ¡Te esperamos!"
        out.append({"script": "humanize", "tipo": "muletilla", "texto": texto,
                    "esperado": {"no_contiene": [m], "contiene": [url, "¿", "¡Te esperamos!"]}})
    # 3. Signos huérfanos y tipografía.
    resto = n - 2 * tercio
    for i in range(resto):
        variante = i % 3
        base = fill("Bordamos {n} {prod} para {cli}.", r)
        if variante == 0:
            texto = base + " ¡Síguenos para más!"
            esperado = {"no_contiene": ["¡!", "¡ !", "Síguenos para más"]}
        elif variante == 1:
            texto = base + " ¿Qué esperas?"
            esperado = {"no_contiene": ["¿?", "¿ ?", "Qué esperas"]}
        else:
            texto = base.replace(".", "") + " — listas en 3 días… “sin pretextos”."
            esperado = {"no_contiene": ["—", "…", "“", "”"], "contiene": ["..."]}
        out.append({"script": "humanize", "tipo": "signos", "texto": texto, "esperado": esperado})
    return out


# ---------------------------------------------------------------- detector

HUMANO = [
    "La semana pasada nos llegó un pedido raro: {n} {prod} para {cli} de {lug}.",
    "¿Se podía? Sí, pero no con vinil.",
    "Lo sacamos en {tec} y los nombres en bordado.",
    "El {dia} en la noche ya estaban dobladas.",
    "Nos tardamos {d} días, uno más de lo que prometimos, y lo dijimos desde el principio.",
    "La señora {nom} llegó por ellas con su hija y se las probó ahí mismo.",
    "A mí me tocó planchar.",
    "¿Tienes un equipo que necesita {prod}? Mándanos tu logo y te cotizamos en 24 horas.",
    "Ojo: si son menos de 12 piezas, el {tec} sale más caro que el bordado.",
    "Te lo digo porque nos ha pasado.",
]
FOLLETO = [
    "En el mundo actual, la imagen de tu empresa juega un papel fundamental.",
    "No es solo un uniforme, es la identidad de tu marca.",
    "Nos enorgullece ofrecer {prod} de la más alta calidad, diseñadas meticulosamente para potenciar tu negocio.",
    "Además, contamos con un amplio abanico de opciones innovadoras que marcan la diferencia.",
    "Sin lugar a dudas, somos tu mejor aliado para llevar tu marca al siguiente nivel.",
    "Ofrecemos soluciones integrales con calidad excepcional y atención personalizada.",
    "Cabe destacar que nuestro compromiso con la excelencia es inigualable.",
    "En la era digital, tu equipo merece una experiencia única.",
    "✨ Calidad excepcional\n✅ Soluciones integrales\n🚀 Atención personalizada",
    "¡Síguenos para más! #uniformes #bordado #empresa #calidad #mexico #negocios",
]


def casos_detector(r, n):
    out = []
    for i in range(n):
        humano = i % 2 == 0
        fuente = HUMANO if humano else FOLLETO
        k = r.randint(6, len(fuente))
        lineas = [fill(t, r) for t in r.sample(fuente, k)]
        texto = "\n\n".join(lineas) if not humano else " ".join(lineas)
        out.append({"script": "detect", "tipo": "humano" if humano else "folleto", "texto": texto,
                    "esperado": {"no_veredicto": "MARCADO" if humano else "PASA"}})
    return out


# ------------------------------------------------------------------ ganchos

GANCHOS_BUENOS = [
    "Deja de pagar ${p} por {prod} bordadas",
    "Nadie te dice que el vinil se cae a las {n} lavadas",
    "Perdimos ${p} por no pedir el logo en vector",
    "Solo {d} días para {n} {prod} de {cli}, sin pagar urgente",
    "Tu logo en {tec} cuesta ${p} menos de lo que crees",
    "Nunca pidas {prod} sin ver una muestra primero",
    "El error de ${p} que comete {cli} al pedir {prod}",
    "Si tu equipo usa {n} {prod} distintas, no estás solo",
]
GANCHOS_MALOS = [
    "Hola a todos, hoy les quiero platicar de {prod}",
    "En este video te voy a enseñar cómo elegir {prod}",
    "Bienvenidos a nuestro canal de {tec}",
    "Hola amigos, ¿cómo están? Hoy hablamos de calidad 🔥",
    "Bueno, pues hoy les traigo algo muy interesante sobre la calidad de nuestros productos y servicios",
    "Deja de hacer scroll y mira esto",
    "Qué tal, hoy en el video de hoy vamos a ver algo #uniformes",
    "Este es un tema que siempre nos preguntan y que es muy importante para todos",
]


def casos_ganchos_calidad(r, n):
    out = []
    for i in range(n):
        bueno = i % 2 == 0
        t = r.choice(GANCHOS_BUENOS if bueno else GANCHOS_MALOS)
        out.append({"script": "hookscore", "tipo": "bueno" if bueno else "malo",
                    "texto": fill(t, r),
                    "esperado": ({"veredicto_no": "FLOJO"} if bueno
                                 else {"veredicto": "FLOJO"})})
    return out


# Variantes por fórmula (id -> plantillas). Distintas del ejemplo de hooks.json.
FORMULAS = {
    1: ["${p} es lo que nos costó no revisar la talla", "Me costó ${p} aprender esto del {tec}",
        "Perdimos ${p} con {cli} por un error de color"],
    2: ["Deja de mandar tu logo en JPG", "No compres {prod} sin muestra", "Dejen de pedir {tec} para 5 piezas"],
    3: ["Nadie te dice cuánto dura el {tec}", "Lo que nadie te cuenta de las {prod} baratas",
        "Nadie habla de lo que pasa en la tercera lavada"],
    4: ["Una prensa de ${p} reemplazó a nuestro proveedor", "En vez de pagar ${p} por pieza, hicimos esto",
        "Este molde de ${p} reemplaza tres pasos"],
    5: ["Antes nos tomaba {d} días cotizar", "Ahora sale en {n} minutos", "Antes me tardaba una semana en entregar"],
    6: ["Publicamos diario durante {n} días", "Estos son nuestros números de {mes}",
        "Bordamos por {d} semanas sin parar"],
    7: ["El error más común al pedir {prod}", "Lo estás haciendo mal con tu logo", "Este error te cuesta caro"],
    8: ["Llevo {d} años bordando y esto no se dice", "Trabajé {d} años en una maquiladora",
        "Lo que los talleres no te dicen del precio"],
    9: ["Róbate esta tabla de tallas", "Roba esta plantilla para cotizar",
        "Aquí está la plantilla exacta que usamos"],
    10: ["Si tienes un equipo de {n}, mira esto", "Si eres entrenador, esto es para ti",
         "Si necesitas {prod} para {mes}, ojo"],
    11: ["{n} tips para elegir {prod}", "7 técnicas de personalización", "3 errores al pedir {prod}"],
    12: ["\"El bordado es carísimo\". Va, hagamos cuentas", "«Las {prod} se despintan». Te respondo",
         "\"No hay mínimo\". Claro, te explico"],
    13: ["Así llegó la tela. Así quedó", "Así estaba el logo. Así quedó bordado",
         "Antes en vinil, después en bordado"],
    14: ["Entrenadores: esto es para ustedes", "Todas las escuelas deberían saber esto",
         "Para los que organizan torneos"],
    15: ["Nuestros primeros {n} pedidos salieron mal", "Mis primeros {n} posts no vendieron nada",
         "Las primeras {n} gorras fueron un desastre"],
    16: ["¿Cuánto cuesta bordar un logo?", "¿Qué técnica conviene para {n} piezas?",
         "¿Cuántas piezas mínimo para pedir?"],
    17: ["Bordado vs vinil para {n} {prod}", "Las diferencias entre {tec} y bordado",
         "¿Cuál conviene más para {cli}?"],
    18: ["Mira lo que pasa al lavar vinil barato", "Mira cómo se borda una gorra", "Te muestro la máquina por dentro"],
    19: ["Antes del {n} de {mes} cierra pedidos", "Último día para pedir uniformes",
         "Cerramos pedidos el viernes"],
    20: ["No necesitas 100 piezas para bordar", "No tienes que pedir mínimo", "No hace falta mandar el logo en vector"],
    21: ["...y ahí fue cuando se rompió la aguja", "Y entonces el cliente pidió otro color",
         "…y de repente se fue la luz"],
    22: ["El bordado barato sale más caro", "La sublimación es mejor de lo que crees",
         "El vinil está sobrevalorado"],
    23: ["El {n}% de los logos llegan en baja calidad", "70 por ciento de las devoluciones son por talla",
         "El 9% de los pedidos se retrasan por el diseño"],
    24: ["Esta es la nueva bordadora de {n} cabezas", "Estos son los nuevos colores de hilo",
         "Ya llegó la plancha nueva"],
    25: ["Una escuela nos pidió {n} {prod} y pasó esto", "Un cliente de {lug} nos mandó esto",
         "Había una constructora que no quería uniformes"],
    26: ["La forma más barata de uniformar a {n}", "La manera más rápida de bordar nombres",
         "El mejor truco para planchar vinil"],
}


def casos_formula(r, n):
    out = []
    ids = sorted(FORMULAS)
    i = 0
    while len(out) < n:
        fid = ids[i % len(ids)]
        plantillas = FORMULAS[fid]
        t = plantillas[(i // len(ids)) % len(plantillas)]
        out.append({"script": "swipe", "tipo": "formula", "texto": fill(t, r),
                    "esperado": {"formula": fid}})
        i += 1
    return out


def main():
    ap = argparse.ArgumentParser(description="Genera el set de 1000 casos en español.")
    ap.add_argument("--semilla", type=int, default=2026)
    ap.add_argument("--salida", default=os.path.join(AQUI, "casos.jsonl"))
    args = ap.parse_args()
    r = random.Random(args.semilla)

    casos = (casos_caption_peticion(r, 200) + casos_caption_hashtags(r, 100)
             + casos_humanizar(r, 200) + casos_detector(r, 200)
             + casos_ganchos_calidad(r, 144) + casos_formula(r, 156))
    assert len(casos) == 1000, len(casos)
    with open(args.salida, "w", encoding="utf-8") as fh:
        for i, c in enumerate(casos, 1):
            c = {"id": i, **c}
            fh.write(json.dumps(c, ensure_ascii=False) + "\n")
    print(f"escrito {args.salida}: {len(casos)} casos")


if __name__ == "__main__":
    main()
