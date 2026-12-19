/* Compra Atinada: buscador de inicio y comparador. Lee los datos de datos.js (window.CA). */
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
