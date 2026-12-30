/* =========================================================
   KOMPONENT: JADRO · semienko, čas, dych
   Vložiť raz, pred ostatné komponenty.
   ========================================================= */
(function(){
  var K = window.Kompas = window.Kompas || {};
  var koren = document.documentElement;

  // pohyb: systémové nastavenie „obmedziť pohyb“ alebo voľba návštevníka (tlačidlo Zastaviť pohyb), zapamätá sa
  K.systemTicho = !!(window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches);
  K.pouzivatelStoj = false;
  try{ K.pouzivatelStoj = localStorage.getItem('kompas-pohyb') === 'stoj'; }catch(e){}
  // stránky s data-mobil-ticho (Gabor): na mobile vždy pokojná verzia. Staršie iPhony živú vrstvu nezvládali
  // a Safari stránku zhodil („opakovane sa vyskytol problém“), kým ľudia nezapli Obmedziť pohyb.
  if(koren.hasAttribute('data-mobil-ticho') && window.matchMedia &&
     (matchMedia('(pointer: coarse)').matches || matchMedia('(max-width: 820px)').matches)){
    K.systemTicho = true; koren.classList.add('mobil-ticho');
  }
  K.menejPohybu = K.systemTicho || K.pouzivatelStoj;
  if(K.pouzivatelStoj) koren.classList.add('pohyb-stoj');
  K.nastavPohyb = function(stoj){
    K.pouzivatelStoj = !!stoj; K.menejPohybu = K.systemTicho || K.pouzivatelStoj;
    koren.classList.toggle('pohyb-stoj', K.pouzivatelStoj);
    try{ localStorage.setItem('kompas-pohyb', K.pouzivatelStoj ? 'stoj' : 'ide'); }catch(e){}
    var ev; try{ ev = new Event('kompas-pohyb'); }catch(e){ ev = document.createEvent('Event'); ev.initEvent('kompas-pohyb', false, false); }
    document.dispatchEvent(ev);
  };

  // semienko: pri každej návšteve iné
  K.semienko = Math.floor(Math.random()*90000)+10000;
  K.nahoda = function(semienko){           // mulberry32
    var a = semienko>>>0;
    return function(){
      a |= 0; a = a + 0x6D2B79F5 | 0;
      var t = Math.imul(a ^ a>>>15, 1 | a);
      t = t + Math.imul(t ^ t>>>7, 61 | t) ^ t;
      return ((t ^ t>>>14)>>>0)/4294967296;
    };
  };
  K.ukazSemienko = function(){
    var el = document.querySelectorAll('[data-semienko]');
    for(var i=0;i<el.length;i++) el[i].textContent = K.semienko;
  };

  // čas a ročné obdobie podľa hodín návštevníka
  // hranice: [ráno od, deň od, večer od, noc od]
  var HRANICE = {zima:[7,10,15,18], jar:[6,10,17,20], leto:[5,10,19,22], jesen:[6,10,16,19]};
  K.nastavCas = function(cas, obdobie){
    var d = new Date(), m = d.getMonth(), h = d.getHours();
    var o = obdobie || (m<2||m===11 ? 'zima' : m<5 ? 'jar' : m<8 ? 'leto' : 'jesen');
    var hr = HRANICE[o];
    var c = cas || (h<hr[0]||h>=hr[3] ? 'noc' : h<hr[1] ? 'rano' : h<hr[2] ? 'den' : 'vecer');
    koren.setAttribute('data-cas', c);
    koren.setAttribute('data-obdobie', o);
    if(K.podhubie) K.podhubie.prefarbi();
  };
  K.nastavCas();
  setInterval(function(){ if(!K.rucnyCas) K.nastavCas(); }, 10*60*1000);

  // dych: všetky animácie sa zosynchronizujú s hodinami, aj medzi komponentmi
  koren.style.setProperty('--dych-posun', -(Date.now()%10000)+'ms');

  document.addEventListener('DOMContentLoaded', K.ukazSemienko);
})();

/* =========================================================
   KOMPONENT: PODHUBIE
   Potrebuje: <canvas id="podhubie"> hneď za <body>, JADRO.
   Vlákna rastú len tam, kde nie je text (mimo .obal a [data-ticho]).
   ========================================================= */
(function(){
  var K = window.Kompas;
  var platno = document.getElementById('podhubie');
  if(!platno || !platno.getContext) return;
  // pokojná verzia na mobile: podhubie vôbec nekreslíme (statické prekresľovanie celého lesa bolo pre slabšie telefóny príliš ťažké)
  if(document.documentElement.classList.contains('mobil-ticho')){ platno.style.display='none'; return; }
  var ctx = platno.getContext('2d');

  var NASTAVENIA = {
    krok: 7,              // dĺžka jedného článku vlákna v px
    rychlostRastu: 300,   // px za sekundu
    hustota: 1,           // 0.5 redšie, 1.5 hustejšie
    dosahDotyku: 130,     // px okolo kurzora alebo prsta
    silaDotyku: 24,       // o koľko px vlákna uhnú
    maxBodov: 60000
  };
  if(platno.dataset.hustota) NASTAVENIA.hustota = parseFloat(platno.dataset.hustota);

  var W=0, H=0, vh=0, dpr=1, vrch=0, vyska=0;
  var ticho=[], tmave=[], stromy=[], vlakna=[], poStyle=[];
  var raf=0, vynut=true, prvy=true;
  var farby=null;
  var dotyk={x:-9999,y:-9999,sila:0,ciel:0,cas:0,cx:-9999,cy:-9999};

  function meraj(){
    var sy = window.pageYOffset;
    W = document.documentElement.clientWidth;
    H = Math.max(document.body.scrollHeight, document.documentElement.scrollHeight);
    vh = window.innerHeight;
    ticho = [];
    var el = document.querySelectorAll('.obal,[data-ticho]');
    for(var i=0;i<el.length;i++){
      var r = el[i].getBoundingClientRect(), cs = getComputedStyle(el[i]);
      var pl = parseFloat(cs.paddingLeft)||0, pr = parseFloat(cs.paddingRight)||0;
      ticho.push({x0:r.left+pl-12, x1:r.right-pr+12, y0:r.top+sy-26, y1:r.bottom+sy+26});
    }
    tmave = [];
    el = document.querySelectorAll('[data-tma]');
    for(i=0;i<el.length;i++){ r = el[i].getBoundingClientRect(); tmave.push({y0:r.top+sy, y1:r.bottom+sy}); }
  }
  function volno(x,y){
    if(x<2||x>W-2||y<2||y>H-2) return false;
    for(var i=0;i<ticho.length;i++){ var t=ticho[i]; if(y>t.y0&&y<t.y1&&x>t.x0&&x<t.x1) return false; }
    return true;
  }
  function jeTma(y){
    for(var i=0;i<tmave.length;i++){ if(y>=tmave[i].y0&&y<tmave[i].y1) return 1; }
    return 0;
  }

  function generuj(){
    meraj();
    var rnd = K.nahoda(K.semienko);
    var krok = NASTAVENIA.krok, maly = W<760;
    var hust = NASTAVENIA.hustota*(maly?0.7:1);
    stromy=[]; vlakna=[]; poStyle=[[],[],[],[],[],[],[],[]];
    var bodov=0, rad=[];

    function zasad(x,y,uhly){
      if(!volno(x,y)) return;
      var s = stromy.length; stromy.push({y:y, start:-1});
      for(var i=0;i<uhly.length;i++){
        var hl=y/H;
        rad.push({x:x,y:y,a:uhly[i],gen:0,d:0,zost:(260+rnd()*380)*(0.85+hl*hl*0.6),s:s});
      }
    }
    // 1) okraje stránky: smerom dole hustnú
    for(var y=40;y<H-20;y+=90){
      var hl=y/H, p=(0.13+hl*hl*hl*0.34)*hust;
      if(rnd()<p) zasad(3+rnd()*5, y+rnd()*80, [0.25+rnd()*0.9]);
      if(rnd()<p) zasad(W-3-rnd()*5, y+rnd()*80, [Math.PI-0.25-rnd()*0.9]);
    }
    // 2) pásy medzi sekciami a ich uzly
    var pasy = document.querySelectorAll('.pas'), sy=window.pageYOffset;
    for(var i=0;i<pasy.length;i++){
      var r = pasy[i].getBoundingClientRect(), y0=r.top+sy, hp=r.height, hl2=y0/H;
      var uz = pasy[i].querySelector('.uzol');
      if(uz){
        var ur = uz.getBoundingClientRect(), n=4+Math.floor(rnd()*3), uhly=[], z=rnd()*6.28;
        for(var j=0;j<n;j++) uhly.push(z+j*6.283/n+(rnd()-.5)*0.5);
        zasad(ur.left+ur.width/2, ur.top+sy+ur.height/2, uhly);
      }
      var pocet = Math.round((1+hl2*hl2*2.6)*hust);
      for(j=0;j<pocet;j++) zasad(20+rnd()*(W-40), y0+hp*(0.2+rnd()*0.6), [rnd()*6.283]);
    }

    function nove(x,y,d,sirka,tma,s){
      var v = {pts:[x,y], d0:d, w:sirka, tma:tma, s:s, hrot:false, y0:y, y1:y, vytrus:0};
      vlakna.push(v); poStyle[tma*4+sirka].push(v);
      return v;
    }
    // rast do šírky: staršie vetvy najprv
    while(rad.length && bodov<NASTAVENIA.maxBodov){
      var t = rad.shift();
      var x=t.x, y2=t.y, a=t.a, d=t.d, zost=t.zost, gen=t.gen, om=0;
      var hl3 = y2/H;
      var sirka = gen===0 ? (hl3>0.7?3:2) : gen===1 ? 1 : 0;
      var v = nove(x,y2,d,sirka,jeTma(y2),t.s);
      while(zost>0){
        hl3 = y2/H;
        om = om*0.8 + (rnd()-.5)*(gen?0.17:0.11);   // zotrvačnosť: vlákno sa vlní plynulo
        a += om;
        if(gen===0) a += Math.sin(Math.PI/2-a)*0.028*(0.4+hl3*2.2);     // ťah nadol, v hĺbke silnejší
        var nx=x+Math.cos(a)*krok, ny=y2+Math.sin(a)*krok;
        if(!volno(nx,ny)){
          if(rnd()<0.55) break;                       // pri texte vlákno väčšinou skončí, neobkresľuje ho
          var ok=false, st2=rnd()<.5?1:-1, skus=[1.1*st2,-1.1*st2,1.9*st2,-1.9*st2,2.6,3.14];
          for(var q=0;q<6;q++){
            var b=a+skus[q]; nx=x+Math.cos(b)*krok; ny=y2+Math.sin(b)*krok;
            if(volno(nx,ny)){ a=b; om=0; ok=true; break; }
          }
          if(!ok) break;
        }
        var tm = jeTma(ny);
        if(tm!==v.tma){ v = nove(x,y2,d,sirka,tm,t.s); }
        x=nx; y2=ny; d+=krok; zost-=krok; bodov++;
        v.pts.push(x,y2);
        if(y2<v.y0) v.y0=y2; if(y2>v.y1) v.y1=y2;
        if(gen<3 && rnd()<(gen===0?0.075:gen===1?0.07:0.1)*(0.75+hl3*hl3*0.7)*Math.min(hust,1.3)){
          // jemné rozvetvenie až po tenké chĺpky: tak vyzerá podhubie
          rad.push({x:x,y:y2,a:a+(rnd()<.5?-1:1)*(0.45+rnd()*0.75),gen:gen+1,d:d,
            zost:gen===0?(90+rnd()*200):gen===1?(28+rnd()*80):(10+rnd()*26), s:t.s});
        }
      }
      v.hrot = true;
      v.vytrus = rnd()<0.42 ? 1.1+rnd()*1.5 : 0;
    }
    for(i=0;i<vlakna.length;i++) vlakna[i].dlzka = (vlakna[i].pts.length/2-1)*krok;
  }

  function nacitajFarby(){
    var cs = getComputedStyle(document.documentElement);
    var vl = (cs.getPropertyValue('--vlakno')||'142,170,147').trim();
    var vy = (cs.getPropertyValue('--vytrus')||'142,170,147').trim();
    var s = parseFloat(cs.getPropertyValue('--vlakno-sila'))||1;
    farby = {
      ciara: [
        'rgba('+vl+','+(0.6*s)+')', 'rgba('+vl+','+(0.9*s)+')', 'rgba(98,130,106,'+(0.8*s)+')', 'rgba(24,53,51,'+(0.36*s)+')',
        'rgba('+vl+','+(0.3*s)+')', 'rgba('+vl+','+(0.5*s)+')', 'rgba('+vl+','+(0.7*s)+')', 'rgba('+vl+','+(0.9*s)+')'
      ],
      hrubka: [0.75,1.1,1.6,2.6, 0.75,1.1,1.6,2.6],
      vytrus: 'rgba('+vy+',.9)',
      vytrusTma: 'rgba('+vy+',.75)'
    };
  }

  function rozmer(){
    dpr = Math.min(window.devicePixelRatio||1, W<800?2:1.5);
    vyska = Math.min(Math.round(vh*1.9), H);
    platno.width = Math.round(W*dpr);
    platno.height = Math.round(vyska*dpr);
    platno.style.height = vyska+'px';
    vrch = -1;
  }
  function umiestni(sy){
    if(vrch<0 || sy<vrch+30 && vrch>0 || sy+vh>vrch+vyska-30 && vrch+vyska<H){
      vrch = Math.max(0, Math.min(H-vyska, Math.round(sy-(vyska-vh)/2)));
      platno.style.transform = 'translate3d(0,'+vrch+'px,0)';
      return true;
    }
    return false;
  }

  function kresli(teraz){
    raf = 0;
    if(!poStyle.length) return;            // les ešte nie je zasadený
    if(!farby) nacitajFarby();
    var sy = window.pageYOffset, i, j;
    var posun = umiestni(sy);
    var rastie = false;

    // stromy začnú rásť, keď sa k nim návštevník priblíži
    var hranica = sy+vh*0.94;
    for(i=0;i<stromy.length;i++){
      var st = stromy[i];
      if(st.start===-1 && st.y<hranica){
        if(K.menejPohybu || st.y<sy-60 && !prvy){ st.start = -1e9; st.hotovo = true; }
        else st.start = teraz + (prvy ? 250+Math.random()*900 : Math.random()*250);
      }
    }
    prvy = false;

    // dotyk: sila pomaly doznieva
    if(dotyk.ciel && teraz-dotyk.cas>700) dotyk.ciel = 0;
    dotyk.sila += (dotyk.ciel-dotyk.sila)*0.1;
    dotyk.cx += (dotyk.x-dotyk.cx)*0.25; dotyk.cy += (dotyk.y-dotyk.cy)*0.25;
    var aktivny = dotyk.sila>0.012;
    if(!aktivny && !dotyk.ciel) dotyk.sila = 0;

    var y0 = vrch-20, y1 = vrch+vyska+20;
    var krok = NASTAVENIA.krok, R = NASTAVENIA.dosahDotyku, R2=R*R, F=NASTAVENIA.silaDotyku*dotyk.sila;
    var px = dotyk.cx, py = dotyk.cy;
    var bodky=[[],[]];

    // najprv zistíme, či sa niečo mení; ak nie, neprekresľujeme
    if(!posun && !vynut && !aktivny){
      var zmena=false;
      for(i=0;i<stromy.length;i++){ st=stromy[i]; if(st.start>0 && st.y>y0-900 && st.y<y1+200 && !st.hotovo){ zmena=true; break; } }
      if(!zmena) return;
    }
    vynut = false;

    ctx.setTransform(dpr,0,0,dpr,0,-vrch*dpr);
    ctx.clearRect(0,vrch,W,vyska);
    ctx.lineCap='round'; ctx.lineJoin='round';
    var rastuce = {};

    for(var s=0;s<8;s++){
      var zoz = poStyle[s]; if(!zoz.length) continue;
      ctx.beginPath();
      for(i=0;i<zoz.length;i++){
        var v = zoz[i];
        if(v.y1<y0 || v.y0>y1) continue;
        var strom = stromy[v.s];
        if(strom.start===-1) continue;
        var vyrast = (teraz-strom.start)*NASTAVENIA.rychlostRastu/1000 - v.d0;
        if(vyrast<=0){ rastie=true; rastuce[v.s]=1; continue; }
        var p = v.pts, n = p.length/2, plne = vyrast>=v.dlzka;
        var kolko = plne ? n : Math.min(n, Math.floor(vyrast/krok)+1);
        var x, y, lx=0, ly=0;
        for(j=0;j<kolko;j++){
          x=p[j*2]; y=p[j*2+1];
          if(aktivny){
            var dx=x-px, dy=y-py, d2=dx*dx+dy*dy;
            if(d2<R2 && d2>0.01){ var dd=Math.sqrt(d2), f=(1-dd/R); f=f*f*F; x+=dx/dd*f; y+=dy/dd*f; }
          }
          if(j===0) ctx.moveTo(x,y); else ctx.lineTo(x,y);
          lx=x; ly=y;
        }
        if(!plne){
          rastie=true; rastuce[v.s]=1;
          if(kolko<n){
            var cast = (vyrast - (kolko-1)*krok)/krok;
            ctx.lineTo(lx+(p[kolko*2]-p[kolko*2-2])*cast, ly+(p[kolko*2+1]-p[kolko*2-1])*cast);
          }
        } else if(v.hrot && v.vytrus){
          bodky[v.tma].push(lx,ly,v.vytrus);
        }
      }
      ctx.strokeStyle = farby.ciara[s];
      ctx.lineWidth = farby.hrubka[s];
      ctx.stroke();
    }
    for(var t=0;t<2;t++){
      var b = bodky[t]; if(!b.length) continue;
      ctx.beginPath();
      for(i=0;i<b.length;i+=3){ ctx.moveTo(b[i]+b[i+2],b[i+1]); ctx.arc(b[i],b[i+1],b[i+2],0,6.283); }
      ctx.fillStyle = t ? farby.vytrusTma : farby.vytrus;
      ctx.fill();
    }
    // stromy v zábere, ktoré dorástli, si označíme
    for(i=0;i<stromy.length;i++){
      st = stromy[i];
      if(st.start>0 && !st.hotovo && !rastuce[i] && teraz-st.start>4500) st.hotovo = true;
      else if(st.start>0 && !st.hotovo) rastie = true;
    }
    if(rastie || aktivny || dotyk.ciel) ziadaj();
  }
  function ziadaj(){ if(!raf && !document.hidden) raf = requestAnimationFrame(kresli); }

  function zasadit(znova){
    generuj(); rozmer(); nacitajFarby();
    if(znova){ for(var i=0;i<stromy.length;i++) if(stromy[i].y<window.pageYOffset+vh) stromy[i].start=-1e9, stromy[i].hotovo=true; }
    vynut = true; ziadaj();
  }

  // dotyk: myš aj prst
  {
    var pohyb = function(x,y){ if(K.menejPohybu) return; dotyk.x=x; dotyk.y=y+window.pageYOffset; dotyk.ciel=1; dotyk.cas=performance.now(); if(dotyk.sila===0){dotyk.cx=dotyk.x;dotyk.cy=dotyk.y;} ziadaj(); };
    window.addEventListener('pointermove', function(e){ if(e.pointerType!=='touch') pohyb(e.clientX,e.clientY); }, {passive:true});
    window.addEventListener('touchstart', function(e){ var t=e.touches[0]; if(t) pohyb(t.clientX,t.clientY); }, {passive:true});
    window.addEventListener('touchmove', function(e){ var t=e.touches[0]; if(t) pohyb(t.clientX,t.clientY); }, {passive:true});
  }
  window.addEventListener('scroll', ziadaj, {passive:true});
  document.addEventListener('visibilitychange', function(){ if(!document.hidden){ vynut=true; ziadaj(); } });
  // tlačidlo Zastaviť pohyb: rastúce vlákna hneď dorastú a dotyk prestane pôsobiť
  document.addEventListener('kompas-pohyb', function(){
    if(!K.menejPohybu) return;
    for(var i=0;i<stromy.length;i++) if(stromy[i].start>0 && !stromy[i].hotovo){ stromy[i].start=-1e9; stromy[i].hotovo=true; }
    dotyk.ciel=0; vynut=true; ziadaj();
  });

  // zmena veľkosti: nový les z toho istého semienka
  var poslW=0, poslH=0, cakaj=0;
  function skontroluj(){
    var w=document.documentElement.clientWidth, h=document.body.scrollHeight;
    if(w!==poslW || Math.abs(h-poslH)>40){ var prve=!poslW; poslW=w; poslH=h; zasadit(!prve); }
    else if(window.innerHeight!==vh){ vh=window.innerHeight; rozmer(); vynut=true; ziadaj(); }   // len lišta prehliadača
  }
  function odloz(){ clearTimeout(cakaj); cakaj=setTimeout(skontroluj, 260); }
  window.addEventListener('resize', odloz);
  if(window.ResizeObserver) new ResizeObserver(odloz).observe(document.body);

  var hotovo=false;
  function start(){ if(hotovo) return; hotovo=true; skontroluj(); }
  if(document.fonts && document.fonts.ready) document.fonts.ready.then(start);
  setTimeout(start, 1200);

  K.podhubie = {
    nastavenia: NASTAVENIA,
    prefarbi: function(){ nacitajFarby(); vynut=true; ziadaj(); },
    zasad: function(semienko){ if(semienko) K.semienko=semienko; prvy=true; poslW=0; skontroluj(); K.ukazSemienko(); }
  };
})();

/* =========================================================
   KOMPONENT: LES V REZE
   Potrebuje: <div class="les" data-les><div class="les__scena"><canvas></canvas></div>…</div>, JADRO.
   Nad zemou stoja stromy a ľudia, pod zemou ich spája podhubie.
   Po vláknach putujú svetielka: správy od jedného k druhému.
   ========================================================= */
(function(){
  var K = window.Kompas, vsetky = [];
  var sceny = document.querySelectorAll('[data-les]');
  for(var i=0;i<sceny.length;i++) zaloz(sceny[i]);
  K.les = { znova: function(){ for(var j=0;j<vsetky.length;j++) vsetky[j](); } };

  function zaloz(el){
    var sc = el.querySelector('.les__scena'), c = sc && sc.querySelector('canvas');
    if(!c || !c.getContext) return;
    var ctx = c.getContext('2d');
    var podklad = document.createElement('canvas'), pctx = podklad.getContext('2d');
    var NASTAVENIA = {
      roztec: parseFloat(el.dataset.roztec) || 0,   // px medzi postavami, 0 = automaticky
      podielLudi: parseFloat(el.dataset.ludia) || 0.42,
      svetielka: el.dataset.svetielka ? parseFloat(el.dataset.svetielka) : 1   // 0 vypne, 2 zdvojnásobí
    };
    var W=0, H=0, zem=0, dpr=1, bytosti=[], ciary=[], cesty=[], huby=[], uzly=[], iskry=[];
    var start=0, upecene=false, vidno=false, bezi=false, posl=0, dalsia=0, poslB=-1, poslCas=0;
    var RAST = 5400;   // ms: les vyrastie, potom sa podzemie už neprekresľuje
    var F = { les:'#183533', salvia:'#8eaa93', smrek:'#6b8c73', krem:'#fffbf6', broskyna:'#ffe6db', oranz:'#ff9c00',
      ciara:['rgba(142,170,147,.95)','rgba(255,230,219,.9)','rgba(255,251,246,.66)','rgba(255,251,246,.38)'] };

    function koren(x,y,a,dl,w0,w1,rnd){
      var p=[x,y], om=0, krok=5;
      for(var d=0; d<dl; d+=krok){
        om = om*0.8 + (rnd()-.5)*0.16; a += om + Math.sin(Math.PI/2-a)*0.035;
        x += Math.cos(a)*krok; y += Math.sin(a)*krok;
        if(y>H-14 || x<4 || x>W-4) break;
        p.push(x,y);
      }
      return {p:p, w0:w0, w1:w1, farba:0, t0:0, dur:900};
    }

    function postav(){
      var r = sc.getBoundingClientRect();
      W = r.width; H = r.height; zem = Math.round(H*0.38);
      if(W<10 || H<10) return;
      dpr = Math.min(window.devicePixelRatio||1, W<800?2:1.5);
      c.width = podklad.width = Math.round(W*dpr);
      c.height = podklad.height = Math.round(H*dpr);
      var rnd = K.nahoda(K.semienko+101);
      bytosti=[]; ciary=[]; cesty=[]; huby=[]; uzly=[]; iskry=[]; upecene=false;
      var maly = W<700, roztec = NASTAVENIA.roztec || (maly?80:124), n = Math.max(4, Math.round(W/roztec)), pod = H-zem, i, j, k;

      // 1) kto stojí na zemi: stromy a ľudia pomiešaní
      var typy=[];
      for(i=0;i<n;i++) typy.push(rnd()<NASTAVENIA.podielLudi ? 'clovek' : 'strom');
      for(i=2;i<n;i++) if(typy[i]===typy[i-1] && typy[i]===typy[i-2]) typy[i] = typy[i]==='strom' ? 'clovek' : 'strom';
      if(typy.indexOf('clovek')<0) typy[1]='clovek';
      if(typy.indexOf('strom')<0) typy[0]='strom';
      for(i=0;i<n;i++){
        var x = (i+0.5)*W/n + (rnd()-.5)*W/n*0.3;
        if(typy[i]==='strom'){
          var sm = rnd()<0.5;
          bytosti.push({typ:sm?'smrek':'listnac', x:x, h:zem*(sm ? 0.68+rnd()*0.26 : 0.54+rnd()*0.3), s:rnd()});
        } else {
          var hh = zem*(0.32+rnd()*0.06);
          bytosti.push({typ:'clovek', x:x, h:hh, s:rnd()});
          if(rnd()<0.4) bytosti.push({typ:'clovek', x:x+hh*0.44*(rnd()<.5?-1:1), h:hh*(rnd()<0.5?0.62:0.93), s:rnd()});
        }
      }
      bytosti.sort(function(a,b){ return a.x-b.x; });

      // 2) korene
      for(i=0;i<bytosti.length;i++){
        var b = bytosti[i], cl = b.typ==='clovek';
        b.ziara=0; b.korene=[]; b.cesty=[]; b.t0 = 150+i*(maly?110:75);
        var nr = cl ? 2 : 3+Math.floor(rnd()*2);
        for(k=0;k<nr;k++){
          var a = Math.PI*(0.16+0.68*(k+0.5)/nr) + (rnd()-.5)*0.3;
          var dl = pod*(cl ? 0.16+rnd()*0.12 : 0.3+rnd()*0.22);
          var kor = koren(b.x+(cl?0:(k-(nr-1)/2)*3), zem, a, dl, cl?1.5:3.4, cl?0.6:0.9, rnd);
          kor.t0 = b.t0+500; kor.dur = 1000; kor.farba = cl?1:0;
          b.korene.push(kor); ciary.push(kor);
          if(!cl && rnd()<0.85 && kor.p.length>12){
            var m = Math.floor(kor.p.length/2*(0.35+rnd()*0.3))*2;
            var bo = koren(kor.p[m], kor.p[m+1], a+(rnd()<.5?-1:1)*(0.5+rnd()*0.5), dl*0.42, 1.6, 0.6, rnd);
            bo.t0 = kor.t0+450; bo.dur = 700; ciary.push(bo);
          }
        }
      }

      // 3) podhubie: vlákna od koreňa ku koreňu
      function vyber(B, smer){
        var naj = B.korene[0];
        for(var q=1;q<B.korene.length;q++){
          var kp = B.korene[q].p, np = naj.p;
          if((kp[kp.length-2]-np[np.length-2])*smer > 0) naj = B.korene[q];
        }
        return naj;
      }
      function chlp(x,y,a,dl,t0){
        var h = koren(x,y,a,dl,0.6,0.6,rnd); h.farba=3; h.t0=t0; h.dur=420; ciary.push(h);
        if(dl>14 && rnd()<0.35){
          var mm = Math.floor(h.p.length/4)*2;
          var h2 = koren(h.p[mm],h.p[mm+1],a+(rnd()<.5?-1:1)*0.8,dl*0.6,0.6,0.6,rnd); h2.farba=3; h2.t0=t0+200; h2.dur=350; ciary.push(h2);
        }
      }
      function spoj(ia, ib, hlavne){
        var A = bytosti[ia], B = bytosti[ib];
        var ka = vyber(A,1), kb = vyber(B,-1), pa = ka.p, pb = kb.p;
        var ax=pa[pa.length-2], ay=pa[pa.length-1], bx=pb[pb.length-2], by=pb[pb.length-1];
        var dx = bx-ax, prehyb = Math.min(16+rnd()*Math.min(70,pod*0.3), Math.abs(dx)*0.4+6);
        var c1x=ax+dx*0.3, c1y=Math.min(H-18,ay+prehyb), c2x=bx-dx*0.3, c2y=Math.min(H-18,by+prehyb*(0.6+rnd()*0.8));
        var N = Math.max(8, Math.ceil((Math.abs(dx)+Math.abs(by-ay))/5)), p=[], f1=rnd()*6.28, f2=rnd()*6.28, amp=1.5+rnd()*3.5;
        for(var q=0;q<=N;q++){
          var t=q/N, u=1-t;
          var x1=u*u*u*ax+3*u*u*t*c1x+3*u*t*t*c2x+t*t*t*bx, y1=u*u*u*ay+3*u*u*t*c1y+3*u*t*t*c2y+t*t*t*by;
          p.push(x1, Math.min(H-8, y1+Math.sin(t*Math.PI)*amp*(Math.sin(t*9+f1)+0.6*Math.sin(t*21+f2))));
        }
        var t0 = 1900+rnd()*1000;
        ciary.push({p:p, w0:hlavne?1.35:0.95, w1:hlavne?1.35:0.95, farba:2, t0:t0, dur:1300});
        uzly.push(ax,ay,t0, bx,by,t0+1300);
        // jemné chĺpky pozdĺž vlákna
        for(q=3;q<N-2;q+=3+Math.floor(rnd()*3)){
          if(rnd()<0.75){
            var tg = Math.atan2(p[q*2+3]-p[q*2-1], p[q*2+2]-p[q*2-2]);
            var dolu = rnd()<0.14;
            chlp(p[q*2],p[q*2+1], dolu ? Math.PI/2+(rnd()-.5)*0.7 : tg+(rnd()<.5?-1:1)*(0.7+rnd()*0.7), dolu ? 30+rnd()*pod*0.3 : 8+rnd()*18, t0+1300*q/N);
          }
        }
        // celá cesta pre svetielko: koreň dole, vlákno, druhý koreň hore
        var cela = pa.slice();
        for(q=2;q<p.length;q++) cela.push(p[q]);
        for(q=pb.length-4;q>=0;q-=2) cela.push(pb[q],pb[q+1]);
        var dlz=[0];
        for(q=2;q<cela.length;q+=2){ var ex=cela[q]-cela[q-2], ey=cela[q+1]-cela[q-1]; dlz.push(dlz[dlz.length-1]+Math.sqrt(ex*ex+ey*ey)); }
        cesty.push({p:cela, dl:dlz, dlzka:dlz[dlz.length-1], a:ia, b:ib});
        A.cesty.push(cesty.length-1); B.cesty.push(cesty.length-1);
      }
      for(i=0;i<bytosti.length-1;i++){
        spoj(i,i+1,true);
        if(rnd()<0.45) spoj(i,i+1,false);
        if(i+2<bytosti.length && rnd()<0.5) spoj(i,i+2,false);
        if(i+3<bytosti.length && rnd()<0.14) spoj(i,i+3,false);
      }
      // chĺpky na koncoch koreňov
      for(i=0;i<bytosti.length;i++) for(k=0;k<bytosti[i].korene.length;k++){
        var kp2 = bytosti[i].korene[k].p, tx=kp2[kp2.length-2], ty=kp2[kp2.length-1];
        for(j=0;j<2;j++) chlp(tx,ty, Math.PI*(0.2+rnd()*0.6), 10+rnd()*20, 2600+rnd()*800);
      }

      // 4) huby: podľa nich každý spozná, že ide o podhubie
      var nh = Math.max(2, Math.round(n*0.45));
      for(i=0;i<nh;i++){
        var gi = Math.floor(rnd()*(bytosti.length-1)), x0 = bytosti[gi].x, x1b = bytosti[gi+1].x;
        if(x1b-x0<40) continue;
        var hx = x0+(x1b-x0)*(0.36+rnd()*0.28), ht = 1500+rnd()*900;
        huby.push({x:hx, v:8+rnd()*5, t0:ht, oranz:i===0});
        if(rnd()<0.55) huby.push({x:hx+10+rnd()*4, v:5+rnd()*2.5, t0:ht+250});
        var hk = koren(hx, zem, Math.PI/2+(rnd()-.5)*0.9, pod*(0.12+rnd()*0.16), 0.9, 0.5, rnd);
        hk.farba=2; hk.t0=ht-200; hk.dur=800; ciary.push(hk);
      }

      if(K.menejPohybu){
        for(i=0;i<Math.min(5,cesty.length);i++){ var ci=Math.floor(rnd()*cesty.length); iskry.push({c:ci, s:cesty[ci].dlzka*(0.25+rnd()*0.5), smer:1, v:0}); }
      }
    }

    function kresliCiaru(g, L, t){
      var pr = (t-L.t0)/L.dur; if(pr<=0) return;
      if(pr>1) pr=1; pr = 1-(1-pr)*(1-pr);
      var p=L.p, n=p.length/2, kolko=Math.max(2, Math.ceil(pr*(n-1))+1); if(kolko>n) kolko=n;
      g.strokeStyle = F.ciara[L.farba];
      var casti = L.w0===L.w1 ? 1 : 3, od=0;
      for(var q=0;q<casti;q++){
        var po = q===casti-1 ? kolko-1 : Math.min(kolko-1, Math.round((n-1)*(q+1)/casti));
        if(po<=od) break;
        g.beginPath(); g.moveTo(p[od*2],p[od*2+1]);
        for(var j=od+1;j<=po;j++) g.lineTo(p[j*2],p[j*2+1]);
        g.lineWidth = casti===1 ? L.w0 : L.w0+(L.w1-L.w0)*(q+0.5)/casti;
        g.stroke(); od=po;
      }
    }
    function kresliPodzemie(g, t){
      g.lineCap='round'; g.lineJoin='round';
      var i, f;
      for(f=3;f>=0;f--) for(i=0;i<ciary.length;i++) if(ciary[i].farba===f) kresliCiaru(g, ciary[i], t);
      g.fillStyle='rgba(255,251,246,.9)'; g.beginPath();
      for(i=0;i<uzly.length;i+=3) if(t>uzly[i+2]){ g.moveTo(uzly[i]+1.9,uzly[i+1]); g.arc(uzly[i],uzly[i+1],1.9,0,6.283); }
      g.fill();
      // dole sa sieť stráca do stránky
      var gr = g.createLinearGradient(0,H-50,0,H); gr.addColorStop(0,'rgba(0,0,0,0)'); gr.addColorStop(1,'rgba(0,0,0,1)');
      g.globalCompositeOperation='destination-out'; g.fillStyle=gr; g.fillRect(0,H-50,W,50); g.globalCompositeOperation='source-over';
    }
    function upec(){ pctx.setTransform(dpr,0,0,dpr,0,0); pctx.clearRect(0,0,W,H); kresliPodzemie(pctx, 1e12); upecene=true; }

    function bod(cs, s){
      var d=cs.dl, lo=0, hi=d.length-1;
      if(s<=0) return [cs.p[0],cs.p[1]]; if(s>=cs.dlzka) return [cs.p[hi*2],cs.p[hi*2+1]];
      while(hi-lo>1){ var m=(lo+hi)>>1; if(d[m]<=s) lo=m; else hi=m; }
      var k=(s-d[lo])/(d[hi]-d[lo]||1);
      return [cs.p[lo*2]+(cs.p[hi*2]-cs.p[lo*2])*k, cs.p[lo*2+1]+(cs.p[hi*2+1]-cs.p[lo*2+1])*k];
    }
    function vypust(ci, smer){
      if(iskry.length >= (W<700?5:10)*NASTAVENIA.svetielka) return;
      iskry.push({c:ci, s:smer>0?0:cesty[ci].dlzka, smer:smer, v:44+Math.random()*30});
    }
    function odBytosti(bi, okrem, max){
      var b=bytosti[bi], poc=0;
      for(var q=0;q<b.cesty.length && poc<max;q++){
        var ci=b.cesty[q]; if(ci===okrem) continue;
        vypust(ci, cesty[ci].a===bi ? 1 : -1); poc++;
      }
    }

    function kresliBytost(b, e, dych){
      var h=b.h, k, m = 1+0.012*dych+0.04*b.ziara;
      ctx.save(); ctx.translate(b.x, zem); ctx.scale(0.7+0.3*e, e);
      if(b.typ==='smrek'){
        ctx.fillStyle=F.les; ctx.fillRect(-2.5,-h*0.13,5,h*0.13+1);
        ctx.translate(0,-h*0.1); ctx.scale(m,m); ctx.fillStyle=F.smrek;
        var hc=h*0.9, sir=h*0.25;
        for(k=0;k<4;k++){
          var yb=-hc*k*0.215, wk=sir*(1-k*0.2), ya=Math.max(-hc, yb-hc*0.42);
          ctx.beginPath(); ctx.moveTo(-wk,yb); ctx.quadraticCurveTo(0,yb+wk*0.22,wk,yb); ctx.lineTo(0,ya); ctx.closePath(); ctx.fill();
        }
      } else if(b.typ==='listnac'){
        ctx.fillStyle=F.les; ctx.beginPath(); ctx.moveTo(-3.6,1); ctx.lineTo(3.6,1); ctx.lineTo(2,-h*0.55); ctx.lineTo(-2,-h*0.55); ctx.closePath(); ctx.fill();
        ctx.translate(0,-h*0.68); ctx.scale(m,m); ctx.fillStyle=F.salvia;
        var R=h*0.3, o=(b.s-.5)*0.3;
        ctx.beginPath();
        ctx.arc(0,0,R,0,6.283);
        ctx.moveTo(-R*0.75+R*0.66,R*0.26); ctx.arc(-R*0.75,R*0.26,R*0.66,0,6.283);
        ctx.moveTo(R*0.78+R*0.7,R*(0.2+o)); ctx.arc(R*0.78,R*(0.2+o),R*0.7,0,6.283);
        ctx.moveTo(-R*0.3+R*0.62,-R*(0.6-o)); ctx.arc(-R*0.3,-R*(0.6-o),R*0.62,0,6.283);
        ctx.moveTo(R*0.42+R*0.56,-R*0.54); ctx.arc(R*0.42,-R*0.54,R*0.56,0,6.283);
        ctx.fill();
      } else {
        var rh=h*0.15, ys=-h*0.68, ws=h*0.36, wb=h*0.27, rr=ws*0.42;
        ctx.fillStyle=F.les;
        ctx.beginPath(); ctx.arc(0,-h+rh,rh,0,6.283); ctx.fill();
        ctx.beginPath(); ctx.moveTo(-wb/2,1); ctx.lineTo(-ws/2,ys+rr); ctx.quadraticCurveTo(-ws/2,ys,-ws/2+rr,ys);
        ctx.lineTo(ws/2-rr,ys); ctx.quadraticCurveTo(ws/2,ys,ws/2,ys+rr); ctx.lineTo(wb/2,1); ctx.closePath(); ctx.fill();
        // iskra v človeku: rozžiari sa, keď k nemu dorazí správa
        var iy=ys+h*0.2;
        if(b.ziara>0.02){ ctx.fillStyle='rgba(255,156,0,'+(0.3*b.ziara)+')'; ctx.beginPath(); ctx.arc(0,iy,h*0.3,0,6.283); ctx.fill(); }
        ctx.fillStyle=F.oranz; ctx.beginPath(); ctx.arc(0,iy,Math.max(1.8,h*0.045)+1.4*b.ziara,0,6.283); ctx.fill();
      }
      ctx.restore();
    }
    function kresliHubu(hb, e){
      var v=hb.v;
      ctx.save(); ctx.translate(hb.x, zem); ctx.scale(e,e);
      ctx.lineWidth=1.3; ctx.strokeStyle=F.les; ctx.lineJoin='round';
      ctx.fillStyle=F.krem; ctx.beginPath(); ctx.rect(-v*0.22,-v*0.95,v*0.44,v*0.95+1); ctx.fill(); ctx.stroke();
      ctx.fillStyle = hb.oranz ? F.oranz : F.broskyna;
      ctx.beginPath(); ctx.ellipse(0,-v*0.9,v,v*0.78,0,Math.PI,0); ctx.closePath(); ctx.fill(); ctx.stroke();
      ctx.restore();
    }
    function mekko(x){ if(x<=0) return 0; if(x>=1) return 1; x=1-x; return 1-x*x*x; }

    function kresli(t, dt){
      var i, q;
      ctx.setTransform(dpr,0,0,dpr,0,0); ctx.clearRect(0,0,W,H);
      if(t>=RAST){ if(!upecene) upec(); ctx.drawImage(podklad,0,0,W,H); }
      else kresliPodzemie(ctx, t);

      // svetielka: správy putujú od jedného k druhému
      if(t>3300 && !K.menejPohybu && NASTAVENIA.svetielka>0 && cesty.length){
        dalsia -= dt;
        if(dalsia<=0){ vypust(Math.floor(Math.random()*cesty.length), Math.random()<.5?1:-1); dalsia=(W<700?0.9:0.5)+Math.random()*1.3; }
      }
      for(i=iskry.length-1;i>=0;i--){
        var k=iskry[i], cs=cesty[k.c];
        k.s += k.smer*k.v*dt;
        if(k.s<0 || k.s>cs.dlzka){
          var ciel = k.smer>0 ? cs.b : cs.a;
          bytosti[ciel].ziara = 1;
          iskry.splice(i,1);
          if(Math.random()<0.4) odBytosti(ciel, k.c, 1);     // správa ide ďalej
          continue;
        }
        for(q=4;q>=0;q--){
          var bd = bod(cs, k.s-k.smer*q*7), al = 1-q*0.2;
          if(q===0){ ctx.fillStyle='rgba(255,156,0,.18)'; ctx.beginPath(); ctx.arc(bd[0],bd[1],9,0,6.283); ctx.fill(); }
          ctx.fillStyle='rgba(255,214,170,'+(0.5*al)+')'; ctx.beginPath(); ctx.arc(bd[0],bd[1],3.4*al+0.4,0,6.283); ctx.fill();
          if(q===0){ ctx.fillStyle='rgba(255,251,246,1)'; ctx.beginPath(); ctx.arc(bd[0],bd[1],1.7,0,6.283); ctx.fill(); }
        }
      }

      var dych = 0.5-0.5*Math.cos(6.283*((Date.now()%10000)/10000));
      for(i=0;i<huby.length;i++){ var eh=mekko((t-huby[i].t0)/600); if(eh>0) kresliHubu(huby[i], eh); }
      for(i=0;i<bytosti.length;i++){
        var b=bytosti[i], e=mekko((t-b.t0)/950);
        if(b.ziara>0) b.ziara = b.ziara<0.02 ? 0 : b.ziara*Math.pow(0.22,dt);
        if(e>0) kresliBytost(b, e, K.menejPohybu?0:dych);
      }
    }
    function slucka(teraz){
      if(!vidno || document.hidden){ bezi=false; return; }
      requestAnimationFrame(slucka);
      var dt=Math.min((teraz-posl)/1000,0.05); posl=teraz;
      kresli(teraz-start, dt);
    }
    function spusti(){
      if(K.menejPohybu || bezi || !vidno || document.hidden) return;
      if(!start) start=performance.now();
      bezi=true; posl=performance.now(); requestAnimationFrame(slucka);
    }
    function znova(){
      postav();
      if(K.menejPohybu){ kresli(1e12,0); return; }
      if(start) start = performance.now();     // nový les vyrastie odznova
      spusti();
    }
    vsetky.push(znova);

    postav();
    if(K.menejPohybu){ kresli(1e12,0); }
    else {
      if(window.IntersectionObserver) new IntersectionObserver(function(z){ vidno=z[0].isIntersecting; spusti(); },{threshold:0.05}).observe(sc);
      else { vidno=true; spusti(); }
      document.addEventListener('visibilitychange', spusti);
      // dotyk: kto sa dotkne stromu alebo človeka, pošle od neho správu ďalej
      var dotyk = function(cx){
        var t=performance.now()-start; if(!start || t<2600) return;
        var x=cx-sc.getBoundingClientRect().left, naj=-1, nd=48;
        for(var q=0;q<bytosti.length;q++){ var d=Math.abs(bytosti[q].x-x); if(d<nd){ nd=d; naj=q; } }
        if(naj<0 || (naj===poslB && performance.now()-poslCas<1500)) return;
        poslB=naj; poslCas=performance.now(); bytosti[naj].ziara=1; odBytosti(naj,-1,3);
      };
      sc.addEventListener('pointermove', function(e){ if(e.pointerType!=='touch') dotyk(e.clientX); }, {passive:true});
      sc.addEventListener('touchstart', function(e){ if(e.touches[0]) dotyk(e.touches[0].clientX); }, {passive:true});
    }
    var cak=0, poslW=W;
    window.addEventListener('resize', function(){ clearTimeout(cak); cak=setTimeout(function(){
      var w=sc.getBoundingClientRect().width; if(Math.abs(w-poslW)<2) return; poslW=w;
      postav(); if(K.menejPohybu) kresli(1e12,0); else if(start) start=performance.now()-RAST;
    },250); });
  }
})();

/* =========================================================
   KOMPONENT: OHEŇ · uhlíky
   Potrebuje: <div class="ohnisko" data-ohen><canvas></canvas></div>
   ========================================================= */
(function(){
  var K = window.Kompas;
  var ohne = document.querySelectorAll('[data-ohen]');
  for(var o=0;o<ohne.length;o++) zaloz(ohne[o]);

  function zaloz(el){
    var c = el.querySelector('canvas'); if(!c || !c.getContext) return;
    var ctx = c.getContext('2d'), W=0, H=0, dpr=1, uhliky=[], bezi=false, vidno=false, posl=0;
    var rnd = K.nahoda(K.semienko+7);
    var POCET = parseInt(el.dataset.pocet,10) || 0;

    function novy(u, odZaciatku){
      u.x = W/2 + (rnd()+rnd()+rnd()-1.5)*W*0.26;
      u.y = H + 4;
      u.vy = 9+rnd()*15;                 // px za sekundu, pomaly
      u.r = 0.8+rnd()*1.6;
      u.zivot = 5+rnd()*5;
      u.vek = odZaciatku ? rnd()*u.zivot : 0;
      u.faza = rnd()*6.28; u.kyv = 6+rnd()*14;
      return u;
    }
    function rozmer(){
      var r = el.getBoundingClientRect();
      W=r.width; H=r.height; dpr=Math.min(window.devicePixelRatio||1,2);
      c.width=Math.round(W*dpr); c.height=Math.round(H*dpr);
      var n = POCET || (W<700?10:20);
      uhliky=[]; for(var i=0;i<n;i++) uhliky.push(novy({},true));
    }
    function kresli(dt){
      ctx.setTransform(dpr,0,0,dpr,0,0);
      ctx.clearRect(0,0,W,H);
      ctx.globalCompositeOperation='lighter';
      for(var i=0;i<uhliky.length;i++){
        var u=uhliky[i];
        u.vek+=dt; if(u.vek>u.zivot) novy(u,false);
        var t=u.vek/u.zivot, y=u.y-u.vy*u.vek, x=u.x+Math.sin(u.faza+u.vek*0.7)*u.kyv*t;
        if(y<H*0.12) { u.vek=u.zivot; continue; }
        var a=Math.sin(Math.PI*t); a*=a;
        ctx.fillStyle='rgba(255,156,0,'+(0.14*a)+')';
        ctx.beginPath(); ctx.arc(x,y,u.r*3.4,0,6.283); ctx.fill();
        ctx.fillStyle='rgba(255,214,170,'+(0.9*a)+')';
        ctx.beginPath(); ctx.arc(x,y,u.r,0,6.283); ctx.fill();
      }
      ctx.globalCompositeOperation='source-over';
    }
    function slucka(teraz){
      if(!vidno || document.hidden || K.menejPohybu){ bezi=false; return; }
      requestAnimationFrame(slucka);
      if(teraz-posl<32) return;          // 30 snímok za sekundu stačí
      var dt=Math.min((teraz-posl)/1000,0.1); posl=teraz;
      kresli(dt);
    }
    function spusti(){ if(!bezi && vidno && !document.hidden && !K.menejPohybu){ bezi=true; posl=performance.now(); requestAnimationFrame(slucka); } }

    rozmer();
    if(K.menejPohybu) kresli(0);   // statické uhlíky
    document.addEventListener('kompas-pohyb', function(){ if(K.menejPohybu){ bezi=false; kresli(0); } else spusti(); });
    if(window.IntersectionObserver){
      new IntersectionObserver(function(z){ vidno=z[0].isIntersecting; spusti(); }).observe(el);
    } else { vidno=true; spusti(); }
    document.addEventListener('visibilitychange', spusti);
    var cak=0; window.addEventListener('resize', function(){ clearTimeout(cak); cak=setTimeout(function(){ rozmer(); if(K.menejPohybu) kresli(0); },250); });
  }
})();

/* =========================================================
   KOMPONENT: RAST, FOTKY, UZLY
   Všetko, čo reaguje na príchod do záberu.
   ========================================================= */
(function(){
  var PAPRAD = '<svg class="paprad" viewBox="0 0 28 28" aria-hidden="true"><path pathLength="1" d="M3 26C3 13 9 5 17 5a7.5 7.5 0 0 1 7.5 7.5 5.6 5.6 0 0 1-5.6 5.6 4 4 0 0 1-4-4 2.6 2.6 0 0 1 2.6-2.6"/></svg>';
  var stitky = document.querySelectorAll('.stitok');
  for(var i=0;i<stitky.length;i++) stitky[i].insertAdjacentHTML('afterbegin', PAPRAD);

  var rast = document.querySelectorAll('[data-rast]'), fotky = document.querySelectorAll('.foto'), pasy = document.querySelectorAll('.pas');
  if(!window.IntersectionObserver){
    for(i=0;i<rast.length;i++) rast[i].classList.add('vyrastene');
    for(i=0;i<fotky.length;i++) fotky[i].classList.add('nadych');
    return;
  }
  function sleduj(prvky, trieda, okraj){
    var io = new IntersectionObserver(function(zaznamy){
      for(var j=0;j<zaznamy.length;j++){
        if(zaznamy[j].isIntersecting){ zaznamy[j].target.classList.add(trieda); io.unobserve(zaznamy[j].target); }
      }
    }, {rootMargin: okraj, threshold: 0.08});
    for(var j=0;j<prvky.length;j++) io.observe(prvky[j]);
  }
  sleduj(rast, 'vyrastene', '0px 0px -8% 0px');
  // poistka: keby sa prehliadač zasekol a sledovanie nezabralo, text sa ukáže aj tak
  setTimeout(function(){ for(var j=0;j<rast.length;j++) rast[j].classList.add('vyrastene'); }, 2500);
  sleduj(fotky, 'nadych', '0px 0px -12% 0px');
  var uzly = []; for(i=0;i<pasy.length;i++){ var u=pasy[i].querySelector('.uzol'); if(u) uzly.push(u); }
  sleduj(uzly, 'svieti', '0px 0px -35% 0px');
})();

/* =========================================================
   Drobnosti stránky: formulár, predvoľba témy, náhľad
   ========================================================= */
(function(){
  var K = window.Kompas;
  var tema = document.getElementById('f-tema');
  document.addEventListener('click', function(e){
    var a = e.target.closest && e.target.closest('a[data-tema]');
    if(a && tema) tema.value = a.getAttribute('data-tema');
  });
  // formuláre, ktoré ešte nie sú napojené (majú data-sprava), len ukážu správu
  var formy = document.querySelectorAll('form[data-sprava]');
  for(var fi=0; fi<formy.length; fi++) formy[fi].addEventListener('submit', function(e){
    e.preventDefault();
    var sp = this.querySelector('.formular__sprava');
    if(sp) sp.textContent = this.getAttribute('data-sprava') || '';
  });

  // REGISTRÁCIA · odošle sa na pozadí, človek ostáva na stránke v našom dizajne.
  // Bez JavaScriptu sa formulár odošle normálne a skript ho vráti späť s ?registracia=…
  // novinky (pás Newsletter): komunita/novinky.php → SmartEmailing
  Array.prototype.forEach.call(document.querySelectorAll('form[data-novinky]'), function(f){
    var sp = f.querySelector('.formular__sprava'), tl = f.querySelector('button[type=submit]');
    function hlaska(ok, kod){
      if(sp) sp.textContent = f.getAttribute(ok ? 'data-ok' : (kod === 'email' ? 'data-email' : 'data-chyba'));
      if(ok){ f.classList.add('formular--hotovo'); if(window.umami) umami.track('novinky'); }
    }
    var v = /[?&]novinky=([a-z]+)/.exec(location.search); if(v) hlaska(v[1] === 'ok', v[1]);
    if(!window.fetch || !window.FormData) return;
    f.addEventListener('submit', function(e){
      e.preventDefault(); if(tl.disabled) return;
      tl.disabled = true; if(sp) sp.textContent = f.getAttribute('data-caka');
      fetch(f.action, {method:'POST', body:new FormData(f), headers:{'Accept':'application/json'}})
        .then(function(r){ return r.json(); }).then(function(d){ hlaska(d && d.ok, d && d.kod); })
        .catch(function(){ hlaska(false, 'server'); }).then(function(){ tl.disabled = false; });
    });
  });
  var reg = document.querySelectorAll('form[data-registracia]');
  // partnerský odkaz (?ref=bmu): zapamätá sa, odošle s registráciou a ukáže políčko partnera
  var ref = '';
  try { ref = (new URLSearchParams(location.search).get('ref') || sessionStorage.getItem('kompas-ref') || '').toLowerCase(); } catch(e){}
  if(!/^[a-z0-9-]{1,30}$/.test(ref)) ref = '';
  if(ref){
    try { sessionStorage.setItem('kompas-ref', ref); } catch(e){}
    Array.prototype.forEach.call(reg, function(f){
      var h = f.querySelector('input[name="ref"]'); if(h) h.value = ref;
      var p = f.querySelectorAll('[data-partner="'+ref+'"]');
      for(var pi=0; pi<p.length; pi++) p[pi].hidden = false;
      if(p.length){ var z = f.querySelectorAll('[data-zakladny]'); for(var zi=0; zi<z.length; zi++) z[zi].hidden = true; }
    });
  }
  function hotovo(f, ok, kod){
    var sp = f.querySelector('.formular__sprava');
    if(ok){ f.classList.add('formular--hotovo'); if(sp) sp.textContent = f.getAttribute('data-ok');
      var kr = f.querySelector('input[name="kruh"]'), rf = f.querySelector('input[name="ref"]');
      meraj('registracia', {kruh: kr && kr.checked ? 'ano' : 'nie', zdroj: (rf && rf.value) || 'priamo', jazyk: document.documentElement.lang || ''}); }
    else if(sp) sp.textContent = f.getAttribute(kod === 'email' ? 'data-email' : 'data-chyba');
  }
  // voľné miesta v kruhoch: max z data-max mínus kruh z registracie.json
  var km = document.querySelector('.kruh-miesta');
  if(km && window.fetch){
    var zdroj = (document.querySelector('.svetla__siet')||{getAttribute:function(){return 'registracie.json';}}).getAttribute('data-zdroj');
    fetch(zdroj+'?t='+Date.now(), {cache:'no-store'}).then(function(r){ return r.ok ? r.json() : null; }).then(function(d){
      if(!d) return;
      var ost = Math.max(0, (+km.getAttribute('data-max')) - ((d.kruh|0)));
      var txt = ost===0 ? km.getAttribute('data-plne') : (km.getAttribute(ost===1?'data-1':(ost<5?'data-2':'data-5'))||'').replace('{n}', ost);
      km.innerHTML = txt; km.hidden = false;
      if(ost===0){ var ch = km.parentNode.querySelector('input[name=kruh]'); if(ch){ ch.checked=false; ch.disabled=true; } }
    }).catch(function(){});
  }
  for(var ri=0; ri<reg.length; ri++){
    var vysl = /[?&]registracia=([a-z]+)/.exec(location.search);
    if(vysl) hotovo(reg[ri], vysl[1] === 'ok', vysl[1]);
    if(!window.fetch || !window.FormData) continue;
    reg[ri].addEventListener('submit', function(e){
      e.preventDefault();
      var f = this, tl = f.querySelector('button[type=submit]'), sp = f.querySelector('.formular__sprava');
      if(tl.disabled) return;
      tl.disabled = true; if(sp) sp.textContent = f.getAttribute('data-caka');
      fetch(f.action, {method:'POST', body:new FormData(f), headers:{'Accept':'application/json'}})
        .then(function(r){ return r.json(); })
        .then(function(d){
          hotovo(f, d && d.ok, d && d.kod);
          // značka pre Meta pixel (assets/suhlas.js): CompleteRegistration len po skutočnej registrácii a len so súhlasom
          // len registrácia na večer s Gaborom (gabor-qa/registracia.php), nie iné formuláre (napr. záujem o Šamana)
          var gaborReg = /(^|\/)gabor-qa\/registracia\.php$|^registracia\.php$/.test(f.getAttribute('action')||'');
          if(d && d.ok && gaborReg){
            try { sessionStorage.setItem('kompas-meta-reg', Date.now().toString(36) + Math.random().toString(36).slice(2, 8)); } catch(e){}
            if((document.documentElement.lang||'') !== 'sk' && window.kompasSuhlas) window.kompasSuhlas.registracia();
          }
          // registrácia → stránka so záznamom (od 19. 12. 2026; predtým uvítacia stránka /gabor-qa/vitajte/);
          // česká pre českú stránku aj pre toho, kto na slovenskej zaklikol Česko (napr. cez ?ref=bmu).
          var jazykStr = document.documentElement.lang || '';
          var kr2 = f.querySelector('input[name="krajina"]:checked');
          var vitajte = (jazykStr === 'cs' || (jazykStr === 'sk' && kr2 && kr2.value === 'cz')) ? '/cz/gabor-qa/nazivo/' : (jazykStr === 'sk' ? '/gabor-qa/nazivo/' : '');
          if(d && d.ok && gaborReg && vitajte){
            try {
              var m = f.querySelector('input[name="meno"]'), nv = f.querySelector('input[name="novinky"]');
              sessionStorage.setItem('kompas-vitajte', JSON.stringify({meno: ((m && m.value)||'').trim().split(/\s+/)[0], pocet: d.pocet||0, novinky: !!(nv && nv.checked)}));
            } catch(e){}
            setTimeout(function(){ location.href = vitajte + (d.k ? '?k=' + encodeURIComponent(d.k) : ''); }, 600);
          }
        })
        .catch(function(){ hotovo(f, false, 'server'); })
        .then(function(){ tl.disabled = false; });
    });
  }

})();

/* =========================================================
   HLAVIČKA · pri skrolovaní nadol sa skryje, nahor sa vráti
   MOBILNÉ MENU · tri čiarky otvoria panel s odkazmi
   ========================================================= */
(function(){
  var h = document.querySelector('.hlavicka'); if(!h) return;
  var tl = h.querySelector('.menu-tl'), panel = document.getElementById('mobilne-menu');
  var posl = window.pageYOffset, cakaj = false;

  function otvorene(){ return tl && tl.getAttribute('aria-expanded') === 'true'; }
  function zavri(vratFokus){
    if(!otvorene()) return;
    tl.setAttribute('aria-expanded','false'); panel.hidden = true;
    if(vratFokus) tl.focus();
  }
  function otvor(){
    tl.setAttribute('aria-expanded','true'); panel.hidden = false;
    h.classList.remove('skryta');
    var prvy = panel.querySelector('a'); if(prvy) prvy.focus({preventScroll:true});
  }

  function skrol(){
    cakaj = false;
    var y = window.pageYOffset, dy = y - posl;
    h.classList.toggle('plava', y > 40);
    if(otvorene()){ posl = y; return; }
    if(y < 120 || dy < -6) h.classList.remove('skryta');
    else if(dy > 6) h.classList.add('skryta');
    if(Math.abs(dy) > 6) posl = y;
  }
  window.addEventListener('scroll', function(){ if(!cakaj){ cakaj = true; requestAnimationFrame(skrol); } }, {passive:true});
  // keď niekto prejde klávesnicou na hlavičku, ukáže sa
  h.addEventListener('focusin', function(){ h.classList.remove('skryta'); });
  skrol();

  if(!tl || !panel) return;
  tl.addEventListener('click', function(){ otvorene() ? zavri(false) : otvor(); });
  panel.addEventListener('click', function(e){ if(e.target.closest('a')) zavri(false); });
  document.addEventListener('keydown', function(e){ if(e.key === 'Escape') zavri(true); });
  document.addEventListener('click', function(e){ if(otvorene() && !h.contains(e.target)) zavri(false); });
  window.addEventListener('resize', function(){ if(window.innerWidth > 760) zavri(false); });
})();

/* =========================================================
   MOBIL · ikonka jazyka vedľa burgera otvorí malý panel SK / CZ / EN
   ========================================================= */
(function(){
  var tl = document.querySelector('.jazyk-tl'), panel = document.getElementById('jazyk-panel');
  if(!tl || !panel) return;
  var menuTl = document.querySelector('.menu-tl');
  function zavri(){ tl.setAttribute('aria-expanded','false'); panel.hidden = true; }
  tl.addEventListener('click', function(e){
    e.stopPropagation();
    var otvor = tl.getAttribute('aria-expanded') !== 'true';
    if(otvor && menuTl && menuTl.getAttribute('aria-expanded') === 'true') menuTl.click();
    tl.setAttribute('aria-expanded', otvor ? 'true' : 'false'); panel.hidden = !otvor;
  });
  if(menuTl) menuTl.addEventListener('click', zavri);
  document.addEventListener('click', function(e){ if(!panel.hidden && !panel.contains(e.target)) zavri(); });
  document.addEventListener('keydown', function(e){ if(e.key === 'Escape' && !panel.hidden){ zavri(); tl.focus(); } });
  window.addEventListener('resize', function(){ if(window.innerWidth > 760) zavri(); });
})();

/* =========================================================
   KOMPONENT: SVETIELKA REGISTRÁCIÍ · „Nie ste v tom sami“ (gabor-qa)
   Vlákna rastú z Česka (vľavo) a zo Slovenska (vpravo) a stretnú sa v strede.
   Každá registrácia = jedno teplé svetielko. Počet z data-zdroj (JSON {"pocet": N}).
   Pokojné: žiadne blikanie ani odpočítavanie, nové svetielko sa rozsvieti za ~3 s.
   ========================================================= */
(function(){
  var K = window.Kompas || {};
  var siet = document.querySelector('.svetla__siet');
  if(!siet) return;
  var cv = siet.querySelector('canvas'), ctx = cv.getContext('2d');
  var sek = siet.closest('.svetla');
  var pocetP = sek.querySelector('.svetla__pocet'), pocetB = sek.querySelector('[data-pocet]');
  var cakame = sek.querySelector('.svetla__cakame'), stop = sek.querySelector('.svetla__stop');
  var ticho = !!K.menejPohybu, stoji = false, bezi = false, vidno = true;
  try{ stoji = localStorage.getItem('kompas-svetla-stop') === '1'; }catch(e){}
  var nahoda = K.nahoda || function(a){ return function(){ a=(a*16807)%2147483647; return a/2147483647; }; };
  var semienko = K.semienko || 4242;
  var W=0,H=0,dpr=1,vlakna=null,ziara=null,body=[],bodyCZ=[],bodySK=[],pocet=0,cz=0,sk=0,zrod=[];

  function rast(){
    var r = nahoda(semienko+313), seg=[]; body=[];
    function vetva(x,y,a,dl,hl,strana,w){
      if(hl>5||dl<8) return;
      var nx=x+Math.cos(a)*dl, ny=y+Math.sin(a)*dl;
      var mx=(x+nx)/2+(r()-.5)*dl*.35, my=(y+ny)/2+(r()-.5)*dl*.35;
      seg.push([x,y,mx,my,nx,ny,w]);
      for(var k=1;k<=3;k++){ var t=k/4,u=1-t; body.push({x:u*u*x+2*u*t*mx+t*t*nx, y:u*u*y+2*u*t*my+t*t*ny, s:strana}); }
      var tx = strana ? W*.36 : W*.64, ty = H*(.15+.7*((seg.length*.618)%1));
      var ciel = Math.atan2(ty-ny, tx-nx);
      while(ciel-a>Math.PI) ciel-=6.283; while(a-ciel>Math.PI) ciel+=6.283;
      var deti = r()<.35 ? 3 : 2;
      for(var i=0;i<deti;i++){
        var na = a+(i-(deti-1)/2)*(.3+r()*.35)+(r()-.5)*.25;
        na += (ciel-na)*.3;
        vetva(nx,ny,na,dl*(.8+r()*.12),hl+1,strana,w*.72);
      }
    }
    var L = Math.max(W*.11,40);
    [.2,.5,.8].forEach(function(f){
      vetva(0,H*f,(r()-.5)*.6,L*(1+r()*.3),0,0,2.2);
      vetva(W,H*(1-f+(r()-.5)*.1),Math.PI+(r()-.5)*.6,L*(1+r()*.3),0,1,2.2);
    });
    body = body.filter(function(p){ return p.x>4&&p.x<W-4&&p.y>4&&p.y<H-4; });
    for(var i=body.length-1;i>0;i--){ var j=Math.floor(r()*(i+1)), q=body[i]; body[i]=body[j]; body[j]=q; }
    var A=body.filter(function(p){return !p.s;}), B=body.filter(function(p){return p.s;}); body=[]; bodyCZ=A; bodySK=B;
    for(i=0;i<Math.max(A.length,B.length);i++){ if(A[i]) body.push(A[i]); if(B[i]) body.push(B[i]); }
    body.forEach(function(p){ p.f=r()*6.283; p.per=6+r()*6; p.v=.7+r()*.6; });

    vlakna = document.createElement('canvas'); vlakna.width=W*dpr; vlakna.height=H*dpr;
    var g = vlakna.getContext('2d'); g.scale(dpr,dpr); g.lineCap='round';
    var hz = g.createRadialGradient(W/2,H/2,0,W/2,H/2,Math.min(W,H)*.45);
    hz.addColorStop(0,'rgba(255,207,138,.07)'); hz.addColorStop(1,'rgba(255,207,138,0)');
    g.fillStyle=hz; g.fillRect(0,0,W,H);
    seg.forEach(function(s){
      g.strokeStyle='rgba(142,170,147,'+(.18+s[6]*.1)+')'; g.lineWidth=Math.max(.5,s[6]*.6);
      g.beginPath(); g.moveTo(s[0],s[1]); g.quadraticCurveTo(s[2],s[3],s[4],s[5]); g.stroke();
    });
    if(!ziara){
      ziara = document.createElement('canvas'); ziara.width=ziara.height=64;
      var z = ziara.getContext('2d'), gr = z.createRadialGradient(32,32,0,32,32,32);
      gr.addColorStop(0,'rgba(255,240,215,1)'); gr.addColorStop(.12,'rgba(255,207,138,.9)');
      gr.addColorStop(.4,'rgba(255,156,0,.22)'); gr.addColorStop(1,'rgba(255,156,0,0)');
      z.fillStyle=gr; z.fillRect(0,0,64,64);
    }
  }
  function kresli(teraz){
    if(!vlakna){ if(bezi) requestAnimationFrame(kresli); return; }
    var t = teraz/1000, pokoj = ticho||stoji, dokresli = false;
    ctx.setTransform(dpr,0,0,dpr,0,0); ctx.clearRect(0,0,W,H);
    ctx.globalAlpha = pokoj ? 1 : .85+.15*Math.sin(t*Math.PI/5);
    ctx.drawImage(vlakna,0,0,W,H);
    // Česko svieti vľavo, Slovensko vpravo, bez krajiny striedavo po celej sieti
    var zoz=[], ost=Math.max(0,pocet-cz-sk);
    function pridaj(arr,k){ if(!arr.length) return; for(var j=0;j<k;j++) zoz.push([arr[j%arr.length], Math.floor(j/arr.length)]); }
    pridaj(bodyCZ,cz); pridaj(bodySK,sk); pridaj(body,ost);
    var n = Math.min(zoz.length, body.length*3), vel = Math.max(10,Math.min(26,W/45))*(pocet>body.length?.8:1);
    for(var i=0;i<n;i++){
      var p = zoz[i][0], o = zoz[i][1];
      var x = p.x+(o?((i*7)%11-5):0), y = p.y+(o?((i*13)%9-4):0);
      var a = pokoj ? .75 : .55+.35*Math.sin(t*6.283/p.per+p.f);
      if(zrod[i]!==undefined){ var k=Math.min(1,(teraz-zrod[i])/3500); a*=k*k; if(k<1&&pokoj) dokresli=true; }
      ctx.globalAlpha=a; var s=vel*p.v; ctx.drawImage(ziara,x-s/2,y-s/2,s,s);
    }
    ctx.globalAlpha=1;
    // jedna ďalšia snímka, nie jedna za každé rozsvecujúce sa svetielko (inak sa snímky násobili a prehliadač zamrzol)
    if(bezi || dokresli) requestAnimationFrame(kresli);
  }
  function chod(){
    var chce = vidno && !stoji && !ticho && !document.hidden;
    if(chce && !bezi){ bezi=true; requestAnimationFrame(kresli); }
    else if(!chce){ bezi=false; requestAnimationFrame(kresli); }
  }
  function rozmer(){
    var r = siet.getBoundingClientRect(); if(!r.width) return;
    W=r.width; H=r.height; dpr=Math.min(2,window.devicePixelRatio||1);
    cv.width=W*dpr; cv.height=H*dpr; rast(); requestAnimationFrame(kresli);
  }
  function nastavPocet(v, plynulo, c, s){
    v = Math.max(0, v|0); cz = Math.max(0, c|0); sk = Math.max(0, s|0);
    if(plynulo) for(var i=pocet;i<v;i++) zrod[i]=performance.now();
    pocet = v;
    pocetB.textContent = v.toLocaleString('sk-SK');
    pocetP.hidden = v===0; cakame.hidden = v>0;
    requestAnimationFrame(kresli);
  }
  if(window.ResizeObserver) new ResizeObserver(rozmer).observe(siet); else { rozmer(); window.addEventListener('resize', rozmer); }
  if(window.IntersectionObserver) new IntersectionObserver(function(e){ vidno=e[0].isIntersecting; chod(); }).observe(siet);
  document.addEventListener('visibilitychange', chod);
  document.addEventListener('kompas-pohyb', function(){ ticho=!!K.menejPohybu; chod(); });

  if(stop && !ticho){
    stop.hidden = false;
    var popis = function(){ stop.textContent = stoji ? stop.getAttribute('data-pusti') : stop.getAttribute('data-stoj'); stop.setAttribute('aria-pressed', stoji); };
    popis();
    stop.addEventListener('click', function(){ stoji=!stoji; try{ localStorage.setItem('kompas-svetla-stop', stoji?'1':'0'); }catch(e){} popis(); chod(); });
  }

  // počet: ?ukazka=N na náhľad, inak zo súboru
  var ukazka = parseInt(new URLSearchParams(location.search).get('ukazka'), 10);
  if(ukazka>0) nastavPocet(ukazka, false);
  else fetch(siet.getAttribute('data-zdroj')+'?t='+Date.now(), {cache:'no-store'})
    .then(function(r){ return r.ok ? r.json() : null; })
    .then(function(d){ if(d && d.pocet>0) nastavPocet(d.pocet, true, d.cz, d.sk); })
    .catch(function(){});
  chod();
})();

/* =========================================================
   KOMPONENT: PÔDA V ÚVODE · les v reze
   Pohľad spredu do zeme: hore povrch s trávou a spodkami kmeňov,
   pod ním korene a podhubie, ktoré ich prepája.
   Pri načítaní rastú korene, z ich koncov sa rozbehne podhubie,
   prepojí susedné stromy a na povrchu vyrastú malé huby.
   Potom z času na čas (nepravidelne) prejde teplé svetlo
   od koreňov jedného stromu cez podhubie ku koreňom druhého.
   Dotyk: tráva uhne pod prstom, ťuknutie pošle svetlo celým lesom.
   Dve farby zeme: data-zem="tmava" (predvolená) alebo "svetla".
   prefers-reduced-motion: hotový obraz bez pohybu.
   ========================================================= */
(function(){
  var K = window.Kompas || {};
  // viac lesov na stránke: úvod a karta vypredaného podujatia; slovo „les“ a vchod pod povrch patria len prvému
  var lesy = document.querySelectorAll('.poda');
  for(var li=0; li<lesy.length; li++) les(lesy[li], li===0);
  function les(obal, hlavna){
  var cv = obal.querySelector('canvas'), ctx = cv.getContext('2d');
  var zad = document.createElement('canvas');
  zad.className = 'poda__zem'; zad.setAttribute('aria-hidden','true');
  obal.insertBefore(zad, cv);
  var zctx = zad.getContext('2d');
  var koren = document.documentElement;
  var volba = obal.getAttribute('data-zem') || 'tmava';
  var TMAVA = volba !== 'svetla';
  obal.classList.add(TMAVA ? 'poda--tmava' : 'poda--svetla');
  var ticho = !!K.menejPohybu;
  var PLNYa = obal.getAttribute('data-plny'), PLNY = PLNYa===null ? -1 : (PLNYa==='stred' ? 0 : +PLNYa);   // ktorý kmeň sa plní svetlom; „stred“ = prostredný   // index kmeňa, ktorý sa plní svetlom (vypredané)
  var sp = navigator.connection && navigator.connection.saveData;
  var slaby = !!(sp || (navigator.deviceMemory && navigator.deviceMemory<=2) || (navigator.hardwareConcurrency && navigator.hardwareConcurrency<=2));
  var nahoda = K.nahoda || function(a){ return function(){ a=(a*16807)%2147483647; return a/2147483647; }; };

  var F = TMAVA ? {
    zemHore:'#2a4a43', zemStred:'#1f3d39', zemDole:'#173230', humus:'rgba(142,170,147,.35)',
    zrno:'255,251,246', zrnoA:.07, kamen:'rgba(255,251,246,.07)', kmen:'24,53,51',
    koren:'110,94,73', korenA:1, hyfa:'244,238,220', hyfaA:.74, trava:'85,115,89'
  } : {
    zemHore:'#ece0cd', zemStred:'#f1e7da', zemDole:'#f6efe6', humus:'rgba(120,100,76,.35)',
    zrno:'110,90,66', zrnoA:.09, kamen:'rgba(120,100,76,.1)', kmen:'112,98,80',
    koren:'176,157,131', korenA:1, hyfa:'86,122,98', hyfaA:.72, trava:'85,115,89'
  };
  var CIAP='rgb(196,128,86)', NOHA='rgb(246,237,222)', TEPLA='255,166,60';

  var W=0, H=0, dpr=1, G=0, HB=0, rez=[], f1=0, f2=0, start=0, koniec=0, bezi=false, vidno=true, posl=0, dalsi=0;
  var stromy=[], uzly=[], korene=[], hyfy=[], trasy=[], trava=[], huby=[], pulzy=[];
  var hotove=null, hg=null, hotoveH=null, hgH=null, upecene=0, vlnaId=0, poslednaVlna=0, naraz=0, narazCiel=0, dalsiNaraz=0;
  var VEL=28, CHVOST=60, RPULZ=80, svetlo=1, ziara=null;
  var dotyk={x:-999,y:-999,s:0,ciel:0};
  // slovo „les“ a podhubie patria k sebe
  var slovo=hlavna?document.querySelector('.uvod a.vstup-les'):null, svit=0, svitCiel=0, svitR=0, svitX=0, teply=null, svitC=null, posledneSlovo=-1e9;

  function gy(x){ return G + Math.sin(x*.0043+f1)*2.4 + Math.sin(x*.0117+f2)*1.1; }
  // zem ako vyrezaný kus: hore povrch, dole mierne nepravidelný rez (ako lopatou)
  function cestaZeme(g){
    g.beginPath(); g.moveTo(-6, gy(-6)-1);
    for(var x=0;x<=W+12;x+=6) g.lineTo(x, gy(x)-1);
    for(var i=rez.length-1;i>=0;i--) g.lineTo(rez[i].x, rez[i].y);
    g.closePath();
  }
  function farby(){
    var cas = koren.getAttribute('data-cas');
    svetlo = cas==='noc' ? 1.3 : cas==='vecer' ? 1.15 : cas==='rano' ? .95 : 1;
  }

  /* ---------- rast lesa zo semienka ---------- */
  function postav(){
    var r = nahoda((K.semienko||777)+521);
    stromy=[]; uzly=[]; korene=[]; hyfy=[]; trasy=[]; trava=[]; huby=[]; pulzy=[];
    var mier = Math.min(1.2, Math.max(.75, W/1000));
    var hust = slaby ? .6 : 1;
    G = H*(PLNY>=0 ? .42 : .25); f1=r()*6.283; f2=r()*6.283; HB = H-14;   // v karte vypredaného podujatia viac kmeňa nad zemou
    var rr3=nahoda((K.semienko||777)+4242), f3=rr3()*6.283, f4=rr3()*6.283;
    rez=[];
    for(var xr=-6; xr<=W+12; xr+=5) rez.push({x:xr, y:HB+Math.sin(xr*.011+f3)*2+Math.sin(xr*.037+f4)+(rr3()-.5)*1.4});
    var D = HB-G, RR = D/1.45, i, j, k;

    // stromy
    var nt = W<600 ? 3 : W<1000 ? 4 : 5;
    for(i=0;i<nt;i++){
      var x = (i+.5)/nt*W + (r()-.5)*W/nt*.28;
      stromy.push({x:x, tw:Math.max(15,Math.min(30,W/52))*(.82+r()*.36), tipy:[], t:Infinity});
    }
    if(PLNYa==='stred') PLNY=Math.floor(nt/2);
    if(PLNY>=0 && stromy[PLNY]) stromy[PLNY].tw*=1.35;   // plný kmeň je mohutnejší

    // korene: hlavné do strán aj nadol, ťahá ich to jemne k hĺbke
    function korenik(s, x, y, a, dl, w, t, hl, rodic, pi){
      var b=[{x:x,y:y,t:t}], da=0, KR=4, n=Math.max(3,Math.round(dl/KR)), idx=korene.length;
      var l={b:b, w0:w, w1:Math.max(.55,w*.2), a0:F.korenA, rodic:rodic, pi:pi, typ:0};
      korene.push(l);
      var deti=[];
      for(var q=0;q<n;q++){
        da += (r()-.5)*.16; da *= .85; a += da;
        var o=Math.PI/2-a; while(o>Math.PI)o-=6.283; while(o<-Math.PI)o+=6.283;
        a += o*(hl===0?.01:.018);
        x += Math.cos(a)*KR; y += Math.sin(a)*KR;
        var g=gy(x);
        if(y<g+4){ y=g+4; a += (Math.cos(a)>0?1:-1)*.15; }
        t += KR/RR*1000*(1+hl*.45);
        b.push({x:x,y:y,t:t});
        if(x<-6 || x>W+6 || y>H+6) break;
        if(hl<3 && q>2 && r()<(hl===0?.085:.07)*hust){
          var f=q/n, wt=(w+(l.w1-w)*f)*.55;
          deti.push([x,y,a+(r()<.5?-1:1)*(.4+r()*.55), dl*(.3+r()*.28), wt, t, hl+1, idx, b.length-1]);
        }
      }
      for(q=0;q<deti.length;q++){ var d=deti[q]; korenik(s,d[0],d[1],d[2],d[3],d[4],d[5],d[6],d[7],d[8]); }
      var p=b[b.length-1];
      s.tipy.push({x:p.x, y:p.y, t:p.t, br:idx, pi:b.length-1, hl:hl});
    }
    for(i=0;i<nt;i++){
      var s=stromy[i], gx=gy(s.x), nr=4+(r()*2|0);
      s.t = 300;
      for(k=0;k<nr;k++){
        var roz = -1.15 + 2.3*(k+.5)/nr + (r()-.5)*.25, a=Math.PI/2+roz, lat=Math.abs(roz);
        var dl = lat>.7 ? (W/nt)*(.42+r()*.22) : D*(.5+r()*.3);
        var x0 = s.x + Math.cos(a)*s.tw*.55;
        korenik(s, x0, gy(x0)+2, a, dl, s.tw*(.3-lat*.09), 400+r()*250, 0, -1, 0);
      }
    }

    // podhubie: chumáče na koncoch koreňov (tak huba obaľuje korene)
    function hyfa(x, y, a, dl, w, t, hl, rch){
      var b=[{x:x,y:y,t:t}], da=0, n=Math.max(2,Math.round(dl/3));
      for(var q=0;q<n;q++){
        da += (r()-.5)*.26; da *= .6; a += da;
        x += Math.cos(a)*3; y += Math.sin(a)*3;
        var g=gy(x); if(y<g+3){ y=g+3; a += (Math.cos(a)>0?1:-1)*.3; }
        t += 3/rch*1000;
        b.push({x:x,y:y,t:t});
        if(y>H-2 || x<-4 || x>W+4) break;
        if(hl<3 && q>1 && r()<.2*hust) hyfa(x, y, a+(r()<.5?-1:1)*(.5+r()*.6), dl*(.45+r()*.25), w*.75, t, hl+1, rch*.9);
      }
      hyfy.push({b:b, w0:w, w1:w*.6, a0:F.hyfaA*Math.max(.45,1-hl*.17), typ:1});
    }
    var rch0 = 46*mier;
    for(i=0;i<nt;i++){
      s=stromy[i];
      for(j=0;j<s.tipy.length;j++){
        var tp=s.tipy[j]; if(r()>.92) continue;
        var m=5+(r()*6|0), smer=Math.atan2(tp.y-gy(s.x), tp.x-s.x);
        for(k=0;k<m;k++) hyfa(tp.x, tp.y, smer+(r()-.5)*2.8, (12+r()*34)*mier, .75, tp.t+150+r()*300, 1, rch0);
      }
    }

    for(i=0;i<korene.length;i++){
      var kl=korene[i]; if(kl.rodic<0) continue;
      for(var e2=6+r()*10; e2<kl.b.length-2; e2+=(6+r()*7)/hust){
        var c0=kl.b[Math.floor(e2)], c1=kl.b[Math.floor(e2)+1], ka=Math.atan2(c1.y-c0.y,c1.x-c0.x);
        hyfa(c0.x, c0.y, ka+(r()<.5?-1:1)*(.7+r()*.8), (6+r()*16)*mier, .55, c0.t+300, 2, rch0);
      }
    }
    // spojenia medzi susednými stromami: podhubie rastie z oboch strán a stretne sa
    function cesta(br, pi){
      var l=korene[br], pts=l.b.slice(0,pi+1);
      return l.rodic<0 ? pts : cesta(l.rodic, l.pi).concat(pts.slice(1));
    }
    function krokuj(P, Q){
      var b=[{x:P.x,y:P.y}], x=P.x, y=P.y, a=Math.atan2(Q.y-y,Q.x-x)+(r()-.5)*.8, da=0;
      for(var q=0;q<3000;q++){
        var dx=Q.x-x, dy=Q.y-y, d=Math.hypot(dx,dy);
        if(d<14){                                         // posledný kúsok rovno, aby vlákno nekrúžilo okolo cieľa
          for(var z=1;z<=3;z++) b.push({x:x+dx*z/3, y:y+dy*z/3});
          break;
        }
        var o=Math.atan2(dy,dx)-a; while(o>Math.PI)o-=6.283; while(o<-Math.PI)o+=6.283;
        da += (r()-.5)*.38; da *= .8; a += da + o*Math.min(.3, .06+8/d);
        x += Math.cos(a)*3; y += Math.sin(a)*3;
        var g=gy(x); if(y<g+3) y=g+3; if(y>H-3) y=H-3;
        b.push({x:x,y:y});
      }
      return b;
    }
    function vlakno(b, t0, hs){                       // rastie od oboch koncov k stredu
      var L=0, q; b[0].d=0;
      for(q=1;q<b.length;q++){ L+=Math.hypot(b[q].x-b[q-1].x, b[q].y-b[q-1].y); b[q].d=L; }
      var pol=Math.floor(b.length/2), A=[], B=[];
      for(q=0;q<=pol;q++) A.push({x:b[q].x, y:b[q].y, t:t0+b[q].d/hs*1000});
      for(q=b.length-1;q>=pol;q--) B.push({x:b[q].x, y:b[q].y, t:t0+(L-b[q].d)/hs*1000});
      hyfy.push({b:A, w0:.9, w1:.7, a0:F.hyfaA, typ:1}); hyfy.push({b:B, w0:.9, w1:.7, a0:F.hyfaA, typ:1});
      for(var e=8+r()*10; e<b.length*3-6; e+=(9+r()*12)/hust){       // chĺpky do strán
        var qi=Math.min(b.length-2,Math.round(e/3)), p0=b[qi], p1=b[qi+1], aa=Math.atan2(p1.y-p0.y,p1.x-p0.x);
        var tt=t0+Math.min(p0.d, L-p0.d)/hs*1000;
        hyfa(p0.x, p0.y, aa+(r()<.5?-1:1)*(.6+r()*.8), (6+r()*18)*mier, .55, tt, 2, rch0);
      }
      return L;
    }
    function trasa(a, kk, body){
      var L=0; body[0].d=0;
      for(var q=1;q<body.length;q++){ L+=Math.hypot(body[q].x-body[q-1].x, body[q].y-body[q-1].y); body[q].d=L; }
      var id=trasy.length; trasy.push({b:body, L:L, a:a, k:kk});
      uzly[a].sus.push({c:id, k:kk}); uzly[kk].sus.push({c:id, k:a});
    }
    // uzly: okraj vľavo, stromy, okraj vpravo
    uzly.push({okraj:true, sus:[]});
    for(i=0;i<nt;i++){ stromy[i].sus=[]; stromy[i].zar=0; stromy[i].kruh=1; stromy[i].vlna=0; uzly.push(stromy[i]); }
    uzly.push({okraj:true, sus:[]});
    var hs = 60*mier;
    for(i=0;i<nt-1;i++){
      var A=stromy[i], B=stromy[i+1], par=[];
      for(j=0;j<A.tipy.length;j++) if(A.tipy[j].x>A.x+4) for(k=0;k<B.tipy.length;k++) if(B.tipy[k].x<B.x-4){
        var ta=A.tipy[j], tb=B.tipy[k]; if(ta.y>HB-8 || tb.y>HB-8) continue; par.push([Math.hypot(ta.x-tb.x, ta.y-tb.y), ta, tb]);
      }
      par.sort(function(p,q){ return p[0]-q[0]; });
      var vybrane=[];
      for(j=0;j<par.length && vybrane.length<(W<600?2:3);j++){
        var ok=true; for(k=0;k<vybrane.length;k++) if(Math.abs(vybrane[k][1].y-par[j][1].y)<D*.18) ok=false;
        if(ok) vybrane.push(par[j]);
      }
      for(j=0;j<vybrane.length;j++){
        var pa=vybrane[j][1], pb=vybrane[j][2], t0=Math.max(pa.t,pb.t)+250+r()*300, prva=null;
        for(k=0;k<3;k++){ var bb=krokuj(pa,pb); vlakno(bb, t0+k*180, hs); if(!prva) prva=bb; }
        if(j===0) trasa(i+1, i+2, cesta(pa.br,pa.pi).concat(prva.slice(1), cesta(pb.br,pb.pi).reverse().slice(1)));
      }
    }
    // podhubie pokračuje za okraj obrazovky (ďalej do sveta)
    [[0,-1],[nt-1,1]].forEach(function(o){
      var s=stromy[o[0]], best=null;
      for(var q=0;q<s.tipy.length;q++){ var tp=s.tipy[q]; if(tp.y>HB-8) continue; if(!best || tp.x*o[1] > best.x*o[1]) best=tp; }
      if(!best) return;
      var ciel={x: o[1]<0 ? -14 : W+14, y: Math.max(gy(0)+D*.2, Math.min(HB-10, best.y+(r()-.5)*D*.3))};
      var t0=best.t+300, prva=null;
      for(var k2=0;k2<2;k2++){
        var bb=krokuj(best,ciel), L=0; bb[0].d=0;
        for(var q2=1;q2<bb.length;q2++){ L+=Math.hypot(bb[q2].x-bb[q2-1].x, bb[q2].y-bb[q2-1].y); bb[q2].d=L; }
        hyfy.push({b:bb.map(function(p){ return {x:p.x,y:p.y,t:t0+k2*200+p.d/hs*1000}; }), w0:.9, w1:.6, a0:F.hyfaA, typ:1});
        if(!prva) prva=bb;
      }
      trasa(o[0]+1, o[1]<0 ? 0 : nt+1, cesta(best.br,best.pi).concat(prva.slice(1)));
    });

    koniec=0;
    for(i=0;i<korene.length;i++){ var lb=korene[i].b; korene[i].tk=lb[lb.length-1].t; if(korene[i].tk>koniec) koniec=korene[i].tk; }
    for(i=0;i<hyfy.length;i++){ lb=hyfy[i].b; hyfy[i].tk=lb[lb.length-1].t; if(hyfy[i].tk>koniec) koniec=hyfy[i].tk; }

    // tráva a machy na povrchu, v trsoch
    var n=Math.round(W/6*hust), px=r()*W;
    for(i=0;i<n;i++){
      px = r()<.65 ? px+(r()-.5)*14 : r()*W;
      var blizko=false; for(j=0;j<nt;j++) if(Math.abs(px-stromy[j].x)<stromy[j].tw*.75) blizko=true;
      if(blizko || px<0 || px>W) continue;
      trava.push({x:px, h:2+r()*r()*9, nak:(r()-.5)*.7, f:r()*6.283, a:.35+r()*.45});
    }
    // huby: keď sa podhubie rozrastie, na povrchu vykuknú plodnice
    var nh = W<600 ? 2 : 3;
    for(i=0;i<nh;i++){
      var gi=Math.floor(r()*(nt-1)), hx=stromy[gi].x+(stromy[gi+1].x-stromy[gi].x)*(.25+r()*.5);
      var vel=(6.5+r()*4)*Math.min(1.15,mier+.1), tm=koniec*.8+r()*900;
      huby.push({x:hx, s:vel, t:tm, nak:(r()-.5)*.25});
      if(r()<.6) huby.push({x:hx+vel*(1.1+r()*.6)*(r()<.5?-1:1), s:vel*(.5+r()*.25), t:tm+300+r()*500, nak:(r()-.5)*.35});
    }
  }

  /* ---------- zem (statická vrstva) ---------- */
  function cestaKmena(g, s){
    var gx=gy(s.x), hw=s.tw/2, v=s.v, j2, yy2;
    g.beginPath();
    g.moveTo(s.x-hw*2.6, gx+4);
    g.bezierCurveTo(s.x-hw*1.35, gx+1, s.x-hw*1.1, gx-hw*.4, s.x-hw*1.04, gx-hw*1.1);
    for(j2=1;j2<=8;j2++){ yy2=gx-hw*1.1-(v-hw*1.1)*j2/8; g.lineTo(s.x-hw*(1.04-.1*j2/8)+s.jit[j2-1], yy2); }
    for(j2=8;j2>=1;j2--){ yy2=gx-hw*1.1-(v-hw*1.1)*j2/8; g.lineTo(s.x+hw*(1.04-.1*j2/8)+s.jit[16-j2], yy2); }
    g.lineTo(s.x+hw*1.04, gx-hw*1.1);
    g.bezierCurveTo(s.x+hw*1.1, gx-hw*.4, s.x+hw*1.35, gx+1, s.x+hw*2.6, gx+4);
    g.closePath();
  }
  // PLNÝ KMEŇ · korene ťahajú svetlo, kmeň sa ním naplní ako miazgou až po vrch, chvíľu žiari
  // a pustí svetlo koreňmi k ostatným stromom (ďalší kmeň). Kolo 11 s; bez pohybu ostane plný.
  var plnyFaza=-1, plnyVlna=false;
  function kresliPlny(teraz, stale){
    if(PLNY<0 || !stromy[PLNY] || !stromy[PLNY].jit) return;
    var s=stromy[PLNY], gx=gy(s.x), hw=s.tw/2, v=s.v, k=stale ? .6 : (teraz%11000)/11000;
    var hl=k<.46 ? (1-Math.cos(Math.PI*k/.46))/2 : 1, alfa=k<.86 ? 1 : Math.max(0,1-(k-.86)/.12);
    if(stale){ hl=1; alfa=1; }
    if(hl*alfa<=0) return;
    var top=gx+4-(v+6)*hl, plno=k>=.46 && k<.86 ? Math.sin(Math.PI*(k-.46)/.4) : (stale?1:0);
    // teplá žiara okolo plného kmeňa
    if(plno>0){ ctx.globalAlpha=.55*plno*alfa; var zz=v*2.6; ctx.drawImage(ziara, s.x-zz/2, gx-v*.55-zz/2, zz, zz); }
    ctx.save(); cestaKmena(ctx, s); ctx.clip();
    var mg=ctx.createLinearGradient(0,gx+4,0,gx-v);
    mg.addColorStop(0,'rgba(242,138,0,'+alfa+')'); mg.addColorStop(.45,'rgba(255,177,61,'+alfa+')'); mg.addColorStop(1,'rgba(255,226,170,'+(alfa*.9)+')');
    ctx.globalAlpha=1; ctx.fillStyle=mg; ctx.fillRect(s.x-hw*3, top, hw*6, gx+6-top);
    // hladina: mäkký svetlý okraj
    if(hl<1){ var hg2=ctx.createLinearGradient(0,top-3,0,top+5); hg2.addColorStop(0,'rgba(255,243,223,0)'); hg2.addColorStop(.45,'rgba(255,243,223,'+(.95*alfa)+')'); hg2.addColorStop(1,'rgba(255,243,223,0)');
      ctx.fillStyle=hg2; ctx.fillRect(s.x-hw*3, top-3, hw*6, 8); }
    // kôra presvitá cez svetlo
    ctx.strokeStyle='rgba(20,40,38,.35)'; ctx.lineWidth=.9;
    for(var q=0;q<(s.ryhy||[]).length;q++){ var bx=s.ryhy[q][0], ff=s.ryhy[q][1];
      ctx.beginPath(); ctx.moveTo(bx, gx-hw*.6); for(var q3=1;q3<=10;q3++) ctx.lineTo(bx+Math.sin(q3*.9+ff)*.8, gx-hw*.6-(v*.8)*q3/10); ctx.stroke(); }
    ctx.restore();
    // svetlušky stúpajú z plného kmeňa
    if(plno>0){ for(var f=0;f<7;f++){ var ph=((k-.46)/.4*1.3+f*.17)%1, fx=s.x+Math.sin(f*2.3+ph*5)*hw*1.6, fy=gx-v*.25-ph*v*.9, fr=2.6+f%3;
      ctx.globalAlpha=Math.sin(Math.PI*ph)*.9*plno; ctx.drawImage(ziara, fx-fr*2, fy-fr*2, fr*4, fr*4); } }
    // päta žiari, pri plnosti pošle svetlo celým lesom
    s.zar=Math.max(s.zar, .3+.9*hl*alfa);
    if(!stale){
      if(k>=.55 && plnyFaza<.55 && !plnyVlna){ plnyVlna=true; vlnaId++; var iu=PLNY+1; uzly[iu].vlna=vlnaId; uzly[iu].kruh=0; vysli(iu, -1, vlnaId); }
      if(k<.5) plnyVlna=false; plnyFaza=k;
    }
    ctx.globalAlpha=1;
  }
  function kresliZem(){
    var g=zctx, r=nahoda((K.semienko||777)+313), i, x;
    g.setTransform(dpr,0,0,dpr,0,0); g.clearRect(0,0,W,H);
    // spodky kmeňov nad zemou: rozšírená päta prechádza do koreňov, smerom hore sa strácajú
    for(i=0;i<stromy.length;i++){
      var s=stromy[i], gx=gy(s.x), hw=s.tw/2, v=Math.min(G+6, 96), j2, yy2;
      var gr=g.createLinearGradient(0,gx,0,gx-v);
      gr.addColorStop(0,'rgba('+F.kmen+',1)'); gr.addColorStop(.4,'rgba('+F.kmen+',.92)'); gr.addColorStop(1,'rgba('+F.kmen+',0)');
      s.ryhy=[]; s.jit=[]; for(j2=0;j2<16;j2++) s.jit.push((r()-.5)*.9);
      s.v=v; g.fillStyle=gr; cestaKmena(g, s); g.fill();
      // kôra: pár jemných pozdĺžnych rýh
      var kr=g.createLinearGradient(0,gx,0,gx-v*.8);
      kr.addColorStop(0, TMAVA?'rgba(255,251,246,.09)':'rgba(40,30,20,.12)'); kr.addColorStop(1,'rgba(0,0,0,0)');
      g.strokeStyle=kr; g.lineWidth=.8;
      for(j2=0;j2<3;j2++){
        var bx=s.x+(j2-1)*hw*.55+(r()-.5)*hw*.2, ff=r()*6.283;
        (s.ryhy||(s.ryhy=[])).push([bx,ff]);
        g.beginPath(); g.moveTo(bx, gx-hw*.6);
        for(var q3=1;q3<=10;q3++) g.lineTo(bx+Math.sin(q3*.9+ff)*.8, gx-hw*.6-(v*.8)*q3/10);
        g.stroke();
      }
    }
    // pôda
    cestaZeme(g);
    var zg=g.createLinearGradient(0,G,0,HB);
    zg.addColorStop(0,F.zemHore); zg.addColorStop(.45,F.zemStred); zg.addColorStop(1,F.zemDole);
    g.save(); g.shadowColor='rgba(24,53,51,.22)'; g.shadowBlur=10; g.shadowOffsetY=4;
    g.fillStyle=zg; g.fill(); g.restore();
    // rez: tenká tmavšia hrana a pár drobných hrudiek pri nej
    g.strokeStyle='rgba(8,22,21,.35)'; g.lineWidth=1; g.beginPath();
    for(i=0;i<rez.length;i++){ if(i) g.lineTo(rez[i].x, rez[i].y); else g.moveTo(rez[i].x, rez[i].y); }
    g.stroke();
    cestaZeme(g);
    // humus: tenká svetlejšia vrstva pod povrchom
    g.save(); g.clip();
    g.strokeStyle=F.humus; g.lineWidth=3; g.beginPath(); g.moveTo(-2,gy(-2)+1.5);
    for(x=4;x<=W+6;x+=6) g.lineTo(x, gy(x)+1.5);
    g.stroke();
    // vrstvy pôdy, ledva viditeľné
    for(var v2=0;v2<2;v2++){
      var yy=G+(H-G)*(.42+v2*.28), ff=r()*6.283;
      g.strokeStyle='rgba('+F.zrno+','+(F.zrnoA*.6)+')'; g.lineWidth=1; g.beginPath();
      for(x=-2;x<=W+6;x+=8){ var y=yy+Math.sin(x*.006+ff)*5+Math.sin(x*.017+ff*2)*2; if(x<0) g.moveTo(x,y); else g.lineTo(x,y); }
      g.stroke();
    }
    // zrno a kamienky
    var nz=Math.round(W*(H-G)/260);
    for(i=0;i<nz;i++){
      x=r()*W; var y2=G+r()*(H-G);
      g.globalAlpha=F.zrnoA*(.4+r()); g.fillStyle='rgb('+F.zrno+')';
      g.beginPath(); g.arc(x,y2,.4+r()*.9,0,6.283); g.fill();
    }
    g.globalAlpha=1; g.fillStyle=F.kamen;
    var nk=Math.round(W/55);
    for(i=0;i<nk;i++){
      x=r()*W; var y3=G+8+r()*(H-G-10), rx=1.6+r()*3.2;
      g.beginPath(); g.ellipse(x,y3,rx,rx*(.55+r()*.3),r()*3,0,6.283); g.fill();
    }
    g.restore();
  }

  /* ---------- kreslenie vlákien ---------- */
  function ciara(g, l, cas, zakl, hroty){
    var b=l.b, n=b.length; if(b[0].t>cas) return;
    var CH=3, i, j, q;
    for(i=0;i<n-1;i+=CH){
      var e=Math.min(n-1,i+CH), f=Math.min(1,(i+CH*.5)/(n-1));
      g.lineWidth = l.w0+(l.w1-l.w0)*f;
      g.globalAlpha = l.a0*(l.typ?1-.35*f:1)*zakl;
      g.beginPath(); g.moveTo(b[i].x,b[i].y);
      for(j=i+1;j<=e;j++){
        q=b[j];
        if(q.t>cas){
          var pr=b[j-1], k=(cas-pr.t)/(q.t-pr.t), hx=pr.x+(q.x-pr.x)*k, hy=pr.y+(q.y-pr.y)*k;
          g.lineTo(hx,hy); g.stroke();
          if(hroty && l.typ) hroty.push(hx,hy);
          return;
        }
        g.lineTo(q.x,q.y);
      }
      g.stroke();
    }
  }
  function skupina(g, zoz, farba, cas, zakl, hroty, len){
    g.strokeStyle='rgb('+farba+')';
    for(var i=0;i<zoz.length;i++){
      var l=zoz[i];
      if(len===1 && (l.hot || l.tk>cas)) continue;      // do pečenia len hotové
      if(len===2 && l.hot) continue;                     // naživo len rastúce
      ciara(g, l, cas, zakl, hroty);
      if(len===1) l.hot=true;
    }
  }
  function pec(cas){                                     // hotové vlákna sa raz zapečú, ďalej sa už nekreslia
    if(!hotove){
      hotove=document.createElement('canvas'); hotove.width=W*dpr; hotove.height=H*dpr;
      hg=hotove.getContext('2d'); hg.scale(dpr,dpr); hg.lineCap='round'; hg.lineJoin='round';
      cestaZeme(hg); hg.clip();
      for(var i=0;i<korene.length;i++) korene[i].hot=false;
      for(i=0;i<hyfy.length;i++) hyfy[i].hot=false;
      hotoveH=null;
    }
    if(!hotoveH){
      hotoveH=document.createElement('canvas'); hotoveH.width=W*dpr; hotoveH.height=H*dpr;
      hgH=hotoveH.getContext('2d'); hgH.scale(dpr,dpr); hgH.lineCap='round'; hgH.lineJoin='round';
      cestaZeme(hgH); hgH.clip();
    }
    skupina(hg, korene, F.koren, cas, 1, null, 1);
    hg.strokeStyle=hgH.strokeStyle='rgb('+F.hyfa+')';
    for(var j=0;j<hyfy.length;j++){
      var l=hyfy[j]; if(l.hot || l.tk>cas) continue;
      ciara(hg, l, cas, 1, null); ciara(hgH, l, cas, 1, null); l.hot=true; teplyStary=true;
    }
    hg.globalAlpha=hgH.globalAlpha=1;
  }

  /* ---------- rozsvietené podhubie (keď je myš nad slovom „les“) ---------- */
  var ziaraP=null, teplyStary=true;
  function pecTeply(){
    if(!hotoveH) return;
    if(!teply){ teply=document.createElement('canvas'); teply.width=W*dpr; teply.height=H*dpr; }
    var g=teply.getContext('2d');
    g.globalCompositeOperation='source-over'; g.clearRect(0,0,teply.width,teply.height);
    g.drawImage(hotoveH,0,0);
    g.globalCompositeOperation='source-in'; g.fillStyle='rgb(255,214,150)'; g.fillRect(0,0,teply.width,teply.height);
    g.globalCompositeOperation='source-over';
    if(!ziaraP){ ziaraP=document.createElement('canvas'); ziaraP.width=Math.max(1,Math.round(W/4)); ziaraP.height=Math.max(1,Math.round(H/4)); }
    var z=ziaraP.getContext('2d'); z.clearRect(0,0,ziaraP.width,ziaraP.height);
    z.drawImage(teply,0,0,ziaraP.width,ziaraP.height);
  }
  function kresliSvit(dt){
    if(svit<.003 && !svitCiel) return;
    svit += (svitCiel-svit)*Math.min(1, dt*(svitCiel>svit?2.4:1.5));
    if(svitCiel) svitR=Math.min(W*1.3, svitR+dt*W*.6); else if(svit<.01) svitR=0;
    if(!teply || teplyStary){ pecTeply(); teplyStary=false; }
    if(!teply) return;
    if(!svitC){ svitC=document.createElement('canvas'); svitC.width=W*dpr; svitC.height=H*dpr; }
    var sg=svitC.getContext('2d');
    sg.globalCompositeOperation='source-over'; sg.clearRect(0,0,svitC.width,svitC.height);
    sg.globalAlpha=.9; sg.drawImage(ziaraP,0,0,svitC.width,svitC.height);   // mäkká žiara okolo vlákien
    sg.globalAlpha=1; sg.drawImage(teply,0,0);
    sg.globalCompositeOperation='destination-in';
    var rg=sg.createRadialGradient(svitX*dpr,G*dpr,0,svitX*dpr,G*dpr,Math.max(1,svitR*dpr));
    rg.addColorStop(0,'rgba(0,0,0,1)'); rg.addColorStop(.7,'rgba(0,0,0,.8)'); rg.addColorStop(1,'rgba(0,0,0,0)');
    sg.fillStyle=rg; sg.fillRect(0,0,svitC.width,svitC.height);
    sg.globalCompositeOperation='source-over';
    ctx.globalAlpha=Math.min(1,svit*.9); ctx.drawImage(svitC,0,0,W,H);
  }

  /* ---------- svetlo, tráva, huby ---------- */
  function pripravZiaru(){
    ziara=document.createElement('canvas'); ziara.width=ziara.height=64;
    var z=ziara.getContext('2d'), gr=z.createRadialGradient(32,32,0,32,32,32);
    gr.addColorStop(0,'rgba(255,238,205,1)'); gr.addColorStop(.12,'rgba(255,186,90,.9)');
    gr.addColorStop(.42,'rgba(255,156,0,.2)'); gr.addColorStop(1,'rgba(255,156,0,0)');
    z.fillStyle=gr; z.fillRect(0,0,64,64);
  }
  function bodNa(p, d){
    var b=p.b, lo=0, hi=b.length-1;
    if(d<=0) return b[0]; if(d>=p.L) return b[hi];
    while(hi-lo>1){ var m=(lo+hi)>>1; if(b[m].d<d) lo=m; else hi=m; }
    var k=(d-b[lo].d)/((b[hi].d-b[lo].d)||1);
    return {x:b[lo].x+(b[hi].x-b[lo].x)*k, y:b[lo].y+(b[hi].y-b[lo].y)*k};
  }
  function rozsvietSlovo(){
    if(!slovo || ticho) return;
    var n=performance.now(); if(n-posledneSlovo<5000) return; posledneSlovo=n;
    slovo.classList.remove('svieti'); void slovo.offsetWidth; slovo.classList.add('svieti');
  }
  if(slovo) slovo.addEventListener('animationend', function(e){ if(e.animationName==='slovo-svit') slovo.classList.remove('svieti'); });
  function vysli(iu, odkial, vlna, skokov){
    if(!skokov && odkial<0) rozsvietSlovo();
    var u=uzly[iu], moz=[];
    for(var i=0;i<u.sus.length;i++) if(u.sus[i].k!==odkial) moz.push(u.sus[i]);
    if(!moz.length) return;
    if(!vlna) moz=[moz[Math.floor(Math.random()*moz.length)]];
    for(i=0;i<moz.length;i++){
      var p=trasy[moz[i].c];
      pulzy.push({p:p, dop:p.a===iu, s:0, v:RPULZ*(vlna?1.3:1)*(.85+Math.random()*.3), z:iu, k:moz[i].k, vlna:vlna, skokov:skokov||0});
    }
  }
  function spontanny(){
    if(pulzy.length>=3) return;
    vysli(1+Math.floor(Math.random()*stromy.length), -1, 0, 0);
  }
  function pohniPulzy(dt){
    for(var i=pulzy.length-1;i>=0;i--){
      var q=pulzy[i]; q.s += q.v*dt;
      if(!q.dorazil && q.s>=q.p.L){
        q.dorazil=true; var u=uzly[q.k];
        if(!u.okraj){ u.zar=Math.min(1.2,u.zar+(q.vlna?.85:1)); u.kruh=0; }
        if(q.vlna){ if(u.vlna!==q.vlna){ u.vlna=q.vlna; if(!u.okraj) vysli(q.k, q.z, q.vlna); } }
        else if(!u.okraj && q.skokov<3 && Math.random()<.5) vysli(q.k, q.z, 0, q.skokov+1);
      }
      if(q.s >= q.p.L+CHVOST) pulzy.splice(i,1);
    }
  }
  function kresliPulz(q){
    var hl=Math.min(q.s,q.p.L), ch=Math.max(0,q.s-CHVOST), KR=16, prev=null;
    if(hl<=ch) return;
    ctx.strokeStyle='rgb('+TEPLA+')'; ctx.lineCap='round';
    for(var i=0;i<=KR;i++){
      var d=ch+(hl-ch)*i/KR, pt=bodNa(q.p, q.dop?d:q.p.L-d);
      if(prev){
        var f=(d-(q.s-CHVOST))/CHVOST;
        ctx.globalAlpha=Math.max(0,f*f)*.85*Math.min(1,svetlo); ctx.lineWidth=1+1.4*f;
        ctx.beginPath(); ctx.moveTo(prev.x,prev.y); ctx.lineTo(pt.x,pt.y); ctx.stroke();
      }
      prev=pt;
    }
    if(q.s<=q.p.L){
      var sz=VEL*.55; ctx.globalAlpha=Math.min(1,.95*svetlo);
      ctx.drawImage(ziara, prev.x-sz/2, prev.y-sz/2, sz, sz);
      ctx.globalAlpha=.9; ctx.fillStyle='rgb(255,248,232)';
      ctx.beginPath(); ctx.arc(prev.x, prev.y, 1.4, 0, 6.283); ctx.fill();
    }
  }
  function kresliStromy(cas, dych, dt){
    for(var i=0;i<stromy.length;i++){
      var s=stromy[i], o=Math.min(1,Math.max(0,(cas-1200)/1500));
      s.zar *= Math.exp(-dt/2.2);
      var z=s.zar, x=s.x, y=gy(x)+4, sz=VEL*(1.1+.8*z);
      var sv=svit*Math.max(0,Math.min(1,1.3-Math.abs(x-svitX)/Math.max(1,svitR)));
      sz*=1+.5*sv;
      ctx.globalAlpha=Math.min(1,((TMAVA?.22:.14)+.08*dych+.7*z+.5*sv)*o*svetlo);
      ctx.drawImage(ziara, x-sz/2, y-sz/2, sz, sz);
      if(s.kruh<1){
        s.kruh=Math.min(1,s.kruh+dt/1.8);
        var kk=1-Math.pow(1-s.kruh,3);
        ctx.globalAlpha=.3*(1-s.kruh)*(1-s.kruh)*svetlo; ctx.strokeStyle='rgb('+TEPLA+')'; ctx.lineWidth=1;
        ctx.beginPath(); ctx.ellipse(x, y, 5+VEL*1.1*kk, (5+VEL*1.1*kk)*.5, 0, 0, 6.283); ctx.stroke();
      }
    }
  }
  function kresliTravu(t, dt){
    if(naraz<narazCiel) naraz+=Math.min(narazCiel-naraz, dt*.5); else naraz+=(narazCiel-naraz)*Math.min(1,dt*.35);
    if(!ticho && t>dalsiNaraz){ narazCiel = narazCiel>.1 ? 0 : .5+Math.random()*.5; dalsiNaraz = t+(narazCiel>.1 ? 2+Math.random()*3 : 8+Math.random()*14); }
    ctx.strokeStyle='rgb('+F.trava+')'; ctx.lineCap='round'; ctx.lineWidth=.9;
    for(var i=0;i<trava.length;i++){
      var b=trava[i], by=gy(b.x)+.5;
      var vietor = ticho ? 0 : Math.sin(t*.9+b.x*.021+b.f)*.08 + naraz*.22*(.7+.3*Math.sin(t*2.1+b.x*.05));
      var tlak=0;
      if(dotyk.s>.01){ var dx=b.x-dotyk.x; if(Math.abs(dx)<46 && dotyk.y<by+40) tlak=(dx>0?1:-1)*(1-Math.abs(dx)/46)*.9*dotyk.s; }
      var u=b.nak+vietor+tlak, tx=b.x+Math.sin(u)*b.h, ty=by-Math.cos(u)*b.h;
      ctx.globalAlpha=b.a; ctx.beginPath(); ctx.moveTo(b.x,by);
      ctx.quadraticCurveTo(b.x+(tx-b.x)*.25, by-b.h*.6, tx, ty); ctx.stroke();
    }
  }
  function kresliHuby(cas){
    for(var i=0;i<huby.length;i++){
      var h=huby[i], k=ticho?1:Math.max(0,Math.min(1,(cas-h.t)/1400)); if(k<=0) continue;
      k=1-Math.pow(1-k,3);
      var by=gy(h.x)+1, vy=h.s*1.05*k, sir=h.s*k, x=h.x, tx=x+Math.sin(h.nak)*vy;
      ctx.globalAlpha=.95;
      ctx.strokeStyle=NOHA; ctx.lineWidth=Math.max(1.1,h.s*.26*k); ctx.lineCap='round';
      ctx.beginPath(); ctx.moveTo(x,by); ctx.quadraticCurveTo(x, by-vy*.5, tx, by-vy); ctx.stroke();
      ctx.fillStyle=CIAP; ctx.beginPath();
      ctx.ellipse(tx, by-vy, sir*.62, sir*.42, h.nak, Math.PI, 2*Math.PI); ctx.closePath(); ctx.fill();
      ctx.globalAlpha=.35; ctx.strokeStyle='rgb(24,53,51)'; ctx.lineWidth=.6;
      ctx.beginPath(); ctx.moveTo(tx-sir*.6, by-vy+.3); ctx.lineTo(tx+sir*.6, by-vy+.3); ctx.stroke();
    }
  }
  function kresliHroty(h){
    for(var i=0;i<h.length;i+=2){ var sz=VEL*.2; ctx.globalAlpha=.8; ctx.drawImage(ziara, h[i]-sz/2, h[i+1]-sz/2, sz, sz); }
  }

  /* ---------- slučka ---------- */
  function snimka(teraz){
    if(!W || ticho){ bezi=false; return; }
    var cas=teraz-start, rastie=cas<=koniec+1500, dotyka=dotyk.s>.01 || dotyk.ciel;
    if(!rastie && !dotyka && posl && teraz-posl<30){ if(vidno && !document.hidden) requestAnimationFrame(snimka); else bezi=false; return; }
    var dt=posl ? Math.min(.06,(teraz-posl)/1000) : .016, t=teraz/1000; posl=teraz;
    if(dotyk.ciel===0) dotyk.s *= Math.pow(.93, dt*60); else dotyk.s += (1-dotyk.s)*Math.min(1,.15*dt*60);
    var dych=.5-.5*Math.cos(6.283*(Date.now()%10000)/10000);
    ctx.setTransform(dpr,0,0,dpr,0,0); ctx.clearRect(0,0,W,H); ctx.lineCap='round'; ctx.lineJoin='round';
    pec(cas);
    ctx.globalAlpha=.9+.1*dych; ctx.drawImage(hotove,0,0,W,H);
    if(cas<=koniec){
      var hroty=[];
      ctx.save(); cestaZeme(ctx); ctx.clip();
      skupina(ctx, korene, F.koren, cas, 1, null, 2);
      skupina(ctx, hyfy, F.hyfa, cas, 1, hroty, 2);
      kresliHroty(hroty);
      ctx.restore();
    }
    kresliSvit(dt);
    if(cas>koniec && teraz>dalsi){ spontanny(); dalsi=teraz+3000+Math.random()*4500; }
    pohniPulzy(dt);
    for(var i=0;i<pulzy.length;i++) kresliPulz(pulzy[i]);
    kresliPlny(teraz, false);
    kresliStromy(cas, dych, dt);
    kresliHuby(cas);
    kresliTravu(t, dt);
    ctx.globalAlpha=1;
    if(vidno && !document.hidden) requestAnimationFrame(snimka); else bezi=false;
  }
  function staticky(){
    ctx.setTransform(dpr,0,0,dpr,0,0); ctx.clearRect(0,0,W,H); ctx.lineCap='round'; ctx.lineJoin='round';
    hotove=null; pec(1e12); ctx.drawImage(hotove,0,0,W,H);
    for(var i=0;i<stromy.length;i++) stromy[i].zar = i%2 ? .45 : .1;
    kresliPlny(0, true); kresliStromy(1e12, .5, 0); kresliHuby(1e12); kresliTravu(0, 0);
    ctx.globalAlpha=1;
  }
  function chod(){
    if(ticho || bezi || !vidno || document.hidden || !W) return;
    bezi=true; posl=0; requestAnimationFrame(snimka);
  }
  function rozmer(){
    var rc=obal.getBoundingClientRect(); if(!rc.width) return;
    var nW=Math.round(rc.width), nH=Math.round(rc.height);
    if(Math.abs(nW-W)<2 && nH===H) return;
    var prvy=!W;
    W=nW; H=nH; dpr=Math.min(2, window.devicePixelRatio||1);
    cv.width=zad.width=W*dpr; cv.height=zad.height=H*dpr;
    VEL=Math.max(22,Math.min(38,W/34)); CHVOST=Math.max(40,Math.min(90,W*.06)); RPULZ=Math.max(55,Math.min(110,W/10));
    if(!ziara) pripravZiaru();
    farby(); postav(); hotove=null; hotoveH=null; teply=null; svitC=null; ziaraP=null; kresliZem();
    if(ticho){ staticky(); return; }
    var teraz=performance.now();
    start = prvy ? teraz : teraz-koniec-1600;
    dalsi = start+koniec+600; dalsiNaraz = teraz/1000+6;
    chod();
  }
  if(window.ResizeObserver) new ResizeObserver(rozmer).observe(obal); else { rozmer(); window.addEventListener('resize', rozmer); }
  if(window.IntersectionObserver) new IntersectionObserver(function(e){ vidno=e[0].isIntersecting; chod(); }).observe(obal);
  document.addEventListener('visibilitychange', chod);
  // tlačidlo Zastaviť pohyb: hotový pokojný obraz, po spustení sieť hneď žije ďalej (bez nového rastu)
  document.addEventListener('kompas-pohyb', function(){
    var nove=!!K.menejPohybu; if(nove===ticho) return; ticho=nove;
    if(!W) return;
    if(ticho){ bezi=false; pulzy=[]; svit=0; svitCiel=0; dotyk.s=0; dotyk.ciel=0; if(slovo) slovo.classList.remove('svieti'); staticky(); }
    else { var t=performance.now(); start=t-koniec-1600; dalsi=t+1500; posl=0; chod(); }
  });
  if(window.MutationObserver) new MutationObserver(function(){ if(W){ farby(); if(ticho) staticky(); } })
    .observe(koren, {attributes:true, attributeFilter:['data-cas']});

  // VCHOD POD POVRCH · po kliknutí na „les“ (keď je zem v úvode na obrazovke) zem narastie cez celú obrazovku
  // a človek do nej klesne. Riadené cez requestAnimationFrame, aby to bolo v rytme ostatného pohybu.
  if(hlavna) K.podaVchod = function(hotovo){
    if(!TMAVA || ticho || !W) return false;
    var rc=obal.getBoundingClientRect(), vh=window.innerHeight;
    if(rc.bottom<40 || rc.top>vh-40) return false;
    var hore=rc.top+G, dole=Math.min(vh, rc.top+H*.82);
    var v=document.createElement('div'); v.className='vchod-zem'; v.setAttribute('aria-hidden','true');
    var sn=document.createElement('canvas'); sn.width=W*dpr; sn.height=(H-G)*dpr;
    var sg=sn.getContext('2d');
    sg.drawImage(zad, 0, G*dpr, W*dpr, (H-G)*dpr, 0, 0, W*dpr, (H-G)*dpr);
    sg.drawImage(cv, 0, G*dpr, W*dpr, (H-G)*dpr, 0, 0, W*dpr, (H-G)*dpr);
    sn.style.width=W+'px'; sn.style.height=(H-G)+'px'; sn.style.top=hore+'px'; sn.style.left=rc.left+'px';
    v.appendChild(sn); document.body.appendChild(v);
    var t0=performance.now(), DL=1500, main=document.querySelector('main');
    function krok(teraz){
      var k=Math.min(1,(teraz-t0)/DL), e=k<.5 ? 4*k*k*k : 1-Math.pow(-2*k+2,3)/2;
      var ch='inset('+(hore*(1-e)).toFixed(1)+'px 0 '+((vh-dole)*(1-e)).toFixed(1)+'px 0)';
      v.style.clipPath=ch; v.style.webkitClipPath=ch;
      // kamera klesá: zem sa priblíži a posúva nahor, stránka nad ňou odchádza hore
      sn.style.transform='translateY('+(-(hore-vh*.08)*e).toFixed(1)+'px) scale('+(1+1.6*e).toFixed(3)+')';
      sn.style.opacity=(1-.55*e).toFixed(3);
      if(main) main.style.transform='translateY('+(-vh*.12*e).toFixed(1)+'px)';
      if(k<1) requestAnimationFrame(krok); else hotovo();
    }
    requestAnimationFrame(krok);
    return true;
  };
  // po návrate tlačidlom Späť (stránka z pamäte prehliadača) zem odstrániť a stránku vrátiť na miesto
  window.addEventListener('pageshow', function(){
    var v=document.querySelectorAll('.vchod-zem');
    for(var i=0;i<v.length;i++) v[i].parentNode.removeChild(v[i]);
    var m=document.querySelector('main'); if(m) m.style.transform='';
  });

  if(slovo){
    var zapni=function(){
      if(ticho) return;
      var rl=slovo.getBoundingClientRect(), ro=obal.getBoundingClientRect();
      svitX=rl.left+rl.width/2-ro.left; if(svit<.05) svitR=0; svitCiel=1; chod();
    };
    var vypni=function(){ svitCiel=0; chod(); };
    slovo.addEventListener('mouseenter', zapni); slovo.addEventListener('mouseleave', vypni);
    slovo.addEventListener('focus', zapni); slovo.addEventListener('blur', vypni);
  }
  {
    var pohyb=function(e){ if(ticho) return; var rc=obal.getBoundingClientRect(); dotyk.x=e.clientX-rc.left; dotyk.y=e.clientY-rc.top; dotyk.ciel=1; chod(); };
    obal.addEventListener('pointermove', pohyb);
    obal.addEventListener('pointerdown', function(e){
      if(ticho) return;
      pohyb(e);
      var teraz=performance.now(); if(teraz-start<koniec || teraz-poslednaVlna<1400) return;
      poslednaVlna=teraz;
      var best=1, bd=1e12;
      for(var i=1;i<=stromy.length;i++){ var d=Math.abs(uzly[i].x-dotyk.x); if(d<bd){ bd=d; best=i; } }
      vlnaId++; uzly[best].vlna=vlnaId; uzly[best].zar=1.2; uzly[best].kruh=0;
      vysli(best, -1, vlnaId);                      // ťuknutie pošle svetlo celým lesom
    });
    obal.addEventListener('pointerleave', function(){ dotyk.ciel=0; });
    obal.addEventListener('pointerup', function(e){ if(e.pointerType!=='mouse') dotyk.ciel=0; });
    obal.addEventListener('pointercancel', function(){ dotyk.ciel=0; });
  }
  }
})();

/* =========================================================
   KOMPONENT: OVLÁDAČ POHYBU · jedno tlačidlo pre celú živú vrstvu (WCAG 2.2.2)
   <button class="pohyb-stop" type="button" data-stoj="Zastaviť pohyb" data-pusti="Pustiť pohyb" hidden>…</button>
   Voľba sa zapamätá pre celý web. Kto má v systéme obmedzený pohyb, tlačidlo nepotrebuje a nevidí.
   ========================================================= */
(function(){
  var K = window.Kompas || {};
  var tl = document.querySelectorAll('.pohyb-stop');
  if(!tl.length || K.systemTicho || !K.nastavPohyb) return;
  function popis(){
    for(var i=0;i<tl.length;i++){ var b=tl[i]; b.textContent = K.pouzivatelStoj ? b.getAttribute('data-pusti') : b.getAttribute('data-stoj'); b.hidden=false; }
  }
  for(var i=0;i<tl.length;i++) tl[i].addEventListener('click', function(){ K.nastavPohyb(!K.pouzivatelStoj); popis(); });
  popis();
})();

/* =========================================================
   OZNAM · lišta hore; po zatvorení ostane skrytá (pre tento oznam)
   ========================================================= */
(function(){
  var o = document.getElementById('oznam'); if(!o) return;
  var kluc = 'kompas-oznam-' + (o.getAttribute('data-oznam')||'');
  try{ if(localStorage.getItem(kluc)==='zavrety'){ o.remove(); return; } }catch(e){}
  var b = o.querySelector('.oznam__zavri'); if(!b) return;
  b.hidden = false;
  b.addEventListener('click', function(){ o.remove(); try{ localStorage.setItem(kluc,'zavrety'); }catch(e){} });
})();

/* =========================================================
   KOMPONENT: POD POVRCHOM · vstup cez „les“, klesnutie, hĺbkomer
   Vstup: <a class="vstup-les" data-pod-povrch href="pod-povrchom/">les</a>
   Bez JS je to obyčajný odkaz. Pri prefers-reduced-motion sa ide rovno, bez klesnutia.
   ========================================================= */
(function(){
  var K = window.Kompas || {};
  var vstupy = document.querySelectorAll('a[data-pod-povrch]');
  for(var i=0;i<vstupy.length;i++){
    var a = vstupy[i];
    // svetielko po vlákne: každý návštevník ho uvidí v inom rytme, ako list vo vetre
    a.style.setProperty('--svetlo', (22+Math.random()*16).toFixed(1)+'s');
    a.style.setProperty('--svetlo-start', (5+Math.random()*9).toFixed(1)+'s');
    a.addEventListener('click', function(e){
      if(K.menejPohybu || e.defaultPrevented || e.button!==0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return;
      e.preventDefault();
      var ciel = this.href;
      var zem = document.createElement('div');
      zem.className = 'klesnutie'; zem.setAttribute('aria-hidden','true');
      document.body.appendChild(zem);
      try{ sessionStorage.setItem('kompas-pod','1'); }catch(err){}
      // keď je v úvode na obrazovke zem, vchod vedie cez ňu (KOMPONENT: PÔDA V ÚVODE)
      if(K.podaVchod && K.podaVchod(function(){ location.href = ciel; })){ zem.parentNode.removeChild(zem); return; }
      zem.getBoundingClientRect();
      requestAnimationFrame(function(){ zem.classList.add('ide'); });
      setTimeout(function(){ location.href = ciel; }, 1350);
    });
  }
  // po návrate tlačidlom Späť (stránka z pamäte prehliadača) zem odstrániť
  window.addEventListener('pageshow', function(){
    var z = document.querySelectorAll('.klesnutie');
    for(var j=0;j<z.length;j++) z[j].parentNode.removeChild(z[j]);
  });

  // hĺbkomer na podstránke
  var meter = document.querySelector('.hlbkomer');
  var vrstvy = document.querySelectorAll('[data-hlbka]');
  if(!meter || !vrstvy.length || !('IntersectionObserver' in window)) return;
  var text = meter.querySelector('.hlbkomer__text');
  var io = new IntersectionObserver(function(zaznamy){
    zaznamy.forEach(function(z){
      if(!z.isIntersecting) return;
      var idx = Array.prototype.indexOf.call(vrstvy, z.target);
      text.textContent = z.target.getAttribute('data-hlbka');
      meter.style.setProperty('--hlbka-y', (idx/(vrstvy.length-1)*100).toFixed(1)+'%');
    });
  }, {rootMargin:'-45% 0px -45% 0px'});
  for(var k=0;k<vrstvy.length;k++) io.observe(vrstvy[k]);
})();

// MERANIE · Umami (bez cookies). Ak sa skript nenačíta, nič sa nedeje.
function meraj(nazov, data){ try { if(window.umami && umami.track) umami.track(nazov, data); } catch(e){} }
(function(){
  // klik na odkaz na Gabora alebo na registráciu, odkazy mimo web, kontakty
  document.addEventListener('click', function(e){
    var a = e.target.closest ? e.target.closest('a[href]') : null; if(!a) return;
    var h = a.getAttribute('href') || '', kde = location.pathname;
    if(/gabor-qa\/?(#.*)?$|#registracia/.test(h)) meraj('klik-gabor', {odkial: kde, text: (a.textContent||'').trim().slice(0,60)});
    else if(/^mailto:/.test(h)) meraj('klik-email', {odkial: kde});
    else if(/^tel:/.test(h)) meraj('klik-telefon', {odkial: kde});
    else if(/^https?:/.test(h) && a.hostname && a.hostname !== location.hostname) meraj('odchod-von', {kam: a.hostname, odkial: kde});
  }, true);
  // rozbalené sekcie
  Array.prototype.forEach.call(document.querySelectorAll('details'), function(d){
    d.addEventListener('toggle', function(){
      if(!d.open) return;
      var s = d.querySelector('summary');
      meraj('rozbalenie', {stranka: location.pathname, sekcia: s ? (s.textContent||'').trim().slice(0,60) : ''});
    });
  });
  // začatie vypĺňania formulára (raz za návštevu stránky)
  Array.prototype.forEach.call(document.querySelectorAll('form[data-registracia]'), function(f){
    var raz = false;
    f.addEventListener('focusin', function(){ if(!raz){ raz = true; meraj('formular-zaciatok', {stranka: location.pathname}); } });
  });
  // ako hlboko ľudia čítajú: 25 / 50 / 75 / 100 %
  var hlbky = [25,50,75,100], hotove = {};
  function skrol(){
    var vyska = document.documentElement.scrollHeight - innerHeight; if(vyska <= 0) return;
    var pct = (scrollY / vyska) * 100;
    hlbky.forEach(function(h){ if(pct >= h - 2 && !hotove[h]){ hotove[h] = true; meraj('citanie-' + h, {stranka: location.pathname}); } });
  }
  var cakam = false;
  addEventListener('scroll', function(){ if(cakam) return; cakam = true; setTimeout(function(){ cakam = false; skrol(); }, 400); }, {passive:true});
})();
