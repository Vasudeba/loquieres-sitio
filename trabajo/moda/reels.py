"""Lo quieres — reels (1080x1920, 30 fps, con música) e infografías (1080x1350) de moda más vendida.
Solo datos reales de nuevos/h_moda.py (precio, calificación, opiniones, vendidos). Fotos locales en moda/fotos/<slug>.<ext>.
Uso: python3 reels.py [--solo-imagenes] [--prueba]"""
import json, os, re, subprocess, sys, html as H
from playwright.sync_api import sync_playwright

ROOT = '/home/claude/atinada'
OUT = f'{ROOT}/moda/salida'; os.makedirs(OUT, exist_ok=True)
FOTOS = f'{ROOT}/moda/fotos'
MUSICA = f'{ROOT}/reel/musica_tiktok.wav'
FECHA = '1 dic 2026'
ns = {}; exec(open(f'{ROOT}/nuevos/h_moda.py').read(), ns)
P = {p['slug']: p for p in ns['P']}
cfg = {}; exec(open(f'{ROOT}/nuevos/z_config.py').read().split('# ---------------------------------------------------------------- Moda más vendida')[1].split('CORTO.update(')[1].join(['CORTO=dict(', '']) if False else '', cfg)
CORTO = {
 "sudadera-termica-forro-polar-hombre": "Sudadera forro polar", "sudadera-hoodie-hombre-con-cierre": "Sudadera con cierre",
 "sudadera-hoodie-hombre-canguro": "Sudadera canguro", "chamarra-nino-capitonada-forro-termico": "Chamarra de niño",
 "pants-jogger-deportivo-slim-fit": "Pants jogger",
 "leggings-deportivos-mujer-licra-vetega": "Leggings deportivos", "conjunto-deportivo-mujer-yoga-secado-rapido": "Conjunto de yoga",
 "calcetines-cortos-unisex-12-pares": "Calcetines (12 pares)", "tenis-sneakers-dama-confort-memory-foam": "Tenis memory foam",
 "botas-mujer-botines-plataforma": "Botines de plataforma", "sandalia-pantufla-eva-plataforma": "Pantufla tipo almohada",
 "zuecos-corcho-dama-hombre-correa": "Zuecos de corcho", "mochila-viaje-mujer-taygeer-avion": "Mochila de viaje",
 "adidas-mochila-clsc-bars-3s": "Mochila adidas", "lonchera-termica-10l": "Lonchera térmica",
 "cartera-hombre-piel-antirrobo": "Cartera antirrobo",
}
def vendidos(p):
    for d in p['destacados']:
        if d.startswith('+') and 'vend' in d: return d
    for d in p['destacados']:
        if 'estrella' not in d: return d
    return p['destacados'][0]
def foto(slug):
    for e in ('jpg', 'jpeg', 'png', 'webp'):
        f = f'{FOTOS}/{slug}.{e}'
        if os.path.exists(f):
            import base64; return 'data:image/jpeg;base64,' + base64.b64encode(open(f, 'rb').read()).decode()
    return ''

GRUPOS = [
 dict(k='invierno', kicker='Lo más pedido para el frío', titulo='Ropa de invierno más vendida', slugs=[
   'sudadera-hoodie-hombre-canguro', 'sudadera-termica-forro-polar-hombre', 'chamarra-nino-capitonada-forro-termico', 'sudadera-hoodie-hombre-con-cierre']),
 dict(k='deportiva', kicker='Lo más pedido para el gym', titulo='Ropa deportiva más vendida', slugs=[
   'pants-jogger-deportivo-slim-fit', 'leggings-deportivos-mujer-licra-vetega', 'conjunto-deportivo-mujer-yoga-secado-rapido', 'calcetines-cortos-unisex-12-pares']),
 dict(k='calzado', kicker='Lo más pedido en calzado', titulo='Tenis, botas y pantuflas', slugs=[
   'tenis-sneakers-dama-confort-memory-foam', 'botas-mujer-botines-plataforma', 'sandalia-pantufla-eva-plataforma', 'zuecos-corcho-dama-hombre-correa']),
 dict(k='mochilas', kicker='Lo más pedido en bolsas', titulo='Mochilas y bolsas más vendidas', slugs=[
   'mochila-viaje-mujer-taygeer-avion', 'adidas-mochila-clsc-bars-3s', 'lonchera-termica-10l', 'cartera-hombre-piel-antirrobo']),
 dict(k='top', kicker='De los más vendidos en Mercado Libre', titulo='Lo más pedido en moda', slugs=[
   'calcetines-cortos-unisex-12-pares', 'pants-jogger-deportivo-slim-fit', 'sandalia-pantufla-eva-plataforma', 'lonchera-termica-10l', 'sudadera-hoodie-hombre-canguro']),
]

LOGO = '<svg width="{s}" height="{s}" viewBox="0 0 32 32"><circle cx="16" cy="16" r="12" fill="none" stroke="#fff" stroke-width="3"/><circle cx="16" cy="16" r="4.6" fill="#ffb31a"/></svg>'
BASE_CSS = """*{margin:0;box-sizing:border-box}
body{background:#0f4f42;color:#fff;font-family:'Inter',sans-serif;overflow:hidden;position:relative}
.marca{display:flex;align-items:center;gap:14px;font:800 40px 'Inter Display','Inter'}
.k{font:800 28px 'Inter';letter-spacing:.08em;text-transform:uppercase;color:#ffb31a}
h1{font:900 84px/1.0 'Inter Display','Inter';letter-spacing:-.025em}
.st{color:#ffd27a;font:700 30px 'Inter'}
.chip{display:inline-block;font:800 26px 'Inter';background:#ffb31a;color:#1f1400;border-radius:999px;padding:8px 20px}
.url{display:flex;align-items:center;justify-content:center;gap:14px;background:#fff;color:#0f4f42;border:6px solid #ffb31a;border-radius:24px;padding:18px 24px;font:900 50px 'Inter Display','Inter'}
.nota{font:600 22px 'Inter';color:rgba(255,255,255,.72)}
"""
def esc(x): return H.escape(str(x))

# ------------------------------------------------------------------ Infografía 1080x1350
def infografia(g):
    s = g['slugs']; top = g['k'] == 'top'
    cards = ''
    for i, slug in enumerate(s):
        p = P[slug]
        cards += f'''<div class="c{' w' if top else ''}"><div class="ph"><img src="{foto(slug)}"><span class="n">{i + 1}</span></div>
          <div class="cb"><div class="pn">{esc(CORTO[slug])}</div>
          <div class="st">★ {p['rating']} · {esc(p['opiniones'])} opiniones</div>
          <div class="row"><span class="chip">{esc(vendidos(p))}</span><span class="pr">${esc(p['precio'])}</span></div></div></div>'''
    grid = 'grid-template-columns:1fr 1fr;grid-template-rows:1fr 1fr' if not top else 'grid-template-columns:1fr;grid-template-rows:repeat(5,1fr);gap:14px'
    return f'''<html><head><meta charset="utf-8"><style>{BASE_CSS}
body{{width:1080px;height:1350px;padding:60px 60px 48px;display:flex;flex-direction:column;gap:26px}}
.top{{display:flex;justify-content:space-between;align-items:center}}
.fe{{background:rgba(255,255,255,.12);border-radius:999px;padding:10px 24px;font:700 24px 'Inter'}}
h1{{font-size:{64 if len(g['titulo']) > 26 else 78}px;margin-top:10px}}
.g{{flex:1;display:grid;{grid};gap:22px;min-height:0}}
.c{{background:#fff;color:#14231d;border-radius:28px;overflow:hidden;display:flex;flex-direction:column;min-height:0}}
.c.w{{flex-direction:row;border-radius:22px}}
.ph{{position:relative;flex:1 1 0;min-height:0;background:#fff;overflow:hidden}}
.c.w .ph{{flex:0 0 230px}}
.ph img{{position:absolute;left:10px;top:10px;width:calc(100% - 20px);height:calc(100% - 20px);object-fit:contain}}
.n{{position:absolute;left:14px;top:14px;width:58px;height:58px;border-radius:50%;background:#ffb31a;color:#1f1400;display:grid;place-items:center;font:900 32px 'Inter Display','Inter'}}
.cb{{padding:16px 20px 18px;background:#f4f1ea;display:flex;flex-direction:column;gap:6px}}
.c.w .cb{{flex:1;justify-content:center;padding:10px 26px;gap:4px}}
.pn{{font:900 32px/1.05 'Inter Display','Inter'}}
.c.w .pn{{font-size:34px}}
.cb .st{{color:#9a5b00;font:800 22px 'Inter'}}
.c.w .st{{font-size:22px}}
.row{{display:flex;justify-content:space-between;align-items:center;gap:8px;margin-top:4px}}
.row .chip{{font-size:20px;padding:6px 14px}}
.pr{{font:900 36px 'Inter Display','Inter';color:#0f4f42}}
.c.w .pr{{font-size:42px}}
.c.w .n{{width:46px;height:46px;font-size:26px;left:10px;top:10px}}
.url{{font-size:44px;padding:14px 20px}}
.pie{{display:flex;justify-content:space-between;align-items:center}}
</style></head><body>
<div class="top"><div class="marca">{LOGO.format(s=50)}Lo quieres</div><div class="fe">Datos al {FECHA}</div></div>
<div><div class="k">{esc(g['kicker'])}</div><h1>{esc(g['titulo'])}</h1></div>
<div class="g">{cards}</div>
<div class="url">🔗 loquieres.netlify.app</div>
<div class="pie"><span class="nota">Precio de referencia en Mercado Libre al {FECHA}; puede cambiar por talla o color.</span></div>
</body></html>'''

# ------------------------------------------------------------------ Reel 1080x1920 animado
SEG_HOOK, SEG_P, SEG_END = 2.6, 3.4, 4.0
def reel_html(g):
    s = g['slugs']; n = len(s)
    slides = ''
    for i, slug in enumerate(s):
        p = P[slug]; t0 = SEG_HOOK + i * SEG_P
        slides += f'''<section class="sl" data-a="{t0}" data-b="{t0 + SEG_P}">
          <div class="num">{i + 1}<small>/{n}</small></div>
          <div class="card"><div class="ph"><img class="zoom" src="{foto(slug)}"></div></div>
          <div class="info"><div class="pn">{esc(CORTO[slug])}</div>
            <div class="st">★ {p['rating']} · {esc(p['opiniones'])} opiniones</div>
            <div class="row"><span class="chip">{esc(vendidos(p))}</span><span class="pr">${esc(p['precio'])}</span></div></div>
        </section>'''
    t_end = SEG_HOOK + n * SEG_P
    dur = t_end + SEG_END
    return dur, f'''<html><head><meta charset="utf-8"><style>{BASE_CSS}
body{{width:1080px;height:1920px}}
.bg{{position:absolute;inset:0;background:radial-gradient(1200px 900px at 80% -10%,#1d7a63 0,transparent 60%),#0f4f42}}
.top{{position:absolute;left:70px;right:70px;top:250px;display:flex;justify-content:space-between;align-items:center;z-index:5}}
.fe{{background:rgba(255,255,255,.14);border-radius:999px;padding:10px 24px;font:700 26px 'Inter'}}
.sl{{position:absolute;inset:0;opacity:0}}
.hook{{position:absolute;left:70px;right:70px;top:520px}}
.hook h1{{font-size:110px;margin-top:22px}}
.hook .sub{{margin-top:34px;font:800 44px 'Inter';color:#ffd27a}}
.num{{position:absolute;left:70px;top:360px;font:900 120px 'Inter Display','Inter';color:#ffb31a;line-height:1}}
.num small{{font-size:50px;color:rgba(255,255,255,.6)}}
.card{{position:absolute;left:70px;right:70px;top:510px;height:760px;border-radius:40px;background:#fff;overflow:hidden;box-shadow:0 30px 80px rgba(0,0,0,.35)}}
.ph{{position:absolute;inset:0}}
.ph img{{position:absolute;left:4%;top:4%;width:92%;height:92%;object-fit:contain}}
.info{{position:absolute;left:70px;right:70px;top:1300px}}
.pn{{font:900 74px/1.02 'Inter Display','Inter';letter-spacing:-.02em}}
.info .st{{font-size:38px;margin-top:16px}}
.row{{display:flex;justify-content:space-between;align-items:center;margin-top:22px}}
.row .chip{{font-size:32px;padding:10px 24px}}
.pr{{font:900 76px 'Inter Display','Inter'}}
.pr::after{{content:'*';font-size:40px;vertical-align:top;color:#ffd27a}}
.leg{{position:absolute;left:70px;right:70px;top:1660px;font:600 24px 'Inter';color:rgba(255,255,255,.7)}}
.end{{position:absolute;left:70px;right:70px;top:520px;text-align:center}}
.end h1{{font-size:96px}}
.end .url{{margin-top:60px;font-size:58px}}
.end .sub{{margin-top:44px;font:800 42px 'Inter';color:#ffd27a}}
.end .nota{{margin-top:40px;font-size:26px}}
</style></head><body><div class="bg"></div>
<div class="top"><div class="marca">{LOGO.format(s=54)}Lo quieres</div><div class="fe">Datos al {FECHA}</div></div>
<section class="sl" data-a="0" data-b="{SEG_HOOK}"><div class="hook"><div class="k">{esc(g['kicker'])}</div><h1>{esc(g['titulo'])}</h1>
  <div class="sub">{n} opciones con calificación y opiniones reales 👇</div></div></section>
{slides}
<div class="leg" id="leg">*Precio de referencia en Mercado Libre al {FECHA}; puede cambiar por talla o color.</div>
<section class="sl" data-a="{t_end}" data-b="{dur + 1}"><div class="end"><div class="k">Compara las {n} y elige</div><h1>Encuéntralas en</h1>
  <div class="url">🔗 loquieres.netlify.app</div><div class="sub">Enlace en la biografía 👆</div>
  <div class="nota">Lo quieres participa en el programa de afiliados de Mercado Libre.</div></div></section>
<script>
const sls=[...document.querySelectorAll('.sl')];const leg=document.getElementById('leg');
const ease=x=>{{x=Math.min(1,Math.max(0,x));return 1-Math.pow(1-x,3)}};
window.render=t=>{{for(const s of sls){{const a=+s.dataset.a,b=+s.dataset.b;const fin=ease((t-a)/0.35),fout=1-ease((t-(b-0.3))/0.3);
  const o=Math.min(fin,fout);s.style.opacity=o;s.style.transform=`translateY(${{(1-fin)*60}}px)`;
  const z=s.querySelector('.zoom');if(z)z.style.transform=`scale(${{1+0.08*Math.min(1,Math.max(0,(t-a)/(b-a)))}})`;}}
 leg.style.opacity=(t>{SEG_HOOK}&&t<{t_end})?1:0;}};
render(0);
</script></body></html>'''

def main():
    solo_img = '--solo-imagenes' in sys.argv; prueba = '--prueba' in sys.argv
    with sync_playwright() as pw:
        b = pw.chromium.launch(); pg = b.new_page()
        for g in GRUPOS:
            pg.set_viewport_size({'width': 1080, 'height': 1350}); pg.set_content(infografia(g)); pg.wait_for_timeout(300)
            ov = pg.evaluate('[document.body.scrollHeight,document.body.scrollWidth]'); assert ov[0] <= 1350 and ov[1] <= 1080, (g['k'], ov)
            pg.screenshot(path=f"{OUT}/infografia-{g['k']}.png")
            if solo_img: continue
            dur, h = reel_html(g)
            pg.close(); pg = b.new_page(viewport={'width': 1080, 'height': 1920}); pg.set_content(h)
            pg.wait_for_function('[...document.images].every(i=>i.complete && i.naturalWidth>0)'); pg.wait_for_timeout(300)
            if prueba:
                for t in (1.5, 4.5, dur - 1.5):
                    pg.evaluate(f'render({t})'); pg.screenshot(path=f"{OUT}/prueba-{g['k']}-{t:.1f}.png")
                continue
            tmp = f"{OUT}/reel-{g['k']}.tmp.mp4"; fin = f"{OUT}/reel-{g['k']}.mp4"
            nf = int(dur * 30)
            ff = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', '30', '-c:v', 'mjpeg', '-i', '-',
                                   '-i', MUSICA, '-map', '0:v', '-map', '1:a', '-t', f'{dur:.2f}',
                                   '-af', f'afade=t=in:d=0.4,afade=t=out:st={dur - 1.5:.2f}:d=1.5,volume=0.9',
                                   '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '21', '-pix_fmt', 'yuv420p', '-r', '30',
                                   '-c:a', 'aac', '-b:a', '160k', '-ar', '48000', '-movflags', '+faststart', tmp], stdin=subprocess.PIPE)
            for i in range(nf):
                pg.evaluate(f'render({i / 30})')
                ff.stdin.write(pg.screenshot(type='jpeg', quality=92))
            ff.stdin.close(); assert ff.wait() == 0
            os.replace(tmp, fin); print('ok', fin, f'{dur:.1f}s')
        b.close()

if __name__ == '__main__':
    main()
