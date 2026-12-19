import json, glob
from playwright.sync_api import sync_playwright
s=open('base/datos.js').read(); I=json.loads(s[s.index('{'):s.rstrip().rstrip(';').rindex('}')+1])['iconos']
cfg={}; exec(open('nuevos/z_config.py').read(),cfg); I.update(cfg['ICONOS_NUEVOS'])
SUBS={k:v['nombre'] for k,v in json.loads(s[s.index('{'):s.rstrip().rstrip(';').rindex('}')+1])['subs'].items()}
PR=[]
for f in sorted(glob.glob('nuevos/[a-e]_*.py')):
    ns={}; exec(open(f).read(),ns); SUBS.update({k:v['nombre'] for k,v in ns['SUBS'].items()}); PR+=ns['P']
SUBS['perfumes']='Perfumes de diseñador'
CNT={'tecno':16,'perfumes':27,'electro':14,'belleza':14,'moda':11,'mascotas':12,'salud':8,'negocios':8}
EJ={'tecno':['Samsung Galaxy A17','iPhone 18 Pro Max','Nintendo Switch 2','PS5 Slim','GTA VI'],
 'perfumes':['Lattafa Yara','Khamrah','Afnan 9 PM','Sol de Janeiro','Dior Sauvage'],
 'electro':['Licuadora Oster','Ninja 1400 W','Boiler Mirage','Freidoras de aire','Audífonos Sony'],
 'belleza':['Maybelline Matte Ink','Teddy Tint','CeraVe','Aceite Elvive','Secadora Revlon'],
 'moda':['Hawkers One','Casio Vintage','Bolsa tote','Smartwatch lavanda','Relojes Seiko'],
 'mascotas':['Rascadores','Arenero antiolores','Cama afelpada','Nupec Indoor','Fuentes de agua'],
 'salud':['Baumanómetro Omron','Beurer BM27','Termómetro infrarrojo','Oxímetro','Botiquín Jaloma'],
 'negocios':['Terminal Point Smart 2','Báscula 40 kg','Freidora industrial','Charolas compostables','Guantes de nitrilo']}
def ico(n,c,size): return f'<svg width="{size}" height="{size}" viewBox="0 0 64 64" fill="none" stroke="{c}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round">{I[n]}</svg>'
LOGO='<svg width="64" height="64" viewBox="0 0 32 32"><circle cx="16" cy="16" r="12" fill="none" stroke="#fff" stroke-width="3"/><circle cx="16" cy="16" r="4.6" fill="#ffb31a"/></svg>'
CSS="""*{margin:0;box-sizing:border-box}body{width:1080px;height:1350px;background:#0f4f42;color:#fff;font-family:'Inter',sans-serif;padding:80px;display:flex;flex-direction:column;justify-content:space-between;overflow:hidden}
.b{display:flex;align-items:center;gap:16px;font:800 44px 'Inter Display','Inter'}.k{font:800 30px 'Inter';letter-spacing:.08em;text-transform:uppercase;color:#ffb31a}
h1{font:800 104px/1 'Inter Display','Inter';letter-spacing:-.02em;margin:20px 0}h2{font:800 92px/1.02 'Inter Display','Inter';letter-spacing:-.02em;margin:26px 0 22px}
p{font:500 42px/1.3 'Inter';color:#d7ece6}.chips{display:flex;flex-wrap:wrap;gap:14px;margin-top:26px}.chips span{background:rgba(255,255,255,.12);padding:12px 22px;border-radius:999px;font:700 32px 'Inter'}
.tile{width:180px;height:180px;border-radius:44px;background:#e9f1ee;display:grid;place-items:center}
.list{margin-top:30px;display:grid;gap:14px}.list div{font:700 38px 'Inter';display:flex;gap:16px;align-items:center}.list div:before{content:"";width:16px;height:16px;border-radius:99px;background:#ffb31a;flex:none}
.f{display:flex;justify-content:space-between;align-items:center;border-top:3px solid #ffb31a;padding-top:28px;font:700 34px 'Inter'}.c{background:#ffb31a;color:#1f1400;padding:14px 28px;border-radius:999px}
.big{font:900 160px/1 'Inter Display','Inter';color:#ffb31a}.o{background:#ffb31a;color:#1f1400}.o .k{color:#0f4f42}.o p{color:#3d2a00}.o .f{border-color:#0f4f42}.o .c{background:#0f4f42;color:#fff}.o .chips span{background:rgba(15,79,66,.12)}
.step{display:flex;gap:26px;align-items:flex-start;margin:22px 0}.step b{font:900 64px/1 'Inter Display','Inter';color:#ffb31a;min-width:60px}.step span{font:700 44px/1.2 'Inter'}.step small{display:block;font:500 32px 'Inter';color:#d7ece6;margin-top:6px}"""
def page(inner,n,tot,cls=''):
    return f"<html><head><style>{CSS}</style></head><body class='{cls}'><div class='b'>{LOGO}Lo quieres</div>{inner}<div class='f'><span>loquieres.netlify.app</span><span class='c'>{n}/{tot}</span></div></body></html>"
slides=[]
slides.append(("",f"<div><div class='k'>¡Nuevo! · Buen Fin 13 al 17 nov</div><h1>Renovamos Lo quieres</h1><p>Ahora con <b style='color:#fff'>110 productos</b> con foto, precio de referencia y calificación de Mercado Libre.</p><div class='chips'><span>8 categorías</span><span>44 comparativas</span><span>19 guías</span></div></div>"))
for c in cfg['CATS']:
    subs=[SUBS[s] for s in c['subs']]
    slides.append(("",f"<div><div class='tile'>{ico(c['icono'],'#0f4f42',120)}</div><h2>{c['nombre']}</h2><div class='k'>{CNT[c['key']]} productos comparados</div><div class='list'>{''.join(f'<div>{e}</div>' for e in EJ[c['key']])}</div></div>"))
slides.append(("",f"<div><div class='k'>Así de fácil</div><h2>Compra a la primera</h2>"+''.join(f"<div class='step'><b>{i}</b><span>{t}<small>{d}</small></span></div>" for i,(t,d) in enumerate([("Busca","Escribe lo que quieres y ve sugerencias con foto y precio."),("Compara","Ficha, ventajas, lo que hay que considerar y comparativas."),("Guarda ♡","Arma tu lista para el Buen Fin."),("Compra en Mercado Libre","Al mismo precio, con tu cuenta de siempre.")],1))+"</div>"))
slides.append(("o","<div><div class='k'>Enlace en el perfil</div><h1>¿Qué vas a comparar hoy?</h1><p>Celulares, videojuegos, perfumes, belleza, electrodomésticos, moda, mascotas, salud y tu negocio… y mucho más.</p><div class='chips'><span>@loquieres_mx</span><span>Lo quieres en Facebook</span></div></div>"))
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1080,'height':1350})
    for i,(cls,inner) in enumerate(slides,1):
        pg.set_content(page(inner,i,len(slides),cls)); pg.screenshot(path=f'kit/redes/carrusel/{i:02d}.png')
    # historia
    pg.set_viewport_size({'width':1080,'height':1920})
    st=CSS.replace('height:1350px','height:1920px').replace('padding:80px','padding:110px 90px')
    inner="<div><div class='k'>¡Nuevo!</div><h1 style='font-size:130px'>Renovamos Lo quieres</h1><p>110 productos con foto, precio y calificación. 8 categorías nuevas y renovadas:</p><div class='chips'>"+''.join(f"<span>{c['nombre']}</span>" for c in cfg['CATS'])+"</div></div>"
    pg.set_content(f"<html><head><style>{st}</style></head><body><div class='b'>{LOGO}Lo quieres</div>{inner}<div class='f'><span>loquieres.netlify.app</span><span class='c'>Toca el enlace ↑</span></div></body></html>")
    pg.screenshot(path='kit/redes/carrusel/historia-renovamos.png')
    b.close()
print(len(slides))
