(function(){
 var root=document.documentElement;
 var a=document.createElement('div');
 a.style.cssText='display:flex;position:absolute;visibility:hidden;flex-direction:column;row-gap:1px';
 a.appendChild(document.createElement('div'));a.appendChild(document.createElement('div'));document.body.appendChild(a);
 if(a.scrollHeight!==1)root.classList.add('no-gap');
 a.parentNode.removeChild(a);
 var tool=window.xhs&&window.xhs.miniTool;
 function size(){
  if(!tool||typeof tool.getWindowInfo!=='function')return;
  try{
   tool.getWindowInfo({success:function(r){
    var safe=r.safeArea||{},m=r.menuButtons||{},t=safe.top||0;
    [m.capsule,m.back,m.me,m.share].forEach(function(b){if(b&&b.width>0&&b.height>0&&isFinite(b.bottom))t=Math.max(t,b.bottom)});
    root.style.setProperty('--host-top',Math.ceil(t)+'px');
    if(r.windowHeight&&safe.bottom)root.style.setProperty('--host-bottom',Math.max(0,Math.ceil(r.windowHeight-safe.bottom))+'px');
    window.dispatchEvent(new Event('hostlayout'));
   },fail:function(){}});
  }catch(e){}
 }
 size(); window.addEventListener('resize',size);
})();