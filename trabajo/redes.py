"""Variantes para Instagram/Facebook (1080x1350) e historias/TikTok (1080x1920) a partir de los pines."""
import os, importlib.util, json
from playwright.sync_api import sync_playwright
spec = importlib.util.spec_from_file_location("pines_mod", "/home/claude/atinada/pines.py")
src = open("/home/claude/atinada/pines.py", encoding="utf-8").read()
src = src.split("datos = []")[0]  # solo definiciones, sin generar
ns = {}; exec(src, ns)
SIZES = {"post": (1080, 1350), "historia": (1080, 1920)}
base = "/home/claude/atinada/kit/redes"
for k in SIZES: os.makedirs(f"{base}/{k}", exist_ok=True)
with sync_playwright() as p:
    b = p.chromium.launch()
    for kind, (w, h) in SIZES.items():
        pg = b.new_page(viewport={"width": w, "height": h})
        for f, k, t, sub, icons, tipo, *_ in ns["PINES"]:
            doc = ns["html"](k, t, sub, icons, tipo).replace("width:1000px;height:1500px", f"width:{w}px;height:{h}px")
            if kind == "post":
                doc = doc.replace("padding:84px 80px", "padding:70px 80px").replace("font:800 104px/1.0", "font:800 96px/1.0")
            else:
                doc = doc.replace("padding:84px 80px", "padding:150px 80px 170px")
            pg.set_content(doc); pg.screenshot(path=f"{base}/{kind}/{f}.png")
    b.close()
print(sorted(os.listdir(f"{base}/post")))
