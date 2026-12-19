/* Lo quieres: buscador de inicio y comparador. Lee los datos de datos.js (window.CA). */
(function () {
  "use strict";
  var CA = window.CA;
  if (!CA) return;

  function esc(s) {
    return String(s).replace(/[&<>"']/g, function (c) {
      return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c];
    });
  }
  function norm(s) {
    return String(s).toLowerCase().normalize("NFD").replace(/[̀-ͯ]/g, "");
  }
  function icon(name) {
    return '<svg viewBox="0 0 64 64" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">' + CA.iconos[name] + "</svg>";
  }

  /* ---------- Buscador ---------- */
  var input = document.getElementById("buscar");
  var results = document.getElementById("resultados");
  if (input && results) {
    var index = CA.productos.map(function (p) {
      return { p: p, text: norm(p.nombre + " " + p.marca + " " + CA.subs[p.sub].nombre + " " + p.destacados.join(" ")) };
    });
    input.addEventListener("input", function () {
      var q = norm(input.value.trim());
      if (q.length < 2) { results.hidden = true; results.innerHTML = ""; return; }
      var words = q.split(/\s+/);
      var found = index.filter(function (it) {
        return words.every(function (w) { return it.text.indexOf(w) !== -1 || it.text.indexOf(w.replace(/s$/, "")) !== -1; });
      }).slice(0, 8);
      results.innerHTML = found.length
        ? found.map(function (it) {
            return '<li><a href="' + esc(it.p.url) + '">' + esc(it.p.nombre) + "<small>" + esc(CA.subs[it.p.sub].nombre) + "</small></a></li>";
          }).join("")
        : '<li class="empty">No encontramos ese producto todavía.</li>';
      results.hidden = false;
    });
    input.addEventListener("keydown", function (ev) {
      if (ev.key === "Escape") { results.hidden = true; }
    });
    document.addEventListener("click", function (ev) {
      if (!results.contains(ev.target) && ev.target !== input) results.hidden = true;
    });
  }

  /* ---------- Comparador ---------- */
  var tabs = document.getElementById("cmp-tabs");
  if (!tabs) return;
  var list = document.getElementById("cmp-list");
  var out = document.getElementById("cmp-out");
  var soloDif = document.getElementById("cmp-solo-dif");
  var MAX = 4;
  var state = { sub: CA.orden[0], sel: [] };

  function prodsOf(sub) {
    return CA.productos.filter(function (p) { return p.sub === sub; });
  }

  function readHash() {
    var h = decodeURIComponent((location.hash || "").slice(1));
    if (!h) return;
    var parts = h.split("--");
    if (CA.subs[parts[0]]) {
      state.sub = parts[0];
      var all = prodsOf(state.sub).map(function (p) { return p.slug; });
      if (parts[1] && all.indexOf(parts[1]) !== -1) {
        state.sel = [parts[1]].concat(all.filter(function (s) { return s !== parts[1]; })).slice(0, Math.min(3, all.length));
      } else {
        state.sel = all.slice(0, MAX);
      }
    }
  }

  function renderTabs() {
    tabs.innerHTML = CA.orden.map(function (s) {
      var on = s === state.sub;
      return '<button type="button" role="tab" aria-selected="' + on + '" data-sub="' + s + '">' + esc(CA.subs[s].nombre) + "</button>";
    }).join("");
  }

  function renderList() {
    list.innerHTML = prodsOf(state.sub).map(function (p) {
      var checked = state.sel.indexOf(p.slug) !== -1;
      var disabled = !checked && state.sel.length >= MAX;
      return '<label><input type="checkbox" value="' + esc(p.slug) + '"' + (checked ? " checked" : "") + (disabled ? " disabled" : "") + "> " + esc(p.nombre) + "</label>";
    }).join("");
  }

  function renderTable() {
    var sel = prodsOf(state.sub).filter(function (p) { return state.sel.indexOf(p.slug) !== -1; });
    if (sel.length < 2) {
      out.innerHTML = '<p class="cmp-empty">Marca al menos dos modelos para compararlos.</p>';
      return;
    }
    var campos = CA.subs[state.sub].campos;
    var head = '<thead><tr><th scope="col"><span class="sr">Característica</span></th>' + sel.map(function (p) {
      return '<th scope="col"><div class="cmp-head-ico">' + icon(CA.subs[p.sub].icono) + '</div><a href="' + esc(p.url) + '">' + esc(p.nombre) + "</a></th>";
    }).join("") + "</tr></thead>";
    var rows = campos.map(function (c) {
      var vals = sel.map(function (p) { return p.specs[c] || "—"; });
      var dif = vals.some(function (v) { return v !== vals[0]; });
      if (soloDif.checked && !dif) return "";
      return '<tr class="' + (dif ? "dif" : "") + '"><th scope="row">' + esc(c) + "</th>" + vals.map(function (v) { return "<td>" + esc(v) + "</td>"; }).join("") + "</tr>";
    }).join("");
    var buy = '<tr><th scope="row">Comprar</th>' + sel.map(function (p) {
      return '<td><a class="btn btn-tienda" href="' + esc(p.tienda) + '" target="_blank" rel="nofollow sponsored noopener">Ver en Mercado Libre</a></td>';
    }).join("") + "</tr>";
    out.innerHTML = '<table class="cmp-table">' + head + "<tbody>" + rows + buy + "</tbody></table>";
  }

  function renderAll() { renderTabs(); renderList(); renderTable(); }

  tabs.addEventListener("click", function (ev) {
    var b = ev.target.closest("button[data-sub]");
    if (!b) return;
    state.sub = b.getAttribute("data-sub");
    state.sel = prodsOf(state.sub).slice(0, Math.min(3, MAX)).map(function (p) { return p.slug; });
    try { history.replaceState(null, "", "#" + state.sub); } catch (e) {}
    renderAll();
  });
  list.addEventListener("change", function (ev) {
    var cb = ev.target;
    if (cb.type !== "checkbox") return;
    if (cb.checked) { if (state.sel.length < MAX) state.sel.push(cb.value); }
    else { state.sel = state.sel.filter(function (s) { return s !== cb.value; }); }
    renderList(); renderTable();
  });
  soloDif.addEventListener("change", renderTable);
  window.addEventListener("hashchange", function () { readHash(); renderAll(); });

  state.sel = prodsOf(state.sub).slice(0, 3).map(function (p) { return p.slug; });
  readHash();
  renderAll();
})();

/* Lo quieres: guardados, vistos recientemente, compartir, búsqueda por ?q=, cuenta regresiva y modo app. */
(function () {
  "use strict";
  var CA = window.CA || { productos: [], subs: {}, iconos: {} };
  var BY = {};
  CA.productos.forEach(function (p) { BY[p.slug] = p; });

  function get(k) { try { return JSON.parse(localStorage.getItem(k) || "[]"); } catch (e) { return []; } }
  function set(k, v) { try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) {} }
  function esc(s) {
    return String(s).replace(/[&<>"']/g, function (c) {
      return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c];
    });
  }
  function toast(msg) {
    var t = document.createElement("div");
    t.className = "toast"; t.setAttribute("role", "status"); t.textContent = msg;
    document.body.appendChild(t);
    setTimeout(function () { t.remove(); }, 2200);
  }
  function card(p) {
    var sub = CA.subs[p.sub] || { nombre: "", icono: "" };
    var ico = '<svg class="card-ico" viewBox="0 0 64 64" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">' + (CA.iconos[sub.icono] || "") + "</svg>";
    return '<article class="card"><a class="card-media" href="' + esc(p.url) + '" tabindex="-1" aria-hidden="true">' + ico + "</a>" +
      '<div class="card-body"><p class="eyebrow">' + esc(p.marca) + " · " + esc(sub.nombre) + "</p>" +
      '<h3 class="card-title"><a href="' + esc(p.url) + '">' + esc(p.nombre) + "</a></h3>" +
      '<ul class="chips">' + p.destacados.map(function (d) { return "<li>" + esc(d) + "</li>"; }).join("") + "</ul>" +
      '<div class="card-actions"><a class="btn btn-ghost" href="' + esc(p.url) + '">Ver ficha</a>' +
      '<a class="btn btn-tienda" href="' + esc(p.tienda) + '" target="_blank" rel="nofollow sponsored noopener">Ver en Mercado Libre</a></div></div></article>';
  }

  /* ---------- Guardados ---------- */
  var FAV = "ca_guardados";
  function favs() { return get(FAV).filter(function (s) { return BY[s]; }); }
  function isFav(s) { return favs().indexOf(s) !== -1; }
  function paint() {
    var n = favs().length;
    document.querySelectorAll("[data-fav-count]").forEach(function (el) { el.textContent = n; el.hidden = !n; });
    document.querySelectorAll("[data-fav]").forEach(function (b) {
      var on = isFav(b.getAttribute("data-fav"));
      b.setAttribute("aria-pressed", on);
      var ico = b.querySelector(".fav-ico"), txt = b.querySelector(".fav-txt");
      if (ico) ico.textContent = on ? "♥" : "♡";
      if (txt) txt.textContent = on ? "Guardado" : "Guardar";
      if (b.classList.contains("card-fav")) {
        b.textContent = on ? "♥" : "♡";
        b.setAttribute("aria-label", (on ? "Quitar de guardados: " : "Guardar: ") + (BY[b.getAttribute("data-fav")] || {}).nombre);
      }
    });
  }
  function toggle(s) {
    var l = favs(), i = l.indexOf(s);
    if (i === -1) { l.unshift(s); toast("Guardado. Lo encuentras en Mis guardados."); }
    else { l.splice(i, 1); toast("Quitado de tus guardados."); }
    set(FAV, l); paint(); renderGuardados();
  }
  function addCardHearts(root) {
    (root || document).querySelectorAll(".card").forEach(function (c) {
      if (c.querySelector(".card-fav")) return;
      var a = c.querySelector('.card-title a[href^="producto-"]');
      if (!a) return;
      var s = a.getAttribute("href").replace(/^producto-|\.html$/g, "");
      if (!BY[s]) return;
      var b = document.createElement("button");
      b.type = "button"; b.className = "card-fav"; b.setAttribute("data-fav", s);
      c.appendChild(b);
    });
  }
  document.addEventListener("click", function (ev) {
    var b = ev.target.closest("[data-fav]");
    if (b) { ev.preventDefault(); toggle(b.getAttribute("data-fav")); }
  });
  function renderGuardados() {
    var box = document.getElementById("guardados-lista");
    if (!box) return;
    var l = favs();
    box.innerHTML = l.map(function (s) { return card(BY[s]); }).join("");
    document.getElementById("guardados-vacio").hidden = l.length > 0;
    addCardHearts(box);
  }

  /* ---------- Vistos recientemente ---------- */
  var VISTOS = "ca_vistos";
  var main = document.querySelector("main[data-producto]");
  if (main) {
    var s = main.getAttribute("data-producto");
    var v = get(VISTOS).filter(function (x) { return x !== s; });
    v.unshift(s); set(VISTOS, v.slice(0, 8));
  }
  var vbox = document.getElementById("vistos");
  if (vbox) {
    var vl = get(VISTOS).filter(function (x) { return BY[x]; }).slice(0, 4);
    if (vl.length) {
      vbox.innerHTML = vl.map(function (x) { return card(BY[x]); }).join("");
      document.getElementById("vistos-sec").hidden = false;
    }
  }

  /* ---------- Compartir ---------- */
  document.querySelectorAll("[data-share]").forEach(function (box) {
    var url = box.getAttribute("data-url"), title = box.getAttribute("data-title");
    if (location.protocol.indexOf("http") === 0 && url.indexOf("tudominio.mx") !== -1) url = location.href.split("#")[0];
    var copy = box.querySelector("[data-copy]");
    if (copy) copy.addEventListener("click", function () {
      var done = function () { toast("Enlace copiado"); };
      if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(url).then(done, function () { prompt("Copia el enlace:", url); });
      else { prompt("Copia el enlace:", url); }
    });
    var nat = box.querySelector("[data-native]");
    if (nat && navigator.share) {
      nat.hidden = false;
      nat.addEventListener("click", function () { navigator.share({ title: title, url: url }).catch(function () {}); });
    }
  });

  /* ---------- Búsqueda desde la URL (?q=freidora) ---------- */
  var input = document.getElementById("buscar");
  if (input) {
    var q = new URLSearchParams(location.search).get("q");
    if (q) { input.value = q; input.dispatchEvent(new Event("input")); input.focus(); }
  }

  /* ---------- Cuenta regresiva del Buen Fin ---------- */
  document.querySelectorAll("[data-countdown]").forEach(function (el) {
    var ini = new Date(el.getAttribute("data-countdown")), fin = new Date(el.getAttribute("data-end"));
    var now = new Date();
    if (now >= fin) return;
    if (now >= ini) { el.textContent = "¡Ya empezó! Termina el 17 de noviembre"; el.hidden = false; return; }
    var d = Math.ceil((ini - now) / 86400000);
    el.textContent = d === 1 ? "Empieza mañana" : "Faltan " + d + " días";
    el.hidden = false;
  });

  /* ---------- App instalable ---------- */
  if ("serviceWorker" in navigator && location.protocol === "https:") {
    window.addEventListener("load", function () { navigator.serviceWorker.register("sw.js").catch(function () {}); });
  }

  addCardHearts();
  paint();
  renderGuardados();
})();
