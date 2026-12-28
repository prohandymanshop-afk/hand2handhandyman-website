{
const sc=document.getElementById('scrim');
const close=()=>{document.querySelectorAll('.drawer.on').forEach(d=>d.classList.remove('on'));sc&&sc.classList.remove('on')};
document.querySelectorAll('[data-open]').forEach(b=>b.addEventListener('click',()=>{const d=document.getElementById(b.dataset.open);const was=d.classList.contains('on');close();if(!was){d.classList.add('on');sc.classList.add('on')}}));
document.querySelectorAll('.drawer .x').forEach(b=>b.addEventListener('click',close));
sc&&sc.addEventListener('click',close);
addEventListener('keydown',e=>{if(e.key==='Escape')close()});
// keep every wall video playing (some phones pause muted video until touched)
(function(){const vs=document.querySelectorAll('video[data-auto]');const go=v=>{v.muted=v.dataset.snd?v.muted:true;if(v.preload==='none')v.preload='auto';const p=v.play();if(p&&p.catch)p.catch(()=>{})};
if(!('IntersectionObserver' in window)){vs.forEach(go);return}
const io=new IntersectionObserver(es=>es.forEach(e=>{const v=e.target;if(e.isIntersecting)go(v);else if(!v.paused)v.pause()}),{rootMargin:'200px 0px'});vs.forEach(v=>io.observe(v))})();
const lb=document.getElementById('lb');
if(lb){
  const im=lb.querySelector('img');let list=[],i=0;
  const show=()=>{im.src=list[i].dataset.full;im.alt=list[i].querySelector('img').alt;lb.classList.add('on')};
  document.querySelectorAll('.mason,.msr,.cw-g').forEach(g=>{const bs=[...g.querySelectorAll('button')];bs.forEach((b,k)=>b.addEventListener('click',()=>{list=bs;i=k;show()}))});
  lb.querySelector('.x').addEventListener('click',()=>lb.classList.remove('on'));
  lb.querySelector('.p').addEventListener('click',()=>{i=(i-1+list.length)%list.length;show()});
  lb.querySelector('.n').addEventListener('click',()=>{i=(i+1)%list.length;show()});
  lb.addEventListener('click',e=>{if(e.target===lb)lb.classList.remove('on')});
}
}
/* ad banners: tap to enlarge, then call or open the plan */
(function(){
  var css=document.createElement('style');
  css.textContent='.adlb{position:fixed;inset:0;z-index:100000;background:rgba(10,30,70,.88);display:flex;flex-direction:column;align-items:center;justify-content:center;padding:16px;gap:14px}.adlb img{max-width:min(100%,1200px);max-height:72vh;border-radius:12px;box-shadow:0 20px 50px rgba(0,0,0,.5)}.adlb .r{display:flex;gap:10px;flex-wrap:wrap;justify-content:center}.adlb a{display:inline-flex;align-items:center;min-height:52px;padding:0 22px;border-radius:8px;font:800 19px "Barlow Condensed",sans-serif;letter-spacing:1px;text-transform:uppercase;text-decoration:none}.adlb .c{background:linear-gradient(100deg,#FFC72C,#FFD95C);color:#0A3D91}.adlb .p{background:#fff;color:#0A3D91}.adlb .x{position:absolute;top:12px;right:14px;width:48px;height:48px;border-radius:50%;border:0;background:#fff;color:#0A3D91;font-size:30px;cursor:pointer}';
  document.head.appendChild(css);
  document.addEventListener('click',function(e){
    var a=e.target.closest&&e.target.closest('a.adban'); if(!a) return;
    e.preventDefault();
    var img=a.querySelector('img'); var src=img.currentSrc||img.src;
    var ov=document.createElement('div'); ov.className='adlb'; ov.setAttribute('role','dialog'); ov.setAttribute('aria-label',img.alt);
    ov.innerHTML='<button class="x" aria-label="Close">&times;</button><img alt=""><div class="r"><a class="c" href="tel:+12818278048">📞 Call 281-827-8048</a><a class="p" href="home-care-plan#join">Sign up for the plan →</a><a class="p" href="home-care-plan">See the plans</a></div>';
    ov.querySelector('img').src=src.replace("images/c/","images/"); ov.querySelector('img').alt=img.alt;
    function close(){ov.remove();document.body.style.overflow=''}
    ov.addEventListener('click',function(ev){if(ev.target===ov||ev.target.classList.contains('x'))close()});
    document.addEventListener('keydown',function k(ev){if(ev.key==='Escape'){close();document.removeEventListener('keydown',k)}});
    document.body.appendChild(ov); document.body.style.overflow='hidden';
  });
})();
;(function(){document.querySelectorAll('section.vidbox').forEach(function(b){var v=b.querySelector('video');if(!v||b.dataset.ad)return;b.dataset.ad=1;
var r=document.createElement('div');r.className='vribbon';r.textContent='HAND 2 HAND HANDYMAN · SEE OUR CREW AT WORK · 281-827-8048';b.insertBefore(r,b.firstChild);
var w=document.createElement('div');w.className='vwrap';v.parentNode.insertBefore(w,v);w.appendChild(v);
var s=document.createElement('button');s.className='snd';s.type='button';s.textContent='🔊 TAP FOR SOUND';w.appendChild(s);
function on(){v.dataset.snd=1;v.muted=false;v.volume=1;v.currentTime=0;v.play();s.textContent='🔊 SOUND ON';s.classList.add('on')}
s.onclick=function(e){e.stopPropagation();if(v.muted)on();else{v.muted=true;s.textContent='🔇 TAP FOR SOUND';s.classList.remove('on')}};
v.addEventListener('click',function(){if(v.muted)on()});
var c=document.createElement('div');c.className='vcta';c.innerHTML='Veteran-owned · Bonded &amp; insured <a href="tel:+12818278048">Call 281-827-8048</a><a href="book-online">Send photos for a price</a>';b.appendChild(c);});})();
