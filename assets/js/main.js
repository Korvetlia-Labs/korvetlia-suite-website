/* KORVETLIA SUITE — Website institucional
   Interações leves em JavaScript vanilla, sem dependências e sem coleta de dados.
   - Menu móvel acessível (aria-expanded, Escape, foco)
   - Submenu de módulos (desktop e móvel)
   - Ano corrente no rodapé
   - Revelação suave no scroll (opcional; respeita prefers-reduced-motion) */
(function () {
  'use strict';

  var doc = document;
  var root = doc.documentElement;
  var body = doc.body;

  /* ---------------------------------------------------------------------
     Cabeçalho: sombra ao rolar
     --------------------------------------------------------------------- */
  var header = doc.querySelector('.site-header');

  function onScrollHeader() {
    if (!header) return;
    header.classList.toggle('is-scrolled', window.scrollY > 8);
  }

  if (header) {
    onScrollHeader();
    window.addEventListener('scroll', onScrollHeader, { passive: true });
  }

  /* ---------------------------------------------------------------------
     Menu móvel
     --------------------------------------------------------------------- */
  var navToggle = doc.querySelector('.nav-toggle');
  var siteNav = doc.getElementById('menu-principal');

  function setNav(open) {
    if (!navToggle || !siteNav) return;
    navToggle.setAttribute('aria-expanded', open ? 'true' : 'false');
    navToggle.setAttribute('aria-label', open ? 'Fechar menu de navegação' : 'Abrir menu de navegação');
    body.classList.toggle('nav-open', open);
  }

  function isMobileNav() {
    return window.matchMedia('(max-width: 1140px)').matches;
  }

  if (navToggle && siteNav) {
    navToggle.addEventListener('click', function () {
      var open = navToggle.getAttribute('aria-expanded') !== 'true';
      if (open) closeSubmenu();
      setNav(open);
    });

    /* Fechar o menu ao escolher um destino */
    siteNav.addEventListener('click', function (event) {
      var link = event.target.closest('a');
      if (link && isMobileNav()) setNav(false);
    });
  }

  /* ---------------------------------------------------------------------
     Submenu de módulos
     --------------------------------------------------------------------- */
  var subParents = Array.prototype.slice.call(doc.querySelectorAll('.has-submenu'));
  var subToggles = Array.prototype.slice.call(doc.querySelectorAll('.nav-subtoggle'));

  function closeSubmenu(except) {
    subParents.forEach(function (parent) {
      if (parent === except) return;
      parent.classList.remove('is-open');
      var btn = parent.querySelector('.nav-subtoggle');
      if (btn) btn.setAttribute('aria-expanded', 'false');
    });
  }

  subToggles.forEach(function (btn) {
    var parent = btn.closest('.has-submenu');
    var submenu = parent ? parent.querySelector('.submenu') : null;

    btn.addEventListener('click', function () {
      if (!parent) return;
      var willOpen = !parent.classList.contains('is-open');
      closeSubmenu(parent);
      parent.classList.toggle('is-open', willOpen);
      btn.setAttribute('aria-expanded', willOpen ? 'true' : 'false');
    });

    btn.addEventListener('keydown', function (event) {
      if (event.key === 'ArrowDown' && submenu) {
        event.preventDefault();
        if (!parent.classList.contains('is-open')) {
          closeSubmenu(parent);
          parent.classList.add('is-open');
          btn.setAttribute('aria-expanded', 'true');
        }
        var first = submenu.querySelector('a');
        if (first) first.focus();
      }
    });
  });

  /* Clique fora fecha o submenu */
  doc.addEventListener('click', function (event) {
    if (!event.target.closest('.has-submenu')) closeSubmenu();
  });

  /* Escape fecha submenu e menu móvel, devolvendo o foco */
  doc.addEventListener('keydown', function (event) {
    if (event.key !== 'Escape') return;

    var openSub = doc.querySelector('.has-submenu.is-open');
    if (openSub) {
      closeSubmenu();
      var subBtn = openSub.querySelector('.nav-subtoggle');
      if (subBtn) subBtn.focus();
      return;
    }

    if (navToggle && navToggle.getAttribute('aria-expanded') === 'true') {
      setNav(false);
      navToggle.focus();
    }
  });

  /* Com o menu móvel aberto, mantém o foco do teclado dentro do cabeçalho */
  doc.addEventListener('keydown', function (event) {
    if (event.key !== 'Tab' || !header || !navToggle) return;
    if (navToggle.getAttribute('aria-expanded') !== 'true' || !isMobileNav()) return;

    var focusables = Array.prototype.slice.call(
      header.querySelectorAll('a[href], button:not([disabled])')
    ).filter(function (el) {
      return el.offsetWidth > 0 || el.offsetHeight > 0 || el.getClientRects().length > 0;
    });
    if (!focusables.length) return;

    var first = focusables[0];
    var last = focusables[focusables.length - 1];

    if (event.shiftKey && doc.activeElement === first) {
      event.preventDefault();
      last.focus();
    } else if (!event.shiftKey && doc.activeElement === last) {
      event.preventDefault();
      first.focus();
    }
  });

  /* Ao voltar para o layout desktop, normaliza o estado do menu */
  var desktopQuery = window.matchMedia('(min-width: 1141px)');
  function handleViewportChange(event) {
    if (event.matches) {
      setNav(false);
      closeSubmenu();
    }
  }

  if (typeof desktopQuery.addEventListener === 'function') {
    desktopQuery.addEventListener('change', handleViewportChange);
  } else if (typeof desktopQuery.addListener === 'function') {
    desktopQuery.addListener(handleViewportChange);
  }

  /* ---------------------------------------------------------------------
     Ano corrente
     --------------------------------------------------------------------- */
  var year = String(new Date().getFullYear());
  Array.prototype.forEach.call(doc.querySelectorAll('[data-year]'), function (el) {
    el.textContent = year;
  });

  /* ---------------------------------------------------------------------
     Revelação suave no scroll
     Só é ativada quando há suporte e o usuário não pediu movimento reduzido.
     Sem JS (ou com movimento reduzido), todo o conteúdo permanece visível.
     --------------------------------------------------------------------- */
  var reduceMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var revealItems = Array.prototype.slice.call(doc.querySelectorAll('[data-reveal]'));

  if (revealItems.length && 'IntersectionObserver' in window && !reduceMotion) {
    root.classList.add('reveal-ready');

    var observer = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) {
          entry.target.classList.add('is-visible');
          observer.unobserve(entry.target);
        }
      });
    }, { rootMargin: '0px 0px -8% 0px', threshold: 0.08 });

    revealItems.forEach(function (el) {
      observer.observe(el);
    });

    window.addEventListener('beforeprint', function () {
      revealItems.forEach(function (el) {
        el.classList.add('is-visible');
      });
    });
  }
})();
