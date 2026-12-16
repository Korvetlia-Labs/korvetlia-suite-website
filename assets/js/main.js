/* Korvetlia Suite - navegacao mobile. Sem dependencias e sem telemetria. */
(function () {
  "use strict";

  var toggle = document.querySelector(".nav-toggle");
  var nav = document.getElementById("menu-principal");
  if (!toggle || !nav) return;

  function fechar() {
    nav.classList.remove("aberto");
    toggle.setAttribute("aria-expanded", "false");
  }

  toggle.addEventListener("click", function () {
    var aberto = nav.classList.toggle("aberto");
    toggle.setAttribute("aria-expanded", aberto ? "true" : "false");
  });

  nav.addEventListener("click", function (evento) {
    if (evento.target.closest("a")) fechar();
  });

  document.addEventListener("keydown", function (evento) {
    if (evento.key === "Escape") fechar();
  });

  window.addEventListener("resize", function () {
    if (window.innerWidth > 820) fechar();
  });
})();
