/* Články: ukazovateľ čítania, zdieľanie, video až po ťuknutí. Bez JavaScriptu stránka funguje aj tak. */
(function(){
  'use strict';
  var cl = document.querySelector('.clanok'); if(!cl) return;
  var min = +cl.getAttribute('data-minuty') || 1;
  var lista = document.querySelector('.citanie');
  if(lista) zastavky(); else ukazovatel();

  // článok bez zastávok: tenký pásik hore a zostávajúci čas dole
  function ukazovatel(){
    var pas = document.querySelector('.citanie-ukazovatel'), ost = document.querySelector('.citanie-ostava'); if(!pas) return;
    function skrol(){
      var r = cl.getBoundingClientRect(), dl = r.height - innerHeight; if(dl <= 0) return;
      var p = Math.min(1, Math.max(0, -r.top / dl));
      pas.hidden = false; pas.firstChild.style.transform = 'scaleX(' + p + ')';
      ost.hidden = !(p > .04 && p < .93);
      ost.textContent = 'ešte ' + Math.max(1, Math.round(min * (1 - p))) + ' min';
    }
    addEventListener('scroll', skrol, {passive:true}); skrol();
  }

  // článok so zastávkami: lišta hore (3 z 8 · Klíma · ešte 11 min), dieliky podľa dĺžky, po ťuknutí zoznam
  function zastavky(){
    var tl = lista.querySelector('button'), kde = lista.querySelector('.citanie__kde'), ost = lista.querySelector('.citanie__ostava');
    var pas = lista.querySelector('.citanie__pas'), zoz = lista.querySelector('.citanie__zoznam');
    var odk = document.querySelectorAll('.zastavky a'), telo = document.querySelector('.clanok-text');
    var koniec = document.querySelector('.clanok-zdroje') || document.querySelector('.clanok-koniec'), hl = document.querySelector('.hlavicka');
    var uvod = +lista.getAttribute('data-uvod') || 0, spolu = uvod, z = [], teraz = -2, videne = {};
    Array.prototype.forEach.call(odk, function(a, i){
      var id = a.getAttribute('href').slice(1), w = +a.getAttribute('data-slova'), d = document.createElement('span'), li = a.parentNode.cloneNode(true);
      d.style.flexGrow = w; d.appendChild(document.createElement('i')); pas.appendChild(d); zoz.appendChild(li);
      spolu += w; z.push({h:document.getElementById(id), w:w, d:d.firstChild, a:li.firstChild, n:a.querySelector('span').textContent});
    });
    function otvor(ano){ zoz.hidden = !ano; tl.setAttribute('aria-expanded', ano ? 'true' : 'false'); lista.classList.toggle('citanie--otvorene', ano); }
    tl.addEventListener('click', function(){ otvor(zoz.hidden); });
    zoz.addEventListener('click', function(e){ if(e.target.closest('a')) otvor(false); });
    document.addEventListener('click', function(e){ if(!zoz.hidden && !lista.contains(e.target)) otvor(false); });
    document.addEventListener('keydown', function(e){ if(e.key === 'Escape' && !zoz.hidden){ otvor(false); tl.focus(); } });
    function skrol(){
      cakaj = false;
      var ciara = innerHeight * .45, zac = telo.getBoundingClientRect().top, kon = koniec.getBoundingClientRect().top, i, t = -1, preslo = 0;
      var body = z.map(function(x){ return x.h.getBoundingClientRect().top; }); body.push(kon);
      for(i = 0; i < z.length; i++) if(body[i] <= ciara) t = i;
      function podiel(a, b){ return Math.min(1, Math.max(0, (ciara - a) / Math.max(1, b - a))); }
      preslo = uvod * podiel(zac, body[0]);
      for(i = 0; i < z.length; i++){ var p = podiel(body[i], body[i + 1]); preslo += z[i].w * p; z[i].d.style.transform = 'scaleX(' + p + ')'; }
      var vidno = zac < 0 && kon > 80;
      if(!vidno && !zoz.hidden) otvor(false);
      lista.hidden = !vidno;
      ost.textContent = 'ešte ' + Math.max(1, Math.round(min * (1 - preslo / spolu))) + ' min';
      if(t !== teraz){
        teraz = t; kde.innerHTML = '';
        if(t < 0) kde.textContent = 'Úvod'; else { var b = document.createElement('b'); b.textContent = (t + 1) + ' z ' + z.length; kde.appendChild(b); kde.appendChild(document.createTextNode(' · ' + z[t].n)); }
        z.forEach(function(x, k){ x.a.classList.toggle('je', k === t); x.a.classList.toggle('bolo', k < t); if(k === t) x.a.setAttribute('aria-current', 'true'); else x.a.removeAttribute('aria-current'); });
      }
      // anonymné počítanie: po ktorú zastávku ľudia dočítajú (bez cookies)
      if(t >= 0 && !videne[t] && window.umami){ videne[t] = 1; umami.track('zastavka', {cislo:t + 1, nazov:z[t].n}); }
      if(kon < innerHeight && !videne.k && window.umami){ videne.k = 1; umami.track('clanok-docitany'); }
    }
    var cakaj = false;
    function naplanuj(){ if(!cakaj){ cakaj = true; requestAnimationFrame(skrol); } }
    // keď sa pri skrolovaní nahor vráti menu webu, lišta sa posunie pod neho
    function podMenu(){ lista.style.transform = hl && !hl.classList.contains('skryta') ? 'translateY(' + hl.offsetHeight + 'px)' : ''; }
    if(hl && window.MutationObserver) new MutationObserver(podMenu).observe(hl, {attributes:true, attributeFilter:['class']});
    addEventListener('scroll', naplanuj, {passive:true}); addEventListener('resize', function(){ podMenu(); naplanuj(); }); podMenu(); skrol();
  }

  // staršie prehliadače samy nerozbalia zoznam zdrojov pri skoku z čísla v texte
  var zd = document.querySelector('.clanok-zdroje');
  Array.prototype.forEach.call(document.querySelectorAll('.pozn a'), function(a){
    a.addEventListener('click', function(){ if(zd) zd.open = true; });
  });

  var z = document.querySelector('.zdielat');
  if(z) z.addEventListener('click', function(e){
    var url = document.querySelector('link[rel="canonical"]').href, titul = document.querySelector('h1').textContent;
    var sp = document.querySelector('.zdielat__sprava');
    if(navigator.share){ e.preventDefault(); navigator.share({title:titul, url:url}).catch(function(){}); }
    else if(navigator.clipboard){ e.preventDefault(); navigator.clipboard.writeText(url).then(function(){ sp.textContent = 'Odkaz je skopírovaný.'; }, function(){ location.href = z.href; }); }
  });

  // box na konci článku: clanky/stretnutie.php → SmartEmailing, každá zaškrtnutá voľba do vlastného zoznamu
  Array.prototype.forEach.call(document.querySelectorAll('form[data-stretnutie]'), function(st){
    var volby = st.querySelectorAll('input[name="co[]"]');
    // pozvánka s dátumom po termíne zmizne
    Array.prototype.forEach.call(st.querySelectorAll('[data-do]'), function(v){ if(Date.now() > Date.parse(v.getAttribute('data-do'))) v.parentNode.removeChild(v); });
    var stS = st.querySelector('.formular__sprava'), stT = st.querySelector('button[type=submit]');
    var stH = function(ok, kod){
      stS.textContent = st.getAttribute(ok ? 'data-ok' : (kod === 'email' ? 'data-email' : kod === 'vyber' ? 'data-vyber' : kod === 'meno' ? 'data-meno' : 'data-chyba'));
      if(ok){ st.classList.add('formular--hotovo'); if(window.umami) umami.track('stretnutie'); }
    };
    var stV = /[?&]stretnutie=([a-z]+)/.exec(location.search); if(stV) stH(stV[1] === 'ok', stV[1]);
    if(window.fetch && window.FormData) st.addEventListener('submit', function(e){
      e.preventDefault(); if(stT.disabled) return;
      if(volby.length && !st.querySelector('input[name="co[]"]:checked')) return stH(false, 'vyber');
      stT.disabled = true; stS.textContent = st.getAttribute('data-caka');
      fetch(st.action, {method:'POST', body:new FormData(st), headers:{'Accept':'application/json'}})
        .then(function(o){ return o.json(); }).then(function(d){ stH(d && d.ok, d && d.kod); })
        .catch(function(){ stH(false, 'server'); }).then(function(){ stT.disabled = false; });
    });
  });

  // počítadlo čitateľov: clanky/citatelia.php. Čitateľ = 30 sekúnd na otvorenej stránke a aspoň jedno posunutie, z prehliadača raz.
  var cit = document.querySelector('.citatelia');
  if(cit && window.fetch && window.URLSearchParams){
    var citC = location.pathname.replace(/\/(index\.html)?$/, '').split('/').pop(), citK = 'kompas-citane-' + citC, citS = 0, citP = false, citB = false;
    var citU = function(d){
      if(!d || !(d.pocet >= 20)) return;   // pod 20 sa číslo neukazuje
      cit.textContent = ' · čítalo\u00a0už\u00a0' + String(d.pocet).replace(/\B(?=(\d{3})+$)/g, '\u00a0') + '\u00a0ľudí'; cit.hidden = false;
    };
    var citF = function(o){ return fetch('../citatelia.php' + (o ? '' : '?clanok=' + citC), o || {cache:'no-store'}).then(function(r){ return r.ok ? r.json() : null; }); };
    citF().then(citU).catch(function(){});
    try { citB = localStorage.getItem(citK) === '1'; } catch(e){}
    if(!citB){
      addEventListener('scroll', function(){ citP = true; }, {passive:true, once:true});
      var citT = setInterval(function(){
        if(document.visibilityState !== 'visible') return;
        if(++citS < 30 || !citP) return;
        clearInterval(citT);
        citF({method:'POST', body:new URLSearchParams({clanok:citC})}).then(function(d){
          if(d){ try { localStorage.setItem(citK, '1'); } catch(e){} citU(d); }
        }).catch(function(){});
      }, 1000);
    }
  }

  var nad = document.querySelector('.nadych-clanok');
  if(nad && window.IntersectionObserver) new IntersectionObserver(function(z, o){
    if(z[0].isIntersecting){ nad.classList.add('dycha'); o.disconnect(); }
  }, {threshold:.6}).observe(nad);

  var kop = document.querySelector('.kopirovat');
  if(kop) kop.addEventListener('click', function(){
    var url = document.querySelector('link[rel="canonical"]').href, sp = document.querySelector('.zdielat__sprava');
    function rucne(){ sp.textContent = url; }
    if(navigator.clipboard) navigator.clipboard.writeText(url).then(function(){ sp.textContent = 'Odkaz je skopírovaný.'; }, rucne); else rucne();
  });

  Array.prototype.forEach.call(document.querySelectorAll('[data-video]'), function(a){
    a.addEventListener('click', function(e){
      e.preventDefault();
      var f = document.createElement('iframe');
      f.src = 'https://www.youtube-nocookie.com/embed/' + a.getAttribute('data-video') + '?autoplay=1';
      f.title = a.getAttribute('data-nazov'); f.allow = 'autoplay; encrypted-media; picture-in-picture'; f.allowFullscreen = true;
      f.referrerPolicy = 'strict-origin-when-cross-origin';
      a.replaceWith(f);
    });
  });
})();
