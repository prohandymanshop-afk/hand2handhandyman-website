{
const sc=document.getElementById('scrim');
const close=()=>{document.querySelectorAll('.drawer.on').forEach(d=>d.classList.remove('on'));sc&&sc.classList.remove('on')};
document.querySelectorAll('[data-open]').forEach(b=>b.addEventListener('click',()=>{const d=document.getElementById(b.dataset.open);const was=d.classList.contains('on');close();if(!was){d.classList.add('on');sc.classList.add('on')}}));
document.querySelectorAll('.drawer .x').forEach(b=>b.addEventListener('click',close));
sc&&sc.addEventListener('click',close);
addEventListener('keydown',e=>{if(e.key==='Escape')close()});
// keep every wall video playing (some phones pause muted video until touched)
document.querySelectorAll('video[autoplay]').forEach(v=>{v.muted=true;const p=v.play();if(p&&p.catch)p.catch(()=>{})});
const lb=document.getElementById('lb');
if(lb){
  const im=lb.querySelector('img');let list=[],i=0;
  const show=()=>{im.src=list[i].dataset.full;im.alt=list[i].querySelector('img').alt;lb.classList.add('on')};
  document.querySelectorAll('.mason').forEach(g=>{const bs=[...g.querySelectorAll('button')];bs.forEach((b,k)=>b.addEventListener('click',()=>{list=bs;i=k;show()}))});
  lb.querySelector('.x').addEventListener('click',()=>lb.classList.remove('on'));
  lb.querySelector('.p').addEventListener('click',()=>{i=(i-1+list.length)%list.length;show()});
  lb.querySelector('.n').addEventListener('click',()=>{i=(i+1)%list.length;show()});
  lb.addEventListener('click',e=>{if(e.target===lb)lb.classList.remove('on')});
}
}
