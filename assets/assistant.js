/* "Questions? Talk to us" button. The assistant itself (ElevenLabs) loads only after a visitor taps the button, so pages stay fast. */
(function(){
  var ID='agent_9501mb2vfnt8fga8nw1x2zp2x5rp',SRC='https://unpkg.com/@elevenlabs/convai-widget-embed@0.35.0',END='End';
  if(document.querySelector('.ast-b'))return;
  var s=document.createElement('style');
  s.textContent='.ast-b{position:fixed;z-index:55;display:flex;align-items:center;gap:8px;cursor:pointer;min-height:46px;box-sizing:border-box;right:18px;bottom:20px;padding:10px 16px;border:2px solid #FFC72C;border-radius:10px;background:#fff;color:#0A3D91;font:700 16px/1.1 Barlow,system-ui,sans-serif;box-shadow:0 6px 18px rgba(10,61,145,.25)}.ast-b svg{width:20px;height:20px;flex:none}.ast-b.wait{opacity:.75;pointer-events:none}.ast-b:focus-visible{outline:3px solid #fff;outline-offset:-5px}@media print{.ast-b{display:none}}.ast-b:focus-visible{outline-color:#1668E3}@media(min-width:901px){body:has(.fab) .ast-b{bottom:84px}}@media(max-width:900px){.ast-b{right:10px;bottom:calc(78px + env(safe-area-inset-bottom));font-size:14px;padding:9px 12px;min-height:44px}}';
  document.head.appendChild(s);
  var b=document.createElement('button'),w=null,t=0,tries=0;
  b.type='button';b.className='ast-b';b.innerHTML='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="9" y="3" width="6" height="11" rx="3"/><path d="M5 11a7 7 0 0 0 14 0M12 18v3"/></svg><span>Questions? Talk to us</span>';
  function labels(){var r=w&&w.shadowRoot,o={};if(r)[].forEach.call(r.querySelectorAll('button'),function(x){o[x.getAttribute('aria-label')||x.textContent.trim()]=1});return o}
  function expand(){document.dispatchEvent(new CustomEvent('elevenlabs-agent:expand',{detail:{action:'expand'}}))}
  function watch(){clearInterval(t);t=setInterval(function(){var o=labels();if(!o.Collapse&&!o[END]&&!o['End chat']){clearInterval(t);w.style.display='none';b.style.display='';b.focus()}},400)}
  function ready(){clearInterval(t);tries=0;t=setInterval(function(){
    var o=labels();
    if(o.Collapse){b.style.display='none';b.classList.remove('wait');watch()}
    else if(Object.keys(o).length)expand();
    else if(++tries>60){clearInterval(t);fail()}
  },250)}
  function fail(){b.classList.remove('wait');b.querySelector('span').textContent='Call 281-827-8048';b.onclick=function(){location.href='tel:+12818278048'};if(w)w.style.display='none'}
  b.onclick=function(){
    try{if(typeof gtag==='function')gtag('event','assistant_open',{page_path:location.pathname})}catch(e){}
    if(w){w.style.display='';ready();return}
    b.classList.add('wait');
    w=document.createElement('elevenlabs-convai');w.setAttribute('agent-id',ID);document.body.appendChild(w);
    var j=document.createElement('script');j.src=SRC;j.async=true;j.onerror=fail;document.head.appendChild(j);ready();
  };
  function add(){document.body.appendChild(b)}
  document.readyState==='complete'?add():window.addEventListener('load',add);
})();
