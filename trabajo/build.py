# -*- coding: utf-8 -*-
"""Compra Atinada: mejora de tráfico (SEO técnico, páginas nuevas, compartir, guardados, PWA).
Lee original/ y escribe sitio/ (listo para subir a Hostinger) y artifact/ (para publicar el artifact).
Para cambiar el dominio: edita DOMINIO y vuelve a correr."""
import json, re, os, shutil, html, itertools, urllib.parse

DOMINIO = "https://loquieres.netlify.app"
HOY = "2026-10-30"
ORIG = "/home/claude/atinada/base"
OUT = "/home/claude/atinada/sitio"

if os.path.exists(OUT):
    shutil.rmtree(OUT)
os.makedirs(OUT)

def rd(n):
    return open(os.path.join(ORIG, n), encoding="utf-8").read()

def wr(n, s):
    p = os.path.join(OUT, n)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, "w", encoding="utf-8").write(s)

esc = lambda s: html.escape(s, quote=True)

# ---------------------------------------------------------------- datos
s = rd("datos.js"); s = s[s.index("{"):s.rstrip().rstrip(";").rindex("}") + 1]
CA = json.loads(s)
SUBS, PRODS = CA["subs"], CA["productos"]
P = {p["slug"]: p for p in PRODS}
ICON = lambda name, cls="card-ico": f'<svg class="{cls}" viewBox="0 0 64 64" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{CA["iconos"][name]}</svg>'

CORTO = {
 "ninja-af101": "Ninja AF101", "oster-ckstaf40wddf": "Oster DiamondForce 4 L", "ninja-foodi-dz201": "Ninja Foodi DZ201",
 "sony-wh-1000xm5": "Sony WH-1000XM5", "jbl-tune-520bt": "JBL Tune 520BT", "soundcore-life-q30": "Soundcore Life Q30",
 "loreal-revitalift-acido-hialuronico": "L'Oréal Revitalift Ácido Hialurónico", "garnier-express-aclara-serum": "Garnier Express Aclara",
 "the-ordinary-niacinamide-zinc": "The Ordinary Niacinamide + Zinc", "la-roche-posay-anthelios-uvmune-400": "La Roche-Posay Anthelios UVmune 400",
 "isdin-fusion-water-magic": "ISDIN Fusion Water Magic", "eucerin-sun-oil-control-dry-touch": "Eucerin Oil Control Dry Touch",
 "casio-a158wa-1": "Casio A158WA-1", "timex-weekender-38": "Timex Weekender 38", "seiko-5-sports-srpk89": "Seiko 5 Sports SRPK89",
 "ariana-grande-cloud-edp": "Ariana Grande Cloud", "carolina-herrera-good-girl-edp": "Carolina Herrera Good Girl",
 "armani-acqua-di-gio-edt": "Armani Acqua di Giò", "momovida-bebedero-2-2l": "Momovida 2.2 L",
 "bebedero-acero-inoxidable-2l": "Bebedero de acero 2 L", "oneisall-pfd-002-pro": "Oneisall PFD-002 PRO",
 "dakuly-comedero-wifi-4l": "Dakuly Wi-Fi 4 L",
}
GUIA = {"freidoras-de-aire": "guia-freidoras-de-aire.html", "audifonos-inalambricos": "guia-audifonos-inalambricos.html",
        "serums-faciales": "guia-serums-faciales.html", "protectores-solares": "guia-protectores-solares.html",
        "relojes": "guia-relojes.html", "perfumes": "guia-perfumes.html", "fuentes-de-agua": "guia-fuentes-de-agua.html",
        "comederos-automaticos": "guia-comederos-automaticos.html"}
CAT_DE_SUB = {"freidoras-de-aire": "electro", "audifonos-inalambricos": "electro", "serums-faciales": "belleza",
              "protectores-solares": "belleza", "relojes": "moda", "perfumes": "moda", "fuentes-de-agua": "mascotas",
              "comederos-automaticos": "mascotas"}

# Texto de cada ficha (para quién, ventajas, a considerar)
for p in PRODS:
    h = rd(p["url"])
    g = lambda pat: (re.search(pat, h, re.S) or [None, ""])[1]
    p["para"] = g(r"<h2>¿Para quién es\?</h2><p>(.*?)</p>")
    p["lead"] = g(r'<div class="product-info">.*?<p class="lead">(.*?)</p>')
    p["ventajas"] = re.findall(r"<li>(.*?)</li>", g(r'<ul class="list-good">(.*?)</ul>'))
    p["contras"] = re.findall(r"<li>(.*?)</li>", g(r'<ul class="list-warn">(.*?)</ul>'))

# Tarjetas tal como están en las páginas de categoría
CARD = {}
for f in os.listdir(ORIG):
    if f.startswith("categoria-"):
        for m in re.finditer(r'<article class="card">.*?</article>', rd(f), re.S):
            slug = re.search(r'href="producto-(.*?)\.html"', m.group(0)).group(1)
            CARD[slug] = m.group(0)
assert len(CARD) == len(PRODS)
grid = lambda slugs: '<div class="grid">' + "".join(CARD[x] for x in slugs) + "</div>"

# Comparativas uno a uno (mismo tipo; perfumes solo si son para el mismo público)
VS = []
for sub in CA["orden"]:
    ps = [p for p in PRODS if p["sub"] == sub]
    for a, b in itertools.combinations(ps, 2):
        if "Para" in a["specs"] and a["specs"]["Para"] != b["specs"]["Para"]:
            continue
        VS.append((a, b))
vs_url = lambda a, b: f"vs-{a['slug']}-vs-{b['slug']}.html"
vs_de = lambda slug: [(a, b) for a, b in VS if slug in (a["slug"], b["slug"])]

# ---------------------------------------------------------------- piezas comunes
plantilla = rd("aviso-de-afiliados.html")
NAV_ITEMS = [("index.html", "Inicio"), ("buen-fin-2026.html", "Buen Fin"), ("categoria-electrodomesticos-y-electronicos.html", "Electro"),
             ("categoria-belleza-y-cuidado-de-la-salud.html", "Belleza"), ("categoria-moda-y-elegancia.html", "Moda"),
             ("categoria-mascotas.html", "Mascotas"), ("comparador.html", "Comparador"), ("comparativas.html", "A vs B"),
             ("guias.html", "Guías"), ("regalos-navidad-2026.html", "Regalos"),
             ("guardados.html", "Guardados")]

def nav(actual):
    out = []
    for href, txt in NAV_ITEMS:
        cls = ' class="nav-hot"' if href == "buen-fin-2026.html" else ""
        cur = ' aria-current="page"' if href == actual else ""
        extra = ' <span class="fav-count" data-fav-count hidden></span>' if href == "guardados.html" else ""
        out.append(f'<a href="{href}"{cls}{cur}>{txt}{extra}</a>')
    return '<nav class="main-nav" aria-label="Principal">' + "".join(out) + "</nav>"

FOOT_SITIO = ('<div><p class="foot-title">Sitio</p><ul><li><a href="comparador.html">Comparador</a></li>'
              '<li><a href="comparativas.html">Comparativas A vs B</a></li><li><a href="buen-fin-2026.html">Buen Fin 2026</a></li>'
              '<li><a href="regalos-navidad-2026.html">Regalos de Navidad</a></li><li><a href="guardados.html">Mis guardados</a></li>'
              '<li><a href="aviso-de-afiliados.html">Aviso de afiliados</a></li><li><a href="privacidad.html">Aviso de privacidad</a></li></ul></div>')
HEADER = re.search(r'<header class="site-head">.*?</header>', plantilla, re.S).group(0)
FOOTER = re.search(r'<footer class="site-foot">.*?</footer>', plantilla, re.S).group(0)
FOOTER = re.sub(r'<div><p class="foot-title">Sitio</p>.*?</ul></div>', FOOT_SITIO, FOOTER, flags=re.S)
FONTS = re.search(r'<link rel="preconnect".*?display=swap">', plantilla).group(0)
SCRIPTS = '<script src="datos.js" defer></script><script src="app.js" defer></script>'

OG = {"default": "og-compra-atinada.png", "electro": "og-electro.png", "belleza": "og-belleza.png", "moda": "og-moda.png",
      "mascotas": "og-mascotas.png", "buenfin": "og-buen-fin.png", "regalos": "og-regalos.png", "vs": "og-comparativas.png"}

def extra_head(fname, title, og_key):
    canon = DOMINIO + "/" + ("" if fname == "index.html" else fname)
    return (f'<meta name="robots" content="{"noindex,follow" if fname in ("guardados.html", "404.html") else "index,follow,max-image-preview:large"}">\n'
            f'<meta property="og:site_name" content="Compra Atinada">\n<meta property="og:url" content="{canon}">\n'
            f'<meta property="og:image" content="{DOMINIO}/img/{OG[og_key]}">\n<meta property="og:image:width" content="1200">\n'
            f'<meta property="og:image:height" content="630">\n<meta name="twitter:card" content="summary_large_image">\n'
            '<link rel="icon" href="favicon.svg" type="image/svg+xml">\n<link rel="icon" href="img/icon-192.png" sizes="192x192" type="image/png">\n'
            '<link rel="apple-touch-icon" href="img/apple-touch-icon.png">\n<link rel="manifest" href="manifest.webmanifest">\n')

def ld(obj):
    return '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False, separators=(",", ":")) + "</script>\n"

def migas(html_doc, fname):
    nav_m = re.search(r'<nav class="crumbs".*?</nav>', html_doc, re.S)
    if not nav_m:
        return None
    items, pos = [], 1
    for m in re.finditer(r'<a href="(.*?)">(.*?)</a>|<span aria-current="page">(.*?)</span>', nav_m.group(0)):
        if m.group(1):
            u = m.group(1).split("#")[0]
            url = DOMINIO + "/" + ("" if u == "index.html" else u)
            if "#" in m.group(1):
                url = DOMINIO + "/" + m.group(1)
            items.append({"@type": "ListItem", "position": pos, "name": html.unescape(m.group(2)), "item": url})
        else:
            items.append({"@type": "ListItem", "position": pos, "name": html.unescape(m.group(3)),
                          "item": DOMINIO + "/" + fname})
        pos += 1
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": items}

ORG = {"@type": "Organization", "name": "Compra Atinada", "url": DOMINIO + "/", "logo": DOMINIO + "/img/icon-512.png"}

def share(fname, titulo):
    url = DOMINIO + "/" + fname
    q = urllib.parse.quote
    wa = "https://wa.me/?text=" + q(f"{titulo} {url}")
    fb = "https://www.facebook.com/sharer/sharer.php?u=" + q(url)
    pin = "https://www.pinterest.com/pin/create/button/?url=" + q(url) + "&description=" + q(titulo)
    xx = "https://x.com/intent/post?url=" + q(url) + "&text=" + q(titulo)
    return (f'<div class="share" data-share data-url="{esc(url)}" data-title="{esc(titulo)}"><span class="share-label">Compartir:</span>'
            f'<a class="share-btn share-wa" href="{esc(wa)}" target="_blank" rel="noopener">WhatsApp</a>'
            f'<a class="share-btn" href="{esc(fb)}" target="_blank" rel="noopener">Facebook</a>'
            f'<a class="share-btn" href="{esc(pin)}" target="_blank" rel="noopener">Pinterest</a>'
            f'<a class="share-btn" href="{esc(xx)}" target="_blank" rel="noopener">X</a>'
            '<button type="button" class="share-btn" data-copy>Copiar enlace</button>'
            '<button type="button" class="share-btn share-native" data-native hidden>Más opciones</button></div>')

def pagina(fname, title, desc, main, og_key="default", actual=None, ldx=()):
    """Página nueva completa con el mismo diseño."""
    head = (f'<!doctype html>\n<html lang="es-MX">\n<head>\n<meta charset="utf-8">\n'
            '<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">\n'
            f'<title>{esc(title)}</title>\n<meta name="description" content="{esc(desc)}">\n'
            f'<link rel="canonical" href="{DOMINIO}/{fname}">\n<meta property="og:title" content="{esc(title)}">\n'
            f'<meta property="og:description" content="{esc(desc)}">\n<meta property="og:type" content="article">\n'
            '<meta property="og:locale" content="es_MX">\n<meta name="theme-color" content="#0f4f42">\n'
            + extra_head(fname, title, og_key) + FONTS + '\n<link rel="stylesheet" href="estilos.css">\n')
    body = f'<a class="skip" href="#contenido">Saltar al contenido</a>\n{HEADER}\n<main id="contenido">\n{main}\n</main>\n{FOOTER}\n{SCRIPTS}\n'
    doc = head + "".join(ld(x) for x in ldx) + "</head>\n<body>\n" + body + "</body>\n</html>\n"
    doc = re.sub(r'<nav class="main-nav".*?</nav>', nav(actual or fname), doc, flags=re.S)
    b = migas(doc, fname)
    if b:
        doc = doc.replace("</head>", ld(b) + "</head>", 1)
    return doc

def articulo(headline, desc, fname):
    return {"@context": "https://schema.org", "@type": "Article", "headline": headline, "description": desc,
            "inLanguage": "es-MX", "datePublished": HOY, "dateModified": HOY, "author": ORG, "publisher": ORG,
            "image": DOMINIO + "/img/" + OG["default"], "mainEntityOfPage": DOMINIO + "/" + fname}

def crumbs(*pares):
    out = ['<nav class="crumbs" aria-label="Ruta">']
    for i, (href, txt) in enumerate(pares):
        if i:
            out.append('<span aria-hidden="true">/</span>')
        out.append(f'<a href="{href}">{txt}</a>' if href else f'<span aria-current="page">{txt}</span>')
    return "".join(out) + "</nav>"

# ================================================================ páginas nuevas
nuevas = {}

# ---------- Comparativas A vs B
def minus(v):
    w = v.split(" ")[0].rstrip(",.;:")
    if len(w) > 1 and w[0].isupper() and w[1:].islower() and w.isalpha() and w not in ("Mujer", "Hombre"):
        return v[0].lower() + v[1:]
    return v

def frase_dif(campo, va, vb, a, b):
    return (f'<li><strong>{esc(campo)}</strong><span class="vs-par"><span><b>{esc(CORTO[a["slug"]])}:</b> {esc(va)}</span>'
            f'<span><b>{esc(CORTO[b["slug"]])}:</b> {esc(vb)}</span></span></li>')

for a, b in VS:
    sub = SUBS[a["sub"]]
    fname = vs_url(a, b)
    A, B = CORTO[a["slug"]], CORTO[b["slug"]]
    titulo = f"{A} vs {B}: diferencias y cuál conviene"
    desc = f"Comparamos {A} y {B} lado a lado: {', '.join(c.lower() for c in sub['campos'][:3])} y más. Te decimos para quién conviene cada uno."
    difs = [(c, a["specs"].get(c, "—"), b["specs"].get(c, "—")) for c in sub["campos"] if a["specs"].get(c) != b["specs"].get(c)]
    filas = "".join(
        f'<tr class="{"dif" if a["specs"].get(c) != b["specs"].get(c) else ""}"><th scope="row">{esc(c)}</th>'
        f'<td>{esc(a["specs"].get(c, "—"))}</td><td>{esc(b["specs"].get(c, "—"))}</td></tr>' for c in sub["campos"])
    def col(p, X):
        return (f'<section class="panel vs-col"><p class="eyebrow">{esc(p["marca"])}</p><h2>Elige {esc(X)} si…</h2>'
                f'<p>{p["para"]}</p><h3>Ventajas</h3><ul class="list-good">{"".join(f"<li>{v}</li>" for v in p["ventajas"])}</ul>'
                f'<h3>A considerar</h3><ul class="list-warn">{"".join(f"<li>{v}</li>" for v in p["contras"])}</ul>'
                f'<div class="vs-actions"><a class="btn btn-tienda" href="{esc(p["tienda"])}" target="_blank" rel="nofollow sponsored noopener">Ver precio en Mercado Libre<span class="sr"> (abre Mercado Libre en otra pestaña)</span></a>'
                f'<a class="btn btn-ghost" href="{p["url"]}">Ver ficha completa</a></div></section>')
    otras = [(x, y) for x, y in VS if x["sub"] == a["sub"] and (x, y) != (a, b)]
    otras_html = ("".join(f'<li><a href="{vs_url(x, y)}">{esc(CORTO[x["slug"]])} vs {esc(CORTO[y["slug"]])}</a></li>' for x, y in otras))
    main = (f'<article class="wrap article page-top vs-page">'
            + crumbs(("index.html", "Inicio"), ("comparativas.html", "Comparativas"), (None, f"{esc(A)} vs {esc(B)}"))
            + f'<h1>{esc(A)} vs {esc(B)}</h1><p class="small muted">Actualizado: octubre de 2026 · {esc(sub["nombre"])}</p>'
            f'<p class="lead">Estos dos modelos de {esc(sub["nombre"].lower())} están entre los más buscados en Mercado Libre México. Aquí tienes en qué se parecen, en qué se distinguen y para quién conviene cada uno.</p>'
            + share(fname, f"{A} vs {B}: ¿cuál conviene?")
            + (f'<h2>Las diferencias en corto</h2><ul class="vs-difs">{"".join(frase_dif(c, x, y, a, b) for c, x, y in difs)}</ul>' if difs else "")
            + f'<h2>Ficha técnica lado a lado</h2><div class="table-scroll"><table class="compare-mini vs-table"><thead><tr><th scope="col"><span class="sr">Característica</span></th>'
            f'<th scope="col"><a href="{a["url"]}">{esc(A)}</a></th><th scope="col"><a href="{b["url"]}">{esc(B)}</a></th></tr></thead><tbody>{filas}</tbody></table></div>'
            '<p class="small muted">Las filas resaltadas son las que cambian entre un modelo y otro.</p>'
            f'</article><div class="wrap vs-grid">{col(a, A)}{col(b, B)}</div>'
            f'<section class="wrap section"><div class="section-head"><h2>Sigue comparando</h2></div>'
            f'<ul class="link-list">{otras_html}<li><a href="{GUIA[a["sub"]]}">Guía: qué revisar antes de comprar {esc(sub["nombre"].lower())}</a></li>'
            f'<li><a href="comparador.html#{a["sub"]}--{a["slug"]}">Comparar todos los modelos en el comparador</a></li></ul></section>'
            '<p class="wrap small muted vs-note">Enlaces de afiliado. El precio, las opiniones de compradores y la disponibilidad se consultan en Mercado Libre.</p>')
    nuevas[fname] = pagina(fname, f"{titulo} | Compra Atinada", desc, main, "vs", "comparativas.html",
                           [articulo(titulo, desc, fname)])

# Índice de comparativas
secs = []
for sub in CA["orden"]:
    pares = [(a, b) for a, b in VS if a["sub"] == sub]
    if not pares:
        continue
    secs.append(f'<section class="section"><h2>{esc(SUBS[sub]["nombre"])}</h2><ul class="vs-index">'
                + "".join(f'<li><a href="{vs_url(a, b)}"><span class="vs-ico">{ICON(SUBS[sub]["icono"], "mini-ico")}</span>'
                          f'<span>{esc(CORTO[a["slug"]])} <em>vs</em> {esc(CORTO[b["slug"]])}</span></a></li>' for a, b in pares)
                + "</ul></section>")
desc = "Comparativas uno a uno de los productos más buscados en Mercado Libre México: freidoras de aire, audífonos, sérums, protectores solares, relojes, perfumes y artículos para mascotas."
nuevas["comparativas.html"] = pagina(
    "comparativas.html", "Comparativas A vs B: cuál conviene más | Compra Atinada", desc,
    '<div class="wrap page-top">' + crumbs(("index.html", "Inicio"), (None, "Comparativas")) +
    '<h1>Comparativas: ¿cuál conviene más?</h1><p class="lead">¿Dudas entre dos modelos? Elige la pareja y ve las diferencias en un minuto.</p></div>'
    f'<div class="wrap">{"".join(secs)}</div>', "vs",
    ldx=[{"@context": "https://schema.org", "@type": "CollectionPage", "name": "Comparativas A vs B", "description": desc,
          "url": DOMINIO + "/comparativas.html", "inLanguage": "es-MX",
          "mainEntity": {"@type": "ItemList", "numberOfItems": len(VS), "itemListElement": [
              {"@type": "ListItem", "position": i + 1, "url": DOMINIO + "/" + vs_url(a, b),
               "name": f"{CORTO[a['slug']]} vs {CORTO[b['slug']]}"} for i, (a, b) in enumerate(VS)]}}])

# ---------- Buen Fin 2026
faq_bf = [
    ("¿Cuándo es el Buen Fin 2026?", "Del viernes 13 al martes 17 de noviembre de 2026."),
    ("¿Cuántos días dura?", "Cinco días, del 13 al 17 de noviembre."),
    ("¿Cómo sé si un descuento es real?", "Anota hoy el precio del producto que te interesa y compáralo con el precio de esos días. Si el precio “antes” es más alto que el que viste en octubre, el descuento no es real."),
    ("¿Conviene comprar a meses sin intereses?", "Solo si el precio a meses es igual al de contado y la mensualidad cabe en tu presupuesto. Revisa siempre el precio total que vas a pagar."),
    ("¿Qué reviso antes de comprar en Mercado Libre?", "La reputación del vendedor, si es tienda oficial, el tiempo de entrega estimado, la garantía y las opiniones de otros compradores."),
]
temas = []
for sub in CA["orden"]:
    ps = [p["slug"] for p in PRODS if p["sub"] == sub]
    v = [(a, b) for a, b in VS if a["sub"] == sub]
    link_vs = f' · <a href="{vs_url(*v[0])}">{esc(CORTO[v[0][0]["slug"]])} vs {esc(CORTO[v[0][1]["slug"]])}</a>' if v else ""
    temas.append(f'<section class="section" id="bf-{sub}"><div class="section-head"><h2>{esc(SUBS[sub]["nombre"])}</h2>'
                 f'<p class="links-row"><a href="{GUIA[sub]}">Qué revisar antes de comprar</a><a href="comparador.html#{sub}">Comparar</a></p></div>'
                 + (f'<p class="muted small">Comparativa rápida: {link_vs[3:]}</p>' if v else "") + f'{grid(ps)}</section>')
desc = "El Buen Fin 2026 es del 13 al 17 de noviembre. Prepara tu lista: compara freidoras, audífonos, sérums, relojes, perfumes y productos para mascotas, y aprende a detectar descuentos falsos."
bf_title = "Buen Fin 2026: fechas, qué comprar y cómo detectar descuentos reales"
nuevas["buen-fin-2026.html"] = pagina(
    "buen-fin-2026.html", f"{bf_title} | Compra Atinada", desc,
    '<article class="wrap article page-top">' + crumbs(("index.html", "Inicio"), (None, "Buen Fin 2026")) +
    '<p class="kicker">Del 13 al 17 de noviembre de 2026</p>'
    f'<h1>Buen Fin 2026: prepara tu lista y compra a la primera</h1>'
    '<p class="small muted">Actualizado: octubre de 2026</p>'
    '<p class="lead">El Buen Fin 2026 dura cinco días: del viernes 13 al martes 17 de noviembre. Los mejores precios se acaban rápido, así que conviene llegar con el modelo ya elegido. Aquí te ayudamos a decidir antes.</p>'
    + share("buen-fin-2026.html", "Buen Fin 2026: compara antes de comprar") +
    '<div class="countdown" data-countdown="2026-11-13T00:00:00-06:00" data-end="2026-11-18T00:00:00-06:00" hidden></div>'
    '<h2>Tu plan en 4 pasos</h2><ol class="criteria">'
    '<li><strong>Elige ahora qué necesitas.</strong> Usa las guías y las comparativas de abajo para decidir el modelo antes de que empiecen las ofertas.</li>'
    '<li><strong>Guarda tus favoritos.</strong> Toca el corazón ♡ en cada producto; quedan en <a href="guardados.html">Mis guardados</a> para revisarlos rápido el 13 de noviembre.</li>'
    '<li><strong>Anota el precio de hoy.</strong> Así sabrás si el descuento del Buen Fin es real.</li>'
    '<li><strong>Revisa al vendedor.</strong> Reputación, tienda oficial, tiempo de entrega y garantía, antes de pagar.</li></ol>'
    '<h2>Preguntas frecuentes</h2><div class="faq">'
    + "".join(f"<details><summary>{esc(q)}</summary><p>{esc(r)}</p></details>" for q, r in faq_bf) +
    '</div></article>'
    f'<div class="wrap">{"".join(temas)}</div>', "buenfin",
    ldx=[articulo(bf_title, desc, "buen-fin-2026.html"),
         {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
             {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": r}} for q, r in faq_bf]}])

# ---------- Regalos de Navidad
grupos = [
    ("Para quien cocina en casa", "Una freidora de aire es de los regalos que más se usan todo el año.", ["ninja-af101", "oster-ckstaf40wddf", "ninja-foodi-dz201"]),
    ("Para quien vive con audífonos puestos", "Para el trayecto, el gimnasio o las juntas desde casa.", ["sony-wh-1000xm5", "soundcore-life-q30", "jbl-tune-520bt"]),
    ("Para quien cuida su piel", "Sérums y protectores solares: fáciles de regalar y de usar diario.", ["loreal-revitalift-acido-hialuronico", "the-ordinary-niacinamide-zinc", "la-roche-posay-anthelios-uvmune-400"]),
    ("Relojes que se regalan fácil", "Desde un clásico digital hasta un automático para quien aprecia la maquinaria.", ["casio-a158wa-1", "timex-weekender-38", "seiko-5-sports-srpk89"]),
    ("Perfumes", "Dos perfumes para mujer y un clásico fresco para hombre.", ["carolina-herrera-good-girl-edp", "ariana-grande-cloud-edp", "armani-acqua-di-gio-edt"]),
    ("Para quien tiene perro o gato", "Agua fresca y comida a sus horas, aunque no haya nadie en casa.", ["momovida-bebedero-2-2l", "oneisall-pfd-002-pro", "dakuly-comedero-wifi-4l"]),
    ("Para el intercambio", "Modelos sencillos y populares, buenos para un intercambio navideño.", ["casio-a158wa-1", "jbl-tune-520bt", "garnier-express-aclara-serum", "bebedero-acero-inoxidable-2l"]),
]
desc = "Ideas de regalo para Navidad 2026 y Día de Reyes: freidoras de aire, audífonos, cuidado de la piel, relojes, perfumes y regalos para quien tiene mascota. Compara y pide con tiempo."
rg_title = "Regalos de Navidad 2026: ideas que sí se usan"
nuevas["regalos-navidad-2026.html"] = pagina(
    "regalos-navidad-2026.html", f"{rg_title} | Compra Atinada", desc,
    '<article class="wrap article page-top">' + crumbs(("index.html", "Inicio"), (None, "Regalos de Navidad")) +
    '<p class="kicker">Navidad y Día de Reyes</p><h1>Regalos de Navidad 2026: ideas que sí se usan</h1>'
    '<p class="small muted">Actualizado: octubre de 2026</p>'
    '<p class="lead">Ideas organizadas por tipo de persona, con la ficha técnica a un clic para que regales a la primera. Consejo: en diciembre las entregas se tardan más; revisa la fecha estimada de llegada en Mercado Libre antes de pagar.</p>'
    + share("regalos-navidad-2026.html", "Ideas de regalo para Navidad 2026") +
    '<nav class="toc" aria-label="En esta página"><p class="foot-title">Ir a</p><ul>'
    + "".join(f'<li><a href="#rg-{i}">{esc(t)}</a></li>' for i, (t, _, _) in enumerate(grupos)) +
    '</ul></nav></article><div class="wrap">'
    + "".join(f'<section class="section" id="rg-{i}"><div class="section-head"><h2>{esc(t)}</h2><p class="muted">{esc(sub)}</p></div>{grid(sl)}</section>'
              for i, (t, sub, sl) in enumerate(grupos)) + "</div>", "regalos",
    ldx=[articulo(rg_title, desc, "regalos-navidad-2026.html")])

# ---------- Guardados
nuevas["guardados.html"] = pagina(
    "guardados.html", "Mis guardados | Compra Atinada", "Los productos que guardaste en Compra Atinada para comparar después.",
    '<div class="wrap page-top">' + crumbs(("index.html", "Inicio"), (None, "Mis guardados")) +
    '<h1>Mis guardados</h1><p class="lead">Los productos que marcaste con ♡. Se guardan solo en este navegador.</p></div>'
    '<section class="wrap section"><div id="guardados-lista" class="grid"></div>'
    '<p id="guardados-vacio" class="cmp-empty">Todavía no guardas productos. Toca ♡ Guardar en cualquier ficha para tenerla aquí.</p></section>')

# ---------- 404
nuevas["404.html"] = pagina(
    "404.html", "Página no encontrada | Compra Atinada", "La página que buscas no existe.",
    '<div class="wrap page-top"><h1>No encontramos esa página</h1><p class="lead">Puede que el enlace haya cambiado. Prueba con el buscador del inicio o entra a una categoría.</p>'
    '<p><a class="btn btn-primary" href="index.html">Ir al inicio</a> <a class="btn btn-ghost" href="guias.html">Ver guías</a></p></div>')

# ================================================================ páginas existentes
def og_de(fname):
    if "electro" in fname or "freidora" in fname or "audifono" in fname: return "electro"
    if "belleza" in fname or "serum" in fname or "protector" in fname: return "belleza"
    if "moda" in fname or "reloj" in fname or "perfume" in fname: return "moda"
    if "mascota" in fname or "fuente" in fname or "comedero" in fname: return "mascotas"
    return "default"

def og_prod(p):
    return CAT_DE_SUB[p["sub"]]

existentes = {}
for fname in sorted(os.listdir(ORIG)):
    if not fname.endswith(".html"):
        continue
    doc = rd(fname)
    if fname == "index.html":
        # el archivo publicado viene envuelto por el visor: lo convertimos en documento completo
        body = doc.split("<body>", 1)[1].rsplit("</body>", 1)[0]
        headpart = body.split('<a class="skip"', 1)[0]
        rest = '<a class="skip"' + body.split('<a class="skip"', 1)[1]
        headpart = headpart.replace('<meta name="claude:viewport-fit-sides" content="cover">\n', "")
        doc = ('<!doctype html>\n<html lang="es-MX">\n<head>\n<meta charset="utf-8">\n'
               '<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">\n'
               + headpart.strip() + "\n</head>\n<body>\n" + rest.strip() + "\n</body>\n</html>\n")
    title = html.unescape(re.search(r"<title>(.*?)</title>", doc).group(1))
    p = next((x for x in PRODS if x["url"] == fname), None)
    ogk = og_prod(p) if p else og_de(fname)
    doc = doc.replace('<link rel="preconnect"', extra_head(fname, title, ogk) + '<link rel="preconnect"', 1)
    doc = re.sub(r'<nav class="main-nav".*?</nav>', nav(fname), doc, flags=re.S)
    doc = re.sub(r'<footer class="site-foot">.*?</footer>', FOOTER, doc, flags=re.S)
    doc = re.sub(r'<script src="datos.js"></script><script src="app.js"></script>\s*', "", doc)
    doc = doc.replace("</body>", SCRIPTS + "\n</body>", 1)
    lds = []
    b = migas(doc, fname)
    if b: lds.append(b)

    if fname == "index.html":
        lds.append({"@context": "https://schema.org", "@type": "WebSite", "name": "Compra Atinada", "url": DOMINIO + "/",
                    "inLanguage": "es-MX", "publisher": ORG,
                    "potentialAction": {"@type": "SearchAction", "target": {"@type": "EntryPoint", "urlTemplate": DOMINIO + "/?q={search_term_string}"},
                                        "query-input": "required name=search_term_string"}})
        lds.append(dict({"@context": "https://schema.org"}, **ORG))
        temporada = (
            '<section class="wrap season" aria-label="Temporada de compras">'
            '<a class="season-card season-bf" href="buen-fin-2026.html"><span class="season-kicker">13 al 17 de noviembre</span>'
            '<strong>Buen Fin 2026</strong><span>Elige tu modelo antes y detecta los descuentos reales.</span>'
            '<span class="countdown countdown-mini" data-countdown="2026-11-13T00:00:00-06:00" data-end="2026-11-18T00:00:00-06:00" hidden></span></a>'
            '<a class="season-card season-rg" href="regalos-navidad-2026.html"><span class="season-kicker">Navidad y Reyes</span>'
            '<strong>Ideas de regalo</strong><span>Organizadas por tipo de persona: cocina, música, piel, relojes, mascotas.</span></a>'
            '<a class="season-card season-vs" href="comparativas.html"><span class="season-kicker">' + str(len(VS)) + ' comparativas</span>'
            '<strong>¿Este o aquel?</strong><span>Dos modelos frente a frente y para quién conviene cada uno.</span></a>'
            '</section>')
        doc = doc.replace('<section class="wrap section"><div class="section-head"><h2>Categorías</h2>', temporada +
                          '\n<section class="wrap section" id="vistos-sec" hidden><div class="section-head"><h2>Viste recientemente</h2></div><div id="vistos" class="grid"></div></section>\n'
                          '<section class="wrap section"><div class="section-head"><h2>Categorías</h2>', 1)
        populares = [VS[0], VS[3], VS[6], VS[9], VS[12]]
        doc = doc.replace('<section class="wrap section"><div class="section-head"><h2>Guías de compra</h2>',
                          '<section class="wrap section"><div class="section-head"><h2>Comparativas populares</h2><p class="links-row"><a href="comparativas.html">Ver todas</a></p></div>'
                          '<ul class="vs-index">' + "".join(
                              f'<li><a href="{vs_url(a, b)}"><span class="vs-ico">{ICON(SUBS[a["sub"]]["icono"], "mini-ico")}</span><span>{esc(CORTO[a["slug"]])} <em>vs</em> {esc(CORTO[b["slug"]])}</span></a></li>'
                              for a, b in populares) + '</ul></section>\n'
                          '<section class="wrap section"><div class="section-head"><h2>Guías de compra</h2>', 1)
        doc = doc.replace('<ul id="resultados"', '<p class="search-hint small">Ejemplos: <a href="?q=freidora">freidora</a> · <a href="?q=perfume">perfume</a> · <a href="?q=gato">gato</a></p>\n<ul id="resultados"', 1)

    elif fname.startswith("guia-") and fname != "guias.html":
        sub = next(k for k, v in GUIA.items() if v == fname)
        h1 = html.unescape(re.search(r"<h1>(.*?)</h1>", doc).group(1))
        dsc = html.unescape(re.search(r'<meta name="description" content="(.*?)">', doc).group(1))
        lds.append(articulo(h1, dsc, fname))
        doc = re.sub(r'(<p class="small muted">Actualizado:.*?</p>)', lambda m: m.group(1) + "\n" + share(fname, h1), doc, count=1)
        v = [(a, b) for a, b in VS if a["sub"] == sub]
        if v:
            bloque = ('<h2>Comparativas uno a uno</h2><ul class="vs-index">' + "".join(
                f'<li><a href="{vs_url(a, b)}"><span class="vs-ico">{ICON(SUBS[sub]["icono"], "mini-ico")}</span><span>{esc(CORTO[a["slug"]])} <em>vs</em> {esc(CORTO[b["slug"]])}</span></a></li>'
                for a, b in v) + "</ul>")
            doc = doc.replace("</article>", bloque + "\n</article>", 1)

    elif p:
        doc = doc.replace('<main id="contenido">', f'<main id="contenido" data-producto="{p["slug"]}">', 1)
        doc = doc.replace('<a class="btn btn-ghost btn-lg" href="comparador.html',
                          f'<button type="button" class="btn btn-ghost btn-lg fav" data-fav="{p["slug"]}" aria-pressed="false"><span aria-hidden="true" class="fav-ico">♡</span> <span class="fav-txt">Guardar</span></button><a class="btn btn-ghost btn-lg" href="comparador.html', 1)
        doc = re.sub(r'(<p class="small muted">Enlace de afiliado\..*?</p>)', lambda m: m.group(1) + "\n" + share(fname, p["nombre"]), doc, count=1)
        v = vs_de(p["slug"])
        if v:
            bloque = (f'<section class="wrap section"><div class="section-head"><h2>{esc(CORTO[p["slug"]])} frente a otros modelos</h2></div><ul class="vs-index">' + "".join(
                f'<li><a href="{vs_url(a, b)}"><span class="vs-ico">{ICON(SUBS[p["sub"]]["icono"], "mini-ico")}</span><span>{esc(CORTO[a["slug"]])} <em>vs</em> {esc(CORTO[b["slug"]])}</span></a></li>'
                for a, b in v) + "</ul></section>\n")
            doc = doc.replace('<section class="wrap section"><div class="section-head"><h2>Otras opciones', bloque + '<section class="wrap section"><div class="section-head"><h2>Otras opciones', 1)

    elif fname.startswith("categoria-"):
        ps = re.findall(r'<h3 class="card-title"><a href="(producto-.*?\.html)">(.*?)</a>', doc)
        lds.append({"@context": "https://schema.org", "@type": "CollectionPage", "name": title.split(" | ")[0], "url": DOMINIO + "/" + fname,
                    "inLanguage": "es-MX", "mainEntity": {"@type": "ItemList", "numberOfItems": len(ps), "itemListElement": [
                        {"@type": "ListItem", "position": i + 1, "url": DOMINIO + "/" + u, "name": html.unescape(n)} for i, (u, n) in enumerate(ps)]}})

    elif fname == "guias.html":
        doc = doc.replace("</div>\n</main>", '<section class="section"><h2>Temporada</h2><ul class="guide-list">'
                          '<li><a href="buen-fin-2026.html">Buen Fin 2026: prepara tu lista y compra a la primera</a></li>'
                          '<li><a href="regalos-navidad-2026.html">Regalos de Navidad 2026: ideas que sí se usan</a></li>'
                          '<li><a href="comparativas.html">Comparativas A vs B: ¿cuál conviene más?</a></li></ul></section></div>\n</main>', 1)

    doc = doc.replace("</head>", "".join(ld(x) for x in lds) + "</head>", 1)
    existentes[fname] = doc

TODAS = dict(existentes, **nuevas)
for f, d in TODAS.items():
    wr(f, d)

# ================================================================ estáticos
shutil.copy(os.path.join(ORIG, "datos.js"), os.path.join(OUT, "datos.js"))
css = rd("estilos.css") + open("/home/claude/atinada/extra.css", encoding="utf-8").read()
wr("estilos.css", css)
wr("app.js", rd("app.js") + "\n" + open("/home/claude/atinada/extra.js", encoding="utf-8").read())

# sitemap y robots
def prioridad(f):
    if f == "index.html": return "1.0"
    if f in ("buen-fin-2026.html", "regalos-navidad-2026.html"): return "0.9"
    if f.startswith(("categoria-", "guia-", "comparativas", "guias")): return "0.8"
    if f.startswith(("producto-", "vs-")): return "0.7"
    return "0.3"
urls = sorted(f for f in TODAS if f not in ("guardados.html", "404.html"))
urls.sort(key=lambda f: -float(prioridad(f)))
wr("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(
    f'  <url><loc>{DOMINIO}/{"" if f == "index.html" else f}</loc><lastmod>{HOY}</lastmod><priority>{prioridad(f)}</priority></url>\n' for f in urls) + "</urlset>\n")
wr("robots.txt", f"User-agent: *\nAllow: /\nDisallow: /guardados.html\n\nSitemap: {DOMINIO}/sitemap.xml\n")

# manifest y service worker
wr("manifest.webmanifest", json.dumps({
    "name": "Compra Atinada", "short_name": "Compra Atinada", "lang": "es-MX",
    "description": "Compara antes de comprar en Mercado Libre México.", "start_url": "./index.html?app=1", "scope": "./",
    "display": "standalone", "background_color": "#f4f7f6", "theme_color": "#0f4f42",
    "icons": [{"src": "img/icon-192.png", "sizes": "192x192", "type": "image/png"},
              {"src": "img/icon-512.png", "sizes": "512x512", "type": "image/png"},
              {"src": "img/icon-512-maskable.png", "sizes": "512x512", "type": "image/png", "purpose": "maskable"}]},
    ensure_ascii=False, indent=1))
wr("sw.js", """/* Compra Atinada: funciona sin conexión con lo último que viste. */
var V = "ca-v1";
var BASE = ["./", "index.html", "estilos.css", "app.js", "datos.js", "guardados.html", "404.html", "favicon.svg"];
self.addEventListener("install", function (e) {
  e.waitUntil(caches.open(V).then(function (c) { return c.addAll(BASE); }).then(function () { return self.skipWaiting(); }));
});
self.addEventListener("activate", function (e) {
  e.waitUntil(caches.keys().then(function (ks) {
    return Promise.all(ks.filter(function (k) { return k !== V; }).map(function (k) { return caches.delete(k); }));
  }).then(function () { return self.clients.claim(); }));
});
self.addEventListener("fetch", function (e) {
  var r = e.request;
  if (r.method !== "GET" || new URL(r.url).origin !== location.origin) return;
  if (r.mode === "navigate") {
    e.respondWith(fetch(r).then(function (res) {
      var copy = res.clone(); caches.open(V).then(function (c) { c.put(r, copy); }); return res;
    }).catch(function () {
      return caches.match(r).then(function (m) { return m || caches.match("index.html"); });
    }));
    return;
  }
  e.respondWith(caches.match(r).then(function (m) {
    var net = fetch(r).then(function (res) {
      var copy = res.clone(); caches.open(V).then(function (c) { c.put(r, copy); }); return res;
    });
    return m || net;
  }));
});
""")

# .htaccess para Hostinger (https, compresión, caché, 404)
wr(".htaccess", """# Compra Atinada en Hostinger
ErrorDocument 404 /404.html
RewriteEngine On
RewriteCond %{HTTPS} off
RewriteRule ^ https://%{HTTP_HOST}%{REQUEST_URI} [L,R=301]

<IfModule mod_deflate.c>
  AddOutputFilterByType DEFLATE text/html text/css application/javascript text/javascript application/json image/svg+xml application/manifest+json application/xml
</IfModule>
<IfModule mod_expires.c>
  ExpiresActive On
  ExpiresByType text/html "access plus 0 seconds"
  ExpiresByType text/css "access plus 7 days"
  ExpiresByType application/javascript "access plus 7 days"
  ExpiresByType text/javascript "access plus 7 days"
  ExpiresByType image/png "access plus 30 days"
  ExpiresByType image/svg+xml "access plus 30 days"
</IfModule>
<Files "sw.js">
  Header set Cache-Control "no-cache"
</Files>
AddType application/manifest+json .webmanifest
""")
wr("favicon.svg", '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32"><rect width="32" height="32" rx="8" fill="#0f4f42"/><circle cx="16" cy="16" r="10" fill="none" stroke="#fff" stroke-width="3"/><circle cx="16" cy="16" r="4" fill="#ffb31a"/></svg>')

json.dump({"vs": len(VS), "paginas": len(TODAS), "urls_sitemap": len(urls)}, open("/home/claude/atinada/resumen.json", "w"))
print("VS", len(VS), "paginas", len(TODAS), "sitemap", len(urls))

# ---------------------------------------------------------------- marca
MARCA = "Lo quieres"
for raiz, _, fs in os.walk(OUT):
    for f in fs:
        if f.endswith((".html", ".js", ".css", ".xml", ".txt", ".webmanifest")):
            ruta = os.path.join(raiz, f)
            t = open(ruta, encoding="utf-8").read()
            t2 = t.replace("Compra Atinada", MARCA).replace("https://www.tudominio.mx", DOMINIO)
            if t2 != t:
                open(ruta, "w", encoding="utf-8").write(t2)
ix = os.path.join(OUT, "index.html")
t = open(ix, encoding="utf-8").read()
t = t.replace("<title>Lo quieres</title>", "<title>Lo quieres: compara antes de comprar en Mercado Libre México</title>", 1)
t = t.replace('<meta property="og:title" content="Lo quieres">', '<meta property="og:title" content="Lo quieres: compara antes de comprar">', 1)
open(ix, "w", encoding="utf-8").write(t)
if os.path.exists(os.path.join(OUT, ".htaccess")):
    os.remove(os.path.join(OUT, ".htaccess"))
# verificación de Google Search Console (no borrar)
wr("google7c9c58de0693e09c.html", "google-site-verification: google7c9c58de0693e09c.html")
