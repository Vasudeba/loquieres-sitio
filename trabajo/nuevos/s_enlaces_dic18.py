# 18 de diciembre de 2026: enlaces de afiliado que llevaban al perfil vacío ("Este perfil aún está vacío").
# La publicación original se pausó o terminó. Se generó un enlace nuevo desde una publicación activa del mismo
# producto (o, si ya no existe, del más vendido equivalente). Datos tomados de las publicaciones ese día.
# build2.py aplica estos cambios encima de los datos del producto (mismo slug, misma página).
I = "https://http2.mlstatic.com/D_NQ_NP_2X_"
_T = "Revisa la guía de tallas de la publicación antes de comprar: el precio puede cambiar según talla y color"

def _e(enlace, img, precio, rating, opiniones, **extra):
    return dict(enlace="https://meli.la/" + enlace, img=I + img + "-F.webp", precio=precio, rating=rating, opiniones=opiniones, **extra)

CAMBIOS = {
 "samsung-galaxy-a17-256gb": _e("2J4qKNH", "807545-MLA91949036595_092025", "4,919", "4.9", "135,553"),
 "motorola-moto-g06-256gb": _e("1Fe3k85", "819589-MLA100977465205_122025", "3,999", "4.9", "75,320"),
 "motorola-edge-60-pro-512gb": _e("1x1H4qz", "894271-MLA99502239694_112025", "9,999", "4.8", "1,320",
    nombre="Motorola Edge 60 Pro 12 GB / 512 GB",
    destacados=["512 GB", "12 GB RAM", "+1000 vendidos"],
    lead="Mucho espacio y memoria: 512 GB y 12 GB de RAM, con pantalla pOLED de 6.67\".",
    contras=["La publicación no detalla batería ni procesador", "Compáralo con el Galaxy A57 antes de decidir"]),
 "anker-soundcore-p30i": _e("1T5T6z5", "745709-MLM118595151124_102026", "519", "4.7", "15",
    destacados=["ANC", "45 h", "+50 mil vendidos"],
    lead="Cancelación de ruido activa a buen precio: de los audífonos con mejor relación precio-calidad, con más de 50 mil vendidos."),
 "bascula-comercial-digital-40kg": _e("1hkhgwQ", "882369-MLM123681463875_122026", "399", "4.7", "4,176",
    marca="Genérica", nombre="Báscula comercial digital 40 kg de acero inoxidable",
    specs={"Tipo": "Báscula comercial digital", "Contenido / capacidad": "Hasta 40 kg",
           "Material o especificación": "Acero inoxidable; plato de 32 × 23 cm",
           "Uso ideal": "Tiendas de abarrotes, carnicerías, fruterías y cocinas",
           "Extras": "Tecla tara y tecla cero; pantalla LCD retroiluminada; 127 V"},
    destacados=["40 kg", "Acero inoxidable", "+10 mil vendidos"],
    lead="Báscula de mostrador de acero inoxidable que pesa hasta 40 kg, con más de 10 mil vendidos.",
    ventajas=["Cuerpo de acero inoxidable, bueno para lugares húmedos", "Tecla tara y tecla cero", "Pantalla retroiluminada que se ve con luz de día"],
    contras=["No imprime tickets", "Para uso comercial verifica si tu giro requiere báscula certificada por PROFECO"]),
 "cama-perro-mediana-afelpada": _e("1Jz8swr", "875583-MLA108027630475_032026", "579", "4.7", "478",
    marca="Una Mascota", nombre="Cama XL para perro mediano o grande, de gamuza, lavable y a prueba de agua",
    specs={"Tipo": "Cama tipo nido con borde acolchado", "Para": "Perros medianos y grandes", "Medidas / contenido": "90 × 60 × 18 cm",
           "Material": "Gamuza con relleno doble de algodón PP", "Extras": "Lavable, a prueba de agua y con base antideslizante"},
    destacados=["Talla XL", "Lavable", "Antideslizante"],
    lead="Cama mullida tipo nido con borde que sirve de almohada, de la tienda oficial Una Mascota.",
    para="Para perros medianos y grandes que duermen enroscados o recargan la cabeza.",
    ventajas=["Relleno doble y borde acolchado para el cuello", "Lavable y a prueba de agua", "Base antideslizante"],
    contras=["Mide 90 × 60 cm: revisa que alcance para tu perro", "La foto principal es rosa: revisa los colores disponibles"]),
 "cortina-luces-led-300-3x3-2pz": _e("2FuJcnw", "806945-MLA94944698288_102025", "145", "4.8", "23,667",
    specs={"Tipo": "Cortina de luces LED (2 piezas)", "Medidas": "3 × 3 m cada una", "Luces": "300 LED por cortina (blanco cálido en este enlace)",
           "Uso": "Interior; protección IP65", "Incluye": "Control remoto; funciona con USB (5 V)"},
    lead="Cortinas de luces para ventanas, paredes o la mesa de la posada. Más de 100 mil vendidas."),
 "adidas-mochila-classic-is7041": _e("1AXAuT2", "702519-MLA84557299566_052025", "599", "4.9", "6,573",
    nombre="Mochila adidas Classic Bars, negra con logo blanco",
    specs={"Tipo": "Mochila urbana", "Para": "Unisex", "Material": "Textil",
           "Medidas / capacidad": "La publicación no indica la capacidad en litros", "Detalles": "Con cremallera y bolsillo para botella"},
    destacados=["adidas", "4.9 estrellas", "+1000 vendidos"],
    lead="Mochila adidas clásica, negra con el logo en blanco: 4.9 de calificación y más de 6 mil opiniones.",
    ventajas=["Marca original adidas", "Bolsillo para botella", "4.9 con más de 6 mil opiniones"],
    contras=["La publicación no indica la capacidad en litros", "Revisa si cabe tu laptop antes de comprar"]),
 "botines-mujer-plataforma-afelpados-getac": _e("2yK2jZo", "828645-MLM117325941061_092026", "298", "4.8", "742",
    specs={"Tipo": "Botín de caña media con plataforma", "Para": "Mujer", "Material": "Forro térmico afelpado (según el título)",
           "Suela": "Gruesa, con dibujo profundo para buen agarre", "Detalles": "Negro en la foto principal; hay más colores en la publicación"},
    lead="Botines de plataforma con forro afelpado, de los más vendidos para el frío, de la tienda oficial Getac.",
    contras=["Revisa el modelo y el color antes de comprar", _T]),
 "zuecos-corcho-pana-getac": _e("1t7oZWV", "607715-MLM108328485667_032026", "298", "4.7", "500",
    destacados=["Corcho", "Pana", "+1000 vendidos"],
    ventajas=["Soporte de arco y plantilla acolchada", "Correa ajustable", "Disponible en 6 colores"]),
}

# 22 de diciembre de 2026: revisión semanal. Estos enlaces volvieron a llevar al perfil vacío; se generaron
# desde la página de catálogo (/p/) del mismo producto. Si la variante cambió, se ajustan nombre y textos.
CAMBIOS_DIC22 = {
 "honor-x5c-plus-256gb": _e("1Tyaxar", "992741-MLA106965134980_022026", "3,049", "4.8", "3,048",
    nombre="Honor X5C Plus 256 GB, 4 GB RAM",
    specs={"Pantalla": "6.74\" HD+, 90 Hz", "Almacenamiento": "256 GB (ampliable con microSDXC)", "RAM": "4 GB",
           "Cámara principal": "50 MP", "Batería": "No especificada en la publicación", "Red": "4G LTE, Dual SIM"},
    destacados=["256 GB", "4 GB RAM", "+1000 vendidos"],
    lead="Uno de los celulares más baratos con 256 GB de almacenamiento.",
    ventajas=["256 GB por alrededor de $3,000", "Cámara de 50 MP", "Más de 1000 vendidos y 4.8 estrellas"],
    contras=["La versión disponible ahora trae 4 GB de RAM (antes había de 6 GB)", "Es 4G, no 5G"]),
 "adidas-mochila-classic-is7041": _e("2P6yrrK", "677675-MLA99993430529_112025", "360", "4.8", "2,635",
    nombre="Mochila adidas Classic Foundation HT4768, negra",
    destacados=["adidas", "+10 mil vendidos", "2 bolsillos"],
    lead="Mochila urbana adidas Classic Foundation, negra y sencilla, de las más vendidas de la marca.",
    ventajas=["Más de 10 mil vendidos y 4.8 estrellas", "Marca original adidas", "Diseño liso que combina con todo"],
    contras=["Solo 2 bolsillos", "No tiene correa de pecho ni de cintura"]),
 "perry-ellis-cartera-piel-harry": _e("2GHpavf", "662159-MLA100515158634_122025", "428", "4.9", "1,302",
    nombre="Cartera Perry Ellis Harry de piel para hombre, multitarjetas, marrón"),
 "motorola-edge-60-pro-512gb": _e("1RDAF38", "749968-MLA99929530691_112025", "9,209", "4.8", "2,710",
    nombre="Motorola Edge 60 Pro 12 GB / 512 GB, azul"),
 "oppo-reno14-f-5g-256gb": _e("1bMXUAw", "750329-MLA117434441763_092026", "8,953", "4.8", "1,439",
    nombre="Oppo Reno14 F 5G 256 GB, 12 GB RAM, verde",
    destacados=["12 GB RAM", "5G", "+1000 vendidos"],
    lead="Celular delgado con 5G, 12 GB de RAM y 256 GB de almacenamiento.",
    ventajas=["12 GB de RAM y 256 GB", "5G", "Más de 1000 vendidos y 4.8 estrellas"],
    contras=["La publicación actual ya no incluye los audífonos de regalo", "Compáralo con el Galaxy A57 antes de decidir"]),
 "xiaomi-redmi-watch-5-active": _e("1No1WgU", "898252-MLA98900843304_112025", "999", "4.8", "1,101",
    nombre="Reloj Xiaomi Redmi Watch 5 Active, correa de silicona"),
 "nintendo-switch-oled-mario-wonder": dict(precio="6,599"),
}
for _k, _v in CAMBIOS_DIC22.items(): CAMBIOS.setdefault(_k, {}).update(_v)
