/* Otázky pre Gabora: rovnaký modul na SK aj CZ stránke, spoločné otázky. */
(function(){
  var el = document.getElementById('otazky'); if(!el) return;
  var R = el.getAttribute('data-r') || 'test';
  var cz = document.documentElement.lang.indexOf('cs') === 0;
  var T = cz ? {
    nadpis:'Otázky pro Gabora', uvod:'Gabor nestihne odpovědět na všechny otázky. Dostane se hlavně na ty s nejvíce hlasy. Když tu najdete otázku podobnou té vaší, dejte jí srdíčko místo psaní nové. Společně ji tak posunete výš.',
    zostava:function(n){return n ? 'Zbývající hlasy: ' + n : 'Rozdali jste všech 5 hlasů.';},
    prazdne:'Zatím tu není žádná otázka. Napište první.', chyba:'Chybí vám tu něco?',
    napis:'Napište svou otázku pro Gabora', poslat:'Poslat otázku',
    pozn:'Jedna otázka na člověka, bez jména.',
    podobne:'Na tohle se už někdo ptá. Chcete jí radši dát hlas?',
    dakujeme:'Děkujeme, vaše otázka je v seznamu.',
    zatvorene:'Otázky jsou teď uzavřené. Děkujeme, že jste se ptali.',
    kratka:'Zkuste otázku napsat trochu celou větou.', siet:'Nepodařilo se to odeslat. Zkuste to prosím ještě jednou.',
    viac:'Zobrazit další otázky', hlas:'Dát hlas'
  } : {
    nadpis:'Otázky pre Gabora', uvod:'Gabor nestihne odpovedať na všetky otázky. Dostane sa hlavne k tým s najviac hlasmi. Keď tu nájdete otázku podobnú vašej, dajte jej srdiečko namiesto písania novej. Spolu ju tak posuniete vyššie.',
    zostava:function(n){return n ? 'Zostávajúce hlasy: ' + n : 'Rozdali ste všetkých 5 hlasov.';},
    prazdne:'Zatiaľ tu nie je žiadna otázka. Napíšte prvú.', chyba:'Chýba vám tu niečo?',
    napis:'Napíšte svoju otázku pre Gabora', poslat:'Poslať otázku',
    pozn:'Jedna otázka na človeka, bez mena.',
    podobne:'Toto sa už niekto pýta. Chcete jej radšej dať hlas?',
    dakujeme:'Ďakujeme, vaša otázka je v zozname.',
    zatvorene:'Otázky sú teraz uzavreté. Ďakujeme, že ste sa pýtali.',
    kratka:'Skúste otázku napísať trochu celou vetou.', siet:'Nepodarilo sa to odoslať. Skúste to prosím ešte raz.',
    viac:'Zobraziť ďalšie otázky', hlas:'Dať hlas'
  };
  function cit(k, d){ try{ return JSON.parse(localStorage.getItem('kompas-otazky-'+R+'-'+k)) || d; }catch(e){ return d; } }
  function daj(k, v){ try{ localStorage.setItem('kompas-otazky-'+R+'-'+k, JSON.stringify(v)); }catch(e){} }
  var kto = cit('kto', null);
  if(!kto){ kto = ''; for(var i=0;i<24;i++) kto += Math.floor(Math.random()*36).toString(36); daj('kto', kto); }
  var moje = cit('moje', []), hlasy = cit('hlasy', []);
  var data = {otvorene:true, otazky:[]}, vsetky = false, poradie = [];

  function h(tag, cls, txt){ var e = document.createElement(tag); if(cls) e.className = cls; if(txt != null) e.textContent = txt; return e; }
  el.appendChild(h('h2','oq-nadpis',T.nadpis));
  el.appendChild(h('p','oq-uvod',T.uvod));
  var stav = h('p','oq-zostava'); el.appendChild(stav);
  var zoznam = h('ul','oq-zoznam'); el.appendChild(zoznam);
  var viac = h('button','oq-viac',T.viac); viac.type='button'; el.appendChild(viac);
  viac.onclick = function(){ vsetky = true; kresli(); };
  var f = h('form','oq-form');
  f.appendChild(h('label','oq-label',T.chyba));
  var ta = h('textarea'); ta.maxLength = 200; ta.rows = 3; ta.placeholder = T.napis; ta.setAttribute('aria-label', T.napis); f.appendChild(ta);
  var pocet = h('p','oq-pocet','0 / 200'); f.appendChild(pocet);
  var pod = h('div','oq-podobne'); pod.hidden = true; f.appendChild(pod);
  var b = h('button','oq-poslat',T.poslat); b.type='submit'; f.appendChild(b);
  f.appendChild(h('p','oq-pozn',T.pozn));
  el.appendChild(f);
  var sprava = h('p','oq-sprava'); sprava.setAttribute('role','status'); sprava.hidden = true; el.appendChild(sprava);

  function povedz(t){ sprava.textContent = t; sprava.hidden = !t; }
  function api(p){
    var b = new URLSearchParams(p); b.set('r', R); b.set('kto', kto);
    return fetch('/gabor-qa/otazky/api.php', {method:'POST', body:b}).then(function(r){ return r.json(); });
  }
  function hlasuj(id, znova){
    if(!data.otvorene) return;
    var on = hlasy.indexOf(id) < 0;
    if(on && hlasy.length >= 5) return;
    api({akcia:'hlas', id:id, on:on?'1':'0'}).then(function(d){
      if(!d.ok){ kresli(); return; }
      data.otazky.forEach(function(o){ if(o.id === id) o.hlasy += on ? 1 : -1; });
      hlasy = d.hlasy; daj('hlasy', hlasy); povedz(moje.length && data.otvorene ? T.dakujeme : ''); kresli();
    }).catch(function(){
      if(!znova){ setTimeout(function(){ hlasuj(id, true); }, 1500 + Math.random()*1500); return; }
      povedz(T.siet); kresli();
    });
  }
  function riadok(o){
    var li = h('li','oq-otazka');
    var t = h('span','oq-text',o.text);
    var moj = hlasy.indexOf(o.id) >= 0;
    var k = h('button','oq-hlas' + (moj ? ' je' : '')); k.type='button';
    k.setAttribute('aria-pressed', moj); k.setAttribute('aria-label', T.hlas + ': ' + o.text);
    k.appendChild(h('span','oq-srdce', moj ? '♥' : '♡')); k.appendChild(h('span','',String(o.hlasy)));
    k.disabled = !data.otvorene || (!moj && hlasy.length >= 5);
    k.onclick = function(){ k.disabled = true; hlasuj(o.id); };
    li.appendChild(t); li.appendChild(k); return li;
  }
  function kresli(){
    var l = data.otazky.slice().sort(function(a,b){ return b.hlasy - a.hlasy || a.id - b.id; });
    zoznam.textContent = '';
    if(!l.length) zoznam.appendChild(h('li','oq-prazdne',T.prazdne));
    (vsetky ? l : l.slice(0,10)).forEach(function(o){ zoznam.appendChild(riadok(o)); });
    viac.hidden = vsetky || l.length <= 10;
    stav.textContent = data.otvorene ? (l.length ? T.zostava(5 - hlasy.length) : '') : T.zatvorene;
    f.hidden = !data.otvorene || moje.length >= 1;
    if(moje.length && data.otvorene && sprava.hidden) povedz(T.dakujeme);
  }
  function slova(s){
    return (s.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,'').match(/[a-z]{4,}/g) || []).map(function(w){ return w.slice(0,5); })
      .filter(function(w){ return ['gabor','ktore','ktora','ktory','mozem','mozne','moze','bude','preco','proc'].indexOf(w) < 0; });
  }
  var cas;
  ta.addEventListener('input', function(){
    pocet.textContent = ta.value.length + ' / 200';
    clearTimeout(cas);
    cas = setTimeout(function(){
      var m = slova(ta.value), naj = [];
      data.otazky.forEach(function(o){
        var w = slova(o.text), n = m.filter(function(x, i){ return m.indexOf(x) === i && w.indexOf(x) >= 0; }).length;
        if(n >= 2 || (n === 1 && m.length <= 3)) naj.push({o:o, n:n});
      });
      naj.sort(function(a,b){ return b.n - a.n; });
      pod.textContent = ''; pod.hidden = !naj.length;
      if(naj.length){ pod.appendChild(h('p','',T.podobne)); var u = h('ul','oq-zoznam'); naj.slice(0,2).forEach(function(x){ u.appendChild(riadok(x.o)); }); pod.appendChild(u); }
    }, 350);
  });
  f.addEventListener('submit', function(e){
    e.preventDefault(); povedz('');
    var t = ta.value.trim();
    if(t.length < 8){ povedz(T.kratka); return; }
    b.disabled = true;
    api({akcia:'otazka', text:t}).then(function(d){
      b.disabled = false;
      if(d.ok){ moje = d.otazky; daj('moje', moje); ta.value = ''; pod.hidden = true; kresli(); setTimeout(nacitaj, 300); }
      else if(d.chyba === 'limit'){ moje = [0]; daj('moje', moje); kresli(); }
      else if(d.chyba === 'zatvorene'){ data.otvorene = false; kresli(); }
      else povedz(T.siet);
    }).catch(function(){ b.disabled = false; povedz(T.siet); });
  });
  function nacitaj(){
    if(document.hidden) return;
    fetch('/gabor-qa/otazky/verejne-' + R + '.json?t=' + Math.floor(Date.now()/5000), {cache:'no-store'})
      .then(function(r){ return r.ok ? r.json() : null; })
      .then(function(d){ if(!d || !d.otazky) return; var novy = JSON.stringify(d); if(novy !== poradie){ poradie = novy; data = d; kresli(); } })
      .catch(function(){});
  }
  kresli(); nacitaj();
  setInterval(nacitaj, 10000 + Math.random()*5000);
  document.addEventListener('visibilitychange', nacitaj);
})();
