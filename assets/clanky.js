/* Články: ukazovateľ čítania, zdieľanie, video až po ťuknutí. Bez JavaScriptu stránka funguje aj tak. */
(function(){
  'use strict';
  var cl = document.querySelector('.clanok'); if(!cl) return;
  var pas = document.querySelector('.citanie-ukazovatel'), ost = document.querySelector('.citanie-ostava');
  var min = +cl.getAttribute('data-minuty') || 1;
  function skrol(){
    var r = cl.getBoundingClientRect(), dl = r.height - innerHeight; if(dl <= 0) return;
    var p = Math.min(1, Math.max(0, -r.top / dl));
    pas.hidden = false; pas.firstChild.style.transform = 'scaleX(' + p + ')';
    ost.hidden = !(p > .04 && p < .93);
    ost.textContent = 'ešte ' + Math.max(1, Math.round(min * (1 - p))) + ' min';
  }
  addEventListener('scroll', skrol, {passive:true}); skrol();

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
