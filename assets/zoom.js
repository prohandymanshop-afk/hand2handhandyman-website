/* tap any photo on the page to see it bigger */
(function(){
  var SKIP='a,button,.cg-chip,.lp-hero,.nav,header,.site-footer,.trust-bar,.mq-t';
  var ov=null;
  function close(){ if(ov){ov.remove();ov=null;document.body.style.overflow='';} }
  function open(src,alt,cap){
    close();
    ov=document.createElement('div');
    ov.setAttribute('role','dialog');ov.setAttribute('aria-label',alt||'Photo');
    ov.style.cssText='position:fixed;inset:0;z-index:99999;background:rgba(10,14,30,.92);display:flex;flex-direction:column;align-items:center;justify-content:center;padding:16px;cursor:zoom-out';
    var im=document.createElement('img');im.src=src.replace("images/c/","images/");im.alt=alt||'';
    im.style.cssText='max-width:100%;max-height:82vh;object-fit:contain;border-radius:12px;box-shadow:0 20px 50px rgba(0,0,0,.5)';
    ov.appendChild(im);
    if(cap){var c=document.createElement('div');c.textContent=cap;c.style.cssText='color:#fff;font:700 17px/1.4 sans-serif;margin-top:12px;text-align:center;max-width:720px';ov.appendChild(c);}
    var x=document.createElement('button');x.type='button';x.textContent='\u00d7';x.setAttribute('aria-label','Close');
    x.style.cssText='position:absolute;top:12px;right:14px;width:48px;height:48px;border-radius:50%;border:0;background:#fff;color:#1A2C86;font-size:30px;line-height:1;cursor:pointer';
    ov.appendChild(x);
    ov.addEventListener('click',close);
    document.body.appendChild(ov);document.body.style.overflow='hidden';
  }
  document.addEventListener('keydown',function(e){if(e.key==='Escape')close();});
  document.addEventListener('click',function(e){
    var t=e.target; if(!t.closest) return;
    var host=(t.tagName==='IMG'&&t.closest('main,.bm-ad')&&!t.closest('a:not(.dr-ad),button,.lp-hero,.cg-chip,.mq-t'))?t:t.closest('main figure, main .sx-gc, main .sx-spec, main .gx-card, main .stp, main .fl-mat, main .crew-band, main .x-card, main .sr-bath, main .ba-card, main .stp-end, .bm-ad .bm-ph, .dr-ad');
    if(!host || t.closest(SKIP) && !t.closest('.dr-ad,.bm-ph')) return;
    var img=t.tagName==='IMG'?t:host.querySelector('img');
    if(!img) {var bg=getComputedStyle(host).backgroundImage.match(/url\(["']?([^"')]+)/); if(!bg) return; img={currentSrc:bg[1],alt:''};}
    var src=img.currentSrc||img.src; if(!src||/logo/.test(src)) return;
    e.preventDefault();
    var b=host.querySelector('b,figcaption b,h3'); open(src,img.alt,b?b.textContent.trim():'');
  });
  var st=document.createElement('style');
  st.textContent='main img,main .sx-gc,main .sx-spec,main .gx-card,main .stp,main .fl-mat,main .crew-band,main .ba-card,main .stp-end{cursor:zoom-in}';
  document.head.appendChild(st);
})();
