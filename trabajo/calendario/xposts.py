"""Posts para X de Lo quieres: una imagen 1600x900 por categoría + una general, con su texto (≤280 caracteres según X)."""
import os, re, sys
sys.argv = sys.argv[:1]
sys.path.insert(0, '/home/claude/atinada/calendario')
import gen
from gen import PROD, LOGO, ico
from playwright.sync_api import sync_playwright

S = 'https://loquieres.netlify.app'
OUT = '/home/claude/atinada/calendario/x'
os.makedirs(OUT, exist_ok=True)

POSTS = [
 dict(k='01-lo-quieres', tema='Lo quieres', icono='carrito', titular='Compara antes de comprar en el Buen Fin', url='',
      cats=[('Celulares y videojuegos', 'celular'), ('Perfumes', 'perfume'), ('Belleza', 'labial'), ('Electrodomésticos', 'licuadora'),
            ('Moda y accesorios', 'lentes'), ('Mascotas', 'huella'), ('Salud y botiquín', 'botiquin'), ('Para tu negocio', 'tienda')],
      texto="Comparo productos de Mercado Libre México para que compres a la primera 🛒\n\n110 productos con calificación, opiniones, lo bueno y lo que hay que considerar.\n\nPrepara tu lista para el #BuenFin2026 👇\n{url}\n\n#MercadoLibre #LoQuieres"),
 dict(k='02-entretenimiento', tema='Entretenimiento', icono='control', titular='Para jugar y escuchar sin parar', url='categoria-celulares-y-videojuegos.html',
      prods=[('nintendo-switch-2', 'Nintendo Switch 2'), ('mario-kart-8-deluxe-switch', 'Mario Kart 8 Deluxe'), ('sony-wh-1000xm5', 'Audífonos Sony WH-1000XM5')],
      texto="🎮 ¿Switch 2 con Mario Kart para toda la familia? 🎧 ¿O audífonos con cancelación de ruido?\n\nCompara consolas, juegos y audífonos antes de comprar en el #BuenFin2026 👇\n{url}\n\n#Videojuegos #NintendoSwitch2 #LoQuieres"),
 dict(k='03-celulares', tema='Celulares', icono='celular', titular='Celulares que valen la pena', url='categoria-celulares-y-videojuegos.html',
      prods=[('xiaomi-poco-m7-256gb', 'Xiaomi POCO M7'), ('honor-x5c-plus-256gb', 'Honor X5C Plus'), ('samsung-galaxy-s26-ultra-512gb', 'Samsung Galaxy S26 Ultra')],
      texto="📱 ¿Batería que dure todo el día o la mejor cámara?\n\nXiaomi POCO M7, Honor X5C Plus y Samsung Galaxy S26 Ultra, comparados con calificación y opiniones de Mercado Libre 👇\n{url}\n\n#Celulares #BuenFin2026 #LoQuieres"),
 dict(k='04-perfumes-arabes', tema='Perfumes árabes', icono='perfume', titular='Perfumes árabes que duran todo el día', url='categoria-perfumes.html',
      prods=[('lattafa-khamrah-edp-100', 'Lattafa Khamrah'), ('rasasi-hawas-for-him-100', 'Rasasi Hawas for Him'), ('armaf-club-de-nuit-intense-man-200', 'Armaf Club de Nuit Intense')],
      texto="✨ Los perfumes árabes que todos piden: Lattafa Khamrah, Rasasi Hawas y Armaf Club de Nuit Intense.\n\nCompáralos antes de comprar 👇\n{url}\n\n#PerfumesArabes #Lattafa #BuenFin2026 #LoQuieres"),
 dict(k='05-perfumes-disenador', tema='Perfumes de diseñador', icono='perfume', titular='Perfumes y body mists favoritos', url='categoria-perfumes.html',
      prods=[('dior-sauvage-edt-200', 'Dior Sauvage'), ('carolina-herrera-good-girl-edp', 'Carolina Herrera Good Girl'), ('ariana-grande-cloud-body-mist-236', 'Ariana Grande Cloud Body Mist')],
      texto="💐 ¿Regalo seguro? Dior Sauvage, Carolina Herrera Good Girl o el body mist Cloud de Ariana Grande.\n\nCompara aromas y opiniones en Lo quieres 👇\n{url}\n\n#Perfumes #Regalos #BuenFin2026 #LoQuieres"),
 dict(k='06-belleza', tema='Belleza y cuidado personal', icono='labial', titular='Maquillaje y cabello con miles de opiniones', url='categoria-belleza-y-cuidado-de-la-salud.html',
      prods=[('maybelline-superstay-lumi-matte', 'Base Maybelline Lumi Matte'), ('loreal-elvive-oleo-extraordinario-100', "L'Oréal Elvive Óleo Extraordinario"), ('revlon-secadora-frizz-iones-1875w', 'Secadora Revlon con iones')],
      texto="💄 Base de larga duración, aceite para el cabello y secadora sin frizz: los favoritos de belleza en Mercado Libre.\n\nCompáralos antes de llenar el carrito 👇\n{url}\n\n#Belleza #Maquillaje #BuenFin2026 #LoQuieres"),
 dict(k='07-electrodomesticos', tema='Electrodomésticos', icono='licuadora', titular='Tu cocina y tu casa, al día', url='categoria-electrodomesticos-y-electronicos.html',
      prods=[('ninja-licuadora-profesional-plus-bn701', 'Licuadora Ninja Profesional Plus'), ('ninja-foodi-dz201', 'Freidora de aire Ninja Foodi 7.6 L'), ('oster-plancha-vapor-gcstbs5051', 'Plancha de vapor Oster')],
      texto="🏠 ¿Licuadora que tritura hielo, freidora de aire de dos canastillas o plancha de vapor?\n\nCompara electrodomésticos antes de comprar en el #BuenFin2026 👇\n{url}\n\n#Hogar #Cocina #LoQuieres"),
 dict(k='08-moda-accesorios', tema='Moda y accesorios', icono='lentes', titular='Relojes y accesorios que combinan con todo', url='categoria-moda-y-elegancia.html',
      prods=[('casio-a158wa-1', 'Casio Vintage A158WA-1'), ('seiko-5-sports-srpk89', 'Seiko 5 Sports automático'), ('bolsa-tote-negra-antirrobo', 'Bolsa tote antirrobo')],
      texto="⌚ Del Casio Vintage al Seiko 5 automático, más una bolsa tote antirrobo: accesorios para regalar o regalarte.\n\nCompáralos 👇\n{url}\n\n#Moda #Accesorios #Relojes #BuenFin2026 #LoQuieres"),
 dict(k='09-mascotas', tema='Mascotas', icono='huella', titular='Lo más práctico para tus mascotas', url='categoria-mascotas.html',
      prods=[('oneisall-pfd-002-pro', 'Comedero Oneisall con Wi\u2011Fi'), ('momovida-bebedero-2-2l', 'Bebedero inalámbrico Momovida'), ('rascador-poste-gato-53cm', 'Rascador de sisal 53 cm')],
      texto="🐾 Comedero automático con Wi-Fi, bebedero inalámbrico y rascador de sisal: para que tus michis y lomitos estén felices aunque no estés en casa.\n\nCompara 👇\n{url}\n\n#Mascotas #Gatos #BuenFin2026 #LoQuieres"),
 dict(k='10-salud', tema='Salud y botiquín', icono='botiquin', titular='Para cuidar a tu familia en casa', url='categoria-salud-y-botiquin.html',
      prods=[('beurer-bm27-baumanometro', 'Baumanómetro Beurer BM27'), ('xignal-md300c2-oximetro', 'Oxímetro Xignal MD300C2'), ('farmadar-termometro-infrarrojo-ad802', 'Termómetro infrarrojo Farmadar')],
      texto="🩺 Baumanómetro, oxímetro y termómetro sin contacto: lo básico para cuidar a tu familia en casa.\n\nCompara modelos y opiniones antes de comprar 👇\n{url}\n\n#Salud #Botiquin #BuenFin2026 #LoQuieres"),
 dict(k='11-negocio', tema='Para tu negocio', icono='tienda', titular='Insumos para tu negocio de comida', url='categoria-para-tu-negocio.html',
      prods=[('freidora-industrial-electrica-6l', 'Freidora industrial eléctrica 6 L'), ('harina-trigo-hoja-de-plata-10kg', 'Harina Hoja de Plata 10 kg'), ('charolas-barco-carton-antigrasa-250', 'Charolas barco antigrasa (250)')],
      texto="🏪 ¿Tienes un negocio de comida? Freidora industrial, harina por bulto y charolas antigrasa: insumos que más se compran en Mercado Libre.\n\nCompara 👇\n{url}\n\n#Emprendedores #NegocioLocal #LoQuieres"),
]

def xlen(t):
    """Cuenta como X: cada enlace = 23; emojis y caracteres fuera de BMP/rangos CJK = 2."""
    t2 = re.sub(r'https?://\S+', 'x' * 23, t)
    n = 0
    for ch in t2:
        o = ord(ch)
        n += 2 if (o > 0x2000 and not (0x2010 <= o <= 0x2027)) else 1
    return n

def html(p):
    W, H = 1600, 900
    if 'prods' in p:
        right = ''
        for i, (slug, corto) in enumerate(p['prods']):
            q = PROD[slug]
            op = f"★ {q['rating']} · {q['opiniones']} opiniones" if q['rating'] else 'Comparado en Lo&nbsp;quieres'
            chips = ''.join(f'<span class="chip">{x}</span>' for x in q['destacados'][:3] if not x.startswith(q['rating'] or '~') and '$' not in x)
            right += f'<div class="card"><div class="n">{i+1}</div><div><div class="pn">{corto}</div><div class="op">{op}</div><div class="chips">{chips}</div></div></div>'
    else:
        right = '<div class="grid">' + ''.join(f'<div class="cat"><div class="ci">{ico(n, "#0f4f42", 44, 3.2)}</div>{lab}</div>' for lab, n in p['cats']) + '</div>'
    return f'''<html><head><meta charset="utf-8"><style>
*{{margin:0;box-sizing:border-box}}
body{{width:{W}px;height:{H}px;background:#0f4f42;color:#fff;font-family:'Inter',sans-serif;overflow:hidden;display:grid;grid-template-columns:600px 1fr;gap:56px;padding:70px 76px}}
.l{{display:flex;flex-direction:column;justify-content:space-between}}
.b{{display:flex;align-items:center;gap:16px;font:800 40px 'Inter Display','Inter'}}
.ic{{width:96px;height:96px;border-radius:26px;background:#ffb31a;display:grid;place-items:center;margin-bottom:26px}}
.k{{font:800 26px 'Inter';letter-spacing:.08em;text-transform:uppercase;color:#ffb31a}}
h1{{font:800 66px/1.04 'Inter Display','Inter';letter-spacing:-.02em;margin-top:12px}}
.u{{display:flex;flex-direction:column;gap:16px}}
.cta{{align-self:flex-start;background:#ffb31a;color:#1f1400;border-radius:999px;padding:16px 30px;font:900 30px 'Inter Display','Inter'}}
.w{{font:700 28px 'Inter'}}
.r{{display:flex;flex-direction:column;justify-content:center;gap:22px}}
.card{{display:flex;gap:24px;align-items:center;background:rgba(255,255,255,.09);border:2px solid rgba(255,255,255,.14);border-radius:28px;padding:26px 30px}}
.n{{width:68px;height:68px;flex:none;border-radius:50%;background:#ffb31a;color:#1f1400;display:grid;place-items:center;font:900 36px 'Inter Display','Inter'}}
.pn{{font:800 38px/1.12 'Inter Display','Inter'}}
.op{{font:700 24px 'Inter';color:#ffd27a;margin-top:8px}}
.chips{{display:flex;flex-wrap:wrap;gap:10px;margin-top:12px}}
.chip{{font:600 21px 'Inter';background:rgba(255,255,255,.13);border-radius:999px;padding:6px 16px}}
.grid{{display:grid;grid-template-columns:1fr 1fr;gap:18px}}
.cat{{display:flex;align-items:center;gap:18px;background:rgba(255,255,255,.09);border:2px solid rgba(255,255,255,.14);border-radius:24px;padding:18px 22px;font:800 30px/1.1 'Inter Display','Inter'}}
.ci{{width:68px;height:68px;flex:none;border-radius:18px;background:#e9f1ee;display:grid;place-items:center}}
.cat:nth-child(even) .ci{{background:#ffb31a}}
</style></head><body>
<div class="l"><div class="b">{LOGO.format(s=52)}Lo&nbsp;quieres</div>
<div><div class="ic">{ico(p['icono'], '#0f4f42', 64, 3.2)}</div><div class="k">{p['tema'].replace('Lo quieres', 'Mercado Libre México')}</div><h1>{p['titular']}</h1></div>
<div class="u"><span class="cta">Compara aquí →</span><span class="w">loquieres.netlify.app</span></div></div>
<div class="r">{right}</div></body></html>'''

if __name__ == '__main__':
    txt = []
    with sync_playwright() as pw:
        b = pw.chromium.launch(); pg = b.new_page(viewport={'width': 1600, 'height': 900})
        for p in POSTS:
            pg.set_content(html(p))
            ov = pg.evaluate('[document.body.scrollHeight,document.body.scrollWidth]')
            assert ov[0] <= 900 and ov[1] <= 1600, (p['k'], ov)
            pg.screenshot(path=f"{OUT}/x-{p['k']}.png")
            t = p['texto'].format(url=f"{S}/{p['url']}" if p['url'] else S)
            n = xlen(t); assert n <= 280, (p['k'], n)
            txt.append(f"===== x-{p['k']}.png ({n}/280) =====\n{t}\n")
            print(p['k'], n)
        b.close()
    open(f'{OUT}/textos-x.txt', 'w').write('\n'.join(txt))
