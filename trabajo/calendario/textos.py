import sys; sys.path.insert(0,'.')
from dias import DIAS, SITIO, cuenta
HT={"Perfumes árabes":"#PerfumesArabes #Lattafa #Armaf","Celulares":"#Celulares #Samsung #Xiaomi","Mascotas":"#Mascotas #Gatos #Perros",
"Belleza":"#Belleza #Maquillaje #CuidadoDeLaPiel","Electrodomésticos":"#Hogar #Cocina #Electrodomesticos","Videojuegos":"#NintendoSwitch2 #PS5 #Xbox",
"Para tu negocio":"#Emprendedores #NegocioLocal #MercadoPago","Mañana empieza el Buen Fin":"#ListaDeCompras #Ahorro","Perfumes más vendidos":"#Perfumes #Fragancias",
"Moda y accesorios":"#Moda #Accesorios #Relojes","Salud y botiquín":"#Salud #Botiquin #Hogar","Perfumes de moda":"#PerfumesVirales #BodyMist","Último día del Buen Fin":"#UltimoDia #Ofertas"}
TT={'2026-11-12':'Prepara tu lista hoy','2026-11-13':'Empieza por los perfumes más vendidos','2026-11-17':'Los favoritos de Lo quieres'}
def textos(d):
    tit=TT.get(d['fecha'],d['titular'])
    url=f"{SITIO}/{d['url']}"; h=HT[d['tema']]
    ig=f"{d['gancho']}\n\n{d['cuerpo']}\n\n👉 Compara aquí: {url}\n(enlace en la biografía)\n\n#BuenFin2026 #MercadoLibre #LoQuieres {h}"
    tt=f"{d['gancho']} {tit}{' 🛒' if int(d['fecha'][-2:])<12 else '.'} Compara en loquieres.netlify.app #BuenFin2026 #MercadoLibre #LoQuieres {h}"
    wa=f"{d['gancho']} {tit} 👉 {url}"
    return ig,tt,wa
if __name__=='__main__':
    out=[]
    for d in DIAS:
        ig,tt,wa=textos(d); n=d['fecha'][-2:]+'nov'
        out.append(f"===== {d['dia']} · {d['tema']} =====\nArchivos: {n}-post.png, {n}-historia.png, {n}-video.mp4\n\n--- Instagram y Facebook (Business Suite) ---\n{ig}\n\n--- TikTok ---\n{tt}\n\n--- Estado de WhatsApp ---\n{wa}\n")
    open('salida/textos-para-copiar.txt','w').write('\n'.join(out)); print(out[0])
