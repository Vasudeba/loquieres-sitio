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
