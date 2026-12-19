/* Compra Atinada: guardados, vistos recientemente, compartir, búsqueda por ?q=, cuenta regresiva y modo app. */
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
