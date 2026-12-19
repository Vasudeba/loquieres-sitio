# -*- coding: utf-8 -*-
"""Prepara base/ a partir de original/: reemplaza productos no disponibles en México,
regenera fichas, tarjetas, tablas de guías y pone los enlaces de afiliado (meli.la)."""
import json, os, re, shutil, html

ORIG = "/home/claude/atinada/original"
BASE = "/home/claude/atinada/base"
if os.path.exists(BASE):
    shutil.rmtree(BASE)
shutil.copytree(ORIG, BASE)
rd = lambda f: open(os.path.join(BASE, f), encoding="utf-8").read()
def wr(f, s): open(os.path.join(BASE, f), "w", encoding="utf-8").write(s)
esc = lambda s: html.escape(s, quote=True)

s = rd("datos.js"); pre = s[:s.index("{")]
CA = json.loads(s[s.index("{"):s.rstrip().rstrip(";").rindex("}") + 1])
LINKS = json.load(open("/home/claude/atinada/enlaces-afiliado.json"))

# ---------------------------------------------------------------- campos nuevos
CA["subs"]["fuentes-de-agua"]["campos"] = ["Capacidad", "Filtro", "Energía", "Material", "Extras"]
CA["subs"]["comederos-automaticos"]["campos"] = ["Capacidad", "Platos", "Conectividad", "Energía", "Extras"]

# ---------------------------------------------------------------- productos nuevos (datos tomados de sus publicaciones)
NUEVOS = {
 "cosori-pro-le-5qt": dict(slug="oster-ckstaf40wddf", sub="freidoras-de-aire", marca="Oster",
   nombre="Oster Freidora de Aire Digital DiamondForce de 4 L (CKSTAF40WDDF)",
   specs={"Capacidad": "4 L (alcanza para un pollo entero de hasta 2.3 kg)", "Canastillas": "1",
          "Potencia": "No especificada en la publicación", "Temperatura": "Hasta 200 °C",
          "Funciones": "10 programas automáticos; freír, recalentar y deshidratar", "Recomendada para": "2 a 4 personas"},
   destacados=["4 L", "Ventana con luz", "10 programas"],
   lead="Freidora digital con recubrimiento DiamondForce y ventana con luz interna para ver la comida sin abrir la canastilla. Es de las más vendidas en Mercado Libre México.",
   para="Para familias de 2 a 4 personas que quieren ver la comida mientras se cocina y una canastilla fácil de limpiar.",
   ventajas=["Ventana transparente con luz interna", "Recubrimiento DiamondForce, fácil de limpiar", "Panel digital con 10 programas automáticos"],
   contras=["Su temperatura máxima (200 °C) es menor que la de otros modelos", "Una sola canastilla"]),
 "seiko-5-sports-srpd55": dict(slug="seiko-5-sports-srpk89", sub="relojes", marca="Seiko",
   nombre="Seiko 5 Sports SRPK89 automático",
   specs={"Mecanismo": "Automático, calibre 4R36 (reserva de aprox. 41 h)", "Tamaño de caja": "42.5 mm, acero inoxidable",
          "Resistencia al agua": "100 m", "Correa": "Acero inoxidable con cierre desplegable", "Funciones": "Día y fecha"},
   destacados=["Automático", "100 m", "Acero"],
   lead="Reloj automático de estilo deportivo: no usa pila y se carga con el movimiento de tu muñeca.",
   para="Para quien quiere su primer reloj automático o un regalo especial.",
   ventajas=["No necesita pila", "Resistente al agua hasta 100 m", "Calidad japonesa reconocida"],
   contras=["Si no lo usas en un par de días, hay que ponerlo a la hora", "Caja grande para muñecas delgadas"]),
 "catit-flower-fountain-3l": dict(slug="momovida-bebedero-2-2l", sub="fuentes-de-agua", marca="Momovida",
   nombre="Momovida Bebedero Inalámbrico de 2.2 L (MMVD-PW-2)",
   specs={"Capacidad": "2.2 L", "Filtro": "Carbón activado y esponja (5 etapas de filtración, según el fabricante)",
          "Energía": "Inalámbrico, con batería recargable", "Material": "Silicona", "Extras": "Bomba ultra silenciosa; temporizador"},
   destacados=["2.2 L", "Inalámbrico", "Silencioso"],
   lead="Bebedero inalámbrico con batería recargable: lo colocas donde quieras, sin depender de un enchufe.",
   para="Para uno o dos gatos y para quien quiere poner la fuente lejos de un enchufe.",
   ventajas=["No necesita estar conectado a la corriente", "Bomba ultra silenciosa", "Vendido por la tienda oficial de la marca"],
   contras=["Hay que recargar la batería", "Capacidad menor que la de una fuente de 3 L"]),
 "catit-pixi-fountain": dict(slug="bebedero-acero-inoxidable-2l", sub="fuentes-de-agua", marca="Genérica",
   nombre="Bebedero automático de acero inoxidable de 2 L con 4 filtros (WF240)",
   specs={"Capacidad": "2 L", "Filtro": "4 filtros incluidos", "Energía": "Corriente doméstica (127 V)",
          "Material": "Acero inoxidable 304", "Extras": "Medidas: 18.5 × 18.5 × 13 cm"},
   destacados=["2 L", "Acero inoxidable", "4 filtros"],
   lead="Bebedero de acero inoxidable 304: más resistente y fácil de mantener limpio que uno de plástico.",
   para="Para quien prefiere un bebedero de acero inoxidable y busca un precio accesible.",
   ventajas=["Acero inoxidable 304", "Incluye 4 filtros", "Precio accesible"],
   contras=["Necesita estar conectado a la corriente", "Marca genérica"]),
 "petlibro-granary-wifi-5l": dict(slug="oneisall-pfd-002-pro", sub="comederos-automaticos", marca="Oneisall",
   nombre="Oneisall PFD-002 PRO para 2 gatos, Wi-Fi y 5 L",
   specs={"Capacidad": "5 L (unos 10 días de alimento, según el fabricante)", "Platos": "2 platos de acero inoxidable",
          "Conectividad": "Wi-Fi con app", "Energía": "Corriente o batería", "Extras": "Temporizador programable; base antideslizante; 41.5 × 16 × 34 cm"},
   destacados=["5 L", "2 platos", "Wi-Fi"],
   lead="Comedero automático con dos platos de acero inoxidable para alimentar a dos gatos al mismo tiempo.",
   para="Para casas con dos gatos que comen a la misma hora.",
   ventajas=["Sirve en dos platos a la vez", "Platos de acero inoxidable", "Programable desde el celular"],
   contras=["Ocupa más espacio (41.5 cm de largo)", "Cuesta más que un comedero de un plato"]),
 "petkit-fresh-element-solo": dict(slug="dakuly-comedero-wifi-4l", sub="comederos-automaticos", marca="Dakuly",
   nombre="Dakuly Comedero Automático Wi-Fi de 4 L",
   specs={"Capacidad": "4 L (hasta 20 días de alimento, según el fabricante)", "Platos": "1 plato",
          "Conectividad": "Wi-Fi con app (Smart Life)", "Energía": "Corriente, con 4 pilas AA de respaldo", "Extras": "Medidas: 25 × 18 × 30 cm"},
   destacados=["4 L", "Wi-Fi", "Pilas de respaldo"],
   lead="Comedero automático con Wi-Fi: programas los horarios desde tu celular y sigue funcionando con pilas si se va la luz.",
   para="Para un gato o un perro pequeño, y para quien quiere programar las comidas desde el celular.",
   ventajas=["Horarios desde la app Smart Life", "Pilas AA de respaldo si se va la luz", "Tamaño compacto"],
   contras=["Plato de plástico", "Un solo plato"]),
}
QUITAR = {"veken-fuente-2-5l"}

viejos = {p["slug"]: p for p in CA["productos"]}
nuevos_list = []
for p in CA["productos"]:
    if p["slug"] in QUITAR:
        continue
    if p["slug"] in NUEVOS:
        n = dict(NUEVOS[p["slug"]]); n["url"] = f"producto-{n['slug']}.html"; n["imagen"] = ""
        n["tienda"] = LINKS[n["slug"]]
        nuevos_list.append(n)
    else:
        q = dict(p); q["tienda"] = LINKS[p["slug"]]; nuevos_list.append(q)
CA["productos"] = nuevos_list
P = {p["slug"]: p for p in nuevos_list}
assert all(p["tienda"].startswith("https://meli.la/") for p in nuevos_list), "faltan enlaces"

# datos.js sin los campos de texto largos
pub = json.loads(json.dumps(CA))
for p in pub["productos"]:
    for k in ("lead", "para", "ventajas", "contras"):
        p.pop(k, None)
wr("datos.js", pre + json.dumps(pub, ensure_ascii=False) + ";\n")

# borrar fichas viejas
for slug in list(NUEVOS) + list(QUITAR):
    os.remove(os.path.join(BASE, f"producto-{slug}.html"))

# ---------------------------------------------------------------- tarjetas
ICO = lambda n, cls: f'<svg class="{cls}" viewBox="0 0 64 64" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{CA["iconos"][n]}</svg>'
def card(p, eyebrow_sub=False):
    sub = CA["subs"][p["sub"]]
    eb = esc(p["marca"]) + (" · " + esc(sub["nombre"]) if eyebrow_sub else "")
    return (f'<article class="card">\n<a class="card-media" href="{p["url"]}" tabindex="-1" aria-hidden="true">{ICO(sub["icono"], "card-ico")}</a>\n'
            f'<div class="card-body">\n<p class="eyebrow">{eb}</p>\n<h3 class="card-title"><a href="{p["url"]}">{esc(p["nombre"])}</a></h3>\n'
            f'<ul class="chips">{"".join(f"<li>{esc(d)}</li>" for d in p["destacados"])}</ul>\n'
            f'<div class="card-actions"><a class="btn btn-ghost" href="{p["url"]}">Ver ficha</a><a class="btn btn-tienda" href="{esc(p["tienda"])}" target="_blank" rel="nofollow sponsored noopener">Ver en Mercado Libre<span class="sr"> (abre Mercado Libre en otra pestaña)</span></a></div>\n</div></article>')
de_sub = lambda sub: [p for p in nuevos_list if p["sub"] == sub]

# ---------------------------------------------------------------- textos de fichas existentes (para tenerlos en P)
for p in nuevos_list:
    if "para" in p:
        continue
    h = rd(p["url"])
    g = lambda pat: (re.search(pat, h, re.S) or [None, ""])[1]
    p["para"] = g(r"<h2>¿Para quién es\?</h2><p>(.*?)</p>")

# ---------------------------------------------------------------- fichas nuevas
CAT = {"freidoras-de-aire": "categoria-electrodomesticos-y-electronicos.html", "audifonos-inalambricos": "categoria-electrodomesticos-y-electronicos.html",
       "serums-faciales": "categoria-belleza-y-cuidado-de-la-salud.html", "protectores-solares": "categoria-belleza-y-cuidado-de-la-salud.html",
       "relojes": "categoria-moda-y-elegancia.html", "perfumes": "categoria-moda-y-elegancia.html",
       "fuentes-de-agua": "categoria-mascotas.html", "comederos-automaticos": "categoria-mascotas.html"}
CATN = {"categoria-electrodomesticos-y-electronicos.html": "Electrodomésticos y electrónicos", "categoria-belleza-y-cuidado-de-la-salud.html": "Belleza y cuidado de la salud",
        "categoria-moda-y-elegancia.html": "Moda y elegancia", "categoria-mascotas.html": "Mascotas"}
GUIA = {"freidoras-de-aire": ("guia-freidoras-de-aire.html", "cómo elegir una freidora de aire en 2026"),
        "fuentes-de-agua": ("guia-fuentes-de-agua.html", "cómo elegir una fuente de agua para tu gato o perro en 2026"),
        "comederos-automaticos": ("guia-comederos-automaticos.html", "cómo elegir un comedero automático en 2026"),
        "relojes": ("guia-relojes.html", "cómo elegir un reloj en 2026")}
plantilla = rd("producto-ninja-af101.html")
for viejo, n in NUEVOS.items():
    p = P[n["slug"]]; sub = CA["subs"][p["sub"]]; cat = CAT[p["sub"]]
    desc = f'{p["nombre"]}: {p["lead"]} Ficha técnica, ventajas y comparación.'
    otros = [x for x in de_sub(p["sub"]) if x["slug"] != p["slug"]]
    main = (f'<main id="contenido">\n<div class="wrap page-top"><nav class="crumbs" aria-label="Ruta"><a href="index.html">Inicio</a><span aria-hidden="true">/</span>'
            f'<a href="{cat}">{CATN[cat]}</a><span aria-hidden="true">/</span><a href="{cat}#{p["sub"]}">{esc(sub["nombre"])}</a><span aria-hidden="true">/</span>'
            f'<span aria-current="page">{esc(p["nombre"])}</span></nav></div>\n<section class="wrap product">\n'
            f'<div class="product-media">{ICO(sub["icono"], "pm-ico")}</div>\n<div class="product-info">\n<p class="eyebrow">{esc(p["marca"])} · {esc(sub["nombre"])}</p>\n'
            f'<h1>{esc(p["nombre"])}</h1>\n<p class="lead">{esc(p["lead"])}</p>\n<ul class="chips">{"".join(f"<li>{esc(d)}</li>" for d in p["destacados"])}</ul>\n'
            f'<div class="product-actions"><a class="btn btn-tienda btn-lg" href="{esc(p["tienda"])}" target="_blank" rel="nofollow sponsored noopener">Ver precio en Mercado Libre<span class="sr"> (abre Mercado Libre en otra pestaña)</span></a>'
            f'<a class="btn btn-ghost btn-lg" href="comparador.html#{p["sub"]}--{p["slug"]}">Comparar este modelo</a></div>\n'
            f'<p class="small muted">Enlace de afiliado. El precio, las opiniones de compradores y la disponibilidad se consultan en Mercado Libre.</p>\n</div>\n</section>\n'
            f'<div class="wrap product-detail">\n<section class="panel"><h2>Ficha técnica</h2><div class="table-scroll"><table class="specs">'
            + "".join(f'<tr><th scope="row">{esc(k)}</th><td>{esc(v)}</td></tr>' for k, v in p["specs"].items()) +
            f'</table></div></section>\n<section class="panel"><h2>¿Para quién es?</h2><p>{esc(p["para"])}</p>\n'
            f'<div class="pc"><div><h3>Ventajas</h3><ul class="list-good">{"".join(f"<li>{esc(v)}</li>" for v in p["ventajas"])}</ul></div>'
            f'<div><h3>A considerar</h3><ul class="list-warn">{"".join(f"<li>{esc(v)}</li>" for v in p["contras"])}</ul></div></div>\n'
            f'<p class="small"><a href="{GUIA[p["sub"]][0]}">Lee la guía: {GUIA[p["sub"]][1]}</a></p></section>\n</div>\n'
            f'<section class="wrap section"><div class="section-head"><h2>Otras opciones de {esc(sub["nombre"].lower())}</h2>\n'
            f'<p class="links-row"><a href="comparador.html#{p["sub"]}--{p["slug"]}">Comparar todos lado a lado</a></p></div>\n'
            f'<div class="grid">{"".join(card(x) for x in otros)}</div></section>\n</main>')
    doc = re.sub(r"<main id=\"contenido\">.*?</main>", lambda m: main, plantilla, flags=re.S)
    title = f'{p["nombre"]} | Compra Atinada'
    doc = re.sub(r"<title>.*?</title>", f"<title>{esc(title)}</title>", doc)
    doc = re.sub(r'<meta name="description" content=".*?">', f'<meta name="description" content="{esc(desc)}">', doc)
    doc = re.sub(r'<meta property="og:description" content=".*?">', f'<meta property="og:description" content="{esc(desc)}">', doc)
    doc = re.sub(r'<meta property="og:title" content=".*?">', f'<meta property="og:title" content="{esc(title)}">', doc)
    doc = re.sub(r'<link rel="canonical" href=".*?">', f'<link rel="canonical" href="https://www.tudominio.mx/{p["url"]}">', doc)
    wr(p["url"], doc)

# "Otras opciones" en fichas existentes: regenerar la rejilla con los productos actuales
for p in nuevos_list:
    if p["slug"] in [n["slug"] for n in NUEVOS.values()]:
        continue
    h = rd(p["url"])
    otros = [x for x in de_sub(p["sub"]) if x["slug"] != p["slug"]]
    h = re.sub(r'(<h2>Otras opciones.*?<div class="grid">).*?(</div></section>\s*</main>)',
               lambda m: m.group(1) + "".join(card(x) for x in otros) + m.group(2), h, flags=re.S)
    wr(p["url"], h)

# ---------------------------------------------------------------- categorías
for cat in CATN:
    h = rd(cat)
    for sub in [s for s, c in CAT.items() if c == cat]:
        h = re.sub(rf'(<section class="section" id="{sub}">.*?<div class="grid">).*?(</div></section>)',
                   lambda m: m.group(1) + "".join(card(x) for x in de_sub(sub)) + m.group(2), h, count=1, flags=re.S)
    wr(cat, h)

# ---------------------------------------------------------------- inicio: "Los más buscados" y conteos
h = rd("index.html")
mas = [de_sub(s)[0] for s in CA["orden"]]
h = re.sub(r'(<h2>Los más buscados</h2>.*?<div class="grid">).*?(</div></section>)',
           lambda m: m.group(1) + "".join(card(x, True) for x in mas) + m.group(2), h, count=1, flags=re.S)
def cuenta(m):
    href = m.group(1); n = sum(1 for p in nuevos_list if CAT[p["sub"]] == href)
    return m.group(0).replace(re.search(r"\d+ productos", m.group(0)).group(0), f"{n} productos")
h = re.sub(r'<h3><a href="(categoria-[^"]+)">.*?cat-meta">\d+ productos', cuenta, h, flags=re.S)
wr("index.html", h)

# ---------------------------------------------------------------- guías: tablas y modelos
GTXT = {
 "guia-fuentes-de-agua.html": (r'<ol class="criteria">.*?</ol>',
   '<ol class="criteria"><li><strong>Capacidad.</strong> 2 a 3 litros alcanzan para uno o dos gatos durante varios días.</li>'
   '<li><strong>Filtro.</strong> Un filtro de carbón activado reduce olores e impurezas del agua de la llave. Revisa si incluye repuestos.</li>'
   '<li><strong>Con cable o inalámbrica.</strong> Las inalámbricas se colocan en cualquier lugar, pero hay que recargarlas; las de cable no se apagan.</li>'
   '<li><strong>Material.</strong> El acero inoxidable es más fácil de mantener limpio que el plástico.</li>'
   '<li><strong>Mantenimiento.</strong> Cambia el filtro y limpia la bomba según indique el fabricante.</li></ol>'),
 "guia-freidoras-de-aire.html": ("Para una familia de 4 o más conviene 4.7 litros o un modelo de dos canastillas.",
   "Para una familia de 4 o más conviene 4 litros o más, o un modelo de dos canastillas."),
}
for g, (a, b) in GTXT.items():
    h = rd(g)
    h = re.sub(a, b, h, count=1, flags=re.S) if a.startswith("<ol") else h.replace(a, b)
    wr(g, h)
for sub, (g, _) in {**GUIA, "audifonos-inalambricos": ("guia-audifonos-inalambricos.html", ""), "serums-faciales": ("guia-serums-faciales.html", ""),
                    "protectores-solares": ("guia-protectores-solares.html", ""), "perfumes": ("guia-perfumes.html", "")}.items():
    h = rd(g)
    campos = CA["subs"][sub]["campos"][:3]
    head = '<thead><tr><th scope="col">Modelo</th>' + "".join(f'<th scope="col">{esc(c)}</th>' for c in campos) + '<th scope="col">Ideal para</th></tr></thead>'
    body = "<tbody>" + "".join(f'<tr><th scope="row"><a href="{p["url"]}">{esc(p["nombre"])}</a></th>' + "".join(f'<td>{esc(p["specs"].get(c, "—"))}</td>' for c in campos)
                               + f'<td>{p["para"]}</td></tr>' for p in de_sub(sub)) + "</tbody>"
    h = re.sub(r'<table class="compare-mini">.*?</table>', lambda m: f'<table class="compare-mini">{head}{body}</table>', h, count=1, flags=re.S)
    h = re.sub(r'(<h2>Los modelos de esta guía</h2></div><div class="grid">).*?(</div></section>)',
               lambda m: m.group(1) + "".join(card(x) for x in de_sub(sub)) + m.group(2), h, count=1, flags=re.S)
    wr(g, h)

# ---------------------------------------------------------------- enlaces de afiliado en todo el sitio
viejos_links = {v["tienda"]: LINKS.get(NUEVOS[k]["slug"] if k in NUEVOS else k) for k, v in viejos.items() if k not in QUITAR}
for f in os.listdir(BASE):
    if f.endswith(".html"):
        h = rd(f)
        for a, b in viejos_links.items():
            h = h.replace(a, b)
        wr(f, h)

# textos completos para build.py
json.dump({p["slug"]: {k: p.get(k) for k in ("lead", "para", "ventajas", "contras")} for p in nuevos_list if "ventajas" in p},
          open("/home/claude/atinada/textos-nuevos.json", "w"), ensure_ascii=False)
restos = [f for f in os.listdir(BASE) if f.endswith(".html") and re.search(r"cosori|catit|veken|petlibro|petkit|srpd55|listado\.mercadolibre", rd(f), re.I)]
print("productos", len(nuevos_list), "| restos:", restos)
