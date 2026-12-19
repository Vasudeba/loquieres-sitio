import json, os
from playwright.sync_api import sync_playwright

OUT = "/home/claude/atinada/kit/pines"
os.makedirs(OUT, exist_ok=True)
s = open("/home/claude/atinada/original/datos.js", encoding="utf-8").read()
CA = json.loads(s[s.index("{"):s.rstrip().rstrip(";").rindex("}") + 1])
I = CA["iconos"]
URL = "https://loquieres.netlify.app/"

def ico(n, c="#0f4f42", size=190):
    return f'<svg width="{size}" height="{size}" viewBox="0 0 64 64" fill="none" stroke="{c}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round">{I[n]}</svg>'

# (archivo, kicker, título, subtítulo, [iconos], tipo, página, tablero, título del pin, descripción)
PINES = [
 ("01-buen-fin-2026", "13 al 17 de noviembre", "Buen Fin 2026", "Prepara tu lista y detecta los descuentos reales", ["freidora", "audifonos", "reloj", "perfume"], "bf",
  "buen-fin-2026.html", "Ofertas y temporadas", "Buen Fin 2026: qué comprar y cómo no caer en descuentos falsos",
  "El Buen Fin 2026 es del 13 al 17 de noviembre. Elige tu freidora, audífonos, perfume o reloj antes, guarda tus favoritos y compara precios. Guía rápida para comprar en Mercado Libre México. #BuenFin2026 #BuenFin #Ofertas"),
 ("02-regalos-navidad", "Navidad y Reyes", "Regalos que sí se usan", "Ideas por tipo de persona, con ficha técnica", ["perfume", "reloj", "audifonos", "comedero"], "rg",
  "regalos-navidad-2026.html", "Ideas de regalo", "Regalos de Navidad 2026: ideas que sí se usan",
  "Ideas de regalo para Navidad y Día de Reyes: para quien cocina, para quien vive con audífonos, para quien cuida su piel, relojes, perfumes y para quien tiene perro o gato. #RegalosDeNavidad #IdeasDeRegalo #Navidad2026"),
 ("03-ninja-vs-oster", "Freidoras de aire", "Ninja AF101 vs Oster 4 L", "3.8 L contra 4 L con ventana: ¿cuál conviene en tu casa?", ["freidora", "freidora"], "vs",
  "vs-ninja-af101-vs-oster-ckstaf40wddf.html", "Cocina", "Ninja AF101 vs Oster DiamondForce 4 L: ¿cuál freidora de aire conviene?",
  "La Ninja AF101 (3.8 L) es para 1 a 3 personas; la Oster DiamondForce (4 L, con ventana y luz interna) es para 2 a 4. Mira la tabla completa y elige a la primera. #FreidoraDeAire #AirFryer #Cocina"),
 ("04-sony-vs-soundcore", "Audífonos inalámbricos", "Sony XM5 vs Soundcore Q30", "Cancelación de ruido: premium contra precio medio", ["audifonos", "audifonos"], "vs",
  "vs-sony-wh-1000xm5-vs-soundcore-life-q30.html", "Tecnología", "Sony WH-1000XM5 vs Soundcore Life Q30: ¿cuáles audífonos conviene comprar?",
  "Sony XM5: cancelación de ruido de primer nivel y 30 h. Soundcore Q30: hasta 40 h con cancelación. Compara batería, carga rápida y comodidad lado a lado. #Audifonos #CancelacionDeRuido #Tecnologia"),
 ("05-casio-vs-timex", "Relojes para regalar", "Casio A158WA vs Timex Weekender", "Digital retro contra analógico con luz Indiglo", ["reloj", "reloj"], "vs",
  "vs-casio-a158wa-1-vs-timex-weekender-38.html", "Ideas de regalo", "Casio A158WA-1 vs Timex Weekender 38: ¿qué reloj regalar?",
  "Dos relojes clásicos para regalar: el Casio digital con pila de unos 7 años y el Timex analógico con luz Indiglo y correa intercambiable. Compara y elige. #Relojes #RegaloParaEl #Casio #Timex"),
 ("06-protectores-solares", "Protector solar facial", "La Roche-Posay vs ISDIN", "FPS 50+ invisible contra base agua ultraligera", ["protector", "protector"], "vs",
  "vs-la-roche-posay-anthelios-uvmune-400-vs-isdin-fusion-water-magic.html", "Belleza y cuidado de la piel", "La Roche-Posay Anthelios vs ISDIN Fusion Water: ¿cuál protector solar elegir?",
  "Anthelios UVmune 400 (FPS 50+, apto para piel sensible) contra ISDIN Fusion Water Magic (FPS 50, se absorbe muy rápido). Diferencias claras para tu tipo de piel. #ProtectorSolar #SkinCare #CuidadoDeLaPiel"),
 ("07-good-girl-vs-cloud", "Perfumes para mujer", "Good Girl vs Cloud", "Floral ambarado contra dulce gourmand", ["perfume", "perfume"], "vs",
  "vs-ariana-grande-cloud-edp-vs-carolina-herrera-good-girl-edp.html", "Ideas de regalo", "Carolina Herrera Good Girl vs Ariana Grande Cloud: ¿cuál perfume regalar?",
  "Good Girl: floral ambarado con almendra, café y tuberosa. Cloud: dulce gourmand con lavanda, pera y coco batido. Compara notas y familia olfativa. #Perfumes #RegaloParaElla #GoodGirl"),
 ("08-fuentes-gato", "Fuentes de agua para gato", "Inalámbrica vs acero inoxidable", "2.2 L sin cables contra 2 L de acero con 4 filtros", ["fuente", "fuente"], "vs",
  "vs-momovida-bebedero-2-2l-vs-bebedero-acero-inoxidable-2l.html", "Mascotas", "Fuente de agua para gato: ¿inalámbrica o de acero inoxidable?",
  "Momovida 2.2 L (inalámbrica, con batería recargable) contra un bebedero de acero inoxidable de 2 L con 4 filtros. Compara capacidad, filtro y material. #Gatos #Mascotas #FuenteParaGatos"),
 ("09-comederos", "Comederos automáticos", "Oneisall vs Dakuly", "Comida a sus horas aunque no estés en casa", ["comedero", "comedero"], "vs",
  "vs-oneisall-pfd-002-pro-vs-dakuly-comedero-wifi-4l.html", "Mascotas", "Oneisall PFD-002 PRO vs Dakuly Wi-Fi 4 L: ¿qué comedero automático conviene?",
  "Oneisall PFD-002 PRO (5 L, dos platos de acero para dos gatos) contra Dakuly (4 L, Wi-Fi y pilas de respaldo). Compara capacidad, platos y app. #Mascotas #Perros #Gatos"),
 ("10-guia-freidoras", "Guía de compra", "Cómo elegir una freidora de aire", "4 cosas que debes revisar antes de pagar", ["freidora"], "guia",
  "guia-freidoras-de-aire.html", "Cocina", "Cómo elegir una freidora de aire en 2026 (sin equivocarte)",
  "Capacidad, una o dos canastillas, potencia y limpieza: lo que debes revisar antes de comprar una freidora de aire, con tabla comparativa. #FreidoraDeAire #TipsDeCocina"),
 ("11-guia-protector", "Guía de compra", "Cómo elegir tu protector solar facial", "FPS, textura y tipo de piel, explicado fácil", ["protector"], "guia",
  "guia-protectores-solares.html", "Belleza y cuidado de la piel", "Cómo elegir un protector solar facial en 2026",
  "FPS, textura y para qué tipo de piel conviene cada protector solar facial. Guía corta con comparativa de los más buscados en México. #ProtectorSolar #SkinCare"),
 ("12-regalos-mascotas", "Regalos de Navidad", "Para quien tiene perro o gato", "Fuentes de agua y comederos automáticos", ["fuente", "comedero"], "rg",
  "regalos-navidad-2026.html#rg-5", "Mascotas", "Regalos de Navidad para quien tiene perro o gato",
  "Ideas de regalo para amantes de las mascotas: fuentes de agua y comederos automáticos para que su perro o gato esté atendido aunque no estén en casa. #Mascotas #RegalosDeNavidad"),
]

TEMA = {"bf": ("#0f4f42", "#ffffff", "#ff944a", "#e9f1ee"), "rg": ("#7a1f12", "#fff6ef", "#ffb31a", "#fbe9df"),
        "vs": ("#f4f7f6", "#0f241f", "#ff7a1a", "#ffffff"), "guia": ("#ffb31a", "#1f1400", "#0f4f42", "#fff4dc")}

def html(k, t, sub, icons, tipo):
    bg, fg, ac, tile = TEMA[tipo]
    if tipo == "vs" and len(icons) == 2:
        mid = (f'<div class="vs"><div class="tile">{ico(icons[0])}</div><div class="vsb">VS</div>'
               f'<div class="tile">{ico(icons[1])}</div></div>')
    elif len(icons) == 1:
        mid = f'<div class="tiles"><div class="tile big">{ico(icons[0], size=260)}</div></div>'
    else:
        mid = '<div class="tiles">' + "".join(f'<div class="tile sm">{ico(n, size=150)}</div>' for n in icons) + "</div>"
    return f"""<html><head><style>
    *{{box-sizing:border-box;margin:0}}
    body{{width:1000px;height:1500px;background:{bg};color:{fg};font-family:'Inter',sans-serif;padding:84px 80px;display:flex;flex-direction:column;justify-content:space-between;overflow:hidden}}
    .brand{{display:flex;align-items:center;gap:16px;font:800 40px 'Inter Display','Inter',sans-serif}}
    .k{{font:800 30px 'Inter',sans-serif;letter-spacing:.08em;text-transform:uppercase;color:{ac};margin-bottom:22px}}
    h1{{font:800 104px/1.0 'Inter Display','Inter',sans-serif;letter-spacing:-.02em;text-wrap:balance}}
    p{{font:500 42px/1.3 'Inter',sans-serif;margin-top:28px;opacity:.88}}
    .tiles{{display:flex;flex-wrap:wrap;gap:26px}}
    .tile{{background:{tile};border-radius:44px;width:300px;height:300px;display:grid;place-items:center;box-shadow:0 2px 0 rgba(0,0,0,.06)}}
    .tile.big{{width:400px;height:400px;border-radius:56px}}
    .tile.sm{{width:190px;height:190px;border-radius:34px}}
    .vs{{display:flex;align-items:center;gap:30px}}
    .vsb{{font:900 64px 'Inter Display','Inter',sans-serif;color:{ac}}}
    .foot{{display:flex;justify-content:space-between;align-items:center;border-top:3px solid {ac};padding-top:30px;font:700 34px 'Inter',sans-serif}}
    .cta{{background:{ac};color:{bg if tipo!='vs' else '#fff'};padding:16px 28px;border-radius:999px;font-size:32px}}
    </style></head><body>
    <div class="brand"><svg width="58" height="58" viewBox="0 0 32 32"><circle cx="16" cy="16" r="13" fill="none" stroke="{ac}" stroke-width="3"/><circle cx="16" cy="16" r="5" fill="{ac}"/></svg>Lo quieres</div>
    <div><div class="k">{k}</div><h1>{t}</h1><p>{sub}</p></div>
    {mid}
    <div class="foot"><span>loquieres.netlify.app</span><span class="cta">Compara aquí</span></div>
    </body></html>"""

datos = []
with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport={"width": 1000, "height": 1500})
    for f, k, t, sub, icons, tipo, page, board, ptitle, desc in PINES:
        pg.set_content(html(k, t, sub, icons, tipo))
        pg.screenshot(path=f"{OUT}/{f}.png")
        datos.append({"img": f"pines/{f}.png", "tablero": board, "titulo": ptitle, "descripcion": desc, "enlace": URL + page})
    b.close()
json.dump(datos, open("/home/claude/atinada/kit/pines.json", "w"), ensure_ascii=False, indent=1)
print(len(datos))
