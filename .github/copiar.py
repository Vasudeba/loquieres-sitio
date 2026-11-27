import re, os, urllib.request, urllib.parse, xml.etree.ElementTree as ET
BASE = 'https://loquieres.netlify.app'
HOST = urllib.parse.urlparse(BASE).netloc
FIJOS = ['index.html', '404.html', 'robots.txt', 'sitemap.xml', 'sw.js', 'manifest.webmanifest', 'favicon.svg',
         'app.js', 'app.v2.js', 'datos.js', 'datos.v2.js', 'estilos.css', 'estilos.v2.css', 'google7c9c58de0693e09c.html',
         'buscar.html', 'comparador.html', 'comparativas.html', 'guardados.html', 'aviso-de-afiliados.html',
         'img/apple-touch-icon.png', 'img/icon-192.png', 'img/icon-512-maskable.png', 'img/icon-512.png', 'img/og-belleza.png',
         'img/og-buen-fin.png', 'img/og-comparativas.png', 'img/og-compra-atinada.png', 'img/og-electro.png', 'img/og-mascotas.png',
         'img/og-moda.png', 'img/og-regalos.png']
def get(p):
    try:
        with urllib.request.urlopen(urllib.request.Request(BASE + '/' + p, headers={'User-Agent': 'Mozilla/5.0'}), timeout=60) as r:
            if urllib.parse.urlparse(r.geturl()).path.rstrip('/') not in ('/' + p).rstrip('/') and not p.endswith('.html'):
                pass
            return r.read()
    except Exception as e:
        return None
def norm(u, desde):
    u = u.split('#')[0].split('?')[0].strip()
    if not u or u.startswith(('mailto:', 'tel:', 'data:', 'javascript:', 'whatsapp:')): return None
    a = urllib.parse.urlparse(urllib.parse.urljoin(BASE + '/' + desde, u))
    if a.netloc != HOST: return None
    p = urllib.parse.unquote(a.path).lstrip('/')
    if p == '' or p.endswith('/'): p += 'index.html'
    if '.' not in p.split('/')[-1]: p += '.html'
    return p
pend, hechos, faltan = list(FIJOS), set(), []
sm = get('sitemap.xml')
if sm:
    for loc in re.findall(rb'<loc>(.*?)</loc>', sm):
        q = norm(loc.decode(), 'index.html')
        if q: pend.append(q)
while pend:
    p = pend.pop()
    if p in hechos: continue
    hechos.add(p)
    data = get(p)
    if data is None:
        faltan.append(p); continue
    if p.endswith('.html'):
        data = re.sub(rb'<script[^>]*/\.netlify/[^>]*>\s*</script>\s*', b'', data)
    os.makedirs(os.path.dirname(p) or '.', exist_ok=True)
    open(p, 'wb').write(data)
    if p.endswith(('.html', '.css', '.js', '.webmanifest')):
        t = data.decode('utf-8', 'ignore')
        refs = re.findall(r'''(?:href|src|content)\s*=\s*["']([^"']+)["']''', t) + re.findall(r'''url\(\s*["']?([^"')]+)''', t)
        refs += re.findall(r'''["']((?:\./|/)?[\w./-]+\.(?:html|png|jpg|jpeg|webp|svg|ico|css|js|webmanifest|json))["']''', t)
        for u in refs:
            q = norm(u, p)
            if q and q not in hechos: pend.append(q)
print('descargados:', len(hechos) - len(faltan))
print('no encontrados:', faltan)
