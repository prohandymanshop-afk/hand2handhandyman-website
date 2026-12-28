/* thin curved back and forward arrows at the top of every page */
(function(){
  if(document.getElementById('bk')||document.querySelector('.h-arr'))return;
  var top=document.querySelector('.hx-top');
  var s=document.createElement('style');
  s.textContent='.h-arr{display:flex;flex:none;align-items:center;margin-left:auto}.h-arr button{all:unset;box-sizing:border-box;width:36px;height:44px;display:flex;align-items:center;justify-content:center;cursor:pointer;color:#0f3c9c;-webkit-tap-highlight-color:transparent}.h-arr button:focus-visible{outline:3px solid #f3c552}.h-arr button[disabled]{opacity:.35;cursor:default}.h-arr svg{width:25px;height:25px;fill:none;stroke:currentColor;stroke-width:1.9;stroke-linecap:round}.hx-top .hx-nm+.h-arr{align-self:flex-start}@media(max-width:900px){.hx-top:has(+.split) .h-arr button,.hx-top:has(+.hx-hero) .h-arr button{color:#fff;filter:drop-shadow(0 1px 3px rgba(0,0,0,.95))}}@media print{.h-arr{display:none}}';
  document.head.appendChild(s);
  var n=document.createElement('div');n.className='h-arr';
  n.innerHTML='<button type="button" aria-label="Go back"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M15 3.5Q8.2 9.6 8.2 12T15 20.5"/></svg></button><button type="button" aria-label="Go forward"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M9 3.5Q15.8 9.6 15.8 12T9 20.5"/></svg></button>';
  if(top){var nm=top.querySelector('.hx-nm');nm?nm.insertAdjacentElement('afterend',n):top.appendChild(n)}else{n.style.cssText='position:absolute;top:6px;right:6px;z-index:9;background:#fff;border-radius:6px';document.body.appendChild(n)}
  var N=window.navigation,b=n.children[0],f=n.children[1];
  function can(){return N&&'canGoBack' in N?N.canGoBack:history.length>1}
  f.disabled=!!(N&&'canGoForward' in N&&!N.canGoForward);
  b.onclick=function(){can()?history.back():location.href='/'};f.onclick=function(){history.forward()};
})();
