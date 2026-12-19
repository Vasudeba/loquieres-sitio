from playwright.sync_api import sync_playwright
from cats import CATS, ico
OUT='/home/claude/atinada/kit/redes/'
LOGO='<svg width="{s}" height="{s}" viewBox="0 0 32 32"><circle cx="16" cy="16" r="12" fill="none" stroke="#fff" stroke-width="3"/><circle cx="16" cy="16" r="4.6" fill="#ffb31a"/></svg>'
BASE="*{margin:0;box-sizing:border-box}body{background:#0f4f42;color:#fff;font-family:'Inter',sans-serif;overflow:hidden}"
def chips(sz,fs,cols):
    return f'<div style="display:grid;grid-template-columns:repeat({cols},auto);gap:{sz//5}px {sz//4}px;justify-content:start">'+''.join(
      f'<div style="display:flex;align-items:center;gap:{sz//4}px;background:rgba(255,255,255,.1);border-radius:{sz//3}px;padding:{sz//8}px {sz//3}px {sz//8}px {sz//8}px;font:800 {fs}px \'Inter Display\',\'Inter\'"><div style="width:{sz}px;height:{sz}px;border-radius:{sz//4}px;background:{"#ffb31a" if i%2 else "#e9f1ee"};display:grid;place-items:center;flex:none">{ico(n,size=int(sz*.64))}</div>{lab}</div>'
      for i,(lab,n) in enumerate(CATS))+'</div>'
def vertical(W,H,pad,k,t,sz,fs,more):
    return f'''<html><head><style>{BASE}body{{width:{W}px;height:{H}px;padding:{pad}px;display:flex;flex-direction:column;justify-content:space-between}}
    .b{{display:flex;align-items:center;gap:18px;font:800 {k+14}px 'Inter Display','Inter'}}.k{{font:800 {k}px 'Inter';letter-spacing:.08em;text-transform:uppercase;color:#ffb31a;line-height:1.35}}
    h1{{font:800 {t}px/1.02 'Inter Display','Inter';letter-spacing:-.02em;margin:18px 0 {t//2}px}}.m{{display:flex;align-items:center;gap:20px;font:900 {more}px 'Inter Display','Inter';color:#ff944a;margin-top:{more//2}px}}
    .f{{display:flex;justify-content:space-between;align-items:center;font:700 {k+4}px 'Inter';border-top:3px solid #ffb31a;padding-top:{k}px}}.c{{background:#ffb31a;color:#1f1400;padding:{k//2}px {k}px;border-radius:999px}}</style></head><body>
    <div class="b">{LOGO.format(s=k*2)}Lo quieres</div>
    <div><div class="k">Comparo productos de Mercado Libre México</div><h1>para que compres a la primera:</h1>{chips(sz,fs,1)}
    <div class="m">{ico("carrito","#ff944a",int(more*1.15),3.5)}…y mucho más</div></div>
    <div class="f"><span>loquieres.netlify.app</span><span class="c">Compara aquí</span></div></body></html>'''
def banner(W,H,sx,sw,k,t,sz,fs,cols):
    return f'''<html><head><style>{BASE}body{{width:{W}px;height:{H}px;display:flex;align-items:center;justify-content:center}}
    .w{{width:{sw}px;display:flex;flex-direction:column;align-items:center;text-align:center}}
    .k{{font:800 {k}px 'Inter';letter-spacing:.08em;text-transform:uppercase;color:#ffb31a}}h1{{font:800 {t}px/1.05 'Inter Display','Inter';letter-spacing:-.02em;margin:{k//2}px 0 {k}px}}
    .w>div:last-child>div{{justify-content:center}}</style></head><body><div class="w">
    <div class="k">Lo quieres · Mercado Libre México</div><h1>Comparo productos para que compres a la primera</h1>
    <div style="display:flex;justify-content:center">{chips(sz,fs,cols).replace("justify-content:start","justify-content:center")}</div></div></body></html>'''
P=[("anuncio-post-1080x1350.png",1080,1350,vertical(1080,1350,76,28,76,66,34,58)),
   ("anuncio-historia-1080x1920.png",1080,1920,vertical(1080,1920,90,36,104,104,52,88)),
   ("anuncio-cuadrado-1080x1080.png",1080,1080,vertical(1080,1080,64,24,62,52,30,46)),
   ("portada-x-1500x500.png",1500,500,banner(1500,500,0,1300,22,52,46,24,3)),
   ("portada-youtube-2560x1440.png",2560,1440,banner(2560,1440,0,1500,24,52,46,24,3))]
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page()
    for f,W,H,h in P:
        pg.set_viewport_size({'width':W,'height':H}); pg.set_content(h); pg.screenshot(path=OUT+f)
        sh=pg.evaluate('[document.body.scrollHeight,document.body.scrollWidth]'); print(f,sh)
    b.close()
