"""Lo quieres: paquete especial con productos elegidos a mano (no rota temas ni toca el historial).
Uso: python3 especial.py  -> genera semanas/2026-12-10-especial/ con 4 días (10 al 13 dic, 19:00).
Reutiliza el diseño y los textos de semana.py (post, historia, video con música, imagen de X y textos por red)."""
import datetime as dt, json, os, subprocess, sys
sys.argv = [sys.argv[0], '2026-12-10']
sys.path.insert(0, '/home/claude/atinada/auto')
import semana as S
from playwright.sync_api import sync_playwright

HORA = '19:00'
OUT = '/mnt/user-data/outputs/compra-atinada/semanas/2026-12-10-especial'
GRUPOS = [
 dict(fecha='2026-12-10', tema='Regalos para él', icono='regalo', url='regalos-navidad-2026.html#rg-19', tablero='Ideas de regalo',
      tit='Regalos para él que sí le van a gustar', gan='¿No sabes qué regalarle? 🎁', ht='#RegalosParaEl #RegalosDeNavidad #Regalos',
      prods=['casio-ae-1200whd-world-time', 'jean-paul-gaultier-le-male-elixir-125', 'perry-ellis-cartera-piel-harry']),
 dict(fecha='2026-12-11', tema='Regalos para ella', icono='regalo', url='regalos-navidad-2026.html#rg-20', tablero='Ideas de regalo',
      tit='Regalos para ella más vendidos', gan='Regalos para ella que no fallan 💝', ht='#RegalosParaElla #RegalosDeNavidad #Moda',
      prods=['victorias-secret-coconut-passion-250', 'botines-mujer-plataforma-afelpados-getac', 'zuecos-corcho-pana-getac']),
 dict(fecha='2026-12-12', tema='Casa y mascotas', icono='arbol', url='regalos-navidad-2026.html#rg-21', tablero='Ofertas y temporadas',
      tit='Para la casa y tu mascota', gan='Tu casa lista para Navidad 🎄', ht='#Navidad2026 #Hogar #Mascotas',
      prods=['luces-navidad-laspang-62m-500led', 'ganchos-terciopelo-50-selectshop', 'pechera-mr-wuff-malla-con-correa']),
 dict(fecha='2026-12-13', tema='Regalos para la familia', icono='control', url='regalos-navidad-2026.html#rg-22', tablero='Ideas de regalo',
      tit='Regalos para toda la familia', gan='Un regalo para cada quien en casa 🎮', ht='#RegalosDeNavidad #Familia #Gamer',
      prods=['ps5-slim-1tb-astro-bot-gt7', 'adidas-mochila-classic-is7041', 'sonolife-oximetro-dedo-a12']),
]

def main():
    os.makedirs(OUT, exist_ok=True)
    plan = []
    for G in GRUPOS:
        f = dt.date.fromisoformat(G['fecha'])
        for s in G['prods']: assert s in S.PRODS and not S.PRODS[s]['agotado'], s
        nombres = [S.PRODS[s]['corto'] for s in G['prods']]
        lista = f'{nombres[0]}, {nombres[1]} y {nombres[2]}'
        url = f"{S.SITIO}/{G['url']}"
        bnd, ht_temp = S.banda(f)
        hts = f"#MercadoLibre #LoQuieres {G['ht']}" + (f' {ht_temp}' if ht_temp and ht_temp not in G['ht'] else '')
        cuerpo = f'Comparé {lista}: calificación, opiniones, lo bueno y lo que hay que considerar de cada uno.'
        tit, gan = G['tit'], G['gan']
        textos = {
            'instagram_facebook': f'{gan}\n\n{cuerpo}\n\n👉 Compara aquí: enlace en la biografía.\n\n{hts}\n\n{S.AVISO}',
            'tiktok': f'{gan} {tit}. Compara en el enlace de mi perfil. {S.SIGUE} {S.AVISO} {hts}',
            'x': f"{gan}\n\n{lista}: comparados con calificación y opiniones 👇\n{url}\n\nEnlaces de afiliado de Mercado Libre. #LoQuieres {G['ht'].split()[0]}",
            'pinterest': {'titulo': tit, 'descripcion': f'{gan} {cuerpo} {S.AVISO} {hts}', 'enlace': url, 'tablero': G['tablero']},
            'youtube': {'titulo': f'{tit} 🛒 #Shorts', 'descripcion': f'{gan} {cuerpo}\n\n👉 Compara aquí: {url}\n\nLo quieres participa en el programa de afiliados de Mercado Libre: si compras desde nuestros enlaces, podemos recibir una comisión sin costo extra para ti.\n\n{hts}'},
            'whatsapp': f'{gan} {tit} 👉 {url}',
        }
        assert len(textos['youtube']['titulo']) <= 100 and len(tit) <= 100
        d = dict(fecha=f.isoformat(), dia=f'{S.DIAS_ES[f.weekday()]} {f.day} {S.MESES[f.month - 1]}', tema=G['tema'], icono=G['icono'],
                 titular=tit, prods=[(s, S.PRODS[s]['corto']) for s in G['prods']], banda=bnd)
        base = f"{OUT}/{f.strftime('%m%d')}-especial"
        plan.append(dict(fecha=f.isoformat(), hora=HORA, dia=d['dia'], tema=G['tema'], productos=G['prods'], banda=bnd,
                         archivos={'post': base + '-post.png', 'historia': base + '-historia.png', 'video': base + '-video.mp4', 'tiktok': base + '-tiktok.mp4'},
                         textos=textos, _d=d))
    with sync_playwright() as pw:
        b = pw.chromium.launch(); pg = b.new_page()
        for it in plan:
            d = it['_d']; a = it['archivos']
            for W, H, key in ((1080, 1350, 'post'), (1080, 1920, 'historia')):
                pg.set_viewport_size({'width': W, 'height': H}); pg.set_content(S.gen.html(d, W, H))
                ov = pg.evaluate('[document.body.scrollHeight,document.body.scrollWidth]'); assert ov[0] <= H and ov[1] <= W, (d['fecha'], key, ov)
                pg.screenshot(path=a[key])
            for dd, dest in ((d, a['video']), (dict(d, sigueme='@loquieres_mx'), a['tiktok'])):
                pg.set_viewport_size({'width': 1080, 'height': 1920}); pg.set_content(S.gen.html(dd, 1080, 1920, True))
                pg.evaluate('render(99)'); ov = pg.evaluate('[document.body.scrollHeight,document.body.scrollWidth]'); assert ov[0] <= 1920 and ov[1] <= 1080, (dest, ov)
                tmp = dest.replace('.mp4', '.tmp.mp4')
                ff = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', str(S.gen.FPS), '-c:v', 'mjpeg', '-i', '-',
                                       '-ss', '3.0', '-t', str(S.gen.DUR), '-i', S.gen.MUSICA, '-af', f'afade=in:st=0:d=0.15,afade=out:st={S.gen.DUR - 1.6}:d=1.6',
                                       '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p',
                                       '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', tmp], stdin=subprocess.PIPE)
                for i in range(int(S.gen.FPS * S.gen.DUR)):
                    pg.evaluate(f'render({i / S.gen.FPS + 0.35})'); ff.stdin.write(pg.screenshot(type='jpeg', quality=92))
                ff.stdin.close(); assert ff.wait() == 0; os.replace(tmp, dest)
            print('listo', it['fecha'], it['tema'], flush=True)
        b.close()
    for it in plan: it.pop('_d')
    json.dump(plan, open(f'{OUT}/especial.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    lines = []
    for it in plan:
        t = it['textos']
        lines.append(f"===== {it['dia']} {it['hora']} · {it['tema']} =====\n\n--- Instagram y Facebook ---\n{t['instagram_facebook']}\n\n--- TikTok ---\n{t['tiktok']}\n"
                     f"\n--- Pinterest ---\nTítulo: {t['pinterest']['titulo']}\nDescripción: {t['pinterest']['descripcion']}\nEnlace: {t['pinterest']['enlace']}\nTablero: {t['pinterest']['tablero']}\n"
                     f"\n--- YouTube Shorts ---\nTítulo: {t['youtube']['titulo']}\nDescripción:\n{t['youtube']['descripcion']}\n\n--- Estado de WhatsApp ---\n{t['whatsapp']}\n")
    open(f'{OUT}/textos-especial.txt', 'w', encoding='utf-8').write('\n'.join(lines))
    # historial: que la corrida semanal no repita estos productos pronto
    hist = json.load(open(S.HIST_F))
    for it in plan:
        for s in it['productos']: hist['productos'][s] = it['fecha']
    json.dump(hist, open(S.HIST_F, 'w'), ensure_ascii=False, indent=1)
    print('carpeta', OUT)

if __name__ == '__main__':
    main()
