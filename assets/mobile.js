!function(){var e=document.querySelector(".nav"),t=document.querySelector(".nav-toggle");t&&e&&t.addEventListener("click",function(){var n=e.classList.toggle("menu-open");t.setAttribute("aria-expanded",n),t.setAttribute("aria-label",n?"Close menu":"Open menu")}),document.querySelectorAll(".dd-btn").forEach(function(e){e.addEventListener("click",function(t){t.stopPropagation();var n=e.parentNode,o=!n.classList.contains("open");document.querySelectorAll(".dd.open").forEach(function(e){e!==n&&(e.classList.remove("open"),e.querySelector(".dd-btn").setAttribute("aria-expanded","false"))}),n.classList.toggle("open",o),e.setAttribute("aria-expanded",o)})}),document.addEventListener("click",function(e){e.target.closest(".dd")||document.querySelectorAll(".dd.open").forEach(function(e){e.classList.remove("open"),e.querySelector(".dd-btn").setAttribute("aria-expanded","false")})}),document.addEventListener("keydown",function(t){"Escape"===t.key&&(document.querySelectorAll(".dd.open").forEach(function(e){e.classList.remove("open")}),e&&e.classList.remove("menu-open"))})}();
/* google reviews: short excerpt with a "Read full review" toggle */
;(function(){
  function setup(){
    document.querySelectorAll('figure blockquote').forEach(function(q){
      if(q.dataset.rvx) return; q.dataset.rvx='1';
      if(q.scrollHeight<=q.clientHeight+2) return;
      var b=document.createElement('button');
      b.type='button'; b.className='rv-more'; b.textContent='Read full review';
      b.setAttribute('aria-expanded','false');
      b.addEventListener('click',function(){
        var open=q.classList.toggle('rv-open');
        b.textContent=open?'Show less':'Read full review';
        b.setAttribute('aria-expanded',open?'true':'false');
      });
      q.addEventListener('click',function(){ b.click(); });
      q.style.cursor='pointer';
      q.insertAdjacentElement('afterend',b);
    });
  }
  if(document.readyState==='loading') document.addEventListener('DOMContentLoaded',setup); else setup();
  window.addEventListener('load',setup);
})();

/* photoJump: estimate-by-photo links go straight to the photo picker */
(function(){document.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('a[href="#photo-estimate"],a[href="#estimate"]');if(!a)return;var sec=document.querySelector(a.getAttribute('href'));if(!sec)return;var inp=sec.querySelector('input[type=file]');if(!inp)return;e.preventDefault();var box=inp.closest('label')||inp;box.scrollIntoView({behavior:'smooth',block:'center'});if(/photo/i.test(a.textContent)){try{inp.click()}catch(_){}}box.style.transition='box-shadow .4s';box.style.boxShadow='0 0 0 4px #E3262E';setTimeout(function(){box.style.boxShadow=''},1800);if(history.replaceState)history.replaceState(null,'',a.getAttribute('href'));},true);})();

/* whole ad box clicks through to its page */
(function(){function go(sel,url){document.querySelectorAll(sel).forEach(function(el){el.style.cursor='pointer';el.addEventListener('click',function(e){if(e.target.closest('a,button'))return;location.href=url;});});}
function run(){go('.bm-ad','building-maintenance.html');go('.sr-box','senior-home-repair.html');}
if(document.readyState!='loading')run();else document.addEventListener('DOMContentLoaded',run);})();


