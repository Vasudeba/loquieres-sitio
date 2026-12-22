"""Lo quieres: paquete de novedades (productos agregados el 15 dic 2026), del 16 al 21 dic a las 13:00.
Uso: python3 novedades.py  -> genera semanas/2026-12-16-novedades/.
Reutiliza el diseño y los textos de semana.py (post, historia, video con música, imagen de X y textos por red)."""
import datetime as dt, json, os, subprocess, sys
sys.argv = [sys.argv[0], '2026-12-23']
sys.path.insert(0, '/home/claude/atinada/auto')
import semana as S
from playwright.sync_api import sync_playwright

HORA = '13:00'
OUT = '/home/claude/atinada/semanas/2026-12-23-semana'
GRUPOS = [
 dict(fecha='2026-12-23', tema='Juegos para Reyes', icono='regalo', url='categoria-bebes-y-juguetes.html#juguetes', tablero='Ideas de regalo',
      tit='Juguetes nuevos más vendidos para Reyes', gan='¿Ya tienes el regalo de Reyes? 🎁', ht='#ReyesMagos #Juguetes #JuegosDeMesa',
      prods=['hasbro-adivina-quien-f6105', 'lego-speed-champions-toyota-supra-77260', 'lego-speed-champions-rayo-mcqueen-77255']),
 dict(fecha='2026-12-24', tema='Videojuegos', icono='control', url='categoria-celulares-y-videojuegos.html#videojuegos', tablero='Tecnología',
      tit='Juegos de Switch para jugar en familia', gan='Vacaciones con la familia 🎮', ht='#NintendoSwitch #Videojuegos #SmashBros',
      prods=['super-smash-bros-ultimate-switch', 'mario-kart-8-deluxe-switch', 'gamesir-g7-pro-xbox-pc']),
 dict(fecha='2026-12-25', tema='Compara antes de comprar', icono='regalo', url='index.html#propon', tablero='Ideas de regalo',
      tit='¿Por qué comparar en Lo quieres?', gan='No la riegues: compara antes de comprar ✨', ht='#ComprasInteligentes #Compara #Ahorro',
      prods=['hasbro-adivina-quien-f6105', 'super-smash-bros-ultimate-switch', 'fancy-pets-arena-gato-12-5kg'], beneficios=True),
 dict(fecha='2026-12-26', tema='Mascotas', icono='huella', url='categoria-mascotas.html#mascotas-tendencia', tablero='Mascotas',
      tit='Lo más vendido para perros y gatos', gan='Lo que más compran para sus mascotas 🐶🐱', ht='#Mascotas #Gatos #Perros',
      prods=['fancy-pets-arena-gato-12-5kg', 'ganador-premium-superfoods-perro-20kg', 'nupec-felino-indoor-3kg']),
 dict(fecha='2026-12-27', tema='Bebés', icono='biberon', url='categoria-bebes-y-juguetes.html#bebes', tablero='Ideas de regalo',
      tit='Lo más vendido para bebé', gan='Para el bebé de la casa 👶', ht='#Bebes #Mamas #RegalosParaBebe',
      prods=['raganet-andadera-bebe-2en1-musical-bb029', 'kwala-rocker-silla-vibradora-bebe', 'gimnasio-bebe-tortuga-raganet-bb008']),
 dict(fecha='2026-12-28', tema='Propósitos de Año Nuevo', icono='pesa', url='categoria-deportes-y-fitness.html#ejercicio-y-aire-libre', tablero='Ofertas y temporadas',
      tit='Empieza el año en movimiento', gan='¿Tu propósito es moverte más? 🛴', ht='#AñoNuevo #Ejercicio #Propositos2027',
      prods=['honeywhale-scooter-electrico-e9-pro', 'tapete-yoga-muuk-8mm', 'mancuernas-lawuto-15kg']),
 dict(fecha='2026-12-29', tema='Perfumes árabes', icono='perfume', url='categoria-perfumes.html#perfumes-arabes', tablero='Perfumes',
      tit='Perfumes árabes más vendidos', gan='Para oler rico en Año Nuevo ✨', ht='#PerfumesArabes #Lattafa #AñoNuevo',
      prods=['lattafa-khamrah-edp-100', 'lattafa-yara-edp-100', 'rasasi-hawas-for-him-100']),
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
        if G.get('beneficios'):
            cuerpo = ('En Lo quieres revisamos por ti la calificación, las opiniones, las características y el precio de referencia de cada producto de Mercado Libre México, '
                      'y te decimos lo bueno y lo que hay que considerar. Así eliges a la primera, sin perder tiempo ni dinero. '
                      '¿No encuentras lo que buscas? Propónlo al final de cualquier página y lo agregamos con su ficha y comparativa.')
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
        base = f"{OUT}/{f.strftime('%m%d')}-novedades"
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
    json.dump(plan, open(f'{OUT}/novedades.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    lines = []
    for it in plan:
        t = it['textos']
        lines.append(f"===== {it['dia']} {it['hora']} · {it['tema']} =====\n\n--- Instagram y Facebook ---\n{t['instagram_facebook']}\n\n--- TikTok ---\n{t['tiktok']}\n"
                     f"\n--- Pinterest ---\nTítulo: {t['pinterest']['titulo']}\nDescripción: {t['pinterest']['descripcion']}\nEnlace: {t['pinterest']['enlace']}\nTablero: {t['pinterest']['tablero']}\n"
                     f"\n--- YouTube Shorts ---\nTítulo: {t['youtube']['titulo']}\nDescripción:\n{t['youtube']['descripcion']}\n\n--- Estado de WhatsApp ---\n{t['whatsapp']}\n")
    open(f'{OUT}/textos-novedades.txt', 'w', encoding='utf-8').write('\n'.join(lines))
    # historial: que la corrida semanal no repita estos productos pronto
    hist = json.load(open(S.HIST_F))
    for it in plan:
        for s in it['productos']: hist['productos'][s] = it['fecha']
    json.dump(hist, open(S.HIST_F, 'w'), ensure_ascii=False, indent=1)
    print('carpeta', OUT)

if __name__ == '__main__':
    main()
