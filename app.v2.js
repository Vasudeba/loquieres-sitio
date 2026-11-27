/* Lo quieres v2: buscador con sugerencias, resultados, filtros y orden, carruseles, guardados,
   vistos recientemente, compartir, cuenta regresiva, comparador y modo app. Lee window.CA (datos.v2.js). */
(function () {
  "use strict";
  var CA = window.CA || { productos: [], subs: {}, iconos: {}, cats: [] };
  var BY = {};
  CA.productos.forEach(function (p) { BY[p.slug] = p; });

  function $(s, r) { return (r || document).querySelector(s); }
  function $$(s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); }
  function get(k) { try { return JSON.parse(localStorage.getItem(k) || "[]"); } catch (e) { return []; } }
  function set(k, v) { try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) {} }
  function esc(s) {
    return String(s == null ? "" : s).replace(/[&<>"']/g, function (c) {
      return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c];
    });
  }
  function norm(s) { return String(s || "").toLowerCase().normalize("NFD").replace(/[̀-ͯ]/g, ""); }
  function icon(n, cls) {
    return '<svg class="' + (cls || "ico") + '" viewBox="0 0 64 64" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">' + (CA.iconos[n] || "") + "</svg>";
  }
  function toast(msg) {
    var t = document.createElement("div");
    t.className = "toast"; t.setAttribute("role", "status"); t.textContent = msg;
    document.body.appendChild(t);
    setTimeout(function () { t.remove(); }, 2200);
  }
  function thumb(p) { return p.img ? p.img.replace("D_NQ_NP_2X_", "D_Q_NP_2X_").replace(/-F\.webp$/, "-V.webp") : ""; }
  function stars(r) { var n = Math.round(parseFloat(r) || 0); return "★★★★★".slice(0, n) + "☆☆☆☆☆".slice(0, 5 - n); }

  function card(p) {
    var sub = CA.subs[p.sub] || { nombre: "", icono: "" };
    var media = p.img ? '<img src="' + esc(thumb(p)) + '" alt="' + esc(p.nombre) + '" loading="lazy" width="320" height="320">'
                      : '<span class="noimg">' + icon(sub.icono) + "</span>";
    return '<article class="card"><a class="card-img" href="' + esc(p.url) + '" tabindex="-1" aria-hidden="true">' + media + "</a>" +
      '<button type="button" class="fav-mini" data-fav="' + esc(p.slug) + '" aria-pressed="false" aria-label="Guardar ' + esc(p.nombre) + '">♡</button>' +
      '<div class="card-body"><p class="eyebrow">' + esc(p.marca) + " · " + esc(sub.nombre) + "</p>" +
      '<h3 class="card-title"><a href="' + esc(p.url) + '">' + esc(p.nombre) + "</a></h3>" +
      (p.rating ? '<p class="rating"><span class="stars" aria-hidden="true">' + stars(p.rating) + "</span>" + esc(p.rating) + ' <span class="n">(' + esc(p.opiniones) + ")</span></p>" : "") +
      '<ul class="chips">' + (p.destacados || []).map(function (d) { return "<li>" + esc(d) + "</li>"; }).join("") + "</ul>" +
      (p.precio ? '<p class="price">$' + esc(p.precio) + "<small>Precio de referencia</small></p>" : "") +
      '<div class="card-actions"><a class="btn btn-tienda" href="' + esc(p.tienda) + '" target="_blank" rel="nofollow sponsored noopener">Ver en Mercado Libre</a>' +
      '<a class="btn btn-ghost" href="' + esc(p.url) + '">Ver ficha y comparar</a></div></div></article>';
  }

  /* ---------- Búsqueda ---------- */
  var SIN = { cel: "celular", celulares: "celular", telefono: "celular", smartphone: "celular", iphone: "iphone", consola: "consola", videojuego: "videojuego",
    juegos: "videojuego", play: "playstation", ps5: "playstation", nintendo: "nintendo", xbox: "xbox", perfumes: "perfume", fragancia: "perfume",
    arabe: "arabe", arabes: "arabe", maquillaje: "maquillaje", labial: "labial", gato: "gato", gatos: "gato", perro: "perro", perros: "perro",
    mascota: "mascota", negocio: "negocio", restaurante: "negocio", presion: "baumanometro", termometro: "termometro", reloj: "reloj", relojes: "reloj",
    licuadora: "licuadora", microondas: "microondas", audifonos: "audifonos", lentes: "lentes", bolsa: "bolsa", freidora: "freidora" };
  var IDX = CA.productos.map(function (p) {
    var sub = CA.subs[p.sub] || {};
    return { p: p, n: norm(p.nombre + " " + p.marca + " " + sub.nombre), t: norm([p.nombre, p.marca, sub.nombre, (p.destacados || []).join(" "), Object.keys(p.specs || {}).map(function (k) { return p.specs[k]; }).join(" ")].join(" ")) };
  });
  function buscar(q) {
    var words = norm(q).split(/[^a-z0-9ñ]+/).filter(function (w) { return w.length > 1; }).map(function (w) { return SIN[w] || w; });
    if (!words.length) return [];
    var res = IDX.map(function (it) {
      var score = 0, ok = true;
      words.forEach(function (w) {
        var base = w.replace(/(es|s)$/, "");
        if (it.n.indexOf(w) !== -1) score += 3; else if (it.t.indexOf(w) !== -1) score += 1; else if (base.length > 2 && it.t.indexOf(base) !== -1) score += 0.5; else ok = false;
      });
      if (norm(it.p.nombre).indexOf(words[0]) !== -1) score += 1;
      return { p: it.p, s: ok ? score + (parseFloat(it.p.rating) || 0) / 10 : 0 };
    }).filter(function (x) { return x.s > 0; });
    res.sort(function (a, b) { return b.s - a.s; });
    return res.map(function (x) { return x.p; });
  }
  function catsFor(q) {
    var n = norm(q);
    return (CA.cats || []).filter(function (c) { return norm(c.nombre).indexOf(n) !== -1; }).slice(0, 2);
  }

  $$("[data-suggest]").forEach(function (input) {
    var form = input.form, list = form && form.querySelector(".suggest");
    if (!list) return;
    var sel = -1;
    function close() { list.hidden = true; sel = -1; input.setAttribute("aria-expanded", "false"); }
    function render() {
      var q = input.value.trim();
      if (q.length < 2) { close(); return; }
      var found = buscar(q).slice(0, 6), cats = catsFor(q);
      var html = cats.map(function (c) {
        return '<li class="s-cat"><a href="' + esc(c.url) + '">' + icon(c.icono) + "Ver toda la categoría: " + esc(c.nombre) + "</a></li>";
      }).join("") + found.map(function (p) {
        return '<li><a href="' + esc(p.url) + '"><img src="' + esc(thumb(p)) + '" alt="" loading="lazy"><span>' + esc(p.nombre) +
          "<small>" + esc((CA.subs[p.sub] || {}).nombre) + (p.precio ? " · $" + esc(p.precio) : "") + "</small></span></a></li>";
      }).join("");
      html += found.length ? '<li class="s-all"><a href="buscar.html?q=' + encodeURIComponent(q) + '">Ver todos los resultados</a></li>'
                           : '<li class="s-empty">No encontramos "' + esc(q) + '". Prueba con otra palabra, por ejemplo: celular, perfume, gato.</li>';
      list.innerHTML = html; list.hidden = false; sel = -1; input.setAttribute("aria-expanded", "true");
    }
    input.setAttribute("aria-autocomplete", "list");
    input.addEventListener("input", render);
    input.addEventListener("focus", function () { if (input.value.trim().length > 1) render(); });
    input.addEventListener("keydown", function (ev) {
      var links = $$("a", list);
      if (ev.key === "Escape") { close(); return; }
      if (list.hidden || !links.length) return;
      if (ev.key === "ArrowDown" || ev.key === "ArrowUp") {
        ev.preventDefault();
        sel = (sel + (ev.key === "ArrowDown" ? 1 : -1) + links.length) % links.length;
        links.forEach(function (a, i) { a.setAttribute("aria-selected", i === sel ? "true" : "false"); });
        links[sel].scrollIntoView({ block: "nearest" });
      } else if (ev.key === "Enter" && sel >= 0) { ev.preventDefault(); location.href = links[sel].getAttribute("href"); }
    });
    document.addEventListener("click", function (ev) { if (!form.contains(ev.target)) close(); });
  });

  // Resultados de búsqueda
  var resBox = $("#resultados-busqueda");
  if (resBox) {
    var q = new URLSearchParams(location.search).get("q") || "";
    $$("[data-suggest]").forEach(function (i) { i.value = q; });
    var r = q ? buscar(q) : [];
    var h = $("#buscar-titulo");
    if (h) h.textContent = q ? (r.length ? r.length + " resultado" + (r.length === 1 ? "" : "s") + ' para "' + q + '"' : 'Sin resultados para "' + q + '"') : "Busca un producto";
    resBox.innerHTML = r.map(card).join("");
    var vacio = $("#buscar-vacio"); if (vacio) vacio.hidden = r.length > 0;
    if (q) document.title = q + " | Buscar en Lo quieres";
  }
  // Compatibilidad: /?q= del inicio lleva a la página de resultados
  if ($("[data-home]")) {
    var hq = new URLSearchParams(location.search).get("q");
    if (hq) location.replace("buscar.html?q=" + encodeURIComponent(hq));
  }

  /* ---------- Guardados y vistos ---------- */
  var FAV = "ca_guardados", VISTOS = "ca_vistos";
  function favs() { return get(FAV).filter(function (s) { return BY[s]; }); }
  function paint() {
    var l = favs();
    $$("[data-fav]").forEach(function (b) {
      var on = l.indexOf(b.getAttribute("data-fav")) !== -1;
      b.setAttribute("aria-pressed", on ? "true" : "false");
      if (b.classList.contains("fav-mini")) b.textContent = on ? "♥" : "♡";
      var ic = b.querySelector(".fav-ico"), tx = b.querySelector(".fav-txt");
      if (ic) ic.textContent = on ? "♥" : "♡";
      if (tx) tx.textContent = on ? "Guardado" : "Guardar";
    });
    $$("[data-fav-count]").forEach(function (c) { c.textContent = l.length; c.hidden = !l.length; });
  }
  document.addEventListener("click", function (ev) {
    var b = ev.target.closest("[data-fav]");
    if (!b) return;
    ev.preventDefault();
    var s = b.getAttribute("data-fav"), l = favs(), i = l.indexOf(s);
    if (i === -1) { l.unshift(s); toast("Guardado en Mis guardados ♥"); } else { l.splice(i, 1); toast("Quitado de Mis guardados"); }
    set(FAV, l); paint(); renderGuardados();
  });
  function renderGuardados() {
    var box = $("#guardados-lista");
    if (!box) return;
    var l = favs();
    box.innerHTML = l.map(function (s) { return card(BY[s]); }).join("");
    var v = $("#guardados-vacio"); if (v) v.hidden = l.length > 0;
    paint();
  }
  var main = $("main[data-producto]");
  if (main) {
    var s = main.getAttribute("data-producto");
    var v = get(VISTOS).filter(function (x) { return x !== s; }); v.unshift(s); set(VISTOS, v.slice(0, 12));
    document.body.classList.add("has-mobile-buy");
  }
  var vbox = $("#vistos");
  if (vbox) {
    var vl = get(VISTOS).filter(function (x) { return BY[x]; }).slice(0, 10);
    if (vl.length) { vbox.innerHTML = vl.map(function (x) { return card(BY[x]); }).join(""); $("#vistos-sec").hidden = false; }
  }

  /* ---------- Filtros y orden en categorías ---------- */
  var chips = $("#filtro-subs");
  if (chips) {
    var secs = $$(".sub-sec");
    function aplicarFiltro(sub) {
      $$("button", chips).forEach(function (b) { b.setAttribute("aria-pressed", b.getAttribute("data-sub") === sub ? "true" : "false"); });
      secs.forEach(function (sec) { sec.hidden = sub !== "todos" && sec.id !== sub; });
    }
    chips.addEventListener("click", function (ev) {
      var b = ev.target.closest("button[data-sub]"); if (!b) return;
      var sub = b.getAttribute("data-sub"); aplicarFiltro(sub);
      try { history.replaceState(null, "", sub === "todos" ? location.pathname : "#" + sub); } catch (e) {}
    });
    var h0 = (location.hash || "").slice(1);
    if (h0 && $("#" + CSS.escape(h0)) && $("#" + CSS.escape(h0)).classList.contains("sub-sec")) aplicarFiltro(h0);
    var sortSel = $("#orden");
    if (sortSel) sortSel.addEventListener("change", function () {
      var k = sortSel.value;
      $$(".sub-sec .grid").forEach(function (g) {
        var cs = $$(".card", g);
        cs.sort(function (a, b) {
          var pa = parseFloat(a.dataset.price) || 0, pb = parseFloat(b.dataset.price) || 0;
          var ra = parseFloat(a.dataset.rating) || 0, rb = parseFloat(b.dataset.rating) || 0;
          var oa = parseFloat(a.dataset.opiniones) || 0, ob = parseFloat(b.dataset.opiniones) || 0;
          if (k === "precio-asc") return (pa || 1e9) - (pb || 1e9);
          if (k === "precio-desc") return pb - pa;
          if (k === "calificacion") return rb - ra || ob - oa;
          if (k === "opiniones") return ob - oa;
          return (parseFloat(a.dataset.pos) || 0) - (parseFloat(b.dataset.pos) || 0);
        });
        cs.forEach(function (c) { g.appendChild(c); });
      });
    });
  }

  /* ---------- Carruseles ---------- */
  $$(".rail").forEach(function (r) {
    var t = $(".rail-track", r);
    $$(".rail-btn", r).forEach(function (b) {
      b.addEventListener("click", function () { t.scrollBy({ left: (b.classList.contains("next") ? 1 : -1) * t.clientWidth * 0.85, behavior: "smooth" }); });
    });
  });

  /* ---------- Compartir ---------- */
  $$("[data-share]").forEach(function (box) {
    var url = box.getAttribute("data-url"), title = box.getAttribute("data-title");
    var c = $("[data-copy]", box);
    if (c) c.addEventListener("click", function () {
      function ok() { toast("Enlace copiado"); }
      try { navigator.clipboard.writeText(url).then(ok, function () { prompt("Copia el enlace:", url); }); } catch (e) { prompt("Copia el enlace:", url); }
    });
    var n = $("[data-native]", box);
    if (n && navigator.share) { n.hidden = false; n.addEventListener("click", function () { navigator.share({ title: title, url: url }).catch(function () {}); }); }
  });

  /* ---------- Cuenta regresiva del Buen Fin ---------- */
  $$("[data-countdown]").forEach(function (el) {
    var ini = new Date(el.getAttribute("data-countdown")), fin = new Date(el.getAttribute("data-end")), now = new Date();
    if (now >= fin) return;
    if (now >= ini) { el.textContent = "¡Ya empezó! Termina el 17 de noviembre"; el.hidden = false; return; }
    var d = Math.ceil((ini - now) / 86400000);
    el.textContent = d === 1 ? "Empieza mañana" : "Faltan " + d + " días";
    el.hidden = false;
  });

  /* ---------- Comparador ---------- */
  var cmpSel = $("#cmp-sub");
  if (cmpSel) {
    var cmpList = $("#cmp-list"), cmpOut = $("#cmp-out"), soloDif = $("#cmp-solo-dif"), MAX = 4;
    var st = { sub: cmpSel.value, sel: [] };
    function prods(sub) { return CA.productos.filter(function (p) { return p.sub === sub; }); }
    function leerHash() {
      var hh = decodeURIComponent((location.hash || "").slice(1)).split("--");
      if (hh[0] && CA.subs[hh[0]]) {
        st.sub = hh[0]; cmpSel.value = hh[0];
        var all = prods(st.sub).map(function (p) { return p.slug; });
        st.sel = hh[1] && all.indexOf(hh[1]) !== -1 ? [hh[1]].concat(all.filter(function (x) { return x !== hh[1]; })).slice(0, 3) : all.slice(0, 3);
      } else { st.sel = prods(st.sub).slice(0, 3).map(function (p) { return p.slug; }); }
    }
    function lista() {
      cmpList.innerHTML = prods(st.sub).map(function (p) {
        var on = st.sel.indexOf(p.slug) !== -1, dis = !on && st.sel.length >= MAX;
        return '<label><input type="checkbox" value="' + esc(p.slug) + '"' + (on ? " checked" : "") + (dis ? " disabled" : "") + '><img src="' + esc(thumb(p)) + '" alt="" loading="lazy">' + esc(p.nombre) + "</label>";
      }).join("");
    }
    function tabla() {
      var sel = prods(st.sub).filter(function (p) { return st.sel.indexOf(p.slug) !== -1; });
      if (sel.length < 2) { cmpOut.innerHTML = '<p class="cmp-empty">Marca al menos dos productos para compararlos.</p>'; return; }
      var campos = CA.subs[st.sub].campos;
      var head = '<thead><tr><th scope="col"><span class="sr">Característica</span></th>' + sel.map(function (p) {
        return '<th scope="col"><img src="' + esc(thumb(p)) + '" alt="" loading="lazy"><a href="' + esc(p.url) + '">' + esc(p.nombre) + "</a></th>";
      }).join("") + "</tr></thead>";
      var extra = [["Calificación", function (p) { return p.rating ? "★ " + p.rating + " (" + p.opiniones + ")" : "—"; }],
                   ["Precio de referencia", function (p) { return p.precio ? "$" + p.precio : "—"; }]];
      var filas = extra.map(function (e) {
        return '<tr><th scope="row">' + e[0] + "</th>" + sel.map(function (p) { return "<td>" + esc(e[1](p)) + "</td>"; }).join("") + "</tr>";
      }).join("") + campos.map(function (c) {
        var vals = sel.map(function (p) { return (p.specs || {})[c] || "—"; });
        var dif = vals.some(function (x) { return x !== vals[0]; });
        if (soloDif.checked && !dif) return "";
        return '<tr class="' + (dif ? "dif" : "") + '"><th scope="row">' + esc(c) + "</th>" + vals.map(function (x) { return "<td>" + esc(x) + "</td>"; }).join("") + "</tr>";
      }).join("");
      var buy = '<tr><th scope="row">Comprar</th>' + sel.map(function (p) {
        return '<td><a class="btn btn-tienda" href="' + esc(p.tienda) + '" target="_blank" rel="nofollow sponsored noopener">Ver en Mercado Libre</a></td>';
      }).join("") + "</tr>";
      cmpOut.innerHTML = '<div class="table-scroll"><table class="cmp-table">' + head + "<tbody>" + filas + buy + "</tbody></table></div>";
    }
    cmpSel.addEventListener("change", function () {
      st.sub = cmpSel.value; st.sel = prods(st.sub).slice(0, 3).map(function (p) { return p.slug; });
      try { history.replaceState(null, "", "#" + st.sub); } catch (e) {}
      lista(); tabla();
    });
    cmpList.addEventListener("change", function (ev) {
      var cb = ev.target; if (cb.type !== "checkbox") return;
      if (cb.checked) { if (st.sel.length < MAX) st.sel.push(cb.value); } else { st.sel = st.sel.filter(function (x) { return x !== cb.value; }); }
      lista(); tabla();
    });
    soloDif.addEventListener("change", tabla);
    window.addEventListener("hashchange", function () { leerHash(); lista(); tabla(); });
    leerHash(); lista(); tabla();
  }

  /* Barra de categorías: muestra la categoría actual */
  var cur = $(".catbar a[aria-current]");
  if (cur && cur.parentNode.scrollTo) cur.parentNode.scrollLeft = cur.offsetLeft - 16;

  /* ---------- Volver arriba ---------- */
  var top = document.createElement("button");
  top.className = "to-top"; top.type = "button"; top.setAttribute("aria-label", "Volver arriba"); top.textContent = "↑"; top.hidden = true;
  top.addEventListener("click", function () { window.scrollTo({ top: 0, behavior: "smooth" }); });
  document.body.appendChild(top);
  window.addEventListener("scroll", function () { top.hidden = window.scrollY < 700; }, { passive: true });

  /* ---------- App instalable ---------- */
  if ("serviceWorker" in navigator && location.protocol === "https:") {
    window.addEventListener("load", function () { navigator.serviceWorker.register("sw.js").catch(function () {}); });
  }

  renderGuardados();
  paint();
})();
