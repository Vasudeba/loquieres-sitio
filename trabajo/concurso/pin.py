"""Pin original para el Concurso Festivo 2026 de Pinterest (México). 1000x1500, sin marcas ni logotipos de terceros, sin precios."""
import json, sys
sys.path.insert(0, '/home/claude/atinada')
import cats
from playwright.sync_api import sync_playwright

src = open('/home/claude/atinada/sitio2/datos.v2.js').read()
D = json.loads(src[src.index('{'):src.rstrip().rstrip(';').rindex('}') + 1])
cats.I.update({k: v for k, v in D['iconos'].items() if k not in cats.I})

IDEAS = [
    ('control', 'Quien vive jugando', 'Un control extra o ese juego que tiene en su lista'),
    ('pesa', 'Quien no falta al gym', 'Tapete, mancuernas o unos tenis cómodos'),
    ('regalo', 'Los peques de la casa', 'Bloques y juguetes para armar juntos en vacaciones'),
    ('laptop', 'Quien estudia o trabaja', 'Algo que le ahorre tiempo cada día'),
    ('sudadera', 'Quien siempre tiene frío', 'Sudadera con forro, pantuflas o una chamarra'),
    ('audifonos', 'Quien vive con música', 'Audífonos o una bocina para la posada'),
    ('perfume', 'Quien ama oler rico', 'Un perfume que dure toda la noche de Año Nuevo'),
    ('huella', 'Quien tiene michi o lomito', 'Juguete, cama o un comedero nuevo'),
]

LOGO = '<svg width="44" height="44" viewBox="0 0 32 32"><circle cx="16" cy="16" r="12" fill="none" stroke="#fff6e5" stroke-width="3"/><circle cx="16" cy="16" r="4.6" fill="#f2b234"/></svg>'

def html():
    tiles = ''
    for i, (ic, t, s) in enumerate(IDEAS):
        tiles += f'''<div class="t"><div class="ic">{cats.ico(ic, '#7a1020', 58, 3.2)}</div>
        <div><div class="tt">{t}</div><div class="ts">{s}</div></div></div>'''
    # copos y estrellas decorativos (formas simples, originales)
    deco = ''
    import random
    random.seed(26)
    for _ in range(38):
        x, y, r = random.randint(0, 1000), random.randint(0, 1500), random.choice([3, 4, 5, 7])
        deco += f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff6e5" opacity="{random.choice([.10, .16, .22])}"/>'
    return f'''<html><head><meta charset="utf-8"><style>
*{{margin:0;box-sizing:border-box}}
body{{width:1000px;height:1500px;overflow:hidden;font-family:'Inter',sans-serif;color:#fff6e5;
 background:radial-gradient(120% 70% at 50% 0%,#14614f 0%,#0b3d33 55%,#082b24 100%);position:relative;padding:70px 64px 56px}}
svg.bg{{position:absolute;inset:0}}
.top{{display:flex;align-items:center;gap:14px;font:800 34px 'Inter Display','Inter';position:relative}}
.k{{margin-top:44px;font:800 26px 'Inter';letter-spacing:.14em;text-transform:uppercase;color:#f2b234;position:relative}}
h1{{font:900 92px/0.98 'Inter Display','Inter';letter-spacing:-.025em;margin-top:14px;position:relative}}
h1 em{{font-style:normal;color:#f2b234}}
.sub{{font:600 31px/1.3 'Inter';margin-top:20px;color:#e9dcc4;position:relative;max-width:820px}}
.grid{{display:grid;grid-template-columns:1fr 1fr;gap:20px;margin-top:46px;position:relative}}
.t{{background:#fff6e5;color:#2b1b10;border-radius:30px;padding:24px 22px;display:flex;gap:18px;align-items:flex-start;min-height:178px;
 box-shadow:0 14px 34px rgba(0,0,0,.28)}}
.t:nth-child(4n+2),.t:nth-child(4n+3){{background:#ffe9c7}}
.ic{{width:84px;height:84px;flex:none;border-radius:24px;background:#f2b234;display:grid;place-items:center}}
.tt{{font:800 30px/1.08 'Inter Display','Inter'}}
.ts{{font:500 22px/1.3 'Inter';margin-top:8px;color:#5a4636}}
.f{{position:absolute;left:64px;right:64px;bottom:52px;display:flex;justify-content:space-between;align-items:center;
 border-top:3px solid #f2b234;padding-top:24px;font:700 27px 'Inter'}}
.f b{{background:#b3172b;color:#fff;padding:12px 26px;border-radius:999px;font:800 26px 'Inter'}}
.ribbon{{position:absolute;right:-70px;top:120px;transform:rotate(38deg);background:#b3172b;color:#fff;font:900 24px 'Inter';
 letter-spacing:.12em;padding:12px 90px;box-shadow:0 8px 20px rgba(0,0,0,.3)}}
</style></head><body>
<svg class="bg" width="1000" height="1500">{deco}</svg>
<div class="ribbon">FIN DE AÑO</div>
<div class="top">{LOGO}Lo quieres</div>
<div class="k">Navidad · Posadas · Año Nuevo</div>
<h1>Regalos que <em>sí</em> se usan</h1>
<div class="sub">8 ideas según quién lo va a recibir, para acertar en el intercambio sin pensarle tanto.</div>
<div class="grid">{tiles}</div>
<div class="f"><span>Compara opiniones antes de comprar</span><b>Guárdalo para tu lista ✓</b></div>
</body></html>'''

if __name__ == '__main__':
    with sync_playwright() as pw:
        b = pw.chromium.launch(); pg = b.new_page(viewport={'width': 1000, 'height': 1500})
        pg.set_content(html()); pg.wait_for_timeout(300)
        ov = pg.evaluate('[document.body.scrollHeight,document.body.scrollWidth]'); print('overflow', ov)
        g = pg.evaluate("(()=>{const g=document.querySelector('.grid').getBoundingClientRect();const f=document.querySelector('.f').getBoundingClientRect();return [g.bottom,f.top]})()"); print('grid bottom vs footer', g)
        pg.screenshot(path='/home/claude/atinada/concurso/pin-concurso-festivo.png'); b.close()
