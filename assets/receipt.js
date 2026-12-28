/* Gives the customer a receipt the moment the estimate form is sent. Kept only in this browser tab. */
(function(){
  var K='estReceipt',L={name:'Name',phone:'Phone',email:'Email',address:'Job address',message:'What needs fixing',timeline:'When',preferred_date:'Preferred day',preferred_time:'Preferred time'};
  var form=document.querySelector('form[name="estimate"]');
  if(form){
    form.addEventListener('submit',function(){
      var no=form.querySelector('[name=receipt_no]'),d=new Date(),p=function(n){return(n<10?'0':'')+n};
      if(no)no.value='E'+String(d.getFullYear()).slice(2)+p(d.getMonth()+1)+p(d.getDate())+'-'+Math.random().toString(36).slice(2,6).toUpperCase();
      try{var o={no:no?no.value:'',at:d.toLocaleString([], {dateStyle:'long',timeStyle:'short'}),rows:[]},f=new FormData(form),n=0,i;
        for(var k in L){var v=String(f.get(k)||'').trim();if(v)o.rows.push([L[k],v])}
        for(i=1;i<6;i++){var x=f.get('photo'+i);if(x&&x.size)n++}
        if(n)o.rows.push(['Photos or video sent',String(n)]);
        sessionStorage.setItem(K,JSON.stringify(o))}catch(e){}
    });
    return}
  var box=document.getElementById('receipt');if(!box)return;
  try{var r=JSON.parse(sessionStorage.getItem(K)||'null')}catch(e){r=null}
  if(!r||!r.rows||!r.rows.length)return;
  var dl=box.querySelector('dl');box.querySelector('.rc-no').textContent=r.no;box.querySelector('.rc-at').textContent=r.at;
  r.rows.forEach(function(x){var a=document.createElement('dt'),b=document.createElement('dd');a.textContent=x[0];b.textContent=x[1];dl.appendChild(a);dl.appendChild(b)});
  box.hidden=false;
  box.querySelector('button').onclick=function(){window.print()};
})();
