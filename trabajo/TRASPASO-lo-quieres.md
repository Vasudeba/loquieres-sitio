# TRASPASO: Lo quieres (Mercado Libre) — leer primero

Documento de traspaso del 18 de diciembre de 2026. A partir de hoy el proyecto "Lo quieres" se trabaja en el proyecto de Claude **"Lo quieres-mercado libre"** (antes estaba dentro de "Varias ideas en una").

## Reglas de trabajo de Vasudeba (obligatorias en este proyecto)
1. Toda la información, siempre en español.
2. Automatizar todos los procesos. Claude tiene acceso a sus redes, a Google, a sus correos, a Metricool y a los programas para programar publicaciones: usarlos.
3. Ella no es programadora ni informática. Minimizar al máximo el trabajo técnico; su papel es solo de relaciones públicas y aportar ideas.
4. Estar siempre atento a lo que necesita la página, publicar videos e infografías cada semana e informar periódicamente a los seguidores de TikTok e Instagram de los beneficios de usar la página para comprar con información actualizada y precisa.
5. Cuando ella tenga que iniciar sesión en algún sitio, darle siempre el enlace directo.

Reglas de seguridad que siguen vigentes: nunca pedir ni usar contraseñas (solo sesiones abiertas); no completar CAPTCHAs; no comprar créditos ni planes; no pagar "Get verified" de X; no borrar el perfil personal de Facebook "Isaac DE LA Parra Martínez"; no inventar precios; imágenes sin precios; aviso de afiliados siempre; datos fiscales los teclea ella; publicar el sitio (push) necesita su sí explícito en el chat; X en pausa por decisión de ella.

## Lo que se sabe de ella para este proyecto
- El nombre se escribe "Lo quieres" (dos palabras, L mayúscula); solo la dirección va junta: loquieres.netlify.app.
- Slogan: "No la riegues... Antes de comprar, compara con información verificada, y atínale a la primera... ¡Con Lo quieres, realmente compras... lo que buscas!"
- No puede pagar hosting ni dominio: Netlify gratis + GitHub (Vasudeba/loquieres-sitio).
- Orden de redes que eligió: Instagram, TikTok, (X en pausa), Facebook; además Pinterest y YouTube.
- Quiere entrar a TikTok Shop como afiliada sin dejar Mercado Libre Afiliados. **TikTok ya tiene 1,304 seguidores (18 dic): ya pasa de los 1,000 que se pedían; revisar si ya es apta.**
- 15 dic: pidió revisar cada semana lo más nuevo, lo más solicitado y lo más vendido en todas las áreas e integrarlo al sitio, videos y fichas.
- 18 dic: quiere que la gente proponga productos que no están en la página, dentro de la misma página (sección «Propónlo» al final de todas las páginas, loquieres.netlify.app/#propon), para integrarlos con ficha, características, opiniones, precio y comparativa.

## Dónde está el trabajo técnico
- Sitio publicado: GitHub Vasudeba/loquieres-sitio, rama main (Netlify publica solo).
- **Espacio de trabajo completo (programas y datos): rama `trabajo` del mismo repositorio**, carpeta trabajo/. Para seguir: add_repo Vasudeba/loquieres-sitio (push), clonar, `git checkout trabajo` y copiar trabajo/ a /home/claude/atinada. Luego `python3 build2.py` genera sitio2/ (232 productos).
- La música de los reels va en trabajo/reel/. Los videos ya hechos no se subieron (pesan mucho); se regeneran con los programas.

## Mensajes directos a seguidos (en curso)
- Aprobado por ella el 18 dic: 15-20 al día por red, mismo texto con saludo variado.
- Instagram: enviados el 18 dic (15): rosalesjju, regalospets, lean07am, ili_velez, maritzasotol, _alli.sxn_, velyaviajes, laylamia.766, cynthialorenasotolopez, arthromedic.cln, inmobliariadominick, baddie7ai, walkyangulocastro, maua.lvarado, fernandamldzz.
- Omitidos (parecen suyos o de familia): sylvia_0782, elizdelaparra.
- Método: en su Chrome con la cuenta loquieres_mx (si está en solucionesinteligentespn: Más → Cambiar de cuenta → loquieres_mx), perfil → botón «Mensaje» → pegar el texto con un evento paste → Enter → verificar.
- TikTok: pendiente. Su Chrome tiene abierta la cuenta solucionesinteligentespn; ella debe entrar con @loquieres_mx (https://www.tiktok.com/login). Solo se puede escribir a amigos mutuos.
- Texto aprobado (después del saludo):

Te escribimos de Lo quieres 🛒

Comparamos productos de Mercado Libre México para que compres a la primera: celulares, electrodomésticos, perfumes, moda, juguetes, todo para tus mascotas... y mucho más. Revisamos calificaciones, opiniones y características para que elijas sin perder tiempo ni dinero.

✨ No la riegues... Antes de comprar, compara con información verificada, y atínale a la primera... ¡Con Lo quieres, realmente compras... lo que buscas!

👉 Visítanos: loquieres.netlify.app

🔎 ¿Buscas un producto que no tenemos? Es muy fácil:
1️⃣ Respóndenos este mensaje con el nombre del producto, o
2️⃣ Propónlo aquí: loquieres.netlify.app/#propon
Lo agregamos con su ficha, características, opiniones, precio y comparativa. ¡Es gratis!

(Participamos en el programa de afiliados de Mercado Libre: si compras desde nuestros enlaces recibimos una comisión, sin costo extra para ti.)

## Tareas programadas que hay que volver a crear en este proyecto
- Tanda diaria de mensajes (15 Instagram + 15 TikTok) a las 11:13 a. m. hasta terminar (Instagram sigue 1,176 cuentas).
- Corrida semanal los domingos a las 10:37 a. m. (siguiente: 20 dic): revisión de precios y enlaces, novedades, sitio, videos e infografías, programación en Facebook + Instagram, YouTube, TikTok y Pinterest, y aviso a seguidores.

---

# Lo quieres: estado del proyecto (actualizado el 15 de diciembre de 2026)

Sitio de afiliados de Mercado Libre México. El nombre del proyecto se escribe **"Lo quieres"**, en dos palabras y con L mayúscula. "Compra Atinada", "Atínale" y "Loquieres" (junto) están mal y no se usan. Solo la dirección web va junta y en minúsculas: loquieres.netlify.app.

**Mensaje de marca (desde el 2 nov):** "Comparo productos de Mercado Libre México para que compres a la primera: entretenimiento, electrodomésticos, accesorios, moda, perfumería, todo para tus mascotas... y mucho más 🛒"

**Regla de trabajo (1 dic):** todo lo técnico y digital (deploys, subidas, publicaciones) lo hace Claude. Ella no es programadora.

## Dónde está todo
- Sitio en línea (gratis, Netlify): https://loquieres.netlify.app (proyecto de Netlify: "loquieres", equipo isaacdelaparramartinez14). Netlify está conectado a GitHub: github.com/Vasudeba/loquieres-sitio (rama main publica sola).
- Pinterest: cuenta de empresa "Lo quieres", usuario loquieres_mx. Dominio verificado con la etiqueta p:domain_verify (ya está en build2.py).
  - Tableros: accesorios, Belleza y cuidado de la piel, botiquín médico, Cocina, Ideas de regalo, Mascotas, negocio, negocios, Ofertas y temporadas, Perfumes, Social, Tecnología.
  - En su Chrome, Pinterest se ve con ventana chica: se trabaja con refs. Para programar: activar "Publicar más adelante", botón "Abrir calendario" y clic en el día (escribir la fecha no la cambia); abrir Hora y clic en la opción "01:00 PM". Perfil > Pines programados muestra la lista. El tablero no se puede elegir con clic (las opciones quedan ocultas): abrir el menú Tablero y mandar por JavaScript pointerdown/mousedown/pointerup/mouseup/click al [role=button] de [data-test-id="board-row-NOMBRE"].
- Instagram: cuenta profesional @loquieres_mx (la buena). La cuenta duplicada loquieres_mx14 se debe eliminar (lo hace ella).
- Facebook: página "Lo quieres" (categoría Compras y ventas minoristas), https://www.facebook.com/profile.php?id=61596132271261.
  - Se administra desde su perfil personal "Isaac DE LA Parra Martínez". NO borrar ese perfil: sin él se pierde la página.
  - Conectada a Instagram @loquieres_mx el 2 nov.
  - Compartir automático Instagram ↔ perfil personal: apagado en ambas direcciones (4 nov).
  - **Límite de enlaces (desde nov 2026):** sin Meta One, Facebook solo deja poner enlaces en 2 publicaciones al mes. Se renovó el 1 de diciembre. En las demás, los textos dicen "👉 enlace en la biografía".
- TikTok: @loquieres_mx (https://www.tiktok.com/@loquieres_mx), creada el 3 nov.
  - Ya es cuenta de empresa. "Contenido de marca" aceptado (autorizado por ella): se marca al subir; lo programado ya no se puede editar.
  - No tiene campo de Sitio web todavía; la descripción muestra https://loquieres.netlify.app.
  - Para subir, usar TikTok Studio en la computadora. Hora en Programación: abrir el selector y hacer clic por JavaScript en span.tiktok-timepicker-left y span.tiktok-timepicker-right.
  - TikTok Shop / afiliados: ver claude/loquieres-tiktok-shop.md.
- X: cuenta exclusiva de la página, creada el 4 nov. Es aparte de su cuenta personal de X.
  - Perfil: Lo quieres, @loquieres_mx, https://x.com/loquieres_mx.
  - NO pagar "Get verified". Desde el 7 dic X pide una verificación de seguridad (escanear código con el teléfono). El 8 dic ella lo intentó y falló (la app de X da error 400 de Google al entrar). **X queda en pausa por decisión de ella** hasta nuevo aviso.
- YouTube: canal "Lo quieres" (cuenta loquieresmx@gmail.com). En YouTube Studio hay que cambiar de cuenta: la que abre primero es el canal personal ISAAC DE LA PARRA MARTINEZ. No presionar Escape en la ventana de subida (la cierra y deja borrador).
- Meta Business Suite (business.facebook.com): publica a la vez en la página de Facebook y en Instagram desde la computadora.
  - A veces abre en el portafolio "Soluciones Inteligentespn": cambiar a portafolio Lo quieres → "Lo quieres, loquieres_mx" (asset_id=1396969203504583).
  - Reels: business.facebook.com/latest/reels_composer. El botón Agregar video abre el selector del sistema, así que antes se intercepta el input de archivo por JavaScript.
  - Fecha: escribir DD/MM/AAAA y clic en el día; hora: clic en el segmento de hora y escribir "13", luego clic en minutos y escribir "00" (Facebook e Instagram por separado).
- Mercado Libre Afiliados: aprobada. Etiqueta id20241018201534. **La cuenta de afiliada es la de isaacdelaparramartinez14@gmail.com** (ahí llegó "Felicitaciones por activar tu cuenta" el 31 oct). NO es loquieresmx@gmail.com (no tiene cuenta de Mercado Libre) ni la de SIN (solucionesinteligentespn.mx@gmail.com, que también abre con el Google de loquieresmx y con su celular; esa cuenta no es afiliada).
  - Con la cuenta correcta aparece arriba la barra negra "Afiliados | Métricas | Configuración | Descubrir ofertas | Compartir". Compartir abre "Generar link / ID de producto" con "Etiqueta en uso: id20241018201534" y el meli.la. El perfil "Lo quieres" muestra "Seguir" aunque sea tu propia cuenta: eso no sirve para saber qué cuenta está abierta.
  - Pendiente de ella: en ese Gmail hay un aviso "Completa tus datos para poder cobrar tus ganancias".
  - Los enlaces meli.la abren primero su "Perfil Social" de afiliada, con el producto destacado y el botón "Ir a producto". Ahí el primer precio es el tachado; el precio real es el que va antes de "% OFF".
  - Si el producto se queda sin stock, el enlace abre "Este perfil aún está vacío".
  - Algunos productos (por ejemplo reacondicionados) no muestran la barra de Afiliados: no se pueden enlazar y no se agregan.
  - Las publicaciones de articulo.mercadolibre.com.mx no abren en la extensión de Chrome: usar solo productos de www.mercadolibre.com.mx (/p/ o /up/).
  - Redes vinculadas en el perfil de afiliada: TikTok, Instagram, Facebook y el sitio. Falta X.
- Dreamina (CapCut IA): cuenta de ella, plan gratis. Seedance (video con voz y boca sincronizada) pide plan Básico; con créditos gratis solo hace clips mudos (~25 créditos por clip de 5 s). Quedaban 71 créditos el 22 nov.
- Plan de tráfico (doc): https://claude.ai/artifact/WgZWCAgskEVB6d37gR2yNC
- Kit para redes: https://claude.ai/artifact/R8bNWQQsEskJFsso621j8P
- **Calendario del Buen Fin, 5 al 17 nov (doc):** https://claude.ai/artifact/CNMUwFr6uPWYyQ6eos4782
  - Generadores en /home/claude/atinada/calendario/: dias.py, gen.py, textos.py, xposts.py.
- Automatización semanal: ver claude/loquieres-automatizacion.md. Scripts en /home/claude/atinada/auto/: semana.py, extraer.js, aplicar_precios.py, enlaces.json (182 enlaces meli.la), revisiones/ (resultados por fecha).
- **Revisión de precios en el navegador:** desde una pestaña de www.mercadolibre.com.mx se cargan los meli.la en iframes (2 a la vez) y se guardan los resultados en localStorage "lqrev"; la lista va en "lqL". Mandar la lista en partes de ~45 enlaces: los scripts grandes se cuelgan. Tarda ~6 min para 182.
- **Reels con fotos de productos (1 dic):** /home/claude/atinada/moda/reels.py hace reels 1080×1920 a 30 fps con música (reel/musica_tiktok.wav) e infografías 1080×1350, con fotos en moda/fotos/. El espacio de trabajo no puede descargar fotos de mlstatic: se obtienen en su Chrome poniendo la foto en una página de www.mercadolibre.com.mx y tomando captura con save_to_disk.
- Videos de títeres:
  - v2 (2D, fieltro): videos-titeres/lo-quieres-titeres-v2.mp4.
  - **v3 (3D, publicada el 22 nov):** videos-titeres/lo-quieres-titeres-3d.mp4, 34 s. Generadores en /home/claude/atinada/titeres3/.
  - Doña Lupe (Dreamina): lo-quieres-dona-lupe.mp4, 13 s, para WhatsApp.
- Archivos de trabajo (copias): /mnt/user-data/outputs/compra-atinada/.
- **Respaldo del espacio de trabajo:** /mnt/user-data/outputs/compra-atinada/respaldo-espacio.tar.gz (sin sitio2 ni videos). Si vuelve a faltar /home/claude/atinada, extraer ese respaldo en /home/claude.

## Sitio versión 2: 232 productos (desde el 17 dic; 229 el 15 dic; antes 182)
- **17 dic, productos que le pidieron (nuevos/j_pedidos.py):** peluches My Hero Academia REIMAY (Juguetes), crema SKTTO ácido tranexámico + niacinamida (Sérums faciales; no genera comparativas automáticas) y protector térmico Ingrid 300 ml (Maquillaje y cabello). Publicado (commit ac8a38d); páginas, fotos y enlaces meli.la verificados en línea. Revisión de enlaces internos del sitio: 0 rotos.
- **15 dic, ampliación (pedido de ella):** 47 productos nuevos en nuevos/i_ampliacion.py (datos crudos en nuevos/datos-i/raw-dic15.txt). Subcategorías nuevas: Extractores de jugo y exprimidores (8, en Electrodomésticos), Tablets (6, en "Computadoras, laptops y tablets"), Pantallas y Smart TV (6, en "Celulares, pantallas y videojuegos"), Relojes inteligentes (5, en Audio y tecnología). Además: 4 celulares, Switch OLED, control GameSir, audífonos Sony WF-C510, 4 perfumes, 4 juguetes, 2 de bebé, 3 de mascotas, pijama navideña y sudadera cobija. 4 guías nuevas, 11 comparativas nuevas y 3 grupos de regalos (Reyes, Tecnología, Cocina: #rg-23 a #rg-25). Descartados por dudosos: tablet UJJ "30 GB RAM", New Balance 530 a $586.
- Publicado con su sí (commits d6c243d, 8405e2d y f2dfd39) y verificado en línea: las 229 fotos cargan y las páginas nuevas abren. Se quitaron precios de las etiquetas que salen en las fichas (regla: imágenes sin precios). La cuenta regresiva de las fichas ahora dice "Nochebuena" (24 dic) en lugar de "Navidad".
- 14 categorías: Celulares y videojuegos, Perfumes, Electrodomésticos y audio, Belleza y cuidado personal, Moda y accesorios, Mascotas, Salud y botiquín, Para tu negocio, Hogar y Navidad, Audio y tecnología, Deportes y fitness, Bebés y juguetes, Autos y motos, Computadoras y laptops.
- 64 comparativas, 34 guías, 305 páginas; sitemap con 302.
- **Moda más vendida (30 nov – 1 dic):** 16 productos en Moda y accesorios (nuevos/h_moda.py): ropa de invierno, ropa deportiva y básicos, tenis/botas/sandalias, mochilas/bolsas/carteras. 4 guías, 6 comparativas y grupo "Moda para el frío" en Regalos de Navidad.
- **Computadoras y laptops (25 nov):** categoria-computadoras-y-laptops.html, datos en nuevos/g_computadoras.py (7 laptops, 5 de escritorio y All in One).
- Medicinas no incluidas (permiso COFEPRIS). En su lugar, Salud y botiquín.
- Precios de referencia: nuevos/actualizacion.json, **último 7 dic 2026** (107 cambios) + ajustes a mano del 8 dic.
  - 8 dic, revisados a mano: los 4 cambios grandes eran el mismo producto y se aplicaron (Ariana Grande Cloud EDP $998, Maybelline Matte Ink $229, mayonesa McCormick $261, cortina LED $243). Volvieron a tener stock: trampolín ($649), Cloud Body Mist ($531), árbol Solnow ($564). Publicado (commit 903c55e) y verificado en línea.
  - 9 dic: los 12 que ya no existían se reemplazaron por los más vendidos de su categoría (nuevos/r_reemplazos.py; las páginas viejas redirigen con _redirects): Casio AE-1200WHD, PS5 Slim 1 TB con ASTRO BOT y GT7, VS Coconut Passion, Le Male Elixir 125 ml, pechera Mr Wuff, oxímetro Sonolife, luces Laspang 62 m, ganchos SelectShop, botines afelpados Getac, zuecos de corcho Getac, mochila adidas IS7041, cartera Perry Ellis. Publicado (commit b8adb9b) y verificado en línea.
  - Siguen no disponibles en pausa (3): Ninja AF101, Sol de Janeiro '40, leggings VETEGA. Antes no disponibles (15). Publicación pausada: Ninja AF101, Sol de Janeiro '40, leggings VETEGA. Perfil vacío (sin publicación): Seiko 5 SRPK89, PS5 Slim Digital, Sol de Janeiro '68, Le Male Elixir, pechera arnés, oxímetro Beurer PO 30, luces VKFGTY 50 m, ganchos de terciopelo, botines de plataforma, zuecos de corcho, mochila adidas, cartera antirrobo.
  - Reporte en auto/reporte-precios.txt.
- Netlify quita el ".html" de los enlaces internos al servir las páginas; es normal y las páginas abren bien.

## Hecho
- [x] Mercado Pago, CLABE, Afiliados aprobado. Search Console verificado (no borrar google7c9c58de0693e09c.html).
- [x] 3–17 nov: sitio v2, redes creadas, calendario del Buen Fin programado.
- [x] 9, 16 y 22 nov: revisiones de precios; 16 nov catálogo ampliado a 154.
- [x] 22 nov: video 3D publicado en todas las redes; paquete del 23 al 29 nov programado; hero de Navidad publicado.
- [x] 25 nov: categoría Computadoras y laptops.
- [x] 1 dic: productos de moda + 5 reels con fotos y música; revisión de precios; sitio de 182 productos publicado (commit 02424c7); reels de moda del 1 al 5 dic en las 6 redes.
- [x] 2–3 dic: "Contenido de marca" activado en los 5 reels de moda de TikTok; desde entonces 2 TikToks al día con "Sígueme".
- [x] 7 dic: corrida semanal atrasada (la del 6 dic no se hizo): revisión de 182 precios, sitio publicado (commit 84e2dad) y verificado en línea; paquete del 8 al 13 dic en semanas/2026-12-08/.
- [x] 9–10 dic: paquete especial de regalos (auto/especial.py → semanas/2026-12-10-especial/): 4 videos y fichas (para él, para ella, casa y mascota, familia) con los productos nuevos, enlazando a regalos-navidad-2026.html#rg-19 a #rg-22. Programado del 10 al 13 dic a las 19:00: YouTube Shorts (4), reels FB + IG (4) y Pinterest (4). TikTok pendiente (se desconectó el navegador).
- [x] 15 dic: paquete de novedades (auto/novedades.py → semanas/2026-12-16-novedades/) programado del 16 al 21 dic a las 13:00 en Facebook + Instagram (6), YouTube Shorts (6), TikTok con "Contenido de marca" (6) y Pinterest (6). Temas: extractores de jugo, tablets, juguetes de Reyes, pantallas de 55", relojes inteligentes y celulares nuevos. X en pausa. La corrida del 13 dic llegó con 2 días de retraso; la siguiente quedó para el domingo 20 dic 10:37.
- [x] 18 dic: revisión de los 232 enlaces (meli.la en iframes desde www.mercadolibre.com.mx). 10 llevaban a "Este perfil aún está vacío" (publicación pausada): Galaxy A17, Moto G06, Edge 60 Pro, Soundcore P30i, báscula 40 kg, cama de perro (cambiada por la cama XL de Una Mascota), cortina de luces, mochila adidas (ahora Classic Bars negra), botines y zuecos Getac. Enlaces regenerados desde publicaciones activas en nuevos/s_enlaces_dic18.py (build2 los aplica por slug); sitio publicado (commit 4e29514) y verificado.
- [x] 7 dic: programado del 8 al 13 dic a las 13:00 (Mazatlán): YouTube Shorts (6), reels en Facebook + Instagram por Business Suite (6), Pinterest (6) y TikTok 2 al día (12, con "Contenido de marca"). X no: pide verificación que solo ella puede hacer.

## Pendiente
- X en pausa (8 dic, decisión de ella). No programar en X hasta que ella diga.
- [ ] Ninja AF101, Sol de Janeiro '40 y leggings VETEGA: publicación pausada; revisar si vuelven o reemplazarlos.
- [ ] Ella: completar datos de cobro de Afiliados (aviso en isaacdelaparramartinez14@gmail.com).
- [ ] Webinar Pinterest Predicts (18 dic, 13:00 CDMX): falta el enlace de registro de su correo.
- [ ] Meta: apagar la opción del correo (acceso básico) cuando aparezca en Configuración del portafolio.
- [ ] Diciembre: usar el enlace en 2 publicaciones de Facebook del mes.
- [ ] Siguiente corrida semanal: domingo 13 dic 10:37 (programada).
- [ ] Estado de WhatsApp diario (ella).
- [ ] X: agregarlo al perfil de afiliada; interactuar 10 minutos al día.
- [ ] TikTok: poner Sitio web cuando aparezca.
- [ ] Facturador de Mercado Libre con su contador.

## Cómo se actualiza el sitio (v2)
1. Revisión de precios: método del navegador de arriba sobre auto/enlaces.json (182) → resultados {slug: {p, ir, bad, tt}} → aplicar_precios.py resultados.json AAAA-MM-DD. Si un enlace manda a "Este perfil aún está vacío", buscar el mismo producto en una publicación activa y regenerar el enlace (barra Afiliados → Compartir, esperar ~10 s a que aparezca el meli.la); si ya no existe, cambiarlo por el más vendido equivalente. Los cambios van en nuevos/s_enlaces_dic18.py (o un archivo nuevo del mismo tipo) y en auto/enlaces.json.
2. Correr build2.py: genera sitio2/ (assert de 182 productos; para agregar productos, nuevo archivo nuevos/i_*.py, cambiar el glob [a-h] y el número).
3. Publicar (lo hace Claude): en el clon /home/claude/loquieres-sitio borrar todo menos .git, README.md, netlify.toml y promo/; `cp -a /home/claude/atinada/sitio2/. ./`; commit y `git -c push.negotiate=true push origin main`. Netlify publica solo desde GitHub. Verificar en línea después.


---

# Lo quieres: automatización semanal (creada el 4 nov 2026; actualizada el 18 dic 2026)

Decisiones de Vasudeba:
- (4 nov) Claude programa las publicaciones en su Chrome. Ella aprueba antes, cada semana. El paquete se genera los domingos en la mañana. La revisión de productos del sitio es semanal.
- (1 dic) Todo lo técnico y digital lo hace Claude; ella no es programadora.
- (2 dic) TikTok: **2 reels al día** con invitación a seguir, para llegar a 1,000 seguidores y entrar a TikTok Shop como afiliada (ver claude/loquieres-tiktok-shop.md). Aceptó la Política de contenido de marca de TikTok: marcar **"Contenido de marca"** en cada video de TikTok al subirlo (en "Mostrar más" > "Avisar sobre el contenido de la publicación"). Las publicaciones programadas ya no se pueden editar después.
- (8 dic) X en pausa hasta que ella diga.
- (15 dic) **Revisar cada semana lo más nuevo, lo más solicitado y lo más vendido** en todas las áreas (electrodomésticos —incluidos extractores de jugo—, moda, perfumería, accesorios, computación, tablets, celulares, entretenimiento, familia, mascotas) e integrarlo al sitio, a los videos y a las fichas.
- (18 dic) **Reglas permanentes de ella:** 1) todo en español; 2) automatizar todos los procesos usando sus redes, Google, sus correos, Metricool y los programas de programación; 3) ella no es programadora: su trabajo es solo de relaciones públicas y aportar ideas; 4) estar siempre atento a lo que necesita la página, publicar videos e infografías cada semana e **informar periódicamente a los seguidores de TikTok e Instagram** de los beneficios de usar la página.
- (18 dic) Mensajes directos a todas las cuentas que sigue Lo quieres en Instagram y TikTok: 15-20 al día por red, texto aprobado en /home/claude/atinada/dm/mensaje.json y progreso en dm/progreso.json. Incluye la opción de proponer productos (sección «Propónlo» al final de todas las páginas, loquieres.netlify.app/#propon). Revisar las respuestas con productos propuestos e integrarlos en la corrida semanal.

Reglas:
- Nunca pedir ni usar contraseñas. Se trabaja solo con las sesiones que ya están abiertas en su Chrome.
- No inventar precios ni promociones. Si la ficha y la descripción de Mercado Libre se contradicen, decirlo en la ficha del producto.
- No agregar productos dudosos (precio demasiado bajo para la marca, "30 GB de RAM" virtuales, etc.).
- Las imágenes no llevan precios.
- Aviso de afiliados en todos los textos ("Lo quieres participa en el programa de afiliados de Mercado Libre.").
- Si algo falla, decirlo tal cual.

WhatsApp no permite programar estados: se le deja el video y el texto del día.

## Repositorio en GitHub (desde el 27 nov 2026)
- github.com/Vasudeba/loquieres-sitio (público) tiene la copia exacta del sitio publicado.
- Incluye netlify.toml (publish ".", sin comando) y README.md.
- El proyecto Netlify "loquieres" está vinculado al repositorio (rama main, auto publicación encendida). Ya no se sube zip.
- Publicar = en el clon /home/claude/loquieres-sitio borrar todo menos .git, README.md, netlify.toml y promo/; `cp -a /home/claude/atinada/sitio2/. ./`; commit y `git -c push.negotiate=true push origin main` (si el clon no existe: add_repo Vasudeba/loquieres-sitio con push). Netlify publica solo en segundos.
- **Publicar necesita su sí explícito en el chat** (la revisión automática de seguridad bloquea el push si no lo hay).
- Antes de cada push, comprobar que sitio2/ trae el sitio completo (todas las páginas actuales, img/, sitemap).

## Cuándo corre
- Domingos a las 10:37 a. m. (hora de Mazatlán).
- Es un recordatorio programado dentro de la conversación de Lo quieres (send_later). Cada corrida programa la del domingo siguiente.

## Dónde está
- Espacio de trabajo: /home/claude/atinada. Si no existe (contenedor nuevo):
  `tar xzf /mnt/user-data/outputs/compra-atinada/respaldo-espacio.tar.gz -C /home/claude`
- Programas en atinada/auto/:
  - Revisión de precios: método del navegador descrito en claude/loquieres-estado.md (iframes desde www.mercadolibre.com.mx, localStorage lqL/lqrun/lqrev). enlaces.json tiene 229 enlaces desde el 15 dic.
  - aplicar_precios.py: escribe nuevos/actualizacion.json y reporte-precios.txt.
  - semana.py: genera el contenido de la semana (usa calendario/gen.py; el parámetro `sigueme` agrega la tarjeta "Sígueme 👉 @loquieres_mx").
  - especial.py y novedades.py: paquetes con productos elegidos a mano (grupos de 3 productos por día, enlace a la sección del sitio).
  - historial.json: evita repetir productos en 28 días.
- build2.py lee nuevos/[a-i]_*.py (229 productos), nuevos/actualizacion.json, pone precio de referencia y fecha, marca "Sin existencias" y exporta productos-semana.json.

## Novedades de la semana (desde el 15 dic)
- Fuentes: www.mercadolibre.com.mx/mas-vendidos/MLM1132 (juguetes), MLM1071 (mascotas), MLM1271 (perfumes), MLM1430 (ropa), MLM1144 (videojuegos y audio), MLM1384 (bebés), y búsquedas por área (listado.mercadolibre.com.mx/<búsqueda>) filtrando +1000 vendidos y 4.5 o más.
- Datos de cada producto: en la página /p/MLM… leer título, precio, calificación, opiniones, foto principal, características y ficha técnica por JavaScript; clic por JavaScript en el botón "Compartir" del nav de Afiliados, esperar 5 s y leer el meli.la del textarea.
- Guardar crudos en nuevos/datos-i/ y escribir el archivo nuevos/<letra>_*.py (ajustar glob y conteo en build2.py y agregar a auto/enlaces.json). Subcategorías nuevas: icono, guía y lugar en CATS en nuevos/z_config.py.

## Pasos de cada domingo
1. **Revisión de precios** en su Chrome → `python3 auto/aplicar_precios.py resultados.json AAAA-MM-DD`. Cambios de más de 45 % o títulos que no coinciden quedan para revisión. Si Chrome no responde, saltar y avisar.
2. **Novedades:** agregar lo más nuevo y vendido de cada área (sección anterior).
3. **Sitio:** `python3 build2.py`; preparar el commit en el clon, sin push hasta su sí.
4. **Contenido:** `python3 auto/semana.py <lunes siguiente>` y/o un paquete de novedades. Por día: MMDD-post.png, MMDD-historia.png, MMDD-video.mp4, MMDD-tiktok.mp4 (y tiktok2), textos y json.
5. **Pedir aprobación a Vasudeba** (SendUserMessage): precios, productos nuevos, temas de cada día, muestra de imágenes. Pedir un sí explícito para (a) publicar el sitio y (b) programar.
6. **Con su sí:** push del sitio y verificación en línea; programar a las 13:00 Facebook + Instagram (Business Suite), Pinterest, YouTube Studio y TikTok (con "Contenido de marca"). X en pausa.
7. **Cierre:** anotar seguidores de TikTok y estado de TikTok Shop; actualizar claude/loquieres-estado.md; rehacer respaldo-espacio.tar.gz; programar el siguiente domingo.


---

# TikTok Shop (doc anterior)
- Decisión (2 dic): entrar a TikTok Shop como afiliada; Mercado Libre Afiliados sigue igual.
- 2 dic: TikTok Studio > Monetización > "TikTok Shop para creadores" decía "No apto". Requisito publicado (no oficial): 1,000 seguidores, mayor de 18, cuenta verificada y sin infracciones.
- Al ser apta: Monetización > TikTok Shop para creadores > Unirse (lo hace Claude; datos fiscales o bancarios los teclea ella).

## Corrida semanal del 27 dic 2026
- Revisión de 242 enlaces: 123 cambios de precio; 13 con «perfil vacío» marcados como no disponibles (dakuly, Honor X5c Plus, Yara Moi, L'bel Fleur Fresco, VS Pure Seduction, tapetes entrenadores, Xtreme PC, botines Getac, Redmi Pad 2 ×2, Redmi Watch 5 Active, pijama reno, scooter E9 Pro): falta regenerar sus enlaces. 28 para revisar a mano (reporte en auto/reporte-precios.txt).
- 6 productos nuevos (nuevos/m_semana_dic27.py, 248 en total): pre-entreno RAW CBUM, Huawei Band 11, termo Buffer Flask, LEGO Ferrari SF-24, camión dinosaurio DOAB, cocina de comida china. Descartados por precio dudoso: proteína Euphoric 2.27 kg $379 y Stanley Quencher $699.
- Commit 2618b61 en el clon del sitio, SIN push (espera su sí).
- Paquete 30 dic – 5 ene en semanas/2026-12-30 (cuenta regresiva a Reyes) + pieza «¿Por qué comparar en Lo quieres?» (beneficios/). Falta su sí para programar.
- TikTok: los 12 seguidos de vuelta el 26 dic aparecen el 27 con botón «Seguir»; vigilar.
- 27 dic (con su sí): sitio publicado (commit 2618b61, 248 productos) y verificado en línea. Paquete 30 dic–5 ene + pieza de beneficios (29 dic 18:00) PROGRAMADO en YouTube Shorts (8), Pinterest (8, 13:00; beneficios 18:00) y Facebook + Instagram por Business Suite (8). El día 31 dic se regeneró con los juguetes nuevos (el montable quedó sin existencias).
- TikTok (15 videos: 2 al día 13:00 y 20:00 + beneficios) PENDIENTE: TikTok Studio pide «Verifica que eres tú» con código al correo; lo hace ella. Textos en semanas/2026-12-30/semana.json.
- Métodos nuevos: Business Suite reels_composer: interceptar HTMLInputElement.prototype.click para poner el input de archivo en el DOM y usar file_upload; fecha dd/mm/aaaa con teclado; horas/minutos enfocando input[aria-label=horas|minutos] y tecleando. Pinterest: tras llenar por JS, teclear espacio+borrar en título y enlace para habilitar «Programar»; luego confirmar el diálogo. YouTube: fecha escrita «30 dic 2026» en el selector y hora «13:00».

## 27 dic (tarde) — Respuestas automáticas en la bandeja de TikTok
- Pedido de Vasudeba: responder a seguidores viejos y nuevos con la info de la página, el enlace y la ventanilla para proponer productos.
- Hecho: 911 conversaciones de la bandeja (de nov a dic) recibieron el mensaje (saludo + localStorage lqC). 61 ya lo tenían; 14 no permiten chatear o son cuentas no disponibles.
- Método (tiktok.com/messages): item = [data-e2e=dm-new-conversation-item], nombre = [data-e2e=dm-new-conversation-nickname], encabezado = [data-e2e=dm-new-chat-nickname], mensajes = [data-e2e=dm-new-message-list], caja = [contenteditable=true], enviar = svg[data-e2e=dm-new-send-btn] (dispatch click). Se salta el chat si el texto ya contiene loquieres.netlify.app.
- Código guardado en localStorage lqSRC (eval) con funciones lqRun/lqMore; registro en lqInboxDone. La lista es virtual: avanzar con scrollTop en el contenedor.
- La pestaña se duerme si no se interactúa: correr el ciclo en segundo plano y consultar cada ~40 s.
- Tarea diaria: repetir sobre la bandeja (solo chats nuevos sin el enlace) además de las bienvenidas a seguidores nuevos.
