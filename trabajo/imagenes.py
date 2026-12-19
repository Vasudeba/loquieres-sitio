import json, os
from playwright.sync_api import sync_playwright

OUT = "/home/claude/atinada/sitio/img"
os.makedirs(OUT, exist_ok=True)
s = open("/home/claude/atinada/original/datos.js", encoding="utf-8").read()
CA = json.loads(s[s.index("{"):s.rstrip().rstrip(";").rindex("}") + 1])
I = CA["iconos"]

def svg(name, size=150, color="#0f4f42"):
    return f'<svg width="{size}" height="{size}" viewBox="0 0 64 64" fill="none" stroke="{color}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round">{I[name]}</svg>'

FONT = '<link href="https://fonts.googleapis.com/css2?family=Familjen+Grotesk:wght@600;700&family=Public+Sans:wght@500;700&display=swap" rel="stylesheet">'
LOGO = '<svg width="54" height="54" viewBox="0 0 32 32"><circle cx="16" cy="16" r="13" fill="none" stroke="#fff" stroke-width="3"/><circle cx="16" cy="16" r="5" fill="#ffb31a"/></svg>'

def og(kicker, title, sub, icons, accent="#ffb31a"):
    tiles = "".join(f'<div class="t">{svg(n, 120)}</div>' for n in icons)
    return f"""<html><head>{FONT}<style>
    *{{box-sizing:border-box;margin:0}} body{{width:1200px;height:630px;background:#0f4f42;color:#fff;font-family:'Inter',sans-serif;display:flex;padding:64px;gap:48px;overflow:hidden}}
    .l{{flex:1;display:flex;flex-direction:column;justify-content:space-between}}
    .brand{{display:flex;align-items:center;gap:14px;font:700 34px 'Inter Display','Inter',sans-serif}}
    .k{{font:700 24px 'Inter',sans-serif;letter-spacing:.06em;text-transform:uppercase;color:{accent}}}
    h1{{font:700 76px/1.02 'Inter Display','Inter',sans-serif;margin-top:14px}} p{{font-size:28px;line-height:1.35;color:#d7ece6;margin-top:18px}}
    .r{{width:340px;display:grid;grid-template-columns:1fr 1fr;gap:20px;align-content:center}}
    .t{{background:#e9f1ee;border-radius:28px;height:160px;display:grid;place-items:center}} .t svg{{width:110px;height:110px}}
    .bar{{position:absolute;left:0;bottom:0;height:14px;width:100%;background:{accent}}}
    </style></head><body><div class="l"><div class="brand">{LOGO}Lo quieres</div>
    <div><div class="k">{kicker}</div><h1>{title}</h1><p>{sub}</p></div><div></div></div><div class="r">{tiles}</div><div class="bar"></div></body></html>"""

OGS = {
    "og-compra-atinada.png": og("Mercado Libre México", "Compara antes de comprar", "Fichas claras y comparativas lado a lado.", ["freidora", "audifonos", "perfume", "fuente"]),
    "og-electro.png": og("Electrodomésticos y electrónicos", "Freidoras de aire y audífonos", "Capacidad, potencia y batería, lado a lado.", ["freidora", "audifonos", "freidora", "audifonos"]),
    "og-belleza.png": og("Belleza y cuidado de la piel", "Sérums y protectores solares", "Qué ingrediente tiene cada uno y para qué piel conviene.", ["serum", "protector", "serum", "protector"]),
    "og-moda.png": og("Moda y elegancia", "Relojes y perfumes", "Mecanismo, resistencia al agua, familia olfativa y notas.", ["reloj", "perfume", "reloj", "perfume"]),
    "og-mascotas.png": og("Mascotas", "Fuentes y comederos automáticos", "Para que tu perro o gato esté atendido aunque no estés.", ["fuente", "comedero", "fuente", "comedero"]),
    "og-buen-fin.png": og("13 al 17 de noviembre", "Buen Fin 2026", "Elige tu modelo antes y detecta los descuentos reales.", ["freidora", "audifonos", "reloj", "perfume"], "#ff944a"),
    "og-regalos.png": og("Navidad y Día de Reyes", "Regalos que sí se usan", "Ideas por tipo de persona, con ficha técnica.", ["perfume", "reloj", "audifonos", "comedero"]),
    "og-comparativas.png": og("Comparativas A vs B", "¿Este o aquel?", "Dos modelos frente a frente y para quién conviene cada uno.", ["audifonos", "audifonos", "freidora", "freidora"]),
}

def icon(size, pad):
    return f"""<html><body style="margin:0;width:{size}px;height:{size}px;background:#0f4f42;display:grid;place-items:center">
    <svg width="{size-2*pad}" height="{size-2*pad}" viewBox="0 0 32 32"><circle cx="16" cy="16" r="12" fill="none" stroke="#fff" stroke-width="3"/><circle cx="16" cy="16" r="4.6" fill="#ffb31a"/></svg></body></html>"""

with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport={"width": 1200, "height": 630})
    for name, h in OGS.items():
        pg.set_content(h, wait_until="networkidle")
        pg.screenshot(path=f"{OUT}/{name}")
    for name, size, pad in [("icon-192.png", 192, 22), ("icon-512.png", 512, 60), ("icon-512-maskable.png", 512, 120), ("apple-touch-icon.png", 180, 20)]:
        pg.set_viewport_size({"width": size, "height": size})
        pg.set_content(icon(size, pad))
        pg.screenshot(path=f"{OUT}/{name}")
    b.close()
print(sorted(os.listdir(OUT)))
