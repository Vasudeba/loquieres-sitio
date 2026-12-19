"""Aplica la revisión semanal de Mercado Libre al sitio.
Uso: python3 aplicar_precios.py resultados.json AAAA-MM-DD
resultados.json = {slug: {"p": "5,520", "ir": true, "bad": false, "tt": "título visto"}} (lo produce extraer.js en cada enlace meli.la).
Escribe nuevos/actualizacion.json y un reporte en auto/reporte-precios.txt. No aplica cambios dudosos: los deja para revisión."""
import json, re, sys, unicodedata
ROOT = '/home/claude/atinada'
MESES = ['enero', 'febrero', 'marzo', 'abril', 'mayo', 'junio', 'julio', 'agosto', 'septiembre', 'octubre', 'noviembre', 'diciembre']

def norm(s):
    s = unicodedata.normalize('NFD', s.lower()); s = ''.join(c for c in s if unicodedata.category(c) != 'Mn')
    return set(w for w in re.findall(r'[a-z0-9]+', s) if len(w) > 2)

def num(s): return float(str(s).replace(',', '') or 0)

res = json.load(open(sys.argv[1], encoding='utf-8')); fecha = sys.argv[2]
y, m, d = map(int, fecha.split('-'))
prods = json.load(open(f'{ROOT}/productos-semana.json', encoding='utf-8'))
prev = {}
try: prev = json.load(open(f'{ROOT}/nuevos/actualizacion.json', encoding='utf-8'))['productos']
except FileNotFoundError: pass

out, rep, dudas = {}, [], []
for slug, p in prods.items():
    r = res.get(slug)
    base = dict(prev.get(slug, {}))
    if not r:
        dudas.append(f'{slug}: no se revisó (sin resultado)'); out[slug] = base or {"precio": p["precio"], "disponible": not p["agotado"]}; continue
    parecido = len(norm(r.get('tt', '')) & norm(p['nombre'] + ' ' + p['corto']))
    if parecido == 0:
        dudas.append(f'{slug}: el título visto no coincide («{r.get("tt", "")}»); sin cambios'); out[slug] = base or {"precio": p["precio"], "disponible": not p["agotado"]}; continue
    if r.get('bad'):
        out[slug] = {"precio": "", "disponible": False}; rep.append(f'AGOTADO/PAUSADO  {p["corto"]}'); continue
    nuevo = r.get('p', '')
    if not nuevo:
        dudas.append(f'{slug}: sin precio visible; sin cambios'); out[slug] = base or {"precio": p["precio"], "disponible": True}; continue
    viejo = p['precio']
    if viejo and abs(num(nuevo) - num(viejo)) / num(viejo) > 0.45:
        dudas.append(f'{slug}: cambio grande ${viejo} → ${nuevo}; revisar antes de aplicar'); out[slug] = base or {"precio": viejo, "disponible": True}; continue
    out[slug] = {"precio": nuevo, "disponible": True}
    if viejo != nuevo: rep.append(f'PRECIO  {p["corto"]}: {("$" + viejo) if viejo else "sin precio"} → ${nuevo}')

json.dump({"fecha": fecha, "fecha_txt": f"{d} de {MESES[m - 1]} de {y}", "productos": out},
          open(f'{ROOT}/nuevos/actualizacion.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
txt = (f'Revisión del {d} de {MESES[m - 1]} de {y}: {len(res)} de {len(prods)} productos revisados.\n\nCambios aplicados ({len(rep)}):\n'
       + '\n'.join(rep) + f'\n\nPara revisar a mano ({len(dudas)}):\n' + '\n'.join(dudas) + '\n')
open(f'{ROOT}/auto/reporte-precios.txt', 'w', encoding='utf-8').write(txt); print(txt)
