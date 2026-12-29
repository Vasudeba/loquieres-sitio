# -*- coding: utf-8 -*-
"""Lo quieres v2: genera el sitio completo en sitio2/ con fotos, menú de categorías, buscador con sugerencias,
filtros, 110 fichas, guías y comparativas. Fuentes: base/ (22 productos y textos originales) + nuevos/ (88 productos)."""
import json, re, os, shutil, html, itertools, urllib.parse, glob

DOMINIO = "https://loquieres.netlify.app"
MARCA = "Lo quieres"
HOY = "2026-11-03"
HOY_TXT = "3 de noviembre de 2026"
ROOT = "/home/claude/atinada"
BASE = f"{ROOT}/base"
OUT = f"{ROOT}/sitio2"
V2 = f"{ROOT}/v2"
CSS, JS, DATA = "estilos.v2.css", "app.v2.js", "datos.v2.js"

if os.path.exists(OUT):
    shutil.rmtree(OUT)
os.makedirs(OUT)
rd = lambda n: open(os.path.join(BASE, n), encoding="utf-8").read()
def wr(n, s):
    p = os.path.join(OUT, n); os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, "w", encoding="utf-8").write(s)
esc = lambda s: html.escape(str(s), quote=True)
txt = lambda s: html.unescape(re.sub(r"<[^>]+>", "", s or "")).strip()

# ================================================================ datos
s = rd("datos.js"); CA = json.loads(s[s.index("{"):s.rstrip().rstrip(";").rindex("}") + 1])
ICONOS = dict(CA["iconos"])
cfg = {}; exec(open(f"{ROOT}/nuevos/z_config.py", encoding="utf-8").read(), cfg)
ICONOS.update(cfg["ICONOS_NUEVOS"])
ICONOS["moda"] = '<path d="M27 18a5 5 0 1 1 5 5c-1.6 0-2.5 1.2-2.5 3v3"/><path d="M29.5 29 8 45h48L34.5 29"/>'
CATS = cfg["CATS"]
SUBS = {}
for k, v in CA["subs"].items():
    SUBS[k] = dict(v, nombre=cfg["RENOMBRAR_SUB"].get(k, v["nombre"]))
IMG_VIEJOS = json.load(open(f"{ROOT}/nuevos/imagenes-viejos.json"))

PRODS = []
# Productos originales (textos tomados de sus fichas)
for p in CA["productos"]:
    h = rd(p["url"])
    g = lambda pat: (re.search(pat, h, re.S) or [None, ""])[1]
    PRODS.append(dict(slug=p["slug"], sub=p["sub"], marca=p["marca"], nombre=p["nombre"], enlace=p["tienda"],
        img=IMG_VIEJOS[p["slug"]], precio="", rating="", opiniones="", specs=p["specs"], destacados=p["destacados"],
        lead=txt(g(r'<div class="product-info">.*?<p class="lead">(.*?)</p>')), para=txt(g(r"<h2>¿Para quién es\?</h2><p>(.*?)</p>")),
        ventajas=[txt(x) for x in re.findall(r"<li>(.*?)</li>", g(r'<ul class="list-good">(.*?)</ul>'))],
        contras=[txt(x) for x in re.findall(r"<li>(.*?)</li>", g(r'<ul class="list-warn">(.*?)</ul>'))], viejo=True))
for f in sorted(glob.glob(f"{ROOT}/nuevos/[a-m]_*.py")):
    ns = {}; exec(open(f, encoding="utf-8").read(), ns)
    SUBS.update(ns["SUBS"]); PRODS += [dict(q, viejo=False) for q in ns["P"]]
# Reemplazos de productos que ya no existen (nuevos/r_reemplazos.py)
_rr = {}; exec(open(f"{ROOT}/nuevos/r_reemplazos.py", encoding="utf-8").read(), _rr)
_RR = {q["slug"]: q for q in _rr["P"]}
for _i, _q in enumerate(PRODS):
    _n = _rr["VIEJO_A_NUEVO"].get(_q["slug"], _q["slug"])
    if _n in _RR: PRODS[_i] = dict(_RR[_n], viejo=False)
# Enlaces renovados (nuevos/s_enlaces_dic18.py): publicaciones que se pausaron y dejaban el perfil vacío
_se = {}; exec(open(f"{ROOT}/nuevos/s_enlaces_dic18.py", encoding="utf-8").read(), _se)
for _q in PRODS:
    if _q["slug"] in _se["CAMBIOS"]: _q.update(_se["CAMBIOS"][_q["slug"]])
assert all(any(q["slug"] == k for q in PRODS) for k in _se["CAMBIOS"])
for p in PRODS:
    p["url"] = f"producto-{p['slug']}.html"
    assert p["enlace"].startswith("https://meli.la/"), p["slug"]
    assert p["lead"] and p["para"] and p["ventajas"] and p["contras"], p["slug"]
P = {p["slug"]: p for p in PRODS}
# Actualización semanal (precios de referencia y disponibilidad revisados en Mercado Libre)
ACT_F = f"{ROOT}/nuevos/actualizacion.json"
if os.path.exists(ACT_F):
    ACT = json.load(open(ACT_F, encoding="utf-8"))
    HOY, HOY_TXT = ACT["fecha"], ACT["fecha_txt"]
    for _slug, _v in ACT["productos"].items():
        if _slug not in P: continue
        if _v.get("disponible") is False:
            P[_slug]["agotado"] = True; P[_slug]["precio"] = ""
        elif _v.get("precio"):
            P[_slug]["precio"] = _v["precio"]
assert len(P) == len(PRODS) == 249, len(PRODS)
CAT_DE_SUB = {s: c for c in CATS for s in c["subs"]}
assert set(CAT_DE_SUB) == set(SUBS), set(SUBS) ^ set(CAT_DE_SUB)
ORDEN = [s for c in CATS for s in c["subs"]]
de_sub = lambda sub: [p for p in PRODS if p["sub"] == sub]
num = lambda s: float(str(s).replace(",", "") or 0)
thumb = lambda p: p["img"].replace("D_NQ_NP_2X_", "D_Q_NP_2X_").replace("-F.webp", "-V.webp")

CORTO = {
 "ninja-af101": "Ninja AF101", "oster-ckstaf40wddf": "Oster DiamondForce 4 L", "ninja-foodi-dz201": "Ninja Foodi DZ201",
 "sony-wh-1000xm5": "Sony WH-1000XM5", "jbl-tune-520bt": "JBL Tune 520BT", "soundcore-life-q30": "Soundcore Life Q30",
 "loreal-revitalift-acido-hialuronico": "L'Oréal Revitalift Ácido Hialurónico", "garnier-express-aclara-serum": "Garnier Express Aclara",
 "the-ordinary-niacinamide-zinc": "The Ordinary Niacinamide + Zinc", "la-roche-posay-anthelios-uvmune-400": "La Roche-Posay Anthelios UVmune 400",
 "isdin-fusion-water-magic": "ISDIN Fusion Water Magic", "eucerin-sun-oil-control-dry-touch": "Eucerin Oil Control Dry Touch",
 "casio-a158wa-1": "Casio A158WA-1", "timex-weekender-38": "Timex Weekender 38", "casio-ae-1200whd-world-time": "Casio AE-1200WHD",
 "ariana-grande-cloud-edp": "Ariana Grande Cloud", "carolina-herrera-good-girl-edp": "Carolina Herrera Good Girl",
 "armani-acqua-di-gio-edt": "Armani Acqua di Giò", "momovida-bebedero-2-2l": "Momovida 2.2 L",
 "bebedero-acero-inoxidable-2l": "Bebedero de acero 2 L", "oneisall-pfd-002-pro": "Oneisall PFD-002 PRO", "dakuly-comedero-wifi-4l": "Dakuly Wi-Fi 4 L",
}
CORTO.update(cfg["CORTO"])
corto = lambda p: CORTO.get(p["slug"], p["nombre"])

# Comparativas: las 18 originales (misma lógica y mismas direcciones) + las nuevas
VS = []
for sub in CA["orden"]:
    _fuera = {"sktto-crema-acido-tranexamico-niacinamida-50ml"}  # productos agregados después: no generan comparativas automáticas
    ps = [p for p in PRODS if p["sub"] == sub and p["slug"] not in _fuera]
    for a, b in itertools.combinations(ps, 2):
        if "Para" in a["specs"] and a["specs"]["Para"] != b["specs"]["Para"]:
            continue
        VS.append((a, b))
assert len(VS) == 18, len(VS)
VS += [(P[a], P[b]) for a, b in cfg["VS_NUEVOS"]]
vs_url = lambda a, b: f"vs-{a['slug']}-vs-{b['slug']}.html"
vs_de = lambda slug: [(a, b) for a, b in VS if slug in (a["slug"], b["slug"])]

# Guías
GUIA = {"freidoras-de-aire": "guia-freidoras-de-aire.html", "audifonos-inalambricos": "guia-audifonos-inalambricos.html",
        "serums-faciales": "guia-serums-faciales.html", "protectores-solares": "guia-protectores-solares.html",
        "relojes": "guia-relojes.html", "perfumes": "guia-perfumes.html", "fuentes-de-agua": "guia-fuentes-de-agua.html",
        "comederos-automaticos": "guia-comederos-automaticos.html"}
GUIA_TIT = {}
for sub, f in GUIA.items():
    GUIA_TIT[sub] = txt(re.search(r"<h1>(.*?)</h1>", rd(f)).group(1))
for sub, (f, t, _, _) in cfg["GUIAS_NUEVAS"].items():
    GUIA[sub] = f; GUIA_TIT[sub] = t
assert set(GUIA) == set(SUBS)

# ================================================================ piezas comunes
def icon(n, cls="ico"):
    return f'<svg class="{cls}" viewBox="0 0 64 64" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICONOS[n]}</svg>'
LOGO = '<svg viewBox="0 0 32 32" aria-hidden="true"><circle cx="16" cy="16" r="12" fill="none" stroke="#fff" stroke-width="3"/><circle cx="16" cy="16" r="4.6" fill="#ffb31a"/></svg>'
LUPA = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="m20 20-4-4"/></svg>'
CORAZON = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M12 20s-7-4.4-9.2-9A5 5 0 0 1 12 6a5 5 0 0 1 9.2 5c-2.2 4.6-9.2 9-9.2 9z"/></svg>'
FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link href="https://fonts.googleapis.com/css2?family=Familjen+Grotesk:wght@500;600;700&family=Public+Sans:wght@400;500;600;700;800&display=swap" rel="stylesheet">')
OG = {"default": "og-compra-atinada.png", "electro": "og-electro.png", "belleza": "og-belleza.png", "moda": "og-moda.png",
      "mascotas": "og-mascotas.png", "buenfin": "og-buen-fin.png", "regalos": "og-regalos.png", "vs": "og-comparativas.png"}

def header(actual):
    items = [("regalos-navidad-2026.html", "Regalos de Navidad", "regalo", "hot")] + [(c["url"], c["nombre"], c["icono"], "") for c in CATS] + \
            [("comparador.html", "Comparador", "vs", ""), ("guias.html", "Guías", "serum", "")]
    links = "".join(f'<a href="{u}"{" class=" + chr(34) + c + chr(34) if c else ""}{" aria-current=" + chr(34) + "page" + chr(34) if u == actual else ""}>{icon(i)}{esc(t)}</a>' for u, t, i, c in items)
    return (f'<header class="site-head"><div class="wrap head-row"><a class="logo" href="index.html" aria-label="{MARCA}, inicio">{LOGO}{MARCA}</a>'
            '<form class="hsearch" action="buscar.html" role="search"><label for="q-top" class="sr">Buscar un producto</label>'
            '<input id="q-top" name="q" type="search" placeholder="Busca audífonos, juguetes, perfumes…" autocomplete="off" data-suggest aria-expanded="false">'
            f'<button type="submit">{LUPA}<span>Buscar</span></button><ul class="suggest" hidden></ul></form>'
            f'<a class="head-fav" href="guardados.html">{CORAZON}<span>Guardados</span> <span class="fav-count" data-fav-count hidden></span></a></div>'
            f'<nav class="catbar" aria-label="Categorías"><div class="wrap catbar-row">{links}</div></nav></header>')

FOOTER = ('<footer class="site-foot"><div class="wrap"><div class="foot-grid">'
          f'<div><p class="foot-title">{MARCA}</p><p>Comparamos productos de Mercado Libre México para que compres a la primera: fichas claras, fotos, calificaciones y comparativas lado a lado.</p>'
          '<p>Síguenos: <a href="https://www.instagram.com/loquieres_mx/" rel="noopener" target="_blank">Instagram</a> · <a href="https://www.pinterest.com/loquieres_mx/" rel="noopener" target="_blank">Pinterest</a></p></div>'
          '<div><p class="foot-title">Categorías</p><ul>' + "".join(f'<li><a href="{c["url"]}">{esc(c["nombre"])}</a></li>' for c in CATS) + '</ul></div>'
          '<div><p class="foot-title">Para decidir</p><ul><li><a href="comparador.html">Comparador</a></li><li><a href="comparativas.html">Comparativas A vs B</a></li>'
          '<li><a href="guias.html">Guías de compra</a></li><li><a href="buen-fin-2026.html">Buen Fin 2026</a></li><li><a href="regalos-navidad-2026.html">Regalos de Navidad</a></li>'
          '<li><a href="guardados.html">Mis guardados</a></li></ul></div>'
          '<div><p class="foot-title">Información</p><ul><li><a href="#propon">¿No encuentras un producto? Propónlo</a></li><li><a href="aviso-de-afiliados.html">Aviso de afiliados</a></li><li><a href="privacidad.html">Aviso de privacidad</a></li></ul></div>'
          '</div><p class="foot-legal">Lo quieres participa en el Programa de Afiliados de Mercado Libre: si compras desde nuestros enlaces recibimos una comisión, sin costo extra para ti. '
          f'Precios y calificaciones de referencia tomados de Mercado Libre el {HOY_TXT}; pueden cambiar. Confirma siempre el precio, el vendedor y la garantía antes de pagar.</p></div></footer>')

_campo = 'style="display:block;width:100%;padding:.7em .8em;margin:.3em 0 .9em;font:inherit;border:1px solid #c9c9c9;border-radius:10px;box-sizing:border-box;background:#fff"'
PROPON = ('<section id="propon" aria-labelledby="propon-t" style="background:#eef6f2;border-top:1px solid #d6e8df;padding:2.2em 0;scroll-margin-top:90px">'
    '<div class="wrap" style="max-width:720px">'
    '<h2 id="propon-t" style="margin-top:0">¿No encuentras el producto que buscas? Propónlo</h2>'
    '<p>Dinos qué producto quieres y lo agregamos a Lo quieres con todo: ficha descriptiva, características, calificación y opiniones, precio de referencia y comparativa contra otras opciones.</p>'
    '<form data-propon onsubmit="return false">'
    f'<label for="pp-prod"><strong>¿Qué producto buscas?</strong></label><input id="pp-prod" placeholder="Ej.: freidora de aire de 5 L, perfume Lattafa, audífonos para correr" {_campo}>'
    f'<label for="pp-det">Detalles (opcional)</label><input id="pp-det" placeholder="Marca, presupuesto aproximado, para quién es…" {_campo}>'
    '<p style="display:flex;flex-wrap:wrap;gap:.6em;margin:.2em 0 0"><button type="button" class="btn btn-tienda" data-via="ig">Proponer por Instagram</button>'
    '<button type="button" class="btn btn-tienda" data-via="mail">Proponer por correo</button></p>'
    '<p data-propon-ok hidden style="margin:.8em 0 0;font-weight:600"></p></form>'
    '<p style="font-size:.92em;margin:1em 0 0">También puedes mandarnos un mensaje directo en <a href="https://ig.me/m/loquieres_mx" target="_blank" rel="noopener">Instagram</a> o '
    '<a href="https://www.tiktok.com/@loquieres_mx" target="_blank" rel="noopener">TikTok</a> (@loquieres_mx) o escribir a <a href="mailto:loquieresmx@gmail.com?subject=Propongo%20un%20producto">loquieresmx@gmail.com</a>. Es gratis.</p>'
    '<script>(function(){var f=document.querySelector("[data-propon]");if(!f)return;f.addEventListener("click",function(e){var b=e.target.closest("[data-via]");if(!b)return;'
    'var p=document.getElementById("pp-prod"),v=p.value.trim();if(!v){p.focus();return}'
    'var t="Hola, Lo quieres. Propongo este producto: "+v,d=document.getElementById("pp-det").value.trim();if(d)t+="\\nDetalles: "+d;'
    'var ok=f.querySelector("[data-propon-ok]");'
    'if(b.dataset.via=="mail"){location.href="mailto:loquieresmx@gmail.com?subject="+encodeURIComponent("Propongo un producto: "+v).slice(0,200)+"&body="+encodeURIComponent(t);ok.textContent="¡Gracias! Se abrió tu correo con el mensaje listo: solo envíalo."}'
    'else{try{navigator.clipboard.writeText(t)}catch(x){}window.open("https://ig.me/m/loquieres_mx","_blank","noopener");ok.textContent="¡Gracias! Ya copiamos tu mensaje: pégalo en el chat de Instagram y envíalo."}'
    'ok.hidden=false})})();</script></div></section>')

def ld(obj):
    return '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False, separators=(",", ":")) + "</script>\n"
ORG = {"@type": "Organization", "name": MARCA, "url": DOMINIO + "/", "logo": DOMINIO + "/img/icon-512.png"}

def crumbs(*pares):
    out = ['<nav class="crumbs" aria-label="Ruta">']
    for i, (href, t) in enumerate(pares):
        if i: out.append('<span aria-hidden="true">/</span>')
        out.append(f'<a href="{href}">{esc(t)}</a>' if href else f'<span aria-current="page">{esc(t)}</span>')
    return "".join(out) + "</nav>"
def crumbs_ld(fname, *pares):
    items = []
    for i, (href, t) in enumerate(pares):
        u = DOMINIO + "/" + ("" if href == "index.html" else (href or fname))
        items.append({"@type": "ListItem", "position": i + 1, "name": t, "item": u})
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": items}

def pagina(fname, title, desc, main, og="default", actual=None, ldx=(), og_img=None, extra_main_attr="", robots="index,follow,max-image-preview:large"):
    canon = DOMINIO + "/" + ("" if fname == "index.html" else fname)
    ogi = og_img or f"{DOMINIO}/img/{OG[og]}"
    head = (f'<!doctype html>\n<html lang="es-MX">\n<head>\n<meta charset="utf-8">\n'
            '<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">\n'
            '<meta name="p:domain_verify" content="5c616188572eaa1425e06df0baee71cb"/>\n'
            f'<title>{esc(title)}</title>\n<meta name="description" content="{esc(desc)}">\n<link rel="canonical" href="{canon}">\n'
            f'<meta name="robots" content="{robots}">\n<meta property="og:site_name" content="{MARCA}">\n<meta property="og:title" content="{esc(title)}">\n'
            f'<meta property="og:description" content="{esc(desc)}">\n<meta property="og:type" content="{"website" if fname == "index.html" else "article"}">\n'
            f'<meta property="og:url" content="{canon}">\n<meta property="og:image" content="{ogi}">\n<meta property="og:locale" content="es_MX">\n'
            '<meta name="twitter:card" content="summary_large_image">\n<meta name="theme-color" content="#0f4f42">\n'
            '<link rel="icon" href="favicon.svg" type="image/svg+xml">\n<link rel="icon" href="img/icon-192.png" sizes="192x192" type="image/png">\n'
            '<link rel="apple-touch-icon" href="img/apple-touch-icon.png">\n<link rel="manifest" href="manifest.webmanifest">\n'
            '<link rel="preconnect" href="https://http2.mlstatic.com">\n' + FONTS + f'\n<link rel="stylesheet" href="{CSS}">\n'
            + "".join(ld(x) for x in ldx) + "</head>\n")
    body = (f'<body>\n<a class="skip" href="#contenido">Saltar al contenido</a>\n{header(actual or fname)}\n'
            f'<main id="contenido"{extra_main_attr}>\n{main}\n</main>\n{PROPON}\n{FOOTER}\n<script src="{DATA}" defer></script><script src="{JS}" defer></script>\n</body>\n</html>\n')
    return head + body

def share(fname, titulo):
    url = DOMINIO + "/" + fname; q = urllib.parse.quote
    return (f'<div class="share" data-share data-url="{esc(url)}" data-title="{esc(titulo)}"><span class="share-label">Compartir:</span>'
            f'<a class="share-btn share-wa" href="{esc("https://wa.me/?text=" + q(titulo + " " + url))}" target="_blank" rel="noopener">WhatsApp</a>'
            f'<a class="share-btn" href="{esc("https://www.facebook.com/sharer/sharer.php?u=" + q(url))}" target="_blank" rel="noopener">Facebook</a>'
            f'<a class="share-btn" href="{esc("https://www.pinterest.com/pin/create/button/?url=" + q(url) + "&description=" + q(titulo))}" target="_blank" rel="noopener">Pinterest</a>'
            f'<a class="share-btn" href="{esc("https://x.com/intent/post?url=" + q(url) + "&text=" + q(titulo))}" target="_blank" rel="noopener">X</a>'
            '<button type="button" class="share-btn" data-copy>Copiar enlace</button><button type="button" class="share-btn" data-native hidden>Más opciones</button></div>')

def stars(r):
    n = round(num(r)); return "★" * n + "☆" * (5 - n)
def rating_html(p, big=False):
    if not p["rating"]:
        return ""
    return (f'<p class="rating"><span class="stars" aria-hidden="true">{stars(p["rating"])}</span>{esc(p["rating"])} '
            f'<span class="n">({esc(p["opiniones"])}{" opiniones en Mercado Libre" if big else ""})</span></p>')
TIENDA = lambda p, txt_="Ver en Mercado Libre", cls="btn btn-tienda": (f'<a class="{cls}" href="{esc(p["enlace"])}" target="_blank" rel="nofollow sponsored noopener">{txt_}'
                                                                    '<span class="sr"> (abre Mercado Libre en otra pestaña)</span></a>')

def card(p, pos=0, eyebrow_sub=True, badge=""):
    sub = SUBS[p["sub"]]
    eb = esc(p["marca"]) + (" · " + esc(sub["nombre"]) if eyebrow_sub else "")
    return (f'<article class="card" data-price="{num(p["precio"]) or ""}" data-rating="{p["rating"]}" data-opiniones="{num(p["opiniones"]) or ""}" data-pos="{pos}">'
            + (f'<span class="badge">{esc(badge)}</span>' if badge else "") +
            f'<a class="card-img" href="{p["url"]}" tabindex="-1" aria-hidden="true"><img src="{esc(thumb(p))}" alt="{esc(p["nombre"])}" loading="lazy" width="320" height="320"></a>'
            f'<button type="button" class="fav-mini" data-fav="{p["slug"]}" aria-pressed="false" aria-label="Guardar {esc(p["nombre"])}">♡</button>'
            f'<div class="card-body"><p class="eyebrow">{eb}</p><h3 class="card-title"><a href="{p["url"]}">{esc(p["nombre"])}</a></h3>'
            + rating_html(p) + f'<ul class="chips">{"".join(f"<li>{esc(d)}</li>" for d in p["destacados"])}</ul>'
            + (f'<p class="price">${esc(p["precio"])}<small>Precio de referencia</small></p>' if p["precio"] else "")
            + f'<div class="card-actions">{TIENDA(p)}<a class="btn btn-ghost" href="{p["url"]}">Ver ficha y comparar</a></div></div></article>')
grid = lambda ps, **k: '<div class="grid">' + "".join(card(p, i, **k) for i, p in enumerate(ps)) + "</div>"
def rail(ps, **k):
    return ('<div class="rail"><button type="button" class="rail-btn prev" aria-label="Anteriores">‹</button><div class="rail-track">'
            + "".join(card(p, i, **k) for i, p in enumerate(ps)) + '</div><button type="button" class="rail-btn next" aria-label="Siguientes">›</button></div>')
def vs_item(a, b):
    return (f'<li><a href="{vs_url(a, b)}"><span class="vs-thumbs"><img src="{esc(thumb(a))}" alt="" loading="lazy"><img src="{esc(thumb(b))}" alt="" loading="lazy"></span>'
            f'<span>{esc(corto(a))} <em>vs</em> {esc(corto(b))}</span></a></li>')
def popularidad(p):
    return num(p["opiniones"]) * (num(p["rating"]) or 4.5) if p["opiniones"] else 0

TODAS = {}

# ================================================================ fichas de producto
for p in PRODS:
    sub = SUBS[p["sub"]]; cat = CAT_DE_SUB[p["sub"]]; f = p["url"]
    otros = sorted([x for x in de_sub(p["sub"]) if x["slug"] != p["slug"]], key=lambda x: -popularidad(x))
    rel = [x for x in PRODS if CAT_DE_SUB[x["sub"]] is cat and x["sub"] != p["sub"]]
    rel = sorted(rel, key=lambda x: -popularidad(x))[:8]
    v = vs_de(p["slug"])
    desc = f'{p["nombre"]}: {p["lead"]}'[:300]
    precio = (f'<div class="price-box"><p class="price">${esc(p["precio"])}<small>Precio de referencia en Mercado Libre el {HOY_TXT}. Puede cambiar: confirma el precio final en Mercado Libre.</small></p></div>'
              if p["precio"] else (f'<p class="note"><strong>No disponible en Mercado Libre el {HOY_TXT}.</strong> Revisa si ya volvió o elige otra opción de esta página.</p>' if p.get("agotado") else '<p class="note">El precio cambia seguido: consúltalo en Mercado Libre con el botón de abajo.</p>'))
    main = (f'<div class="wrap">{crumbs(("index.html", "Inicio"), (cat["url"], cat["nombre"]), (cat["url"] + "#" + p["sub"], sub["nombre"]), (None, p["nombre"]))}</div>'
            f'<section class="wrap product"><div class="product-media"><img src="{esc(p["img"])}" alt="{esc(p["nombre"])}" width="600" height="600" fetchpriority="high"></div>'
            f'<div class="product-info"><p class="eyebrow">{esc(p["marca"])} · {esc(sub["nombre"])}</p><h1>{esc(p["nombre"])}</h1>'
            + rating_html(p, True) + precio +
            f'<p class="lead">{esc(p["lead"])}</p><ul class="chips">{"".join(f"<li>{esc(d)}</li>" for d in p["destacados"])}</ul>'
            f'<div class="product-actions">{TIENDA(p, "Ver precio en Mercado Libre", "btn btn-tienda btn-lg")}'
            f'<button type="button" class="btn btn-ghost btn-lg fav" data-fav="{p["slug"]}" aria-pressed="false"><span aria-hidden="true" class="fav-ico">♡</span> <span class="fav-txt">Guardar</span></button>'
            f'<a class="btn btn-ghost btn-lg" href="comparador.html#{p["sub"]}--{p["slug"]}">Comparar</a></div>'
            '<p class="note">Enlace de afiliado: si compras, recibimos una comisión sin costo extra para ti. Primero verás nuestro perfil en Mercado Libre con este producto: toca «Ir a producto».</p>'
            + share(f, p["nombre"]) + '</div></section>'
            f'<div class="wrap product-detail"><section class="panel"><h2>Ficha técnica</h2><div class="table-scroll"><table class="specs">'
            + "".join(f'<tr><th scope="row">{esc(k)}</th><td>{esc(val)}</td></tr>' for k, val in p["specs"].items()) +
            f'</table></div><p class="note">Datos tomados de la publicación en Mercado Libre y del fabricante.</p></section>'
            f'<section class="panel"><h2>¿Para quién es?</h2><p>{esc(p["para"])}</p><div class="pc"><div><h3>Ventajas</h3><ul class="list-good">'
            + "".join(f"<li>{esc(x)}</li>" for x in p["ventajas"]) + '</ul></div><div><h3>A considerar</h3><ul class="list-warn">'
            + "".join(f"<li>{esc(x)}</li>" for x in p["contras"]) + f'</ul></div></div><p class="small"><a href="{GUIA[p["sub"]]}">Guía: {esc(GUIA_TIT[p["sub"]])}</a></p></section></div>'
            + (f'<section class="wrap section"><div class="section-head"><h2>{esc(corto(p))} frente a otros</h2></div><ul class="vs-index">' + "".join(vs_item(a, b) for a, b in v) + "</ul></section>" if v else "")
            + (f'<section class="wrap section"><div class="section-head"><h2>Otras opciones de {esc(sub["nombre"].lower())}</h2>'
               f'<p class="links-row"><a href="comparador.html#{p["sub"]}--{p["slug"]}">Comparar lado a lado</a><a href="{cat["url"]}#{p["sub"]}">Ver todos</a></p></div>{rail(otros, eyebrow_sub=False)}</section>' if otros else "")
            + (f'<section class="wrap section"><div class="section-head"><h2>También en {esc(cat["nombre"])}</h2></div>{rail(rel)}</section>' if rel else "")
            + f'<div class="mobile-buy">{"<span class=" + chr(34) + "mb-price" + chr(34) + ">$" + esc(p["precio"]) + "</span>" if p["precio"] else ""}{TIENDA(p, "Ver en Mercado Libre")}</div>')
    TODAS[f] = pagina(f, f'{p["nombre"]} | {MARCA}', desc, main, cat["og"], cat["url"],
                      [crumbs_ld(f, ("index.html", "Inicio"), (cat["url"], cat["nombre"]), (None, p["nombre"]))],
                      og_img=p["img"], extra_main_attr=f' data-producto="{p["slug"]}"')

# ================================================================ categorías
for c in CATS:
    ps = [p for p in PRODS if p["sub"] in c["subs"]]
    chips = '<button type="button" data-sub="todos" aria-pressed="true">Todos</button>' + "".join(
        f'<button type="button" data-sub="{s}" aria-pressed="false">{esc(SUBS[s]["nombre"])}</button>' for s in c["subs"])
    secs = "".join(
        f'<section class="section sub-sec" id="{s}"><div class="section-head"><h2>{esc(SUBS[s]["nombre"])}</h2>'
        f'<p class="links-row"><a href="{GUIA[s]}">Guía de compra</a><a href="comparador.html#{s}">Comparar</a></p></div>{grid(de_sub(s), eyebrow_sub=False)}</section>'
        for s in c["subs"])
    vsc = [(a, b) for a, b in VS if a["sub"] in c["subs"]]
    main = (f'<div class="wrap page-top">{crumbs(("index.html", "Inicio"), (None, c["nombre"]))}'
            f'<div class="cat-head"><span class="ci">{icon(c["icono"])}</span><div><h1>{esc(c["nombre"])}</h1><p class="lead">{esc(c["desc"])}</p></div></div>'
            f'<div class="toolbar"><div class="filter-chips" id="filtro-subs" role="group" aria-label="Filtrar">{chips}</div>'
            '<label class="sort">Ordenar: <select id="orden"><option value="relevancia">Recomendados</option><option value="calificacion">Mejor calificados</option>'
            '<option value="opiniones">Más opiniones</option><option value="precio-asc">Menor precio</option><option value="precio-desc">Mayor precio</option></select></label></div>'
            f'{secs}'
            + (f'<section class="section"><div class="section-head"><h2>Comparativas</h2><p class="links-row"><a href="comparativas.html">Ver todas</a></p></div><ul class="vs-index">{"".join(vs_item(a, b) for a, b in vsc)}</ul></section>' if vsc else "")
            + f'<section class="section"><div class="section-head"><h2>Guías de compra</h2></div><ul class="guide-list">'
            + "".join(f'<li><a href="{GUIA[s]}">{icon(SUBS[s]["icono"])}{esc(GUIA_TIT[s])}</a></li>' for s in c["subs"]) + "</ul></section>"
            '<p class="note">Precios y calificaciones de referencia tomados de Mercado Libre; pueden cambiar.</p></div>')
    TODAS[c["url"]] = pagina(c["url"], f'{c["nombre"]}: los más vendidos y cómo elegir | {MARCA}', c["desc"], main, c["og"], c["url"],
        [crumbs_ld(c["url"], ("index.html", "Inicio"), (None, c["nombre"])),
         {"@context": "https://schema.org", "@type": "CollectionPage", "name": c["nombre"], "url": DOMINIO + "/" + c["url"], "inLanguage": "es-MX",
          "mainEntity": {"@type": "ItemList", "numberOfItems": len(ps), "itemListElement": [
              {"@type": "ListItem", "position": i + 1, "url": DOMINIO + "/" + p["url"], "name": p["nombre"]} for i, p in enumerate(ps)]}}])

# ================================================================ comparativas A vs B
def frase_dif(campo, va, vb, a, b):
    return (f'<li><strong>{esc(campo)}</strong><span class="vs-par"><span><b>{esc(corto(a))}:</b> {esc(va)}</span>'
            f'<span><b>{esc(corto(b))}:</b> {esc(vb)}</span></span></li>')
for a, b in VS:
    sub = SUBS[a["sub"]]; f = vs_url(a, b); A, B = corto(a), corto(b)
    titulo = f"{A} vs {B}: diferencias y cuál conviene"
    desc = f"Comparamos {A} y {B} lado a lado: {', '.join(x.lower() for x in sub['campos'][:3])} y más. Te decimos para quién conviene cada uno."
    difs = [(x, a["specs"].get(x, "—"), b["specs"].get(x, "—")) for x in sub["campos"] if a["specs"].get(x) != b["specs"].get(x)]
    extra = []
    if a["rating"] and b["rating"]:
        extra.append(("Calificación en Mercado Libre", f'{a["rating"]} ({a["opiniones"]} opiniones)', f'{b["rating"]} ({b["opiniones"]} opiniones)'))
    if a["precio"] and b["precio"]:
        extra.append(("Precio de referencia", f'${a["precio"]}', f'${b["precio"]}'))
    filas = "".join(f'<tr class="{"dif" if x != y else ""}"><th scope="row">{esc(k)}</th><td>{esc(x)}</td><td>{esc(y)}</td></tr>'
                    for k, x, y in extra + [(x, a["specs"].get(x, "—"), b["specs"].get(x, "—")) for x in sub["campos"]])
    def col(p, X):
        return (f'<section class="panel"><p class="eyebrow">{esc(p["marca"])}</p><h2>Elige {esc(X)} si…</h2><p>{esc(p["para"])}</p>'
                f'<h3>Ventajas</h3><ul class="list-good">{"".join(f"<li>{esc(v)}</li>" for v in p["ventajas"])}</ul>'
                f'<h3>A considerar</h3><ul class="list-warn">{"".join(f"<li>{esc(v)}</li>" for v in p["contras"])}</ul>'
                f'<div class="vs-actions">{TIENDA(p, "Ver precio en Mercado Libre")}<a class="btn btn-ghost" href="{p["url"]}">Ver ficha completa</a></div></section>')
    otras = [(x, y) for x, y in VS if x["sub"] == a["sub"] and (x, y) != (a, b)]
    main = (f'<article class="wrap article page-top">{crumbs(("index.html", "Inicio"), ("comparativas.html", "Comparativas"), (None, f"{A} vs {B}"))}'
            f'<h1>{esc(A)} vs {esc(B)}</h1><p class="small muted">Actualizado: noviembre de 2026 · {esc(sub["nombre"])}</p>'
            f'<div class="vs-hero"><a href="{a["url"]}"><img src="{esc(thumb(a))}" alt="{esc(a["nombre"])}" loading="lazy">{esc(A)}</a><span class="vsb">VS</span>'
            f'<a href="{b["url"]}"><img src="{esc(thumb(b))}" alt="{esc(b["nombre"])}" loading="lazy">{esc(B)}</a></div>'
            f'<p class="lead">Dos de los productos de {esc(sub["nombre"].lower())} más buscados en Mercado Libre México. Aquí ves en qué se parecen, en qué se distinguen y para quién conviene cada uno.</p>'
            + share(f, f"{A} vs {B}: ¿cuál conviene?")
            + (f'<h2>Las diferencias en corto</h2><ul class="vs-difs">{"".join(frase_dif(x, y, z, a, b) for x, y, z in difs)}</ul>' if difs else "")
            + f'<h2>Lado a lado</h2><div class="table-scroll"><table class="vs-table"><thead><tr><th scope="col"><span class="sr">Característica</span></th>'
            f'<th scope="col"><a href="{a["url"]}">{esc(A)}</a></th><th scope="col"><a href="{b["url"]}">{esc(B)}</a></th></tr></thead><tbody>{filas}</tbody></table></div>'
            '<p class="note">Las filas resaltadas son las que cambian entre uno y otro.</p></article>'
            f'<div class="wrap vs-grid">{col(a, A)}{col(b, B)}</div>'
            '<section class="wrap section"><div class="section-head"><h2>Sigue comparando</h2></div>'
            + (f'<ul class="vs-index">{"".join(vs_item(x, y) for x, y in otras)}</ul>' if otras else "")
            + f'<p class="links-row" style="margin-top:12px"><a href="{GUIA[a["sub"]]}">Guía: {esc(GUIA_TIT[a["sub"]])}</a><a href="comparador.html#{a["sub"]}--{a["slug"]}">Comparar más modelos</a></p></section>')
    TODAS[f] = pagina(f, f"{titulo} | {MARCA}", desc, main, "vs", "comparador.html",
                      [crumbs_ld(f, ("index.html", "Inicio"), ("comparativas.html", "Comparativas"), (None, f"{A} vs {B}")),
                       {"@context": "https://schema.org", "@type": "Article", "headline": titulo, "description": desc, "inLanguage": "es-MX",
                        "datePublished": HOY, "dateModified": HOY, "author": ORG, "publisher": ORG, "image": a["img"], "mainEntityOfPage": DOMINIO + "/" + f}])

secs = []
for c in CATS:
    pares = [(a, b) for a, b in VS if a["sub"] in c["subs"]]
    if pares:
        secs.append(f'<section class="section"><h2>{esc(c["nombre"])}</h2><ul class="vs-index">{"".join(vs_item(a, b) for a, b in pares)}</ul></section>')
desc = f"{len(VS)} comparativas uno a uno de los productos más vendidos en Mercado Libre México: celulares, consolas, perfumes, belleza, electrodomésticos, mascotas, salud y más."
TODAS["comparativas.html"] = pagina("comparativas.html", f"Comparativas A vs B: ¿cuál conviene más? | {MARCA}", desc,
    f'<div class="wrap page-top">{crumbs(("index.html", "Inicio"), (None, "Comparativas"))}<h1>Comparativas: ¿cuál conviene más?</h1>'
    f'<p class="lead">¿Dudas entre dos productos? Elige la pareja y ve las diferencias en un minuto. ¿Quieres comparar más de dos? Usa el <a href="comparador.html">comparador</a>.</p>{"".join(secs)}</div>',
    "vs", "comparador.html", [crumbs_ld("comparativas.html", ("index.html", "Inicio"), (None, "Comparativas"))])

# ================================================================ guías
for s in ORDEN:
    f = GUIA[s]; ps = de_sub(s); c = CAT_DE_SUB[s]; campos = SUBS[s]["campos"][:3]
    if s in cfg["GUIAS_NUEVAS"]:
        _, t, intro, crit = cfg["GUIAS_NUEVAS"][s]
        cuerpo = (f'<p class="lead">{esc(intro)}</p>' + share(f, t) + '<h2>Lo que debes revisar</h2><ol class="criteria">'
                  + "".join(f"<li><strong>{esc(a)}.</strong> {esc(b)}</li>" for a, b in crit) + "</ol>")
        d = intro
    else:
        h = rd(f); t = GUIA_TIT[s]
        lead = re.search(r'<p class="lead">(.*?)</p>', h, re.S).group(1)
        resto = re.search(r'(<h2>Lo que debes revisar</h2>.*?)(?=<h2>Comparativa rápida</h2>|</article>)', h, re.S).group(1)
        cuerpo = f'<p class="lead">{lead}</p>' + share(f, t) + resto
        d = txt(re.search(r'<meta name="description" content="(.*?)">', h).group(1))
    tabla = ('<h2>Comparativa rápida</h2><div class="table-scroll"><table><thead><tr><th scope="col">Modelo</th>' + "".join(f'<th scope="col">{esc(x)}</th>' for x in campos)
             + '<th scope="col">Ideal para</th></tr></thead><tbody>' + "".join(
                 f'<tr><th scope="row"><a href="{p["url"]}">{esc(p["nombre"])}</a></th>' + "".join(f'<td>{esc(p["specs"].get(x, "—"))}</td>' for x in campos) + f'<td>{esc(p["para"])}</td></tr>'
                 for p in ps) + "</tbody></table></div>")
    vsg = [(a, b) for a, b in VS if a["sub"] == s]
    main = (f'<article class="wrap article page-top">{crumbs(("index.html", "Inicio"), ("guias.html", "Guías"), (None, SUBS[s]["nombre"]))}'
            f'<h1>{esc(t)}</h1><p class="small muted">Actualizado: noviembre de 2026 · {esc(c["nombre"])}</p>{cuerpo}{tabla}'
            + (f'<h2>Comparativas uno a uno</h2><ul class="vs-index">{"".join(vs_item(a, b) for a, b in vsg)}</ul>' if vsg else "")
            + f'</article><section class="wrap section"><div class="section-head"><h2>Los modelos de esta guía</h2><p class="links-row"><a href="comparador.html#{s}">Compararlos lado a lado</a></p></div>{grid(ps, eyebrow_sub=False)}</section>')
    TODAS[f] = pagina(f, f"{t} | {MARCA}", d, main, c["og"], "guias.html",
                      [crumbs_ld(f, ("index.html", "Inicio"), ("guias.html", "Guías"), (None, SUBS[s]["nombre"])),
                       {"@context": "https://schema.org", "@type": "Article", "headline": t, "description": d, "inLanguage": "es-MX", "datePublished": HOY,
                        "dateModified": HOY, "author": ORG, "publisher": ORG, "image": ps[0]["img"], "mainEntityOfPage": DOMINIO + "/" + f}])
TODAS["guias.html"] = pagina("guias.html", f"Guías de compra | {MARCA}", "Guías cortas para elegir bien: qué revisar antes de comprar celulares, consolas, perfumes, belleza, electrodomésticos, mascotas, salud y más.",
    f'<div class="wrap page-top">{crumbs(("index.html", "Inicio"), (None, "Guías"))}<h1>Guías de compra</h1>'
    '<p class="lead">Lo que importa en cada producto, explicado fácil, con una tabla para comparar los más vendidos.</p>'
    + "".join(f'<section class="section"><h2>{esc(c["nombre"])}</h2><ul class="guide-list">' + "".join(
        f'<li><a href="{GUIA[s]}">{icon(SUBS[s]["icono"])}{esc(GUIA_TIT[s])}</a></li>' for s in c["subs"]) + "</ul></section>" for c in CATS)
    + '<section class="section"><h2>Temporada</h2><ul class="guide-list"><li><a href="buen-fin-2026.html">' + icon("carrito") + 'Buen Fin 2026: prepara tu lista</a></li>'
      '<li><a href="regalos-navidad-2026.html">' + icon("regalo") + 'Regalos de Navidad 2026</a></li></ul></section></div>',
    "default", "guias.html", [crumbs_ld("guias.html", ("index.html", "Inicio"), (None, "Guías"))])

# ================================================================ inicio
top_cat = {c["key"]: sorted([p for p in PRODS if p["sub"] in c["subs"]], key=lambda x: -popularidad(x))[:12] for c in CATS}
populares = [VS[i] for i in (18, 22, 25, 30, 35, 0, 40, 9)]
n_ops = sum(num(p["opiniones"]) for p in PRODS)
main = (f'<section class="hero" data-home><div class="wrap"><p class="kicker">Mercado Libre México · Regalos de Navidad y Reyes</p>'
        '<h1>Compara antes de comprar y acierta a la primera</h1>'
        '<p class="lead">Comparo productos de Mercado Libre México para que compres a la primera: entretenimiento, electrodomésticos, accesorios, moda, perfumería, todo para tus mascotas… y mucho más.</p>'
        '<form class="hero-search" action="buscar.html" role="search"><label for="q-hero" class="sr">Buscar un producto</label>'
        '<input id="q-hero" name="q" type="search" placeholder="¿Qué buscas? Ej.: celular, perfume árabe, freidora" autocomplete="off" data-suggest aria-expanded="false">'
        '<button type="submit">Buscar</button><ul class="suggest" hidden></ul></form>'
        '<p class="pop-searches"><span>Lo más buscado:</span>' + "".join(f'<a href="buscar.html?q={urllib.parse.quote(w)}">{esc(w)}</a>'
            for w in ["celular", "perfume árabe", "Switch 2", "freidora", "gato", "maquillaje", "baumanómetro"]) + "</p>"
        f'<div class="hero-stats"><span><b>{len(PRODS)}</b>productos con ficha</span><span><b>{len(VS)}</b>comparativas</span><span><b>{len(GUIA)}</b>guías</span>'
        f'<span><b>{len(CATS)}</b>categorías</span></div></div></section>'
        '<section class="wrap section"><div class="section-head"><h2>Explora por categoría</h2></div><div class="cat-grid">'
        + "".join(f'<a class="cat-tile" href="{c["url"]}"><span class="ci">{icon(c["icono"])}</span><strong>{esc(c["nombre"])}</strong>'
                  f'<span class="n">{sum(1 for p in PRODS if p["sub"] in c["subs"])} productos</span></a>' for c in CATS) + '</div></section>'
        '<section class="wrap section"><div class="season">'
        '<a class="season-card season-rg" href="regalos-navidad-2026.html"><span class="season-kicker">Navidad y Reyes</span><strong>Ideas de regalo</strong>'
        '<span>Por tipo de persona: gamers, celulares, perfumes, belleza, cocina y mascotas.</span></a>'
        f'<a class="season-card season-vs" href="comparativas.html"><span class="season-kicker">{len(VS)} comparativas</span><strong>¿Este o aquel?</strong>'
        '<span>Dos productos frente a frente y para quién conviene cada uno.</span></a></div></section>'
        '<section class="wrap section" id="vistos-sec" hidden><div class="section-head"><h2>Viste recientemente</h2></div><div id="vistos" class="grid"></div></section>'
        + "".join(f'<section class="wrap section"><div class="section-head"><h2>Lo más vendido en {esc(c["nombre"].lower())}</h2>'
                  f'<p class="links-row"><a href="{c["url"]}">Ver todo</a></p></div>{rail(top_cat[c["key"]], badge="")}</section>' for c in CATS)
        + f'<section class="wrap section"><div class="section-head"><h2>Comparativas populares</h2><p class="links-row"><a href="comparativas.html">Ver todas</a></p></div>'
          f'<ul class="vs-index">{"".join(vs_item(a, b) for a, b in populares)}</ul></section>'
        '<section class="wrap section"><div class="section-head"><h2>Por qué Lo quieres</h2></div><div class="trust">'
        '<div><strong>Datos claros</strong>Ficha técnica, ventajas y lo que hay que considerar, sin letra chiquita.</div>'
        f'<div><strong>Opiniones reales</strong>Mostramos la calificación de Mercado Libre de cada producto: más de {int(n_ops // 1000):,} mil opiniones en total.</div>'
        '<div><strong>Vendedores revisados</strong>Preferimos tiendas oficiales y avisamos cuando el vendedor no lo es.</div>'
        '<div><strong>Sin costo extra</strong>Compras en Mercado Libre al mismo precio; nosotros recibimos una comisión.</div></div></section>'
        '<section class="wrap section"><div class="section-head"><h2>Guías de compra</h2><p class="links-row"><a href="guias.html">Ver todas</a></p></div><ul class="guide-list">'
        + "".join(f'<li><a href="{GUIA[s]}">{icon(SUBS[s]["icono"])}{esc(GUIA_TIT[s])}</a></li>' for s in ["celulares", "videojuegos", "perfumes-arabes", "maquillaje-y-cabello", "electrodomesticos-hogar", "mascotas-tendencia", "insumos-para-negocios", "salud-y-botiquin"])
        + "</ul></section>")
TODAS["index.html"] = pagina("index.html", f"{MARCA}: compara antes de comprar en Mercado Libre México",
    "Comparo productos de Mercado Libre México para que compres a la primera: celulares, videojuegos, audífonos, perfumes, belleza, hogar y Navidad, juguetes, deportes, autos, mascotas y más.",
    main, "default", "index.html",
    [{"@context": "https://schema.org", "@type": "WebSite", "name": MARCA, "url": DOMINIO + "/", "inLanguage": "es-MX", "publisher": ORG,
      "potentialAction": {"@type": "SearchAction", "target": {"@type": "EntryPoint", "urlTemplate": DOMINIO + "/buscar.html?q={search_term_string}"},
                          "query-input": "required name=search_term_string"}}, dict({"@context": "https://schema.org"}, **ORG)])

# ================================================================ buscar, guardados, 404
TODAS["buscar.html"] = pagina("buscar.html", f"Buscar | {MARCA}", "Busca entre los productos comparados en Lo quieres.",
    f'<div class="wrap page-top">{crumbs(("index.html", "Inicio"), (None, "Buscar"))}<h1 id="buscar-titulo">Buscar</h1>'
    '<section class="section"><div id="resultados-busqueda" class="grid"></div><div id="buscar-vacio" class="cmp-empty" hidden>'
    '<p>Prueba con otra palabra o entra a una categoría:</p><ul class="guide-list">' + "".join(f'<li><a href="{c["url"]}">{icon(c["icono"])}{esc(c["nombre"])}</a></li>' for c in CATS)
    + "</ul></div></section></div>", robots="noindex,follow")
TODAS["guardados.html"] = pagina("guardados.html", f"Mis guardados | {MARCA}", "Los productos que guardaste para comparar después.",
    f'<div class="wrap page-top">{crumbs(("index.html", "Inicio"), (None, "Mis guardados"))}<h1>Mis guardados</h1>'
    '<p class="lead">Los productos que marcaste con ♡. Se guardan solo en este navegador.</p><section class="section"><div id="guardados-lista" class="grid"></div>'
    '<p id="guardados-vacio" class="cmp-empty">Todavía no guardas productos. Toca ♡ en cualquier producto para tenerlo aquí.</p></section></div>', robots="noindex,follow")
TODAS["404.html"] = pagina("404.html", f"Página no encontrada | {MARCA}", "La página que buscas no existe.",
    '<div class="wrap page-top"><h1>No encontramos esa página</h1><p class="lead">Puede que el enlace haya cambiado. Usa el buscador de arriba o entra a una categoría.</p>'
    '<ul class="guide-list">' + "".join(f'<li><a href="{c["url"]}">{icon(c["icono"])}{esc(c["nombre"])}</a></li>' for c in CATS) + "</ul></div>", robots="noindex,follow")

# ================================================================ comparador
opts = "".join(f'<optgroup label="{esc(c["nombre"])}">' + "".join(f'<option value="{s}">{esc(SUBS[s]["nombre"])}</option>' for s in c["subs"]) + "</optgroup>" for c in CATS)
TODAS["comparador.html"] = pagina("comparador.html", f"Comparador de productos | {MARCA}",
    "Compara hasta 4 productos lado a lado: especificaciones, calificación y precio de referencia.",
    f'<div class="wrap page-top">{crumbs(("index.html", "Inicio"), (None, "Comparador"))}<h1>Comparador</h1>'
    '<p class="lead">Elige un tipo de producto y marca hasta 4 para verlos lado a lado.</p>'
    f'<div class="cmp-bar"><label for="cmp-sub" class="sort">Tipo de producto:</label><select id="cmp-sub">{opts}</select>'
    '<label class="sort"><input type="checkbox" id="cmp-solo-dif"> Solo diferencias</label></div>'
    '<div id="cmp-list" class="cmp-list"></div><div id="cmp-out"></div>'
    f'<section class="section"><div class="section-head"><h2>Comparativas listas</h2><p class="links-row"><a href="comparativas.html">Ver todas</a></p></div>'
    f'<ul class="vs-index">{"".join(vs_item(a, b) for a, b in populares)}</ul></section></div>', "vs", "comparador.html",
    [crumbs_ld("comparador.html", ("index.html", "Inicio"), (None, "Comparador"))])

# ================================================================ Buen Fin
faq_bf = [
    ("¿Cuándo es el Buen Fin 2026?", "Del viernes 13 al martes 17 de noviembre de 2026."),
    ("¿Cuántos días dura?", "Cinco días, del 13 al 17 de noviembre."),
    ("¿Cómo sé si un descuento es real?", "Anota hoy el precio del producto que te interesa (en cada ficha ponemos un precio de referencia con fecha) y compáralo con el precio de esos días."),
    ("¿Conviene comprar a meses sin intereses?", "Solo si el precio a meses es igual al de contado y la mensualidad cabe en tu presupuesto. Revisa siempre el precio total."),
    ("¿Qué reviso antes de comprar en Mercado Libre?", "La reputación del vendedor, si es tienda oficial, el tiempo de entrega, la garantía y las opiniones de otros compradores."),
]
temas = "".join(f'<section class="section" id="bf-{c["key"]}"><div class="section-head"><h2>{esc(c["nombre"])}</h2><p class="links-row"><a href="{c["url"]}">Ver todo</a></p></div>{rail(top_cat[c["key"]][:10])}</section>' for c in CATS)
desc = "El Buen Fin 2026 es del 13 al 17 de noviembre. Prepara tu lista con precios de referencia: celulares, consolas, perfumes, belleza, electrodomésticos, mascotas y más."
bf_t = "Buen Fin 2026: fechas, qué comprar y cómo detectar descuentos reales"
TODAS["buen-fin-2026.html"] = pagina("buen-fin-2026.html", f"{bf_t} | {MARCA}", desc,
    f'<article class="wrap article page-top">{crumbs(("index.html", "Inicio"), (None, "Buen Fin 2026"))}<p class="kicker">Del 13 al 17 de noviembre de 2026</p>'
    '<h1>Buen Fin 2026: prepara tu lista y compra a la primera</h1><p class="small muted">Actualizado: noviembre de 2026</p>'
    '<p class="lead">El Buen Fin 2026 dura cinco días: del viernes 13 al martes 17 de noviembre. Llega con tu producto ya elegido y con el precio de hoy anotado: así sabrás si el descuento es real.</p>'
    + share("buen-fin-2026.html", "Buen Fin 2026: compara antes de comprar") +
    '<div class="countdown" data-countdown="2026-11-13T00:00:00-06:00" data-end="2026-11-18T00:00:00-06:00" hidden></div>'
    '<h2>Tu plan en 4 pasos</h2><ol class="criteria"><li><strong>Elige ahora.</strong> Usa las guías y comparativas para decidir antes de que empiecen las ofertas.</li>'
    '<li><strong>Guarda tus favoritos.</strong> Toca ♡ en cada producto; quedan en <a href="guardados.html">Mis guardados</a>.</li>'
    f'<li><strong>Anota el precio de hoy.</strong> Cada ficha muestra el precio de referencia del {HOY_TXT}.</li>'
    '<li><strong>Revisa al vendedor.</strong> Reputación, tienda oficial, tiempo de entrega y garantía.</li></ol>'
    '<h2>Preguntas frecuentes</h2><div class="faq">' + "".join(f"<details><summary>{esc(q)}</summary><p>{esc(r)}</p></details>" for q, r in faq_bf) +
    f'</div></article><div class="wrap">{temas}</div>', "buenfin", "buen-fin-2026.html",
    [crumbs_ld("buen-fin-2026.html", ("index.html", "Inicio"), (None, "Buen Fin 2026")),
     {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": r}} for q, r in faq_bf]}])

# ================================================================ Regalos (se conservan los anclas #rg-0 … #rg-6)
grupos = [
    ("Para quien cocina en casa", "Una freidora de aire o una buena licuadora se usan todo el año.", ["ninja-af101", "oster-ckstaf40wddf", "ninja-foodi-dz201", "ninja-licuadora-profesional-plus-bn701"]),
    ("Para quien vive con audífonos puestos", "Para el trayecto, el gimnasio o las juntas desde casa.", ["sony-wh-1000xm5", "soundcore-life-q30", "jbl-tune-520bt"]),
    ("Para quien cuida su piel", "Sérums y protectores solares: fáciles de regalar y de usar diario.", ["loreal-revitalift-acido-hialuronico", "the-ordinary-niacinamide-zinc", "la-roche-posay-anthelios-uvmune-400", "cerave-gel-limpieza-454"]),
    ("Relojes que se regalan fácil", "Clásicos digitales y análogos que se regalan fácil.", ["casio-a158wa-1", "timex-weekender-38", "casio-ae-1200whd-world-time", "casio-vintage-aq-230a"]),
    ("Perfumes", "Clásicos de diseñador para ella y para él.", ["carolina-herrera-good-girl-edp", "ariana-grande-cloud-edp", "armani-acqua-di-gio-edt", "dior-sauvage-edt-200"]),
    ("Para quien tiene perro o gato", "Agua fresca, comida a sus horas y algo para consentirlos.", ["momovida-bebedero-2-2l", "oneisall-pfd-002-pro", "dakuly-comedero-wifi-4l", "arco-rascador-masajeador-gato", "cama-perro-mediana-afelpada"]),
    ("Para el intercambio", "Sencillos, populares y por menos de $500.", ["casio-a158wa-1", "jbl-tune-520bt", "lattafa-yara-edp-100", "maybelline-superstay-matte-ink", "hawkers-one-black-dark"]),
] + cfg["REGALOS_NUEVOS"]
for _, _, sl in grupos:
    for x in sl: assert x in P, x
desc = "Ideas de regalo para Navidad 2026 y Día de Reyes: juguetes, videojuegos, celulares, audífonos, perfumes árabes, belleza, relojes, hogar, deportes y mascotas. Compara y pide con tiempo."
rg_t = "Regalos de Navidad 2026: ideas que sí se usan"
TODAS["regalos-navidad-2026.html"] = pagina("regalos-navidad-2026.html", f"{rg_t} | {MARCA}", desc,
    f'<article class="wrap article page-top">{crumbs(("index.html", "Inicio"), (None, "Regalos de Navidad"))}<p class="kicker">Navidad y Día de Reyes</p>'
    f'<h1>{rg_t}</h1><p class="small muted">Actualizado: noviembre de 2026</p>'
    '<p class="lead">Ideas organizadas por tipo de persona, con foto y ficha a un clic. Consejo: en diciembre las entregas tardan más; revisa la fecha estimada antes de pagar.</p>'
    + share("regalos-navidad-2026.html", "Ideas de regalo para Navidad 2026") +
    '<nav class="toc" aria-label="En esta página"><p class="foot-title" style="color:inherit">Ir a</p><ul>' + "".join(f'<li><a href="#rg-{i}">{esc(t)}</a></li>' for i, (t, _, _) in enumerate(grupos)) +
    '</ul></nav></article><div class="wrap">' + "".join(
        f'<section class="section" id="rg-{i}"><div class="section-head"><h2>{esc(t)}</h2><p class="muted" style="margin:0">{esc(sb)}</p></div>{rail([P[x] for x in sl])}</section>'
        for i, (t, sb, sl) in enumerate(grupos)) + "</div>", "regalos", "regalos-navidad-2026.html",
    [crumbs_ld("regalos-navidad-2026.html", ("index.html", "Inicio"), (None, "Regalos de Navidad"))])

# ================================================================ legales
TODAS["aviso-de-afiliados.html"] = pagina("aviso-de-afiliados.html", f"Aviso de afiliados | {MARCA}", "Cómo funcionan los enlaces de afiliado de Lo quieres.",
    f'<article class="wrap article page-top">{crumbs(("index.html", "Inicio"), (None, "Aviso de afiliados"))}<h1>Aviso de afiliados</h1>'
    '<p><strong>Los botones «Ver en Mercado Libre» son enlaces de afiliado: si compras a través de ellos, recibimos una comisión sin ningún costo extra para ti.</strong></p>'
    f'<p>{MARCA} participa en el Programa de Afiliados de Mercado Libre. Al tocar un botón verás primero nuestro perfil en Mercado Libre con el producto destacado; desde ahí entras a la publicación con «Ir a producto». El precio es exactamente el mismo.</p>'
    '<h2>Cómo elegimos los productos</h2><p>Incluimos productos populares en México, preferimos tiendas oficiales y vendedores con buena reputación, y avisamos en la ficha cuando el vendedor no es tienda oficial. '
    'No inventamos opiniones: mostramos la calificación y el número de opiniones que aparecen en Mercado Libre.</p>'
    f'<h2>Precios</h2><p>Los precios que mostramos son de referencia, tomados de Mercado Libre el {HOY_TXT}. Cambian seguido: confirma siempre el precio final, el vendedor y la disponibilidad en Mercado Libre antes de comprar.</p>'
    '<h2>Salud</h2><p>Los productos de salud son aparatos de medición y botiquines. La información no sustituye la consulta médica.</p>'
    '<h2>Contacto</h2><p>Si encuentras un dato incorrecto, escríbenos a cin@gmail.com y lo corregimos.</p></article>')
TODAS["privacidad.html"] = pagina("privacidad.html", f"Aviso de privacidad | {MARCA}", "Aviso de privacidad de Lo quieres.",
    f'<article class="wrap article page-top">{crumbs(("index.html", "Inicio"), (None, "Aviso de privacidad"))}<h1>Aviso de privacidad</h1>'
    '<p class="small muted">Última actualización: noviembre de 2026</p>'
    f'<p>{MARCA} no te pide registrarte ni recaba datos personales como nombre, teléfono o dirección.</p>'
    '<h2>Datos en tu navegador</h2><p>«Mis guardados» y «Viste recientemente» se guardan solo en tu navegador; no los recibimos.</p>'
    '<h2>Datos técnicos</h2><p>Nuestro proveedor de hospedaje puede registrar datos técnicos de la visita (dirección IP, navegador y páginas vistas) para mantener el sitio seguro.</p>'
    '<h2>Imágenes y enlaces a Mercado Libre</h2><p>Las fotos de los productos se cargan desde los servidores de Mercado Libre. Al hacer clic en un enlace a Mercado Libre sales de este sitio; '
    'Mercado Libre puede usar cookies para asignar la comisión de afiliado. Consulta su aviso de privacidad.</p>'
    '<h2>Contacto</h2><p>Para cualquier duda sobre privacidad escribe a cin@gmail.com.</p></article>')

TODAS["instalar.html"] = pagina("instalar.html", f"Instala Lo quieres en tu celular | {MARCA}", "Agrega el ícono de Lo quieres a la pantalla de tu celular y entra con un toque.",
    '<article class="legal" style="max-width:640px;margin:0 auto">'
    '<div style="text-align:center"><img src="img/icon-192.png" alt="Ícono de Lo quieres" width="96" height="96" style="border-radius:22px;margin:8px auto 4px;display:block">'
    '<h1>Ten Lo quieres en tu celular</h1>'
    '<p>Agrega el ícono a la pantalla de inicio y entra a la página con un solo toque, como si fuera una app. Es gratis y no ocupa casi espacio.</p>'
    '<button id="lq-instalar" type="button" style="display:none;background:#ffb400;color:#1b1b1b;border:0;border-radius:12px;padding:14px 22px;font-size:1.1rem;font-weight:700;cursor:pointer;margin:6px 0 14px">📲 Agregar a mi celular</button>'
    '<p id="lq-instalado" style="display:none;font-weight:700;color:#0f4f42">¡Listo! Ya tienes Lo quieres en tu celular 💚</p></div>'
    '<h2>En Android (Chrome)</h2><ol><li>Toca el botón amarillo <b>«Agregar a mi celular»</b>, si aparece arriba.</li>'
    '<li>Si no aparece: toca los <b>tres puntos ⋮</b> de arriba a la derecha.</li><li>Elige <b>«Agregar a la pantalla principal»</b> o <b>«Instalar app»</b> y confirma.</li></ol>'
    '<h2>En iPhone (Safari)</h2><ol><li>Abre esta página en <b>Safari</b>.</li><li>Toca el botón <b>Compartir</b> (el cuadro con la flecha hacia arriba).</li>'
    '<li>Elige <b>«Agregar a inicio»</b> y toca <b>«Agregar»</b>.</li></ol>'
    '<p style="font-size:.9rem">¿Lo abriste desde WhatsApp? Toca los tres puntos o el ícono de la brújula y elige <b>«Abrir en Chrome»</b> o <b>«Abrir en Safari»</b>; después sigue los pasos.</p>'
    '<p style="text-align:center;margin-top:18px"><a href="index.html" style="font-weight:700">Ir a Lo quieres →</a> · <a href="index.html#propon" style="font-weight:700">Proponer un producto</a></p>'
    '<script>(function(){var d,b=document.getElementById("lq-instalar"),ok=document.getElementById("lq-instalado");'
    'if(window.matchMedia&&matchMedia("(display-mode: standalone)").matches){ok.style.display="block";}'
    'window.addEventListener("beforeinstallprompt",function(e){e.preventDefault();d=e;b.style.display="inline-block";});'
    'b.addEventListener("click",function(){if(!d)return;d.prompt();d.userChoice.then(function(){d=null;b.style.display="none";});});'
    'window.addEventListener("appinstalled",function(){b.style.display="none";ok.style.display="block";});'
    'if("serviceWorker" in navigator){navigator.serviceWorker.register("sw.js").catch(function(){});}})();</script>'
    '</article>')

for f, d in TODAS.items():
    wr(f, d)

# ================================================================ estáticos
pub = {"cats": [dict(key=c["key"], url=c["url"], nombre=c["nombre"], icono=c["icono"], subs=c["subs"]) for c in CATS],
       "subs": {k: dict(nombre=v["nombre"], campos=v["campos"], icono=v["icono"]) for k, v in SUBS.items()},
       "iconos": ICONOS,
       "productos": [{k: p[k] for k in ("slug", "sub", "nombre", "marca", "url", "img", "precio", "rating", "opiniones", "destacados", "specs")} | {"tienda": p["enlace"]} for p in PRODS]}
wr(DATA, "window.CA = " + json.dumps(pub, ensure_ascii=False, separators=(",", ":")) + ";\n")
shutil.copy(f"{V2}/{CSS}", f"{OUT}/{CSS}")
shutil.copy(f"{V2}/{JS}", f"{OUT}/{JS}")
shutil.copytree(f"{ROOT}/sitio/img", f"{OUT}/img")
for f in ("favicon.svg",):
    shutil.copy(f"{ROOT}/sitio/{f}", f"{OUT}/{f}")
# Archivos viejos: se mantienen para quien tenga la versión anterior en caché
for f in ("estilos.css", "app.js", "datos.js"):
    shutil.copy(f"{ROOT}/sitio/{f}", f"{OUT}/{f}")

def prioridad(f):
    if f == "index.html": return "1.0"
    if f in ("buen-fin-2026.html", "regalos-navidad-2026.html"): return "0.9"
    if f.startswith(("categoria-", "guia-", "comparativas", "guias", "comparador")): return "0.8"
    if f.startswith(("producto-", "vs-")): return "0.7"
    return "0.3"
urls = sorted((f for f in TODAS if f not in ("guardados.html", "404.html", "buscar.html")), key=lambda f: (-float(prioridad(f)), f))
wr("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(
    f'  <url><loc>{DOMINIO}/{"" if f == "index.html" else f}</loc><lastmod>{HOY}</lastmod><priority>{prioridad(f)}</priority></url>\n' for f in urls) + "</urlset>\n")
wr("robots.txt", f"User-agent: *\nAllow: /\nDisallow: /guardados.html\nDisallow: /buscar.html\n\nSitemap: {DOMINIO}/sitemap.xml\n")
wr("manifest.webmanifest", json.dumps({
    "name": MARCA, "short_name": MARCA, "lang": "es-MX", "description": "Compara antes de comprar en Mercado Libre México.",
    "start_url": "./index.html?app=1", "scope": "./", "display": "standalone", "background_color": "#f4f7f6", "theme_color": "#0f4f42",
    "icons": [{"src": "img/icon-192.png", "sizes": "192x192", "type": "image/png"}, {"src": "img/icon-512.png", "sizes": "512x512", "type": "image/png"},
              {"src": "img/icon-512-maskable.png", "sizes": "512x512", "type": "image/png", "purpose": "maskable"}]}, ensure_ascii=False, indent=1))
wr("sw.js", f"""/* {MARCA}: funciona sin conexión con lo último que viste. v2 */
var V = "lq-v2-{HOY}";
var BASE = ["./", "index.html", "{CSS}", "{JS}", "{DATA}", "guardados.html", "404.html", "favicon.svg"];
self.addEventListener("install", function (e) {{
  e.waitUntil(caches.open(V).then(function (c) {{ return c.addAll(BASE); }}).then(function () {{ return self.skipWaiting(); }}));
}});
self.addEventListener("activate", function (e) {{
  e.waitUntil(caches.keys().then(function (ks) {{
    return Promise.all(ks.filter(function (k) {{ return k !== V; }}).map(function (k) {{ return caches.delete(k); }}));
  }}).then(function () {{ return self.clients.claim(); }}));
}});
self.addEventListener("fetch", function (e) {{
  var r = e.request;
  if (r.method !== "GET" || new URL(r.url).origin !== location.origin) return;
  e.respondWith(fetch(r).then(function (res) {{
    var copy = res.clone(); caches.open(V).then(function (c) {{ c.put(r, copy); }}); return res;
  }}).catch(function () {{
    return caches.match(r).then(function (m) {{ return m || (r.mode === "navigate" ? caches.match("index.html") : undefined); }});
  }}));
}});
""")
wr("google7c9c58de0693e09c.html", "google-site-verification: google7c9c58de0693e09c.html")
if os.path.exists(f"{ROOT}/nuevos/_redirects"): shutil.copy(f"{ROOT}/nuevos/_redirects", f"{OUT}/_redirects")
print("productos", len(PRODS), "| VS", len(VS), "| páginas", len(TODAS), "| sitemap", len(urls))
# Datos para el generador de contenido semanal (no se publica)
json.dump({p["slug"]: {"corto": corto(p), "nombre": p["nombre"], "sub": p["sub"], "sub_nombre": SUBS[p["sub"]]["nombre"],
           "cat": CAT_DE_SUB[p["sub"]]["key"], "cat_nombre": CAT_DE_SUB[p["sub"]]["nombre"], "cat_url": CAT_DE_SUB[p["sub"]]["url"],
           "url": p["url"], "precio": p["precio"], "rating": p["rating"], "opiniones": p["opiniones"], "destacados": p["destacados"],
           "agotado": bool(p.get("agotado"))} for p in PRODS},
          open(f"{ROOT}/productos-semana.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
