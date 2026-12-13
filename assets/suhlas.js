/* =========================================================================
   SÚHLAS S COOKIES + META PIXEL
   -------------------------------------------------------------------------
   - Lišta sa ukáže, kým návštevník nevyberie Súhlasím alebo Nesúhlasím.
     Obe tlačidlá vyzerajú rovnako (súhlas nesmie byť zvýraznený).
   - Meta pixel sa načíta až po súhlase. Bez súhlasu sa nič neposiela.
   - CompleteRegistration sa pošle len po skutočnej registrácii:
     kompas.js po úspešnom odoslaní formulára zapíše značku 'kompas-meta-reg'
     a stránka /gabor-qa/vitajte/ ju tu spotrebuje. Otvorenie stránky z mailu
     (vitajte/?k=…) sa nezapočíta.
   - fbclid z reklamy si podržíme, aby sa registrácia priradila k reklame,
     aj keď človek súhlasí až neskôr.
   - Umami je bez cookies, súhlas nepotrebuje a beží ďalej ako doteraz.
   - Odkaz „Nastavenia cookies“ sa doplní do pätičky (nav Právne informácie).
   Vloženie do <head>: <script defer src="/assets/suhlas.js?v=…"></script>
   ========================================================================= */
(function () {
  'use strict';

  var PIXEL_ID = '510974531616735';         // Pixel_kompasregeneracie.sk
  var KLUC = 'kompas-suhlas';               // localStorage: 'ano' | 'nie'
  var COOKIE = 'kompas_suhlas';             // to isté ako cookie (vidí ho aj server)
  var DNI = 180;                            // ako dlho si voľbu pamätáme
  var REG = 'kompas-meta-reg';              // značka z kompas.js po úspešnej registrácii

  var lang = (document.documentElement.lang || 'sk').toLowerCase().slice(0, 2);
  var TEXTY = {
    sk: { text: 'Aby sme vedeli, koľko ľudí k nám priviedla reklama na Facebooku a Instagrame, radi by sme použili Meta pixel. Spustí sa len s vaším súhlasom.',
          ano: 'Súhlasím', nie: 'Nesúhlasím', viac: 'Ochrana súkromia', nastavenia: 'Nastavenia cookies', nazov: 'Súhlas s cookies' },
    cs: { text: 'Abychom věděli, kolik lidí k nám přivedla reklama na Facebooku a Instagramu, rádi bychom použili Meta pixel. Spustí se jen s vaším souhlasem.',
          ano: 'Souhlasím', nie: 'Nesouhlasím', viac: 'Ochrana soukromí', nastavenia: 'Nastavení cookies', nazov: 'Souhlas s cookies' },
    en: { text: 'To see how many people found us through ads on Facebook and Instagram, we would like to use the Meta pixel. It only runs with your consent.',
          ano: 'Accept', nie: 'Decline', viac: 'Privacy', nastavenia: 'Cookie settings', nazov: 'Cookie consent' }
  };
  var T = TEXTY[lang] || TEXTY.sk;

  /* ---------- uloženie voľby ---------- */
  function citaj() {
    try { var v = localStorage.getItem(KLUC); if (v) return v; } catch (e) {}
    var m = document.cookie.match(new RegExp('(?:^|; )' + COOKIE + '=([^;]*)'));
    return m ? m[1] : null;
  }
  function uloz(v) {
    try { localStorage.setItem(KLUC, v); } catch (e) {}
    document.cookie = COOKIE + '=' + v + '; max-age=' + (DNI * 86400) + '; path=/; SameSite=Lax; Secure';
  }
  function zmazFbCookies() {
    var dom = location.hostname.replace(/^www\./, '');
    ['_fbp', '_fbc'].forEach(function (c) {
      document.cookie = c + '=; max-age=0; path=/';
      document.cookie = c + '=; max-age=0; path=/; domain=.' + dom;
    });
  }

  /* ---------- fbclid si podržíme, kým nepríde súhlas ---------- */
  try {
    var fbclid = new URLSearchParams(location.search).get('fbclid');
    if (fbclid) sessionStorage.setItem('kompas-fbclid', JSON.stringify({ id: fbclid, t: Date.now() }));
  } catch (e) {}

  function doplnFbc() {
    if (/(?:^|; )_fbc=/.test(document.cookie)) return;
    try {
      var s = JSON.parse(sessionStorage.getItem('kompas-fbclid') || 'null');
      if (s && s.id) document.cookie = '_fbc=fb.1.' + s.t + '.' + s.id + '; max-age=' + (90 * 86400) + '; path=/; SameSite=Lax; Secure';
    } catch (e) {}
  }

  /* ---------- Meta pixel (len po súhlase) ---------- */
  var pixelBezi = false;
  function spustiPixel() {
    if (pixelBezi) return;
    pixelBezi = true;
    doplnFbc();
    /* oficiálny základný kód Meta pixelu */
    !function (f, b, e, v, n, t, s) {
      if (f.fbq) return; n = f.fbq = function () { n.callMethod ? n.callMethod.apply(n, arguments) : n.queue.push(arguments); };
      if (!f._fbq) f._fbq = n; n.push = n; n.loaded = !0; n.version = '2.0'; n.queue = [];
      t = b.createElement(e); t.async = !0; t.src = v; s = b.getElementsByTagName(e)[0]; s.parentNode.insertBefore(t, s);
    }(window, document, 'script', 'https://connect.facebook.net/en_US/fbevents.js');
    window.fbq('set', 'autoConfig', false, PIXEL_ID); // pixel nezbiera kliky ani texty zo stránky
    window.fbq('init', PIXEL_ID);
    window.fbq('track', 'PageView');
    registracia();
  }

  /* ---------- CompleteRegistration: len po skutočnej registrácii ---------- */
  function registracia() {
    if (!pixelBezi) return;                 // bez súhlasu nič
    var znacka = null;
    try { znacka = sessionStorage.getItem(REG); } catch (e) {}
    if (!znacka) return;
    try { sessionStorage.removeItem(REG); } catch (e) {}
    window.fbq('track', 'CompleteRegistration',
      { content_name: 'Gabor Mate ADHD Q&A', currency: 'EUR', value: 0 },
      { eventID: 'reg-' + znacka });
  }

  /* ---------- lišta ---------- */
  var lista;
  function css() {
    if (document.getElementById('kompas-cookies-css')) return;
    var s = document.createElement('style');
    s.id = 'kompas-cookies-css';
    s.textContent =
      '.kompas-cookies{position:fixed;left:12px;right:12px;bottom:12px;z-index:9999;max-width:560px;margin:0 auto;' +
      'background:#183533;color:#fffbf6;border-radius:16px;padding:16px 18px;box-shadow:0 10px 40px rgba(24,53,51,.28);' +
      'font-family:Sora,system-ui,sans-serif;font-size:14px;line-height:1.55}' +
      '.kompas-cookies[hidden]{display:none}' +
      '.kompas-cookies p{margin:0 0 12px}' +
      '.kompas-cookies a{color:#fffbf6;text-decoration:underline;text-underline-offset:2px}' +
      '.kompas-cookies__tl{display:flex;gap:10px}' +
      '.kompas-cookies button{flex:1 1 0;min-height:44px;border-radius:999px;border:1.5px solid #fffbf6;background:transparent;' +
      'color:#fffbf6;font:inherit;font-weight:600;cursor:pointer;padding:10px 14px}' +
      '.kompas-cookies button:hover{background:rgba(255,251,246,.12)}' +
      '.kompas-cookies button:focus-visible{outline:3px solid #8eaa93;outline-offset:2px}';
    document.head.appendChild(s);
  }
  function otvor() {
    css();
    if (lista) { lista.hidden = false; lista.querySelector('button').focus(); return; }
    lista = document.createElement('div');
    lista.className = 'kompas-cookies';
    lista.setAttribute('role', 'region');
    lista.setAttribute('aria-label', T.nazov);
    lista.innerHTML =
      '<p>' + T.text + ' <a href="https://kompasregeneracie.sk/ochrana-sukromia/">' + T.viac + '</a></p>' +
      '<div class="kompas-cookies__tl">' +
      '<button type="button" data-volba="nie">' + T.nie + '</button>' +
      '<button type="button" data-volba="ano">' + T.ano + '</button>' +
      '</div>';
    lista.addEventListener('click', function (e) {
      var b = e.target.closest && e.target.closest('button[data-volba]');
      if (!b) return;
      var v = b.getAttribute('data-volba');
      uloz(v);
      lista.hidden = true;
      if (v === 'ano') spustiPixel();
      else {
        zmazFbCookies();
        try { sessionStorage.removeItem(REG); } catch (err) {}
        if (pixelBezi) location.reload();   // odvolaný súhlas: pixel v tejto stránke zastavíme
      }
    });
    document.body.appendChild(lista);
  }

  /* ---------- odkaz „Nastavenia cookies“ v pätičke ---------- */
  function odkazVPaticke() {
    var nav = document.querySelector('.paticka nav[aria-label="Právne informácie"], .paticka nav[aria-label="Právní informace"], .paticka nav[aria-label="Legal information"]');
    if (!nav || nav.querySelector('[data-cookies-nastavenia]')) return;
    var a = document.createElement('a');
    a.href = '#';
    a.setAttribute('data-cookies-nastavenia', '');
    a.textContent = T.nastavenia;
    nav.appendChild(a);
  }

  window.kompasSuhlas = { otvor: otvor, stav: citaj, registracia: function () { registracia(); } };

  function start() {
    var v = citaj();
    if (v === 'ano') spustiPixel();
    else if (v !== 'nie') otvor();
    odkazVPaticke();
    document.addEventListener('click', function (e) {
      var a = e.target.closest && e.target.closest('[data-cookies-nastavenia]');
      if (a) { e.preventDefault(); otvor(); }
    });
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', start);
  else start();
})();
