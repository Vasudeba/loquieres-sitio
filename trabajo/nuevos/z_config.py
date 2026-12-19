# Configuración del sitio v2 (categorías, íconos nuevos, guías nuevas, comparativas nuevas)

ICONOS_NUEVOS = {
 "celular": '<rect x="19" y="6" width="26" height="52" rx="6"/><path d="M28 12h8"/><circle cx="32" cy="50" r="2.5"/>',
 "control": '<path d="M20 22h24a12 12 0 0 1 12 12l2 12a6 6 0 0 1-10.5 4.5L42 44H22l-5.5 6.5A6 6 0 0 1 6 46l2-12a12 12 0 0 1 12-12z"/><path d="M19 30v8M15 34h8"/><circle cx="43" cy="31" r="2"/><circle cx="48" cy="36" r="2"/>',
 "labial": '<path d="M24 58h16V36H24z"/><path d="M26 36V24l12-8v20"/><path d="M22 36h20"/>',
 "licuadora": '<path d="M20 8h24l-4 32H24z"/><path d="M44 14h6v14h-8"/><rect x="18" y="40" width="28" height="16" rx="4"/><circle cx="32" cy="48" r="3"/>',
 "huella": '<ellipse cx="32" cy="42" rx="11" ry="9"/><ellipse cx="17" cy="28" rx="5" ry="6.5"/><ellipse cx="47" cy="28" rx="5" ry="6.5"/><ellipse cx="25" cy="16" rx="5" ry="6.5"/><ellipse cx="39" cy="16" rx="5" ry="6.5"/>',
 "tienda": '<path d="M10 26l4-14h36l4 14"/><path d="M10 26a7 7 0 0 0 14 0a7 7 0 0 0 16 0a7 7 0 0 0 14 0"/><path d="M14 32v24h36V32"/><path d="M27 56V42h10v14"/>',
 "botiquin": '<rect x="8" y="18" width="48" height="36" rx="6"/><path d="M24 18v-6h16v6"/><path d="M32 28v16M24 36h16"/>',
 "lentes": '<circle cx="18" cy="36" r="10"/><circle cx="46" cy="36" r="10"/><path d="M28 34q4-4 8 0"/><path d="M8 34L12 20M56 34l-4-14"/>',
 "carrito": '<path d="M6 12h8l6 26h28l6-18H17"/><circle cx="24" cy="48" r="3.5"/><circle cx="44" cy="48" r="3.5"/>',
 "regalo": '<rect x="10" y="24" width="44" height="12" rx="2"/><path d="M14 36v20h36V36"/><path d="M32 24v32"/><path d="M32 24c-4-10-16-10-14-2s14 2 14 2c4-10 16-10 14-2s-14 2-14 2"/>',
 "vs": '<path d="M10 16l8 20 8-20"/><path d="M50 18a8 6 0 1 0-8 7 8 6 0 1 1-8 7"/><path d="M8 52h48"/>',
}

# Categorías (se conservan las direcciones viejas y se agregan nuevas)
CATS = [
 dict(key="tecno", url="categoria-celulares-y-videojuegos.html", nombre="Celulares y videojuegos", icono="celular", og="electro",
      subs=["celulares", "videojuegos"],
      desc="Los celulares y videojuegos más vendidos en Mercado Libre México: Samsung, Xiaomi, Motorola, iPhone, Nintendo Switch 2, PS5 y Xbox."),
 dict(key="perfumes", url="categoria-perfumes.html", nombre="Perfumes", icono="perfume", og="moda",
      subs=["perfumes-arabes", "perfumes-mas-vendidos", "perfumes-de-moda", "perfumes"],
      desc="Perfumes árabes, los más vendidos, body mists de moda y perfumes de diseñador, con familia olfativa, notas y duración."),
 dict(key="electro", url="categoria-electrodomesticos-y-electronicos.html", nombre="Electrodomésticos y audio", icono="licuadora", og="electro",
      subs=["electrodomesticos-hogar", "freidoras-de-aire", "audifonos-inalambricos"],
      desc="Licuadoras, microondas, boilers, freidoras de aire y audífonos: los electrodomésticos que más se compran en México."),
 dict(key="belleza", url="categoria-belleza-y-cuidado-de-la-salud.html", nombre="Belleza y cuidado personal", icono="labial", og="belleza",
      subs=["maquillaje-y-cabello", "serums-faciales", "protectores-solares"],
      desc="Maquillaje, cuidado del cabello, sérums y protectores solares: lo más vendido en belleza en Mercado Libre México."),
 dict(key="moda", url="categoria-moda-y-elegancia.html", nombre="Moda y accesorios", icono="lentes", og="moda",
      subs=["accesorios-de-moda", "relojes"],
      desc="Lentes de sol, relojes, bolsas, aretes y cinturones que están de moda en México."),
 dict(key="mascotas", url="categoria-mascotas.html", nombre="Mascotas", icono="huella", og="mascotas",
      subs=["mascotas-tendencia", "fuentes-de-agua", "comederos-automaticos"],
      desc="Todo lo que está de moda para perros y gatos: camas, rascadores, areneros, alimento, fuentes de agua y comederos automáticos."),
 dict(key="salud", url="categoria-salud-y-botiquin.html", nombre="Salud y botiquín", icono="botiquin", og="belleza",
      subs=["salud-y-botiquin"],
      desc="Baumanómetros, termómetros, oxímetros y botiquines para tener en casa o en el negocio."),
 dict(key="negocios", url="categoria-para-tu-negocio.html", nombre="Para tu negocio", icono="tienda", og="default",
      subs=["insumos-para-negocios"],
      desc="Insumos para negocios de comida y comercios: terminal para cobrar con tarjeta, básculas, freidoras industriales, desechables, guantes e ingredientes."),
]

# Nombre visible de la subcategoría vieja de perfumes
RENOMBRAR_SUB = {"perfumes": "Perfumes de diseñador"}

# Nombres cortos para las comparativas nuevas
CORTO = {
 "samsung-galaxy-a17-256gb": "Samsung Galaxy A17", "xiaomi-poco-m7-256gb": "Xiaomi POCO M7", "motorola-moto-g06-256gb": "Moto G06",
 "honor-x5c-plus-256gb": "Honor X5C Plus", "xiaomi-redmi-note-15-128gb": "Redmi Note 15", "xiaomi-poco-x8-pro-256gb": "POCO X8 Pro",
 "samsung-galaxy-s26-ultra-512gb": "Galaxy S26 Ultra", "apple-iphone-18-pro-max-256gb": "iPhone 18 Pro Max",
 "nintendo-switch-2": "Nintendo Switch 2", "ps5-slim-1tb-astro-bot-gt7": "PS5 Slim 1 TB", "xbox-series-s-512gb": "Xbox Series S",
 "mario-kart-8-deluxe-switch": "Mario Kart 8 Deluxe", "donkey-kong-bananza-switch-2": "Donkey Kong Bananza",
 "lattafa-yara-edp-100": "Lattafa Yara", "lattafa-yara-moi-edp-100": "Lattafa Yara Moi", "lattafa-khamrah-edp-100": "Lattafa Khamrah",
 "afnan-9pm-edp-100": "Afnan 9 PM", "armaf-club-de-nuit-intense-man-200": "Club de Nuit Intense Man", "rasasi-hawas-for-him-100": "Rasasi Hawas",
 "armaf-odyssey-mandarin-sky-100": "Odyssey Mandarin Sky",
 "nautica-voyage-edt-200": "Nautica Voyage", "halloween-man-hero-edt-125": "Halloween Man Hero", "lbel-fleur-fresco-50": "L'Bel Fleur Fresco",
 "cyzone-sweet-black-intense-50": "Cyzone Sweet Black Intense", "azzaro-most-wanted-intense-100": "Azzaro The Most Wanted Intense",
 "halloween-man-x-edt-125": "Halloween Man X",
 "victorias-secret-coconut-passion-250": "Coconut Passion", "sol-de-janeiro-cheirosa-40-90": "Sol de Janeiro Cheirosa '40",
 "victorias-secret-bare-vanilla-shimmer-250": "Victoria's Secret Bare Vanilla", "ariana-grande-cloud-body-mist-236": "Cloud Body Mist",
 "jean-paul-gaultier-le-male-elixir-125": "Le Male Elixir", "dior-sauvage-edt-200": "Dior Sauvage",
 "maybelline-superstay-matte-ink": "Maybelline Matte Ink", "maybelline-teddy-tint": "Maybelline Teddy Tint",
 "oster-licuadora-vidrio-blstkag": "Licuadora Oster 800 W", "ninja-licuadora-profesional-plus-bn701": "Licuadora Ninja 1400 W",
 "rascador-poste-gato-53cm": "Rascador poste 53 cm", "rascador-alfombra-gato-mayana": "Rascador alfombra Mayana",
 "charolas-barco-carton-antigrasa-250": "Charolas barco (250)", "charola-855-carton-ecologico-51": "Charola 855 (51)",
 "omron-x2-basico-baumanometro": "Omron X2 Básico", "beurer-bm27-baumanometro": "Beurer BM27",
 "farmadar-termometro-infrarrojo-ad802": "Termómetro Farmadar", "sacre-termometro-infrarrojo-ad801": "Termómetro Sacré",
 "sonolife-oximetro-dedo-a12": "Oxímetro Sonolife", "xignal-md300c2-oximetro": "Oxímetro Xignal MD300C2",
 "casio-vintage-aq-230a": "Casio Vintage AQ-230A", "casio-mtp-v001d-1b": "Casio MTP-V001",
 "hawkers-one-black-dark": "Hawkers One", "lentes-polarizados-fotocromaticos": "Lentes polarizados fotocromáticos",
}

VS_NUEVOS = [
 ("samsung-galaxy-a17-256gb", "xiaomi-poco-m7-256gb"), ("motorola-moto-g06-256gb", "honor-x5c-plus-256gb"),
 ("xiaomi-redmi-note-15-128gb", "xiaomi-poco-x8-pro-256gb"), ("samsung-galaxy-s26-ultra-512gb", "apple-iphone-18-pro-max-256gb"),
 ("nintendo-switch-2", "ps5-slim-1tb-astro-bot-gt7"), ("ps5-slim-1tb-astro-bot-gt7", "xbox-series-s-512gb"),
 ("mario-kart-8-deluxe-switch", "donkey-kong-bananza-switch-2"),
 ("lattafa-yara-edp-100", "lattafa-yara-moi-edp-100"), ("lattafa-khamrah-edp-100", "afnan-9pm-edp-100"),
 ("armaf-club-de-nuit-intense-man-200", "rasasi-hawas-for-him-100"), ("armaf-odyssey-mandarin-sky-100", "afnan-9pm-edp-100"),
 ("nautica-voyage-edt-200", "halloween-man-hero-edt-125"), ("lbel-fleur-fresco-50", "cyzone-sweet-black-intense-50"),
 ("azzaro-most-wanted-intense-100", "halloween-man-x-edt-125"),
 ("victorias-secret-coconut-passion-250", "sol-de-janeiro-cheirosa-40-90"), ("victorias-secret-bare-vanilla-shimmer-250", "ariana-grande-cloud-body-mist-236"),
 ("jean-paul-gaultier-le-male-elixir-125", "dior-sauvage-edt-200"),
 ("maybelline-superstay-matte-ink", "maybelline-teddy-tint"),
 ("oster-licuadora-vidrio-blstkag", "ninja-licuadora-profesional-plus-bn701"),
 ("rascador-poste-gato-53cm", "rascador-alfombra-gato-mayana"),
 ("charolas-barco-carton-antigrasa-250", "charola-855-carton-ecologico-51"),
 ("omron-x2-basico-baumanometro", "beurer-bm27-baumanometro"), ("farmadar-termometro-infrarrojo-ad802", "sacre-termometro-infrarrojo-ad801"),
 ("sonolife-oximetro-dedo-a12", "xignal-md300c2-oximetro"),
 ("casio-vintage-aq-230a", "casio-mtp-v001d-1b"), ("hawkers-one-black-dark", "lentes-polarizados-fotocromaticos"),
]

# Guías nuevas: (archivo, título, intro, [(criterio, explicación)])
GUIAS_NUEVAS = {
 "celulares": ("guia-celulares.html", "Cómo elegir un celular en 2026",
   "Antes de pagar, revisa estas cinco cosas. Así eliges el celular que de verdad necesitas, sin pagar de más.",
   [("Almacenamiento", "128 GB alcanzan si usas la nube; con 256 GB guardas fotos y videos sin preocuparte. Una ranura microSD te deja ampliar después."),
    ("RAM", "4 GB sirven para WhatsApp y redes; 8 GB o más hacen que todo vaya fluido y dure más años."),
    ("Batería", "5,000 mAh es lo normal hoy; 6,000 a 7,000 mAh te dan un día y medio de uso."),
    ("Pantalla", "AMOLED se ve con mejores colores que LCD. 90 o 120 Hz se siente más fluido al desplazarte."),
    ("Red y pagos", "5G sirve si tu zona tiene cobertura. NFC te permite pagar con el celular."),]),
 "videojuegos": ("guia-videojuegos.html", "Cómo elegir consola y videojuegos en 2026",
   "Nintendo, PlayStation y Xbox tienen públicos distintos. Esto es lo que conviene revisar antes de comprar.",
   [("Qué juegos quieres", "Mario, Zelda y Pokémon solo están en Nintendo. GTA VI y los grandes estrenos llegan a PlayStation y Xbox."),
    ("Digital o físico", "Las consolas digitales no tienen lector de discos: compras los juegos en la tienda en línea. Los juegos físicos se pueden prestar o revender."),
    ("Almacenamiento", "Los juegos actuales pesan de 10 a 100 GB. Revisa cuánto espacio libre tiene la consola."),
    ("Suscripciones", "Para jugar en línea necesitas PlayStation Plus, Game Pass o Nintendo Switch Online."),
    ("Región y garantía", "Revisa en la publicación la región de la consola y quién da la garantía."),]),
 "perfumes-arabes": ("guia-perfumes-arabes.html", "Perfumes árabes: cuáles comprar y cómo elegir",
   "Los perfumes árabes son tendencia por su duración y precio. Así eliges el tuyo.",
   [("Familia olfativa", "Los gourmand (Khamrah, Yara) son dulces; los acuáticos (Hawas) son frescos; los amaderados (Club de Nuit) son intensos."),
    ("Clima", "Con calor, mejor frescos o tropicales; los dulces e intensos lucen más de noche o en temporada de frío."),
    ("Concentración", "Casi todos son eau de parfum: duran más que un eau de toilette. Aplica poco."),
    ("Vendedor", "Compra a tiendas oficiales o vendedores con buena reputación para evitar imitaciones."),]),
 "perfumes-mas-vendidos": ("guia-perfumes-mas-vendidos.html", "Los perfumes más vendidos en México y cómo elegir",
   "Los perfumes con más opiniones en Mercado Libre México, y qué revisar para elegir el tuyo o el de un regalo.",
   [("Para quién es", "Hay perfumes para mujer, para hombre y sin género. Revisa la ficha si es para regalo."),
    ("Eau de toilette o eau de parfum", "El eau de parfum tiene más concentración y dura más; el eau de toilette es más ligero y fresco."),
    ("Tamaño", "Los frascos grandes (125 a 200 ml) cuestan menos por mililitro."),
    ("Opiniones", "Un perfume con miles de opiniones y 4.7 o más es una apuesta segura para regalar."),]),
 "perfumes-de-moda": ("guia-perfumes-de-moda.html", "Perfumes y body mists de moda: qué está en tendencia",
   "Las brumas de Sol de Janeiro y Victoria's Secret y los perfumes virales de redes. Lo que debes saber antes de comprar.",
   [("Body mist o perfume", "Las brumas son más ligeras y baratas, pero duran menos (unas 4 horas). Un perfume dura 8 horas o más."),
    ("Se puede reaplicar", "Las brumas se ponen en cabello y cuerpo y se reaplican durante el día."),
    ("Originalidad", "En marcas de diseñador, compra a tiendas oficiales: un precio demasiado bajo puede ser señal de imitación."),
    ("Aroma", "Vainilla y gourmand son dulces; florales y frutales son más frescos."),]),
 "maquillaje-y-cabello": ("guia-maquillaje-y-cabello.html", "Maquillaje y cuidado del cabello: lo más vendido",
   "Labiales que no se transfieren, bases para clima caluroso y lo básico para el cabello. Qué revisar en cada uno.",
   [("Tono", "En bases y labiales, revisa el tono exacto en la publicación antes de comprar."),
    ("Duración", "Los labiales mate de larga duración no se transfieren, pero pueden resecar: usa bálsamo antes."),
    ("Tipo de piel", "Las bases mate y los limpiadores en gel van mejor con piel mixta a grasa."),
    ("Calor", "Para cabello, un protector térmico evita el daño de la secadora y la plancha."),]),
 "electrodomesticos-hogar": ("guia-electrodomesticos.html", "Electrodomésticos más vendidos: cómo elegir",
   "Licuadoras, microondas, boilers y más. Lo que conviene revisar antes de comprar cada uno.",
   [("Potencia", "Más watts significa más fuerza (licuadora) o más rapidez (microondas), pero también más consumo."),
    ("Capacidad", "Elige según el tamaño de tu familia: una licuadora de 1.5 L alcanza para 4 personas."),
    ("Voltaje", "Revisa que sea de 127 V, el voltaje de las casas en México."),
    ("Instalación", "Un boiler de paso debe coincidir con tu tipo de gas (LP o natural)."),]),
 "mascotas-tendencia": ("guia-mascotas-tendencia.html", "Lo que está de moda para mascotas",
   "Camas, rascadores, areneros y accesorios que más se compran para perros y gatos.",
   [("Tamaño", "Revisa medidas y peso recomendado: una cama o pechera debe quedarle bien a tu mascota."),
    ("Limpieza", "Lo lavable e impermeable dura más y es más higiénico."),
    ("Rascadores", "Los gatos necesitan rascar: un rascador de sisal protege tus muebles."),
    ("Alimento", "Elige alimento según la edad y si tu gato vive dentro de casa. Consulta a tu veterinario si tiene necesidades especiales."),]),
 "insumos-para-negocios": ("guia-insumos-para-negocios.html", "Insumos para tu negocio de comida",
   "Lo básico para un negocio de comida o un comercio pequeño: cobrar con tarjeta, pesar, freír y servir.",
   [("Cobrar con tarjeta", "Una terminal te ayuda a no perder ventas. Revisa la comisión por venta antes de elegir."),
    ("Báscula", "Si vendes por kilo al público, revisa los requisitos de PROFECO para básculas comerciales."),
    ("Desechables", "Las charolas de cartón compostable son una alternativa al unicel."),
    ("Higiene", "Los guantes de nitrilo no tienen látex y son adecuados para manejar alimentos."),
    ("Compra por volumen", "Ingredientes en presentaciones grandes (harina de 10 kg, mayonesa de 1.2 kg) salen más baratos por kilo."),]),
 "salud-y-botiquin": ("guia-salud-y-botiquin.html", "Salud y botiquín: qué tener en casa",
   "Los aparatos y el botiquín básico que conviene tener en casa o en el negocio. No sustituyen la consulta médica.",
   [("Baumanómetro", "Los de brazo son más confiables que los de muñeca. Revisa que el brazalete sea de tu medida."),
    ("Termómetro", "Los infrarrojos de frente miden sin contacto en segundos; útiles con niños."),
    ("Oxímetro", "Mide la oxigenación y el pulso. Úsalo según las indicaciones de tu médico."),
    ("Botiquín", "Ten material de curación y revisa las caducidades cada seis meses. Protección Civil pide botiquín en negocios."),]),
 "accesorios-de-moda": ("guia-accesorios-de-moda.html", "Accesorios de moda: qué está en tendencia",
   "Lentes de sol, relojes retro, bolsas tote y joyería que combinan con todo.",
   [("Protección UV", "Unos lentes de sol deben tener protección UV o UV400. Los polarizados reducen reflejos al manejar."),
    ("Estilo retro", "Los relojes Casio vintage están de moda y son económicos."),
    ("Material", "Revisa si es piel genuina, piel recuperada o sintética; cambia la duración y el precio."),
    ("Talla", "En cinturones y anillos elige la talla correcta en la publicación."),]),
}

# Grupos nuevos para la página de regalos
REGALOS_NUEVOS = [
 ("Para quien juega videojuegos", "Consolas, controles y juegos que se regalan fácil.", ["nintendo-switch-2", "ps5-slim-1tb-astro-bot-gt7", "mario-kart-8-deluxe-switch", "control-dualsense-ps5-blanco"]),
 ("Para estrenar celular", "De económicos con mucha batería a los más nuevos de Samsung y Apple.", ["samsung-galaxy-a17-256gb", "xiaomi-poco-m7-256gb", "samsung-galaxy-s26-ultra-512gb", "apple-iphone-18-pro-max-256gb"]),
 ("Perfumes árabes", "Los perfumes de moda que duran todo el día.", ["lattafa-yara-edp-100", "lattafa-khamrah-edp-100", "afnan-9pm-edp-100", "armaf-odyssey-mandarin-sky-100"]),
 ("Body mists y brumas", "Detalles que siempre gustan.", ["victorias-secret-coconut-passion-250", "victorias-secret-bare-vanilla-shimmer-250", "ariana-grande-cloud-body-mist-236"]),
 ("Para ella: belleza", "Maquillaje y cuidado que se usan todos los días.", ["maybelline-superstay-matte-ink", "maybelline-teddy-tint", "revlon-secadora-frizz-iones-1875w", "loreal-elvive-oleo-extraordinario-100"]),
 ("Accesorios", "Lentes, relojes y bolsas que combinan con todo.", ["hawkers-one-black-dark", "casio-vintage-aq-230a", "bolsa-tote-negra-antirrobo", "lige-smartwatch-lavanda"]),
]

# ======================================================================
# Ampliación del catálogo (16 nov 2026): hogar y Navidad, tecnología, deportes, bebés y juguetes, autos y motos
ICONOS_NUEVOS.update({
 "arbol": '<path d="M32 6l12 16h-6l10 14h-7l11 14H12l11-14h-7l10-14h-6z"/><path d="M32 50v8"/>',
 "casa": '<path d="M8 30L32 10l24 20"/><path d="M14 26v28h36V26"/><path d="M27 54V40h10v14"/>',
 "bocina": '<rect x="16" y="6" width="32" height="52" rx="6"/><circle cx="32" cy="38" r="9"/><circle cx="32" cy="18" r="4"/>',
 "enchufe": '<path d="M24 8v12M40 8v12"/><path d="M18 20h28v10a14 14 0 0 1-28 0z"/><path d="M32 44v14"/>',
 "pesa": '<path d="M20 32h24"/><rect x="10" y="20" width="10" height="24" rx="2"/><rect x="44" y="20" width="10" height="24" rx="2"/><path d="M6 28v8M58 28v8"/>',
 "biberon": '<path d="M26 6h12l-2 8h-8z"/><path d="M24 14h16v4H24z"/><path d="M22 18h20v34a6 6 0 0 1-6 6h-8a6 6 0 0 1-6-6z"/><path d="M22 30h8M22 40h8"/>',
 "auto": '<path d="M8 40V30l6-12h36l6 12v10"/><path d="M8 40h48v8H8z"/><circle cx="18" cy="48" r="5"/><circle cx="46" cy="48" r="5"/><path d="M14 30h36"/>',
})

CATS += [
 dict(key="hogar", url="categoria-hogar-y-navidad.html", nombre="Hogar y Navidad", icono="arbol", og="regalos",
      subs=["decoracion-navidena", "hogar-y-organizacion"],
      desc="Árboles de Navidad, luces, mesas plegables para posadas, espejos con luz, sábanas y organizadores: lo más vendido para la casa en Mercado Libre México."),
 dict(key="compu", url="categoria-audio-tecnologia.html", nombre="Audio y tecnología", icono="bocina", og="electro",
      subs=["audio-y-streaming", "accesorios-de-tecnologia"],
      desc="Audífonos Xiaomi, Soundcore, JBL y Sony, Echo Dot, Roku, Starlink Mini, reguladores, power banks y soportes de TV."),
 dict(key="deportes", url="categoria-deportes-y-fitness.html", nombre="Deportes y fitness", icono="pesa", og="default",
      subs=["suplementos-deportivos", "ejercicio-y-aire-libre"],
      desc="Creatina, proteína, tenis, tapetes de yoga, step, mancuernas y casas de campaña: lo más vendido en deportes en Mercado Libre México."),
 dict(key="bebes", url="categoria-bebes-y-juguetes.html", nombre="Bebés y juguetes", icono="biberon", og="regalos",
      subs=["bebes", "juguetes"],
      desc="Toallitas, bañeras, cangureras y biberones, y los juguetes más vendidos para Navidad y Reyes: Barbie, LEGO, Mega Bloks, trampolines y montables."),
 dict(key="autos", url="categoria-autos-y-motos.html", nombre="Autos y motos", icono="auto", og="default",
      subs=["autos-y-motos"],
      desc="Arrancadores, compresores, cargadores de batería, focos LED, fundas para asientos y aceite: accesorios para tu auto o moto."),
]

CORTO.update({
 "arbol-navidad-solnow-180cm": "Árbol Solnow 1.8 m", "cortina-luces-led-300-3x3-2pz": "Cortina de luces 300 LED",
 "luces-navidad-laspang-62m-500led": "Luces Laspang 62 m", "mesa-plegable-180m-portafolio": "Mesa plegable 1.80 m",
 "espejo-led-touch-bano-vunesta": "Espejo LED Vunesta", "sabanas-matrimonial-cuory-3000-hilos": "Sábanas Cuory matrimonial",
 "recipientes-hermeticos-24-pz-raganet": "Recipientes 24 pz", "recipientes-vidrio-hermeticos-5-pz-raganet": "Recipientes de vidrio 5 pz",
 "ganchos-terciopelo-50-selectshop": "Ganchos SelectShop 50 pz",
 "xiaomi-redmi-buds-6-play": "Redmi Buds 6 Play", "anker-soundcore-p30i": "Soundcore P30i", "jbl-vibe-beam-2": "JBL Vibe Beam 2",
 "sony-wh-ch520": "Sony WH-CH520", "amazon-echo-dot-5": "Echo Dot 5ª gen", "roku-streaming-stick-3840": "Roku Streaming Stick",
 "starlink-mini": "Starlink Mini", "regulador-koblenz-rs-1410": "Koblenz RS-1410", "soporte-tv-articulado-14-55": "Soporte TV articulado",
 "mouse-inalambrico-silencioso-recargable": "Mouse silencioso recargable", "power-bank-1hora-20000mah": "Power bank 1Hora 20,000 mAh",
 "birdman-creatina-450g": "Creatina Birdman 450 g", "empower-whey-pro-2-2kg": "Empower Whey Pro 2.27 kg",
 "birdman-fitmingo-proteina-vegana-510g": "Birdman Fitmingo", "new-balance-530": "New Balance 530", "tapete-yoga-muuk-8mm": "Tapete Muuk 8 mm",
 "step-aerobics-raganet": "Step Raganet", "mancuernas-lawuto-15kg": "Mancuernas Lawuto 15 kg", "casa-campana-4-personas-raganet": "Casa de campaña 4 personas",
 "huggies-supreme-toallitas-12-pack": "Toallitas Huggies Supreme", "banera-plegable-bebe-raganet": "Bañera plegable",
 "cangurera-portabebe-raganet": "Cangurera Raganet", "biberon-evenflo-advanced-270ml": "Biberón Evenflo 270 ml",
 "barbie-casa-resbaladilla-jnt90": "Casa Barbie con resbaladilla", "lego-speed-champions-delorean-77256": "LEGO DeLorean 77256",
 "mega-bloks-60-piezas-dch55": "Mega Bloks 60 piezas", "pizarron-blanco-magnetico-90x60": "Pizarrón magnético 90 × 60",
 "trampolin-infantil-140cm-raganet": "Trampolín 1.40 m", "montable-electrico-buggy-control-remoto": "Montable buggy 12 V",
 "arrancador-energyark-compresor": "Arrancador EnergyArk", "compresor-aire-inalambrico-bupmova": "Compresor Bupmova",
 "cargador-bateria-12v-brpom-ml163": "Cargador BRPOM 12 V", "focos-led-punkzz-h4": "Focos LED PUNKZZ",
 "fundas-asientos-auto-9-piezas": "Fundas para asientos", "castrol-edge-5w30-4-73l": "Castrol Edge 5W-30",
})

VS_NUEVOS += [
 ("cortina-luces-led-300-3x3-2pz", "luces-navidad-laspang-62m-500led"),
 ("recipientes-hermeticos-24-pz-raganet", "recipientes-vidrio-hermeticos-5-pz-raganet"),
 ("xiaomi-redmi-buds-6-play", "anker-soundcore-p30i"), ("anker-soundcore-p30i", "jbl-vibe-beam-2"),
 ("amazon-echo-dot-5", "roku-streaming-stick-3840"),
 ("arrancador-energyark-compresor", "compresor-aire-inalambrico-bupmova"),
 ("empower-whey-pro-2-2kg", "birdman-fitmingo-proteina-vegana-510g"),
 ("lego-speed-champions-delorean-77256", "mega-bloks-60-piezas-dch55"),
]

GUIAS_NUEVAS.update({
 "decoracion-navidena": ("guia-decoracion-navidena.html", "Navidad y posadas: qué comprar para decorar",
   "Árbol, luces y mesa extra: lo básico para decorar y recibir visitas en diciembre sin gastar de más.",
   [("Altura del árbol", "Mide del piso al techo y deja unos 20 cm libres para la estrella. Para salas normales, 1.8 m es lo más común."),
    ("Luces de interior o exterior", "Para el patio o la fachada busca protección IP44 o mayor. Las luces USB son para interior."),
    ("Color de la luz", "Blanca fría se ve moderna; cálida se ve acogedora. Revisa cuál eliges antes de pagar."),
    ("Mesa y sillas", "Una mesa plegable de 1.80 m sienta a 8 personas y se guarda en poco espacio."),
    ("Seguridad", "No conectes muchas series en un solo contacto y apaga las luces al dormir.")]),
 "hogar-y-organizacion": ("guia-hogar-y-organizacion.html", "Hogar y organización: mejoras baratas para tu casa",
   "Espejos con luz, sábanas, recipientes y ganchos: cosas pequeñas que cambian el día a día.",
   [("Medidas", "Mide el espacio, el colchón o el clóset antes de comprar."),
    ("Material", "Vidrio para recalentar comida; plástico para ligereza. Revisa la ficha técnica, no solo el título."),
    ("Opiniones", "En artículos para el hogar, miles de opiniones con 4.7 o más son buena señal."),
    ("Instalación", "Los espejos con luz necesitan un enchufe cerca.")]),
 "audio-y-streaming": ("guia-audio-y-streaming.html", "Audífonos, bocinas y streaming: cómo elegir",
   "Qué revisar en audífonos inalámbricos, bocinas inteligentes y dispositivos para ver series en la tele.",
   [("Cancelación de ruido", "La cancelación activa (ANC) reduce el ruido del camión o la oficina. La \"reducción de ruido en llamadas\" no es lo mismo."),
    ("Batería", "Revisa las horas con el estuche y sin el estuche."),
    ("In-ear o diadema", "In-ear para salir y hacer ejercicio; diadema para estar sentado muchas horas."),
    ("Streaming", "Un Roku convierte una TV con HDMI en Smart TV. Las suscripciones se pagan aparte."),
    ("Asistente de voz", "Echo Dot funciona con Alexa en español y necesita Wi-Fi.")]),
 "accesorios-de-tecnologia": ("guia-accesorios-de-tecnologia.html", "Accesorios de tecnología que sí valen la pena",
   "Regulador, power bank, soporte de TV y más: lo que protege y hace más útiles tus aparatos.",
   [("Regulador o no-break", "Un regulador protege de variaciones de voltaje; si se va la luz, solo un no-break mantiene el equipo encendido."),
    ("Capacidad de la power bank", "20,000 mAh alcanzan para varias cargas de celular. Más capacidad, más peso."),
    ("Soporte de TV", "Revisa el tamaño de pantalla, el peso máximo y el patrón VESA."),
    ("Internet satelital", "Starlink cobra el equipo y un plan mensual aparte. Confirma la cobertura antes.")]),
 "suplementos-deportivos": ("guia-suplementos-deportivos.html", "Creatina y proteína: qué revisar antes de comprar",
   "Información básica para comparar suplementos. No sustituye la recomendación de un médico o nutriólogo.",
   [("Tipo", "La creatina monohidratada es la más estudiada. La proteína whey viene de la leche; la vegetal no tiene lactosa."),
    ("Porciones", "Divide el precio entre las porciones para comparar de verdad."),
    ("Tabla nutricional", "Revisa cuántos gramos de proteína trae cada porción."),
    ("Vendedor", "Compra en la tienda oficial o en vendedores con buena reputación."),
    ("Salud", "Si tienes algún padecimiento o tomas medicamentos, consulta a tu médico antes.")]),
 "ejercicio-y-aire-libre": ("guia-ejercicio-y-aire-libre.html", "Ejercicio en casa y aire libre: lo básico",
   "Tapete, step, mancuernas, tenis y casa de campaña para empezar sin gastar mucho.",
   [("Espacio", "Con 2 × 1 m puedes usar tapete, step y mancuernas."),
    ("Grosor del tapete", "6 a 8 mm protegen las rodillas en pisos duros."),
    ("Peso de las mancuernas", "Las ajustables crecen contigo; empieza ligero."),
    ("Talla de tenis", "Revisa la tabla de tallas de la publicación y las opiniones sobre la horma."),
    ("Campismo", "Revisa si la casa de campaña es impermeable y si incluye mosquitero.")]),
 "bebes": ("guia-bebes.html", "Básicos para bebé: qué revisar",
   "Toallitas, bañera, cangurera y biberón: lo que más compran las familias en Mercado Libre.",
   [("Edad y peso", "Revisa la edad y el peso que indica cada producto."),
    ("Materiales", "Busca biberones libres de BPA y toallitas sin alcohol ni fragancia para piel sensible."),
    ("Seguridad", "Nunca dejes al bebé solo en la bañera."),
    ("Comprar por paquete", "En toallitas y pañales, compara el precio por pieza.")]),
 "juguetes": ("guia-juguetes.html", "Juguetes para Navidad y Reyes: cómo elegir",
   "Los juguetes más vendidos por edad, y qué revisar para no fallar con el regalo.",
   [("Edad recomendada", "Respeta la edad de la caja: las piezas pequeñas no son para menores de 3 años."),
    ("Espacio", "Casas de muñecas, trampolines y montables ocupan mucho lugar."),
    ("Pilas y baterías", "Revisa si incluye batería y cargador."),
    ("Compra con tiempo", "Para el 24 de diciembre o el 6 de enero, pide con anticipación."),
    ("Originales", "Compra LEGO, Barbie y Mega Bloks en la tienda oficial o en vendedores con buena reputación.")]),
 "autos-y-motos": ("guia-autos-y-motos.html", "Accesorios para auto y moto: lo que conviene traer",
   "Arrancador, compresor, cargador y más para no quedarte tirado en el camino.",
   [("Compatibilidad", "Confirma el voltaje (12 V), la medida de foco o el aceite que pide el manual de tu vehículo."),
    ("Emergencias", "Un arrancador portátil te saca de apuros sin depender de otro auto."),
    ("Presión de llantas", "Revísala cada mes; un compresor con paro automático lo hace fácil."),
    ("Instalación", "Los focos LED deben quedar bien alineados para no deslumbrar.")]),
})

REGALOS_NUEVOS += [
 ("Para niñas y niños", "Los juguetes más vendidos para Navidad y Reyes.", ["barbie-casa-resbaladilla-jnt90", "lego-speed-champions-delorean-77256", "montable-electrico-buggy-control-remoto", "mega-bloks-60-piezas-dch55"]),
 ("Tecnología que se regala fácil", "Audífonos, bocina con Alexa y streaming.", ["xiaomi-redmi-buds-6-play", "anker-soundcore-p30i", "amazon-echo-dot-5", "roku-streaming-stick-3840"]),
 ("Para quien entrena", "Suplementos, tenis y equipo para hacer ejercicio.", ["birdman-creatina-450g", "new-balance-530", "mancuernas-lawuto-15kg", "tapete-yoga-muuk-8mm"]),
 ("Para el auto", "Regalos útiles para quien maneja.", ["arrancador-energyark-compresor", "compresor-aire-inalambrico-bupmova", "power-bank-1hora-20000mah", "fundas-asientos-auto-9-piezas"]),
]

# ---------------------------------------------------------------- Computadoras y laptops (25 nov 2026)
ICONOS_NUEVOS.update({
 "laptop": '<rect x="12" y="12" width="40" height="28" rx="3"/><path d="M4 48h56l-4 6H8z"/><path d="M26 48h12"/>',
 "monitor": '<rect x="6" y="8" width="52" height="34" rx="3"/><path d="M26 42l-3 10h18l-3-10"/><path d="M18 54h28"/>',
})

CATS += [
 dict(key="computadoras", url="categoria-computadoras-y-laptops.html", nombre="Computadoras y laptops", icono="laptop", og="electro",
      subs=["laptops", "computadoras-de-escritorio"],
      desc="Las laptops y computadoras más vendidas en Mercado Libre México: HP, Lenovo, MacBook, laptops gamer, All in One y Mac mini, con su procesador, RAM y pantalla."),
]

CORTO.update({
 "hp-245-g9-ryzen3-16gb-512gb": "HP 245 G9", "hp-255-g10-ryzen3-8gb-512gb": "HP 255 G10",
 "hp-14-dq6015dx-n150-4gb-128gb": "HP 14 (N150)", "lenovo-ideapad-slim-3-14-oled-core3-8gb-512gb": "IdeaPad Slim 3 OLED",
 "apple-macbook-neo-13-a18-pro-256gb": "MacBook Neo", "hp-victus-15-i5-13420h-rtx3050": "HP Victus RTX 3050",
 "lenovo-loq-15-ryzen7-rtx4050-16gb": "Lenovo LOQ RTX 4050",
 "akioek-all-in-one-19-i5-8gb-256gb": "All in One AKIOEK 19\"", "all-in-one-24-curva-i5-16gb-512gb": "All in One 24\" curva",
 "xtreme-pc-gaming-ryzen5-16gb-1tb-monitor": "Xtreme PC Ryzen 5", "lenovo-ideacentre-a100-i3-n305-8gb-512gb": "Lenovo IdeaCentre A100",
 "apple-mac-mini-m6-16gb-512gb": "Mac mini M6",
})

VS_NUEVOS += [
 ("hp-245-g9-ryzen3-16gb-512gb", "hp-255-g10-ryzen3-8gb-512gb"),
 ("hp-14-dq6015dx-n150-4gb-128gb", "hp-245-g9-ryzen3-16gb-512gb"),
 ("lenovo-ideapad-slim-3-14-oled-core3-8gb-512gb", "apple-macbook-neo-13-a18-pro-256gb"),
 ("hp-victus-15-i5-13420h-rtx3050", "lenovo-loq-15-ryzen7-rtx4050-16gb"),
 ("all-in-one-24-curva-i5-16gb-512gb", "lenovo-ideacentre-a100-i3-n305-8gb-512gb"),
 ("akioek-all-in-one-19-i5-8gb-256gb", "all-in-one-24-curva-i5-16gb-512gb"),
]

GUIAS_NUEVAS.update({
 "laptops": ("guia-laptops.html", "Cómo elegir una laptop en 2026",
   "Cinco cosas que revisar antes de pagar, para que la laptop te dure varios años y no pagues de más.",
   [("RAM", "8 GB alcanzan para escuela y oficina; 16 GB hacen que todo vaya fluido con muchas pestañas y programas. 4 GB se quedan cortos."),
    ("Almacenamiento", "Busca SSD de 512 GB: arranca rápido y tiene espacio. 128 o 256 GB se llenan pronto."),
    ("Procesador", "Ryzen 3, Core 3 o Core i3 son para lo básico; Ryzen 5/7 o Core i5/i7 dan más años de uso. Intel N150 es de gama de entrada."),
    ("Pantalla", "Full HD (1920 × 1080) o más se ve nítida; HD (1366 × 768) se ve menos definida. Para jugar, 144 Hz se siente más fluido."),
    ("Juegos y edición", "Solo las laptops con tarjeta NVIDIA RTX (3050, 4050) corren juegos recientes. Los gráficos integrados son para juegos ligeros.")]),
 "computadoras-de-escritorio": ("guia-computadoras-de-escritorio.html", "All in One, torre o mini PC: cuál te conviene",
   "Qué revisar antes de comprar una computadora de escritorio para la casa, la escuela o el negocio.",
   [("All in One", "Pantalla y computadora en una pieza: ocupa poco y se instala fácil, pero casi no se puede mejorar después."),
    ("Torre", "Ocupa más espacio, pero puedes agregar RAM, disco o tarjeta de video con el tiempo."),
    ("Mini PC", "Muy compacta; casi siempre se vende sin monitor, teclado ni mouse. Súmalos al presupuesto."),
    ("Año del procesador", "Algunos equipos baratos usan procesadores de hace más de 10 años (por ejemplo i5-3470 o i5-3320M). Sirven para oficina básica, pero son lentos para programas actuales."),
    ("Sistema operativo", "Revisa que traiga Windows 11. Windows 10 ya no recibe actualizaciones de seguridad gratuitas.")]),
})

REGALOS_NUEVOS += [
 ("Para estudiar y trabajar", "Laptops y computadoras más vendidas para la escuela, la oficina o jugar.",
  ["hp-245-g9-ryzen3-16gb-512gb", "apple-macbook-neo-13-a18-pro-256gb", "hp-victus-15-i5-13420h-rtx3050", "lenovo-ideacentre-a100-i3-n305-8gb-512gb"]),
]

# ---------------------------------------------------------------- Moda más vendida (30 nov 2026)
ICONOS_NUEVOS.update({
 "sudadera": '<path d="M24 10l-14 8 4 14 6-3v25h24V29l6 3 4-14-14-8"/><path d="M24 10c2 6 14 6 16 0"/><path d="M26 40h12v8H26z"/>',
 "tenis": '<path d="M6 40c0-6 2-14 6-20l10 4c4 6 10 8 18 9l14 3c3 1 4 3 4 6v4H6z"/><path d="M6 46h52"/><path d="M24 28l3-3M28 31l3-3"/>',
 "mochila": '<rect x="14" y="18" width="36" height="38" rx="8"/><path d="M24 18v-4a8 8 0 0 1 16 0v4"/><path d="M22 36h20v10H22z"/>',
})

for _c in CATS:
    if _c["key"] == "moda":
        _c["subs"] = ["ropa-de-invierno", "ropa-deportiva", "calzado", "bolsas-y-mochilas"] + _c["subs"]
        _c["desc"] = ("La ropa, el calzado y las bolsas más vendidos en Mercado Libre México: sudaderas, chamarras, pants, tenis, "
                      "botas, mochilas, lentes y relojes, con su calificación y opiniones reales.")

CORTO.update({
 "sudadera-termica-forro-polar-hombre": "Sudadera forro polar", "sudadera-hoodie-hombre-con-cierre": "Sudadera con cierre",
 "sudadera-hoodie-hombre-canguro": "Sudadera canguro", "chamarra-nino-capitonada-forro-termico": "Chamarra de niño",
 "pants-jogger-deportivo-slim-fit": "Pants jogger",
 "leggings-deportivos-mujer-licra-vetega": "Leggings VETEGA", "conjunto-deportivo-mujer-yoga-secado-rapido": "Conjunto de yoga",
 "calcetines-cortos-unisex-12-pares": "Calcetines 12 pares", "tenis-sneakers-dama-confort-memory-foam": "Tenis memory foam",
 "botines-mujer-plataforma-afelpados-getac": "Botines afelpados", "sandalia-pantufla-eva-plataforma": "Pantufla EVA",
 "zuecos-corcho-pana-getac": "Zuecos de corcho", "mochila-viaje-mujer-taygeer-avion": "Mochila de viaje",
 "adidas-mochila-classic-is7041": "Mochila adidas", "lonchera-termica-10l": "Lonchera térmica",
 "perry-ellis-cartera-piel-harry": "Cartera Perry Ellis",
})

VS_NUEVOS += [
 ("sudadera-termica-forro-polar-hombre", "sudadera-hoodie-hombre-con-cierre"),
 ("sudadera-hoodie-hombre-canguro", "sudadera-hoodie-hombre-con-cierre"),
 ("leggings-deportivos-mujer-licra-vetega", "conjunto-deportivo-mujer-yoga-secado-rapido"),
 ("tenis-sneakers-dama-confort-memory-foam", "botines-mujer-plataforma-afelpados-getac"),
 ("sandalia-pantufla-eva-plataforma", "zuecos-corcho-pana-getac"),
 ("mochila-viaje-mujer-taygeer-avion", "adidas-mochila-classic-is7041"),
]

_GT = ("Tallas", "Mide una prenda que te quede bien y compárala con la tabla de tallas de la publicación; en ropa económica las tallas suelen ser chicas.")
GUIAS_NUEVAS.update({
 "ropa-de-invierno": ("guia-ropa-de-invierno.html", "Cómo elegir sudadera o chamarra para el frío",
   "Qué revisar antes de comprar ropa de invierno barata en Mercado Libre para que sí abrigue.",
   [("Afelpada o no", "Las prendas afelpadas por dentro abrigan mucho más que las de tela lisa."),
    ("Repelente no es impermeable", "\"Superficie repelente\" aguanta una llovizna, no un aguacero."), _GT,
    ("Colores", "Las fotos pueden variar un poco de tono; lee las opiniones con fotos de compradores."),
    ("Opiniones", "Prefiere productos con muchas opiniones y 4.5 estrellas o más.")]),
 "ropa-deportiva": ("guia-ropa-deportiva.html", "Ropa deportiva barata que sí vale la pena",
   "Pants, leggings, conjuntos y calcetines: en qué fijarte para no comprar dos veces.",
   [("Tela", "Busca licra o telas transpirables y de secado rápido para entrenar."), _GT,
    ("Calificación", "Con miles de opiniones, 4.5 o más es buena señal; con 4.4 lee las quejas sobre tallas."),
    ("Paquetes", "En calcetines y básicos, los paquetes salen más baratos por pieza."),
    ("Colores", "Si compras varios, combina colores neutros: negro, gris y azul marino.")]),
 "calzado": ("guia-calzado.html", "Cómo elegir tenis, botas o sandalias en línea",
   "Cinco consejos para acertar con la talla y la comodidad al comprar calzado sin probártelo.",
   [("Mide tu pie", "Mide del talón a la punta del dedo más largo, en centímetros, y compáralo con la tabla de la publicación."),
    ("Suela", "Para caminar mucho, busca suela antiderrapante y plantilla acolchada o memory foam."),
    ("Material", "El calzado sintético no se estira como la piel: si dudas entre dos tallas, elige la grande."),
    ("Garantía", "Revisa si la publicación ofrece garantía y devolución gratis."),
    ("Uso", "Las pantuflas de EVA son para casa; para caminar en la calle, mejor tenis o botas.")]),
 "bolsas-y-mochilas": ("guia-mochilas-y-bolsas.html", "Mochilas, loncheras y carteras: qué revisar",
   "Medidas, materiales y detalles que conviene confirmar antes de comprar.",
   [("Medidas", "Confirma las medidas en centímetros: a veces el título y la descripción no coinciden."),
    ("Avión", "Para equipaje de mano, revisa las medidas que permite tu aerolínea."),
    ("Laptop", "Si es para laptop, busca compartimento acolchado y compara con el tamaño de tu equipo."),
    ("Material", "Oxford 600D y forro impermeable aguantan mejor el uso diario."),
    ("Originales", "En marcas como adidas, compra en publicaciones de catálogo o tiendas oficiales.")]),
})

REGALOS_NUEVOS += [
 ("Moda para el frío", "Lo más vendido en ropa de invierno y calzado para regalar esta Navidad.",
  ["sudadera-termica-forro-polar-hombre", "chamarra-nino-capitonada-forro-termico", "botines-mujer-plataforma-afelpados-getac", "tenis-sneakers-dama-confort-memory-foam"]),
]

# Grupos del 9 dic 2026 (productos nuevos que reemplazaron a los que ya no existen)
REGALOS_NUEVOS += [
 ("Regalos para él", "Reloj, perfume y cartera con miles de opiniones.", ["casio-ae-1200whd-world-time", "jean-paul-gaultier-le-male-elixir-125", "perry-ellis-cartera-piel-harry"]),
 ("Regalos para ella", "Body mist y calzado de los más vendidos.", ["victorias-secret-coconut-passion-250", "botines-mujer-plataforma-afelpados-getac", "zuecos-corcho-pana-getac"]),
 ("Para la casa y tu mascota", "Luces, orden en el clóset y paseos con tu mascota.", ["luces-navidad-laspang-62m-500led", "ganchos-terciopelo-50-selectshop", "pechera-mr-wuff-malla-con-correa"]),
 ("Regalos para toda la familia", "Para el gamer, la escuela y el botiquín.", ["ps5-slim-1tb-astro-bot-gt7", "adidas-mochila-classic-is7041", "sonolife-oximetro-dedo-a12"]),
]

# ======================================================================
# Ampliación del 15 dic 2026 (nuevos/i_ampliacion.py): extractores de jugo, tablets, pantallas,
# relojes inteligentes y novedades en celulares, videojuegos, audio, perfumes, juguetes, bebés, mascotas y moda
ICONOS_NUEVOS.update({
 "jugo": '<path d="M18 14h28l-4 42H22z"/><path d="M20 26h24"/><path d="M38 14l6-8"/><circle cx="30" cy="38" r="3"/><circle cx="36" cy="46" r="2"/>',
 "tablet": '<rect x="12" y="6" width="40" height="52" rx="5"/><path d="M28 52h8"/>',
 "tele": '<rect x="6" y="12" width="52" height="34" rx="3"/><path d="M24 56h16M32 46v10"/>',
})
for _c in CATS:
    if _c["key"] == "electro":
        _c["subs"] = ["extractores-de-jugo"] + [s for s in _c["subs"] if s != "extractores-de-jugo"]
        _c["desc"] = "Extractores de jugo, licuadoras, microondas, boilers, freidoras de aire y audífonos: los electrodomésticos que más se compran en México."
    if _c["key"] == "tecno":
        _c["subs"] = _c["subs"] + ["pantallas-smart-tv"]
        _c["nombre"] = "Celulares, pantallas y videojuegos"
        _c["desc"] = "Los celulares, pantallas Smart TV y videojuegos más vendidos en Mercado Libre México: Samsung, Motorola, iPhone, Roku, LG, TCL, Nintendo, PS5 y Xbox."
    if _c["key"] == "computadoras":
        _c["subs"] = _c["subs"] + ["tablets"]
        _c["nombre"] = "Computadoras, laptops y tablets"
        _c["desc"] = "Las laptops, computadoras y tablets más vendidas en Mercado Libre México: HP, Lenovo, MacBook, iPad, Galaxy Tab y Redmi Pad."
    if _c["key"] == "compu":
        _c["subs"] = _c["subs"] + ["relojes-inteligentes"]
        _c["desc"] = "Audífonos, relojes inteligentes, Echo Dot, Roku, Starlink Mini, reguladores, power banks y soportes de TV."

CORTO.update({
 "sokany-sk-4000-extractor-800w": "Sokany SK-4000", "hamilton-beach-67608z-big-mouth": "Hamilton Beach Big Mouth",
 "xinest-je2106-extractor-1200w": "XINEST 1200 W", "trench-extractor-800w-1-6l": "Trench 800 W", "sangkee-jc2-extractor-1000w": "SANGKEE 1000 W",
 "shtark-shtej500-extractor-1000w": "SHTARK 1000 W", "t-fal-power-press-exprimidor-1l": "T-fal Power Press", "t-fal-turbo-press-zp520dmx": "T-fal Turbo Press",
 "apple-ipad-11-a16-128gb-plata": "iPad 11 (A16)", "samsung-galaxy-tab-s10-lite-128gb": "Galaxy Tab S10 Lite", "samsung-galaxy-tab-s10-fe-128gb": "Galaxy Tab S10 FE",
 "xiaomi-redmi-pad-2-8gb-256gb": "Redmi Pad 2 (256 GB)", "xiaomi-redmi-pad-2-4gb-128gb": "Redmi Pad 2 (128 GB)", "samsung-galaxy-tab-a11-plus-256gb": "Galaxy Tab A11+",
 "aiwa-roku-55-qled-4k-aw55rkq": "Aiwa Roku 55\"", "hisense-55qd5sr-hi-qled-roku": "Hisense 55\" Roku", "samsung-55-mini-led-m70haf-2026": "Samsung 55\" Mini LED",
 "tcl-55qm6k-qd-mini-led": "TCL QM6K 55\"", "lg-55-nano-4k-55nu855bpsa": "LG Nano 55\"", "lg-32-smart-tv-hd-32lb660bpsb": "LG 32\"",
 "samsung-galaxy-a57-5g-256gb": "Galaxy A57", "samsung-galaxy-a37-5g-256gb": "Galaxy A37", "motorola-edge-60-pro-512gb": "Motorola Edge 60 Pro",
 "oppo-reno14-f-5g-256gb": "Oppo Reno14 F", "nintendo-switch-oled-mario-wonder": "Switch OLED + Mario Wonder", "gamesir-g7-pro-xbox-pc": "GameSir G7 Pro",
 "sony-wf-c510-negro": "Sony WF-C510", "huawei-watch-fit-3-negro": "Huawei Watch Fit 3", "xiaomi-redmi-watch-5-active": "Redmi Watch 5 Active",
 "amazfit-bip-6-46mm": "Amazfit Bip 6", "samsung-galaxy-watch9-44mm-plata": "Galaxy Watch9", "apple-watch-series-10-46mm-gps": "Apple Watch Series 10",
 "rasasi-hawas-ice-edp-100": "Rasasi Hawas Ice", "rasasi-hawas-kobra-edp-100": "Rasasi Hawas Kobra", "armaf-odyssey-candee-edp-100": "Odyssey Candee",
 "lbel-bleu-intense-night-100": "L'Bel Bleu Intense Night", "lego-harry-potter-ford-anglia-76424": "LEGO Ford Anglia", "lego-speed-champions-rayo-mcqueen-77255": "LEGO Rayo McQueen",
 "play-doh-licuadora-batidos": "Play-Doh licuadora", "lego-minecraft-steve-taiga-21583": "LEGO Minecraft Taiga", "gimnasio-bebe-tortuga-raganet-bb008": "Gimnasio tortuga",
 "silla-periquera-amulay-milo-3en1": "Periquera Amulay Milo", "minino-plus-gato-adulto-1-3kg": "Minino Plus 1.3 kg", "whiskas-humedo-multisabor-24": "Whiskas 24 sobres",
 "ganador-premium-cachorro-4kg": "Ganador Cachorro 4 kg", "pijama-familiar-navidena-reno": "Pijama navideña", "sudadera-cobija-hoodie-afelpada-4pz": "Sudadera cobija",
})

VS_NUEVOS += [
 ("sokany-sk-4000-extractor-800w", "hamilton-beach-67608z-big-mouth"),
 ("xinest-je2106-extractor-1200w", "sangkee-jc2-extractor-1000w"),
 ("t-fal-power-press-exprimidor-1l", "t-fal-turbo-press-zp520dmx"),
 ("apple-ipad-11-a16-128gb-plata", "samsung-galaxy-tab-s10-lite-128gb"),
 ("xiaomi-redmi-pad-2-8gb-256gb", "samsung-galaxy-tab-a11-plus-256gb"),
 ("aiwa-roku-55-qled-4k-aw55rkq", "hisense-55qd5sr-hi-qled-roku"),
 ("samsung-55-mini-led-m70haf-2026", "tcl-55qm6k-qd-mini-led"),
 ("samsung-galaxy-a57-5g-256gb", "samsung-galaxy-a37-5g-256gb"),
 ("huawei-watch-fit-3-negro", "xiaomi-redmi-watch-5-active"),
 ("samsung-galaxy-watch9-44mm-plata", "apple-watch-series-10-46mm-gps"),
 ("rasasi-hawas-ice-edp-100", "rasasi-hawas-kobra-edp-100"),
]

GUIAS_NUEVAS.update({
 "extractores-de-jugo": ("guia-extractores-de-jugo.html", "Extractor de jugos o exprimidor: cuál te conviene",
   "Qué revisar antes de comprar para hacer jugo en casa sin batallar.",
   [("Extractor o exprimidor", "El extractor sirve para frutas y verduras (zanahoria, betabel, apio, manzana). El exprimidor solo sirve para cítricos: naranja, limón y toronja."),
    ("Boca de entrada", "Con boca de 7.5 a 8 cm metes la manzana casi entera; con 6.5 cm hay que cortar más."),
    ("Potencia", "800 W alcanzan para uso diario; 1,000 a 1,200 W rinden mejor con verduras duras."),
    ("Capacidad", "Una jarra de 500 ml da para una o dos personas; para la familia busca 1.5 a 2 L."),
    ("Limpieza", "Busca partes aptas para lavavajillas y un cepillo para el filtro; lava el filtro en cuanto termines.")]),
 "tablets": ("guia-tablets.html", "Cómo elegir una tablet en 2026",
   "Cinco cosas que revisar para que la tablet te sirva para la escuela, el trabajo o las series.",
   [("Almacenamiento", "128 GB alcanzan para escuela y series; con 256 GB o una ranura microSD no te quedas sin espacio."),
    ("RAM", "4 GB es lo mínimo; con 6 u 8 GB las apps abren más rápido y dura más años."),
    ("Lápiz", "Si vas a tomar apuntes o dibujar, la Galaxy Tab S10 Lite incluye S Pen; en el iPad el lápiz se compra aparte."),
    ("Pantalla", "11 pulgadas es un buen tamaño para ver series y leer. 90 Hz o más se siente más fluido."),
    ("iPad o Android", "Si tienes iPhone, el iPad se lleva mejor con él. Si tienes Android, Samsung y Xiaomi son buenas opciones.")]),
 "pantallas-smart-tv": ("guia-pantallas-smart-tv.html", "Cómo elegir pantalla o Smart TV en 2026",
   "Tamaño, tecnología y sistema: lo que hay que revisar antes de comprar una pantalla.",
   [("Tamaño", "Para una sala normal, 55 pulgadas es el tamaño más vendido. Para recámara o cocina, 32 pulgadas."),
    ("Resolución", "En 50 pulgadas o más, busca 4K. Las de 32\" suelen ser HD: se ven bien de cerca, pero menos nítidas."),
    ("Tecnología", "LED es la básica; QLED da colores más vivos; Mini LED da más brillo y mejores negros."),
    ("Sistema", "Roku es el más sencillo; Google TV tiene todas las apps; webOS (LG) y Tizen (Samsung) son rápidos."),
    ("Conexiones", "Cuenta cuántos aparatos vas a conectar (consola, barra de sonido, decodificador): algunas traen solo 2 HDMI.")]),
 "relojes-inteligentes": ("guia-relojes-inteligentes.html", "Cómo elegir un reloj inteligente",
   "Lo que conviene revisar para que el smartwatch te sirva y funcione con tu celular.",
   [("Tu celular", "El Apple Watch solo funciona con iPhone. Los Galaxy Watch funcionan mejor con celulares Samsung. Huawei, Xiaomi y Amazfit funcionan con Android y iPhone."),
    ("GPS", "Si corres o caminas sin el celular, busca GPS integrado."),
    ("Batería", "Los relojes sencillos duran de 7 a 14 días; los más completos (Apple, Samsung) hay que cargarlos casi diario."),
    ("Agua", "5 ATM (50 m) aguanta lluvia, lavado de manos y alberca."),
    ("Pagos", "Para pagar con el reloj necesitas NFC; muchos relojes baratos no lo tienen.")]),
})

REGALOS_NUEVOS += [
 ("Regalos de Reyes", "LEGO, Play-Doh y Nintendo: lo más vendido en juguetes para el 6 de enero.",
  ["lego-harry-potter-ford-anglia-76424", "lego-speed-champions-rayo-mcqueen-77255", "play-doh-licuadora-batidos", "nintendo-switch-oled-mario-wonder"]),
 ("Tecnología para regalar", "Tablets, relojes inteligentes y audífonos con miles de opiniones.",
  ["xiaomi-redmi-pad-2-8gb-256gb", "huawei-watch-fit-3-negro", "sony-wf-c510-negro", "samsung-galaxy-a37-5g-256gb"]),
 ("Para la cocina", "Extractores y exprimidores más vendidos para empezar el año con jugos naturales.",
  ["sokany-sk-4000-extractor-800w", "hamilton-beach-67608z-big-mouth", "t-fal-power-press-exprimidor-1l"]),
]

# Productos pedidos (17 dic 2026, nuevos/j_pedidos.py)
CORTO.update({"reimay-peluches-my-hero-academia-3pz": "Peluches My Hero Academia",
 "sktto-crema-acido-tranexamico-niacinamida-50ml": "Crema SKTTO tranexámico",
 "ingrid-protector-termico-300ml": "Ingrid protector térmico"})
