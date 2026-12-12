(function(){
 var $=function(id){return document.getElementById(id)},index=0,mode=1,v=0,timer=0;
 function mark(id,n){Array.prototype.forEach.call($(id).querySelectorAll('button'),function(b,i){b.setAttribute('aria-pressed',String(i===n))})}
 function paint(){
    index=(index+27)%27;
    $('fs').src='./assets/t'+index+'.webp';$('fc').src='./assets/'+(v?'b':'a')+index+'.webp';
    $('fs').style.opacity=[1,.22,0][mode];$('fc').style.opacity=mode===0?0:1;
    mark('fbmode',mode);mark('fbvariant',v)
 }
 function pause(){clearInterval(timer);timer=0;$('fbplay').textContent='自动环视'}
 function wire(id,set){Array.prototype.forEach.call($(id).querySelectorAll('button'),function(b,i){b.onclick=function(){set(i);paint()}})}
 wire('fbmode',function(i){mode=i});wire('fbvariant',function(i){v=i;if(mode===0)mode=1});
 $('prev').onclick=function(){pause();index--;paint()};$('next').onclick=function(){pause();index++;paint()};
 $('fbplay').onclick=function(){if(timer)return pause();this.textContent='暂停';timer=setInterval(function(){index++;paint()},800)};
 var x=null;
 $('fbmodel').addEventListener('touchstart',function(e){pause();x=e.touches[0].clientX});
 $('fbmodel').addEventListener('touchmove',function(e){var n=e.touches[0].clientX;if(Math.abs(n-x)>18){index+=n>x?-1:1;x=n;paint()}});
 document.addEventListener('visibilitychange',function(){if(document.hidden)pause()});
 window.DSAtlas={active:false,show:function(){this.active=true;$('atlas').hidden=false;paint()},hide:function(){this.active=false;pause();$('atlas').hidden=true}};
 window.addEventListener('load',function(){if(document.body.dataset.ready!=='true')window.DSAtlas.show()})
})();