import json
s=open('/home/claude/atinada/original/datos.js').read()
I=json.loads(s[s.index('{'):s.rstrip().rstrip(';').rindex('}')+1])['iconos']
I['moda']='<path d="M27 18a5 5 0 1 1 5 5c-1.6 0-2.5 1.2-2.5 3v3"/><path d="M29.5 29 8 45h48L34.5 29"/>'
I['carrito']='<path d="M6 12h8l6 26h28l6-18H17"/><circle cx="24" cy="48" r="3.5"/><circle cx="44" cy="48" r="3.5"/>'
CATS=[("Entretenimiento","audifonos"),("Electrodomésticos","freidora"),("Accesorios","reloj"),("Moda","moda"),("Perfumería","perfume"),("Todo para tus mascotas","comedero")]
MENSAJE="Comparo productos de Mercado Libre México para que compres a la primera: entretenimiento, electrodomésticos, accesorios, moda, perfumería, todo para tus mascotas... y mucho más 🛒"
def ico(n,c="#0f4f42",size=62,sw=3):
    return f'<svg width="{size}" height="{size}" viewBox="0 0 64 64" fill="none" stroke="{c}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round">{I[n]}</svg>'
