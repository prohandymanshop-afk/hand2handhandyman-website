/* Counts leads in Google Analytics: phone taps, text taps, email taps and finished forms. No customer details are sent. */
(function(){
  var K='leadPending';
  function ev(n,p){try{if(typeof gtag==='function')gtag('event',n,p)}catch(e){}}
  document.addEventListener('click',function(e){
    var a=e.target&&e.target.closest?e.target.closest('a[href]'):null;if(!a)return;
    var h=a.getAttribute('href')||'',n=/^tel:/i.test(h)?'phone_call_click':/^sms:/i.test(h)?'text_message_click':/^mailto:/i.test(h)?'email_click':'';
    if(n)ev(n,{page_path:location.pathname,transport_type:'beacon'});
  },true);
  document.addEventListener('submit',function(e){
    var f=e.target,h=f&&f.querySelector&&f.querySelector('input[name="form-name"]'),n=h?h.value:(f&&f.getAttribute&&f.getAttribute('data-netlify')?f.getAttribute('name'):''); /* Netlify removes data-netlify on the live site and adds form-name */
    if(n)try{sessionStorage.setItem(K,n)}catch(x){}
  },true);
  if(/thanks/i.test(location.pathname)){
    var n=null;try{n=sessionStorage.getItem(K);sessionStorage.removeItem(K)}catch(x){}
    if(n)ev(n==='job-application'?'job_application':'generate_lead',{form_name:n});
  }
})();
