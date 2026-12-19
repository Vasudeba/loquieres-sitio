"""Lo quieres: genera el paquete de contenido de una semana.
Uso: python3 semana.py AAAA-MM-DD [--dias 7] [--sin-video] [--temas k1,k2,...]
  AAAA-MM-DD = primer día que se publica (normalmente el lunes siguiente).
Por cada día: post 1080x1350 (Instagram, Facebook, Pinterest), historia 1080x1920, video 12 s con música (TikTok,
Reels, YouTube Shorts, estado de WhatsApp) e imagen 1600x900 (X), más los textos de cada red.
Solo usa datos reales del sitio (calificación, opiniones, características); no inventa precios ni promociones.
Lleva un historial para no repetir productos en 4 semanas y salta los productos agotados."""
import datetime as dt, json, math, os, re, subprocess, sys
sys.argv_orig = sys.argv[:]; ARGS = sys.argv[1:]; sys.argv = sys.argv[:1]
sys.path.insert(0, '/home/claude/atinada/calendario')
import gen, xposts
from playwright.sync_api import sync_playwright

ROOT = '/home/claude/atinada'
SITIO = 'https://loquieres.netlify.app'
# TikTok (desde dic 2026): 2 reels al día (13:00 y 20:00), con invitación a seguir, para llegar a 1,000 seguidores (TikTok Shop afiliados)
TIKTOK2_HORA = '20:00'
SIGUE = 'Sígueme para ver la comparación de mañana 👉 @loquieres_mx.'
AVISO = 'Lo quieres participa en el programa de afiliados de Mercado Libre.'
HIST_F = f'{ROOT}/auto/historial.json'
PRODS = json.load(open(f'{ROOT}/productos-semana.json', encoding='utf-8'))
CORTOS = json.load(open(f'{ROOT}/auto/cortos.json', encoding='utf-8'))
def _corto(s, p):
    if s in CORTOS: return CORTOS[s]
    c = p['corto']
    if c != p['nombre'] and len(c) <= 34 and '(' not in c: return c
    n = re.split(r',| con | para | de \d| \d+ (?:GB|ml|L|kg|g)\b| \(', p['nombre'])[0].strip()
    return n if len(n) <= 34 else n[:34].rsplit(' ', 1)[0]
for _s, _p in PRODS.items(): _p['corto'] = _corto(_s, _p)
def calidad(p):
    r = float(p['rating'] or 4.6); o = float(str(p['opiniones'] or '1000').replace(',', ''))
    return r >= 4.5 and o >= 100
DIAS_ES = ['Lunes', 'Martes', 'Miércoles', 'Jueves', 'Viernes', 'Sábado', 'Domingo']
MESES = ['ene', 'feb', 'mar', 'abr', 'may', 'jun', 'jul', 'ago', 'sep', 'oct', 'nov', 'dic']

# Temas que rotan. subs = subcategorías del sitio; url = página a la que lleva el enlace.
TEMAS = [
 dict(k='perfumes-arabes', tema='Perfumes árabes', icono='perfume', subs=['perfumes-arabes'], url='categoria-perfumes.html', tablero='Perfumes',
      tit=['Perfumes árabes que más se venden', 'Perfumes árabes con mejores opiniones', 'Tu próximo perfume árabe'],
      gan=['¿Antojo de un perfume árabe? 👀', '¿Buscas un perfume que dure todo el día? ✨', 'Los perfumes árabes que todos piden 🔥'],
      ht='#PerfumesArabes #Perfumes #Fragancias'),
 dict(k='perfumes', tema='Perfumes', icono='perfume', subs=['perfumes-mas-vendidos', 'perfumes', 'perfumes-de-moda'], url='categoria-perfumes.html', tablero='Perfumes',
      tit=['Perfumes favoritos para regalar', 'Perfumes y body mists de moda', 'Perfumes con miles de opiniones'],
      gan=['¿Regalo seguro? Un buen perfume 🎁', 'Los perfumes que todos están usando ✨', 'Huele increíble sin equivocarte 💐'],
      ht='#Perfumes #Fragancias #Regalos'),
 dict(k='celulares', tema='Celulares', icono='celular', subs=['celulares'], url='categoria-celulares-y-videojuegos.html', tablero='Tecnología',
      tit=['3 celulares que valen la pena', 'Celulares mejor calificados', '¿Qué celular te conviene?'],
      gan=['¿Vas a cambiar de celular? 📱', 'Antes de comprar celular, compara 📱', '¿Batería, cámara o almacenamiento? 📱'],
      ht='#Celulares #Smartphone #Tecnologia'),
 dict(k='videojuegos', tema='Videojuegos', icono='control', subs=['videojuegos', 'audifonos-inalambricos'], url='categoria-celulares-y-videojuegos.html', tablero='Tecnología',
      tit=['Para jugar y escuchar sin parar', 'Videojuegos y consolas favoritas', 'Entretenimiento para toda la familia'],
      gan=['¿Noche de videojuegos? 🎮', 'Para los gamers de la casa 🎮', 'Diversión para todos 🎧'],
      ht='#Videojuegos #Gamer #Entretenimiento'),
 dict(k='belleza', tema='Belleza', icono='labial', subs=['maquillaje-y-cabello', 'serums-faciales', 'protectores-solares'], url='categoria-belleza-y-cuidado-de-la-salud.html', tablero='Belleza y cuidado de la piel',
      tit=['Belleza que sí funciona', 'Favoritos de belleza con miles de opiniones', 'Tu rutina de cuidado, comparada'],
      gan=['Momento de autocuidado 💄', 'Lo que no puede faltar en tu tocador 💄', '¿Maquillaje o cuidado de la piel? ✨'],
      ht='#Belleza #Maquillaje #CuidadoDeLaPiel'),
 dict(k='electro', tema='Electrodomésticos', icono='licuadora', subs=['electrodomesticos-hogar', 'freidoras-de-aire'], url='categoria-electrodomesticos-y-electronicos.html', tablero='Cocina',
      tit=['Para tu casa: los más vendidos', 'Tu cocina, al día', 'Electrodomésticos mejor calificados'],
      gan=['¿Te falta algo en la cocina? 🏠', 'Para la casa, lo que más se compra 🏠', 'Hazte la vida más fácil 🏠'],
      ht='#Hogar #Cocina #Electrodomesticos'),
 dict(k='mascotas', tema='Mascotas', icono='huella', subs=['mascotas-tendencia', 'fuentes-de-agua', 'comederos-automaticos'], url='categoria-mascotas.html', tablero='Mascotas',
      tit=['Lo favorito para tus mascotas', 'Lo más práctico para tus mascotas', 'Para michis y lomitos felices'],
      gan=['Para los michis y lomitos de la casa 🐾', '¿Tu mascota merece lo mejor? 🐾', 'Consiente a tu mascota 🐾'],
      ht='#Mascotas #Gatos #Perros'),
 dict(k='moda', tema='Moda y accesorios', icono='lentes', subs=['accesorios-de-moda', 'relojes'], url='categoria-moda-y-elegancia.html', tablero='accesorios',
      tit=['Accesorios que combinan con todo', 'Relojes y accesorios favoritos', 'Para regalar o regalarte'],
      gan=['Día de estrenar 😎', 'El detalle que completa tu look ⌚', 'Accesorios con buenas opiniones 😎'],
      ht='#Moda #Accesorios #Relojes'),
 dict(k='salud', tema='Salud y botiquín', icono='botiquin', subs=['salud-y-botiquin'], url='categoria-salud-y-botiquin.html', tablero='botiquín médico',
      tit=['Un botiquín completo en casa', 'Para cuidar a tu familia en casa', 'Lo básico de salud en casa'],
      gan=['Lo que toda casa debería tener 🩺', 'Más vale estar preparados 🩺', 'Cuida a los tuyos 🩺'],
      ht='#Salud #Botiquin #Familia'),
 dict(k='negocios', tema='Para tu negocio', icono='tienda', subs=['insumos-para-negocios'], url='categoria-para-tu-negocio.html', tablero='negocios',
      tit=['Lo que tu negocio necesita', 'Insumos para tu negocio de comida', 'Herramientas para emprender'],
      gan=['¿Tienes un negocio? Esto es para ti 🏪', 'Para emprendedores 🏪', 'Haz crecer tu negocio 🏪'],
      ht='#Emprendedores #NegocioLocal #Negocios'),
 dict(k='juguetes', tema='Juguetes', icono='regalo', subs=['juguetes'], url='categoria-bebes-y-juguetes.html', tablero='Ideas de regalo',
      tit=['Los juguetes más vendidos', 'Juguetes para Navidad y Reyes', 'Regalos que los niños piden'],
      gan=['¿Ya tienes el regalo de los niños? 🎁', 'Navidad y Reyes ya vienen 🎄', 'Los juguetes que más se venden 🔥'],
      ht='#Juguetes #RegalosDeNavidad #DiaDeReyes'),
 dict(k='audio', tema='Audio y tecnología', icono='bocina', subs=['audio-y-streaming', 'accesorios-de-tecnologia'], url='categoria-audio-tecnologia.html', tablero='Tecnología',
      tit=['Tecnología que más se vende', 'Tecnología bien calificada', 'Tecnología para regalar'],
      gan=['Tecnología con buenas opiniones 🔌', 'Tecnología que sí vale la pena ⚡', 'Regalos de tecnología que siempre gustan 🎁'],
      ht='#Tecnologia #Gadgets #Regalos'),
 dict(k='hogar', tema='Hogar y Navidad', icono='arbol', subs=['decoracion-navidena', 'hogar-y-organizacion'], url='categoria-hogar-y-navidad.html', tablero='Ofertas y temporadas',
      tit=['Lo más vendido para tu casa', 'Tu casa lista para diciembre', 'Navidad y posadas en casa'],
      gan=['¿Ya decoraste para Navidad? 🎄', 'Tu casa lista para las posadas ✨', 'Cosas para la casa que todos compran 🏠'],
      ht='#DecoracionNavidena #Navidad2026 #Hogar'),
 dict(k='deportes', tema='Deportes y fitness', icono='pesa', subs=['suplementos-deportivos', 'ejercicio-y-aire-libre'], url='categoria-deportes-y-fitness.html', tablero='Ofertas y temporadas',
      tit=['Lo más vendido para entrenar', 'Ejercicio en casa sin gastar mucho', 'Para quien entrena'],
      gan=['¿Entrenas en casa? 💪', 'Empieza a moverte 🏃', 'Lo que más compran quienes entrenan 🔥'],
      ht='#Fitness #Ejercicio #Gym'),
 dict(k='bebes', tema='Bebés', icono='biberon', subs=['bebes'], url='categoria-bebes-y-juguetes.html', tablero='Ideas de regalo',
      tit=['Básicos para bebé más vendidos', 'Lo que más compran las mamás', 'Para tu bebé'],
      gan=['¿Esperas bebé o ya llegó? 👶', 'Básicos que facilitan el día 🍼', 'Lo más vendido para bebé 💛'],
      ht='#Bebes #Mamas #Maternidad'),
 dict(k='autos', tema='Autos y motos', icono='auto', subs=['autos-y-motos'], url='categoria-autos-y-motos.html', tablero='Ofertas y temporadas',
      tit=['Accesorios para tu auto o moto', 'Para no quedarte tirado', 'Lo más vendido para tu auto'],
      gan=['¿Viajas en carretera? 🚗', 'Lo que siempre debes traer en la cajuela 🔧', 'Accesorios que sí sirven 🏍️'],
      ht='#Autos #Motos #Accesorios'),
 dict(k='computadoras', tema='Computadoras y laptops', icono='laptop', subs=['laptops', 'computadoras-de-escritorio'], url='categoria-computadoras-y-laptops.html', tablero='Tecnología',
      tit=['Laptops más vendidas', 'Laptop para la escuela o el trabajo', 'Computadoras más vendidas'],
      gan=['¿Necesitas laptop nueva? 💻', 'Compara antes de comprar tu compu 🖥️', 'Laptops para estudiar, trabajar o jugar 🎮'],
      ht='#Laptops #Computadoras #Tecnologia'),
 dict(k='ropa-invierno', tema='Ropa de invierno', icono='sudadera', subs=['ropa-de-invierno'], url='categoria-moda-y-elegancia.html', tablero='Ideas de regalo',
      tit=['Lo más vendido para el frío', 'Sudaderas y chamarras más pedidas', 'Ropa de invierno más vendida'],
      gan=['¿Ya sientes el frío? 🧣', 'Abriga sin gastar de más 🧥', 'Lo más pedido para este invierno ❄️'],
      ht='#Moda #RopaDeInvierno #Sudaderas'),
 dict(k='moda-deportiva', tema='Ropa deportiva', icono='sudadera', subs=['ropa-deportiva'], url='categoria-moda-y-elegancia.html', tablero='Ofertas y temporadas',
      tit=['Ropa deportiva más vendida', 'Lo más pedido para el gym', 'Básicos más vendidos'],
      gan=['Para el gym o para estar cómodo 🏃', 'Los básicos que todos están pidiendo 🧦', 'Comodidad a buen precio 💪'],
      ht='#RopaDeportiva #Gym #Moda'),
 dict(k='calzado', tema='Calzado', icono='tenis', subs=['calzado'], url='categoria-moda-y-elegancia.html', tablero='accesorios',
      tit=['Calzado más vendido', 'Tenis, botas y pantuflas', 'Lo más pedido en calzado'],
      gan=['¿Tenis, botas o pantuflas? 👟', 'Calzado cómodo y barato 👢', 'Lo que más se está vendiendo 🔥'],
      ht='#Tenis #Calzado #Moda'),
 dict(k='mochilas', tema='Mochilas y bolsas', icono='mochila', subs=['bolsas-y-mochilas'], url='categoria-moda-y-elegancia.html', tablero='accesorios',
      tit=['Mochilas y bolsas más vendidas', 'Para viajar, trabajar o la escuela', 'Lo más pedido en bolsas'],
      gan=['¿Viaje, trabajo o escuela? 🎒', 'Las más vendidas y mejor calificadas ⭐', 'Lleva todo a la mano 👜'],
      ht='#Mochilas #Bolsas #Moda'),
]
def fechas_especiales(y):
    # Día del Padre: tercer domingo de junio
    j = dt.date(y, 6, 1); padre = j + dt.timedelta(days=(6 - j.weekday()) % 7 + 14)
    return [(dt.date(y, 1, 6), 'Día de Reyes', '#DiaDeReyes'), (dt.date(y, 2, 14), 'San Valentín', '#SanValentin'),
            (dt.date(y, 4, 30), 'Día del Niño', '#DiaDelNiño'), (dt.date(y, 5, 10), 'Día de las Madres', '#DiaDeLasMadres'),
            (padre, 'Día del Padre', '#DiaDelPadre'), (dt.date(y, 12, 24), 'Nochebuena', '#Nochebuena')]

def banda(f):
    for fe, nombre, ht in sorted(fechas_especiales(f.year) + fechas_especiales(f.year + 1)):
        n = (fe - f).days
        if 0 < n <= 30: return (f'Faltan {n} días para {nombre}' if n > 1 else f'Mañana es {nombre}'), ht
        if n == 0: return f'Hoy es {nombre}', ht
    return 'Compara antes de comprar', ''

def score(p):
    r = float(p['rating'] or 4.5); o = float(str(p['opiniones'] or '1000').replace(',', ''))
    return r * math.log10(o + 10)

def main():
    inicio = dt.date.fromisoformat(ARGS[0]); ndias = int(ARGS[ARGS.index('--dias') + 1]) if '--dias' in ARGS else 7
    video = '--sin-video' not in ARGS
    hist = json.load(open(HIST_F)) if os.path.exists(HIST_F) else {"temas": [], "productos": {}}
    limite = (inicio - dt.timedelta(days=28)).isoformat()
    usados = {s for s, f in hist['productos'].items() if f >= limite}
    out = f'/mnt/user-data/outputs/compra-atinada/semanas/{inicio.isoformat()}'; os.makedirs(out, exist_ok=True)
    # Orden de temas: empieza después del último usado
    ult = hist['temas'][-1] if hist['temas'] else None
    orden = [t['k'] for t in TEMAS]; i0 = (orden.index(ult) + 1) % len(orden) if ult in orden else 0
    semana_n = inicio.isocalendar()[1]
    plan = []
    def disponibles(T): return [(s, p) for s, p in PRODS.items() if p['sub'] in T['subs'] and not p['agotado'] and calidad(p)]
    # Temas principales de la semana, saltando los que no tienen 3 productos disponibles
    principales, j = [], 0
    while len(principales) < ndias and '--temas' not in ARGS:
        T = TEMAS[(i0 + j) % len(TEMAS)]; j += 1
        if len(disponibles(T)) >= 3: principales.append(T)
        assert j < 3 * len(TEMAS), 'no hay temas suficientes con 3 productos disponibles'
    temas_semana = {T['k'] for T in principales}; salto2 = j - ndias
    for n in range(ndias):
        f = inicio + dt.timedelta(days=n)
        if '--temas' in ARGS:
            ks = ARGS[ARGS.index('--temas') + 1].split(','); T = [t for t in TEMAS if t['k'] == ks[n % len(ks)]][0]
        else:
            T = principales[n]
        cand = disponibles(T)
        cand.sort(key=lambda sp: (sp[0] in usados, -score(sp[1])))
        elegidos = cand[:3]
        assert len(elegidos) == 3, (T['k'], len(cand))
        for s, _ in elegidos: usados.add(s)
        v = semana_n % 3; tit = T['tit'][v]; gan = T['gan'][(v + n) % 3]
        bnd, ht_temp = banda(f)
        nombres = [p['corto'] for _, p in elegidos]
        lista = f'{nombres[0]}, {nombres[1]} y {nombres[2]}'
        url = f'{SITIO}/{T["url"]}'
        hts = f'#MercadoLibre #LoQuieres {T["ht"]}' + (f' {ht_temp}' if ht_temp else '')
        d = dict(fecha=f.isoformat(), dia=f'{DIAS_ES[f.weekday()]} {f.day} {MESES[f.month - 1]}', tema=T['tema'], icono=T['icono'],
                 titular=tit, prods=[(s, p['corto']) for s, p in elegidos], banda=bnd)
        cuerpo = f'Comparé {lista}: calificación, opiniones, lo bueno y lo que hay que considerar de cada uno.'
        textos = {
            # Facebook solo permite enlaces en 2 publicaciones al mes sin Meta One: el enlace va en la biografía
            'instagram_facebook': f'{gan}\n\n{cuerpo}\n\n👉 Compara aquí: enlace en la biografía.\n\n{hts}\n\n{AVISO}',
            'tiktok': f'{gan} {tit}. Compara en loquieres.netlify.app {hts}',
            'x': f'{gan}\n\n{lista}: comparados con calificación y opiniones 👇\n{url}\n\nEnlaces de afiliado de Mercado Libre. #LoQuieres {T["ht"].split()[0]}',
            'pinterest': {'titulo': tit, 'descripcion': f'{gan} {cuerpo} {AVISO} {hts}', 'enlace': url, 'tablero': T['tablero']},
            'youtube': {'titulo': f'{tit} 🛒 #Shorts', 'descripcion': f'{gan} {cuerpo}\n\n👉 Compara aquí: {url}\n\nLo quieres participa en el programa de afiliados de Mercado Libre: si compras desde nuestros enlaces, podemos recibir una comisión sin costo extra para ti.\n\n{hts}'},
            'whatsapp': f'{gan} {tit} 👉 {url}',
        }
        textos['tiktok'] = f'{gan} {tit}. Compara en el enlace de mi perfil. {SIGUE} {AVISO} {hts}'
        # Segundo reel de TikTok del día: otro tema, otros productos (para crecer seguidores hacia TikTok Shop)
        for salto in range(len(TEMAS)):  # si un tema no tiene 3 productos disponibles, pasar al siguiente
            T2 = TEMAS[(i0 + ndias + n + salto2 + salto) % len(TEMAS)]
            if T2['k'] in temas_semana: continue
            cand2 = [(s, p) for s, p in PRODS.items() if p['sub'] in T2['subs'] and not p['agotado'] and calidad(p)]
            if len(cand2) >= 3: salto2 += salto; break
        temas_semana.add(T2['k'])
        cand2.sort(key=lambda sp: (sp[0] in usados, -score(sp[1])))
        eleg2 = cand2[:3]
        assert len(eleg2) == 3, (T2['k'], len(cand2))
        for s, _ in eleg2: usados.add(s)
        tit2 = T2['tit'][(v + 1) % 3]; gan2 = T2['gan'][(v + n + 1) % 3]
        hts2 = f'#MercadoLibre #LoQuieres {T2["ht"]}' + (f' {ht_temp}' if ht_temp else '')
        d2 = dict(fecha=f.isoformat(), dia=d['dia'], tema=T2['tema'], icono=T2['icono'], titular=tit2,
                  prods=[(s, p['corto']) for s, p in eleg2], banda=bnd, sigueme='@loquieres_mx')
        tiktok2 = dict(tema=T2['tema'], productos=[s for s, _ in eleg2], hora=TIKTOK2_HORA,
                       texto=f'{gan2} {tit2}. Compara en el enlace de mi perfil. {SIGUE} {AVISO} {hts2}')
        assert xposts.xlen(textos['x']) <= 280, (f, xposts.xlen(textos['x']))
        assert len(textos['youtube']['titulo']) <= 100 and len(textos['pinterest']['titulo']) <= 100
        base = f'{out}/{f.strftime("%m%d")}'
        plan.append(dict(fecha=f.isoformat(), dia=d['dia'], tema=T['tema'], productos=[s for s, _ in elegidos], banda=bnd,
                         archivos={'post': base + '-post.png', 'historia': base + '-historia.png', 'video': base + '-video.mp4', 'x': base + '-x.png',
                                   'tiktok': base + '-tiktok.mp4', 'tiktok2': base + '-tiktok2.mp4'},
                         textos=textos, tiktok2=tiktok2, _d=d, _d2=d2, _T=T, _T2=T2))
    with sync_playwright() as pw:
        b = pw.chromium.launch(); pg = b.new_page()
        for it in plan:
            d = it['_d']; a = it['archivos']
            for W, H, key in ((1080, 1350, 'post'), (1080, 1920, 'historia')):
                pg.set_viewport_size({'width': W, 'height': H}); pg.set_content(gen.html(d, W, H))
                ov = pg.evaluate('[document.body.scrollHeight,document.body.scrollWidth]'); assert ov[0] <= H and ov[1] <= W, (d['fecha'], key, ov)
                pg.screenshot(path=a[key])
            xp = dict(k='', tema=d['tema'], icono=d['icono'], titular=d['titular'], prods=d['prods'])
            pg.set_viewport_size({'width': 1600, 'height': 900}); pg.set_content(xposts.html(xp))
            ov = pg.evaluate('[document.body.scrollHeight,document.body.scrollWidth]'); assert ov[0] <= 900 and ov[1] <= 1600, (d['fecha'], 'x', ov)
            pg.screenshot(path=a['x'])
            for dd, dest in ((d, a['video']), (dict(d, sigueme='@loquieres_mx'), a['tiktok']), (it['_d2'], a['tiktok2'])) if video else ():
                pg.set_viewport_size({'width': 1080, 'height': 1920}); pg.set_content(gen.html(dd, 1080, 1920, True))
                pg.evaluate('render(99)'); ov = pg.evaluate('[document.body.scrollHeight,document.body.scrollWidth]'); assert ov[0] <= 1920 and ov[1] <= 1080, (dd['fecha'], dest, ov)
                tmp = dest.replace('.mp4', '.tmp.mp4')
                ff = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', str(gen.FPS), '-c:v', 'mjpeg', '-i', '-',
                                       '-ss', '3.0', '-t', str(gen.DUR), '-i', gen.MUSICA, '-af', f'afade=in:st=0:d=0.15,afade=out:st={gen.DUR - 1.6}:d=1.6',
                                       '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p',
                                       '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', tmp], stdin=subprocess.PIPE)
                for i in range(int(gen.FPS * gen.DUR)):
                    pg.evaluate(f'render({i / gen.FPS + 0.35})'); ff.stdin.write(pg.screenshot(type='jpeg', quality=92))
                ff.stdin.close(); assert ff.wait() == 0; os.replace(tmp, dest)
            print('listo', it['fecha'], it['tema'], flush=True)
        b.close()
    # manifiesto + textos para copiar
    for it in plan:
        for k in ('_d', '_d2', '_T', '_T2'): it.pop(k)
    json.dump(plan, open(f'{out}/semana.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    lines = []
    for it in plan:
        t = it['textos']
        lines.append(f"===== {it['dia']} · {it['tema']} =====\nArchivos: {', '.join(os.path.basename(x) for x in it['archivos'].values())}\n"
                     f"\n--- Instagram y Facebook ---\n{t['instagram_facebook']}\n\n--- TikTok (1, 13:00, {os.path.basename(it['archivos']['tiktok'])}) ---\n{t['tiktok']}\n"
                     f"\n--- TikTok (2, {it['tiktok2']['hora']}, {os.path.basename(it['archivos']['tiktok2'])} · {it['tiktok2']['tema']}) ---\n{it['tiktok2']['texto']}\n\n--- X ---\n{t['x']}\n"
                     f"\n--- Pinterest ---\nTítulo: {t['pinterest']['titulo']}\nDescripción: {t['pinterest']['descripcion']}\nEnlace: {t['pinterest']['enlace']}\nTablero: {t['pinterest']['tablero']}\n"
                     f"\n--- YouTube Shorts ---\nTítulo: {t['youtube']['titulo']}\nDescripción:\n{t['youtube']['descripcion']}\n\n--- Estado de WhatsApp ---\n{t['whatsapp']}\n")
    open(f'{out}/textos-semana.txt', 'w', encoding='utf-8').write('\n'.join(lines))
    if '--no-historial' not in ARGS:
        for it in plan:
            for s in it['productos'] + it['tiktok2']['productos']: hist['productos'][s] = it['fecha']
            hist['temas'].append([t['k'] for t in TEMAS if t['tema'] == it['tema']][0])
        for it in plan:  # los temas del 2.º reel van al final para que la semana siguiente siga la rotación
            hist['temas'].append([t['k'] for t in TEMAS if t['tema'] == it['tiktok2']['tema']][0])
        json.dump(hist, open(HIST_F, 'w'), ensure_ascii=False, indent=1)
    print('carpeta', out)

if __name__ == '__main__':
    main()
