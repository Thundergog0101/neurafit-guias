(function(){
var C=window.NF||{},K=['utm_source','utm_medium','utm_campaign','utm_content','utm_term','fbclid','sck','src'];
function ler(k){try{return sessionStorage.getItem(k)}catch(e){return null}}
function gravar(k,v){try{sessionStorage.setItem(k,v)}catch(e){}}
var q=new URLSearchParams(location.search),p=new URLSearchParams();
K.forEach(function(k){var v=q.get(k)||ler(k);if(v){p.set(k,v);gravar(k,v)}});
if(C.slug&&!p.get('src'))p.set('src','lp-'+C.slug);
document.querySelectorAll('a[data-buy]').forEach(function(a){var u=new URL(a.href);p.forEach(function(v,k){u.searchParams.set(k,v)});a.href=u.toString()});
// links internos mantem os parametros de campanha
document.querySelectorAll('a[data-int]').forEach(function(a){var u=new URL(a.href);q.forEach(function(v,k){if(K.indexOf(k)>=0)u.searchParams.set(k,v)});a.href=u.toString()});
var barra=document.querySelector('.barra'),hero=document.querySelector('.hero');
if(barra&&hero&&'IntersectionObserver'in window)new IntersectionObserver(function(en){barra.classList.toggle('on',!en[0].isIntersecting)}).observe(hero);
if(!C.pixel)return;
function evt(){return(window.crypto&&crypto.randomUUID)?crypto.randomUUID():Date.now()+'-'+Math.random().toString(36).slice(2)}
var ligado=false;
function px(){if(ligado)return;ligado=true;
!function(f,b,e,v,n,t,s){if(f.fbq)return;n=f.fbq=function(){n.callMethod?n.callMethod.apply(n,arguments):n.queue.push(arguments)};if(!f._fbq)f._fbq=n;n.push=n;n.loaded=!0;n.version='2.0';n.queue=[];t=b.createElement(e);t.async=!0;t.src=v;s=b.getElementsByTagName(e)[0];s.parentNode.insertBefore(t,s)}(window,document,'script','https://connect.facebook.net/en_US/fbevents.js');
fbq('init',C.pixel);fbq('track','PageView',{},{eventID:evt()});
if(C.produto)fbq('track','ViewContent',{content_ids:[C.produto],content_type:'product',content_name:C.nome,value:C.valor,currency:'BRL'},{eventID:evt()});}
// Purchase nunca e disparado aqui: vem da integracao de pixel da Cakto.
document.addEventListener('click',function(ev){var a=ev.target.closest('a[data-buy]');if(!a||!ligado)return;
var d={content_ids:[C.produto],content_type:'product',value:C.valor,currency:'BRL'};
if(C.icNaCakto)fbq('trackCustom','CliqueComprar',d,{eventID:evt()});else fbq('track','InitiateCheckout',d,{eventID:evt()});});
var box=document.querySelector('.ck'),s=null;try{s=localStorage.getItem('ck')}catch(e){}
if(s==='1')px();else if(s===null&&box)box.hidden=false;
if(box)box.addEventListener('click',function(ev){var b=ev.target.closest('button');if(!b)return;try{localStorage.setItem('ck',b.value)}catch(e){}box.hidden=true;if(b.value==='1')px()});
})();
