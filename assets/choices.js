(function(){if(window.__cgm)return;window.__cgm=1;var m=document.getElementById('cgm');
if(!m){m=document.createElement('div');m.className='cgm';m.id='cgm';m.hidden=true;m.innerHTML='<div class="cgm-box"><button class="cgm-x" aria-label="Close">&times;</button><div class="cgm-pic"></div><b class="cgm-t"></b><p class="cgm-d"></p></div>';document.body.appendChild(m)}
function close(){m.hidden=true}
document.querySelectorAll('.cg-chip').forEach(function(c){if(c.classList.contains('cg-click'))return;var ic=c.querySelector('.cg-ic');if(!ic)return;c.classList.add('cg-click');c.setAttribute('role','button');c.tabIndex=0;
function open(){var p=m.querySelector('.cgm-pic');p.innerHTML='';var k=ic.cloneNode(true);k.removeAttribute('class');k.removeAttribute('loading');k.removeAttribute('data-rv');k.style.opacity='1';k.style.transform='none';p.appendChild(k);var b=c.querySelector('b');m.querySelector('.cgm-t').textContent=b?b.textContent:'';m.querySelector('.cgm-d').textContent=c.textContent.replace(b?b.textContent:'','').trim();m.hidden=false}
c.addEventListener('click',open);c.addEventListener('keydown',function(e){if(e.key==='Enter')open()})});
m.addEventListener('click',function(e){if(e.target===m||e.target.classList.contains('cgm-x'))close()});document.addEventListener('keydown',function(e){if(e.key==='Escape')close()})})();
