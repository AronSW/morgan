(function () {
  "use strict";
  var konserter = (window.KONSERTER || []).slice().sort(function (a, b) {
    return String(b.dato || "").localeCompare(String(a.dato || ""));
  });
  var rot = document.getElementById("konserter");
  rot.textContent = "";

  if (!konserter.length) {
    rot.innerHTML = '<p class="tom">Ingen konserter er lagt inn ennå. Kom tilbake senere!</p>';
    return;
  }

  function el(tag, attrs, tekst) {
    var e = document.createElement(tag);
    for (var k in attrs || {}) e.setAttribute(k, attrs[k]);
    if (tekst) e.textContent = tekst;
    return e;
  }

  function formatDato(iso) {
    var d = new Date(iso + "T12:00:00");
    if (isNaN(d)) return iso || "";
    return d.toLocaleDateString("nb-NO", { day: "numeric", month: "long", year: "numeric" });
  }

  function lagVideo(v) {
    var fig = el("figure");
    var tittel = v.tekst || "Video";
    if (v.youtube) {
      fig.appendChild(el("iframe", {
        src: "https://www.youtube-nocookie.com/embed/" + encodeURIComponent(v.youtube),
        title: tittel, loading: "lazy", allowfullscreen: "",
        allow: "accelerometer; encrypted-media; gyroscope; picture-in-picture; fullscreen",
        referrerpolicy: "strict-origin-when-cross-origin"
      }));
    } else if (v.vimeo) {
      fig.appendChild(el("iframe", {
        src: "https://player.vimeo.com/video/" + encodeURIComponent(v.vimeo) + "?dnt=1",
        title: tittel, loading: "lazy", allowfullscreen: "",
        allow: "fullscreen; picture-in-picture"
      }));
    } else if (v.fil) {
      var video = el("video", { controls: "", preload: "metadata", playsinline: "" });
      video.appendChild(el("source", { src: "video/" + v.fil }));
      fig.appendChild(video);
    } else {
      return null;
    }
    if (v.tekst) fig.appendChild(el("figcaption", {}, v.tekst));
    return fig;
  }

  // Alle bilder på siden, i rekkefølge, for bla-funksjonen i lysboksen.
  var alleBilder = [];

  konserter.forEach(function (k) {
    var sek = el("section", { class: "konsert" });
    sek.appendChild(el("h2", {}, k.tittel || "Konsert"));
    var meta = [k.dato && formatDato(k.dato), k.sted].filter(Boolean).join(" · ");
    if (meta) sek.appendChild(el("p", { class: "meta" }, meta));
    if (k.beskrivelse) sek.appendChild(el("p", { class: "beskrivelse" }, k.beskrivelse));

    var videoer = (k.videoer || []).map(lagVideo).filter(Boolean);
    if (videoer.length) {
      var vd = el("div", { class: "videoer" });
      videoer.forEach(function (f) { vd.appendChild(f); });
      sek.appendChild(vd);
    }

    if ((k.bilder || []).length) {
      var bd = el("div", { class: "bilder" });
      k.bilder.forEach(function (b) {
        var indeks = alleBilder.length;
        var tekst = b.tekst || (k.tittel || "Konsertbilde");
        alleBilder.push({ src: "bilder/" + b.fil, tekst: b.tekst || "", alt: tekst });
        var knapp = el("button", { type: "button", "aria-label": "Vis bilde: " + tekst });
        knapp.appendChild(el("img", { src: "bilder/" + b.fil, alt: tekst, loading: "lazy" }));
        knapp.addEventListener("click", function () { vis(indeks); });
        bd.appendChild(knapp);
      });
      sek.appendChild(bd);
    }
    rot.appendChild(sek);
  });

  // Lysboks
  var boks = document.getElementById("lysboks");
  var bilde = boks.querySelector("img");
  var tekstEl = boks.querySelector("p");
  var naa = 0;

  function vis(i) {
    naa = (i + alleBilder.length) % alleBilder.length;
    var b = alleBilder[naa];
    bilde.src = b.src;
    bilde.alt = b.alt;
    tekstEl.textContent = b.tekst;
    if (!boks.open) boks.showModal();
  }
  boks.querySelector(".lukk").addEventListener("click", function () { boks.close(); });
  boks.querySelector(".forrige").addEventListener("click", function () { vis(naa - 1); });
  boks.querySelector(".neste").addEventListener("click", function () { vis(naa + 1); });
  boks.addEventListener("click", function (e) { if (e.target === boks) boks.close(); });
  document.addEventListener("keydown", function (e) {
    if (!boks.open) return;
    if (e.key === "ArrowLeft") vis(naa - 1);
    if (e.key === "ArrowRight") vis(naa + 1);
  });
  var x0 = null;
  boks.addEventListener("touchstart", function (e) { x0 = e.touches[0].clientX; }, { passive: true });
  boks.addEventListener("touchend", function (e) {
    if (x0 === null) return;
    var dx = e.changedTouches[0].clientX - x0;
    if (Math.abs(dx) > 50) vis(naa + (dx < 0 ? 1 : -1));
    x0 = null;
  });
})();
