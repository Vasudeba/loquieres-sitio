"""Genera, para cada día del calendario: post 1080x1350, historia 1080x1920 y video 1080x1920 de 12 s con música."""
import json, os, subprocess, sys
sys.path.insert(0, '/home/claude/atinada'); sys.path.insert(0, '/home/claude/atinada/calendario')
from playwright.sync_api import sync_playwright
from cats import ico
from dias import DIAS, cuenta

OUT = '/home/claude/atinada/calendario/salida'
os.makedirs(OUT, exist_ok=True)
src = open('/home/claude/atinada/sitio2/datos.v2.js').read()
DATA = json.loads(src[src.index('{'):src.rstrip().rstrip(';').rindex('}') + 1])
PROD = {p['slug']: p for p in DATA['productos']}
import cats; cats.I.update({k: v for k, v in DATA['iconos'].items() if k not in cats.I})
LOGO = '<svg width="{s}" height="{s}" viewBox="0 0 32 32"><circle cx="16" cy="16" r="12" fill="none" stroke="#fff" stroke-width="3"/><circle cx="16" cy="16" r="4.6" fill="#ffb31a"/></svg>'
MUSICA = '/home/claude/atinada/reel/musica_tiktok.wav'
FPS, DUR = 30, 12.0

def html(d, W, H, video=False):
    s = H / 1350 if H < 1500 else 1.0           # escala base
    st = H >= 1500                               # historia
    pad = 76 if not st else 90
    fs = lambda x: int(x * (1.18 if st else 1.0))
    items = ''
    if d['prods']:
        for i, (slug, corto) in enumerate(d['prods']):
            p = PROD[slug]
            op = f"★ {p['rating']} · {p['opiniones']} opiniones" if p['rating'] else ''
            chips = ''.join(f'<span class="chip">{x}</span>' for x in p['destacados'][:3] if not x.startswith(p['rating'] or '~') and '$' not in x)
            items += f'''<div class="card a" data-t="{1.0 + i}"><div class="n">{i + 1}</div><div class="cb">
              <div class="pn">{corto}</div>{f'<div class="op">{op}</div>' if op else ''}<div class="chips">{chips}</div></div></div>'''
    else:
        for i, x in enumerate(d['lista']):
            items += f'<div class="card a" data-t="{1.0 + 0.75 * i}"><div class="n">✓</div><div class="cb"><div class="pn">{x.replace('Lo quieres', 'Lo&nbsp;quieres')}</div></div></div>'
    return f'''<html><head><meta charset="utf-8"><style>
*{{margin:0;box-sizing:border-box}}
body{{width:{W}px;height:{H}px;background:#0f4f42;color:#fff;font-family:'Inter',sans-serif;overflow:hidden;
 padding:{pad}px;display:flex;flex-direction:column;gap:{(18 if not st else 30)}px;position:relative}}
.top{{display:flex;justify-content:space-between;align-items:center}}
.b{{display:flex;align-items:center;gap:16px;font:800 {fs(40)}px 'Inter Display','Inter'}}
.fe{{background:rgba(255,255,255,.12);border-radius:999px;padding:12px 26px;font:700 {fs(26)}px 'Inter'}}
.hd{{display:flex;justify-content:space-between;align-items:flex-start;gap:24px;margin-top:{fs(18)}px}}
.k{{font:800 {fs(28)}px 'Inter';letter-spacing:.08em;text-transform:uppercase;color:#ffb31a}}
h1{{font:800 {fs(74)}px/1.03 'Inter Display','Inter';letter-spacing:-.02em;margin-top:14px}}
.ic{{width:{fs(124)}px;height:{fs(124)}px;flex:none;border-radius:30px;background:#ffb31a;display:grid;place-items:center}}
.list{{display:flex;flex-direction:column;gap:{fs(20)}px;flex:1;justify-content:center}}
.card{{display:flex;gap:26px;align-items:center;background:rgba(255,255,255,.09);border:2px solid rgba(255,255,255,.14);border-radius:28px;padding:{fs(26)}px {fs(30)}px}}
.n{{width:{fs(72)}px;height:{fs(72)}px;flex:none;border-radius:50%;background:#ffb31a;color:#1f1400;display:grid;place-items:center;font:900 {fs(38)}px 'Inter Display','Inter'}}
.pn{{font:800 {fs(40)}px/1.12 'Inter Display','Inter'}}
.op{{font:700 {fs(25)}px 'Inter';color:#ffd27a;margin-top:8px}}
.chips{{display:flex;flex-wrap:wrap;gap:10px;margin-top:12px}}
.chip{{font:600 {fs(22)}px 'Inter';background:rgba(255,255,255,.13);border-radius:999px;padding:6px 16px}}
.cd{{background:#ffb31a;color:#1f1400;border-radius:24px;padding:{fs(22)}px {fs(30)}px;font:900 {fs(36)}px 'Inter Display','Inter';text-align:center}}
.f{{display:flex;justify-content:space-between;align-items:center;font:700 {fs(30)}px 'Inter';border-top:3px solid #ffb31a;padding-top:{fs(26)}px}}
.c{{background:#fff;color:#0f4f42;padding:14px 30px;border-radius:999px;font-weight:800}}
.url{{display:flex;align-items:center;justify-content:center;gap:14px;background:#fff;color:#0f4f42;border:5px solid #ffb31a;border-radius:22px;padding:{fs(16)}px 20px;font:900 {fs(46)}px 'Inter Display','Inter';letter-spacing:-.01em}}
.url small{{font:800 {fs(24)}px 'Inter';color:#9a5b00;text-transform:uppercase;letter-spacing:.06em}}
</style></head><body>
<div class="top a" data-t="0"><div class="b">{LOGO.format(s=fs(52))}Lo quieres</div><div class="fe">{d['dia']}</div></div>
<div class="url"><small>Entra a</small>🔗 loquieres.netlify.app</div>
<div class="hd a" data-t="0.3"><div><div class="k">{d['tema']}</div><h1>{d['titular'].replace('Lo quieres', 'Lo&nbsp;quieres')}</h1></div><div class="ic">{ico(d['icono'], '#0f4f42', fs(84), 3.2)}</div></div>
<div class="list">{items}</div>
<div class="cd a" data-t="4.2">{d.get('banda') or cuenta(d['fecha'])}</div>
<div class="f"><span>🔗 loquieres.netlify.app</span><span class="c" id="cta">Compara aquí</span></div>
{f'<div class="sg a" data-t="8.3"><b>Sígueme 👉 {d["sigueme"]}</b><span>Mañana comparo más productos</span></div>' if d.get('sigueme') else ''}
<style>.sg{{position:absolute;left:{pad}px;right:{pad}px;bottom:{fs(128)}px;background:#ffb31a;color:#1f1400;border:6px solid #fff;border-radius:30px;
 padding:{fs(18)}px {fs(24)}px;text-align:center;box-shadow:0 20px 60px rgba(0,0,0,.45);display:flex;flex-direction:column;gap:6px}}
.sg b{{font:900 {fs(44)}px 'Inter Display','Inter'}} .sg span{{font:700 {fs(26)}px 'Inter'}}</style>
<script>
(function(){{const els=[...document.querySelectorAll('.a')];
function ease(x){{x=Math.min(1,Math.max(0,x));return 1-Math.pow(1-x,3)}}
window.render=function(t){{
 for(const e of els){{const p=ease((t-parseFloat(e.dataset.t))/0.45);
  e.style.opacity=p; e.style.transform=`translateY(${{(1-p)*40}}px) scale(${{0.96+0.04*p}})`;}}
 const c=document.getElementById('cta'); const q=t>5.5?Math.sin((t-5.5)*Math.PI*2/2)*0.04:0; c.style.transform=`scale(${{1+Math.max(0,q)}})`;
}};
window.render({99 if not video else 0});
}})();
</script></body></html>'''

def main(only=None):
    with sync_playwright() as pw:
        b = pw.chromium.launch(); pg = b.new_page()
        for d in DIAS:
            tag = d['fecha'][5:].replace('-', '')            # 1105
            if only and tag not in only: continue
            base = f"{OUT}/{d['fecha'][-2:]}nov"
            for W, H, suf in ((1080, 1350, 'post'), (1080, 1920, 'historia')):
                pg.set_viewport_size({'width': W, 'height': H}); pg.set_content(html(d, W, H))
                ov = pg.evaluate('[document.body.scrollHeight,document.body.scrollWidth]')
                assert ov[0] <= H and ov[1] <= W, (tag, suf, ov)
                pg.screenshot(path=f'{base}-{suf}.png')
            if '--sin-video' in sys.argv: continue
            pg.set_viewport_size({'width': 1080, 'height': 1920}); pg.set_content(html(d, 1080, 1920, True))
            tmp = f'{base}-video.tmp.mp4'
            ff = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', str(FPS), '-c:v', 'mjpeg', '-i', '-',
                                   '-ss', '3.0', '-t', str(DUR), '-i', MUSICA,
                                   '-af', f'afade=in:st=0:d=0.15,afade=out:st={DUR - 1.6}:d=1.6',
                                   '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p',
                                   '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', tmp], stdin=subprocess.PIPE)
            for i in range(int(FPS * DUR)):
                t = i / FPS + 0.35                               # el primer cuadro ya muestra el logo (sin negro)
                pg.evaluate(f'render({t})')
                ff.stdin.write(pg.screenshot(type='jpeg', quality=92))
            ff.stdin.close(); assert ff.wait() == 0
            os.rename(tmp, f'{base}-video.mp4'); print('listo', tag, flush=True)
        b.close()

if __name__ == '__main__':
    main([a for a in sys.argv[1:] if not a.startswith('--')] or None)
