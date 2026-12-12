// Cross the triangles directly. A shared mesh edge gives the key for each cut point.
function buildSlicer(g){
  const pos=g.attributes.position.array,indices=g.index.array,N=pos.length/3;
  const bins=Array.from({length:96},()=>[]);
  const bin=z=>Math.max(0,Math.min(95,Math.floor((z+14)*4)));
  for(let i=0;i<indices.length;i+=3){
    const a=pos[indices[i]*3+2],b=pos[indices[i+1]*3+2],c=pos[indices[i+2]*3+2];
    for(let k=bin(Math.min(a,b,c)),last=bin(Math.max(a,b,c));k<=last;k++)bins[k].push(i)
  }
  return function(height){
    const z=height+.000018,graph=new Map(),edges=bins[bin(z)];
    function cross(a,b){
      const offset=a*3,t=(z-pos[offset+2])/(pos[b*3+2]-pos[offset+2]);
      return [a*N+b,pos[offset]+(pos[3*b]-pos[offset])*t,pos[offset+1]+(pos[3*b+1]-pos[offset+1])*t];
    }
    for(const i of edges){
      let from,to;
      for(let j=0;j<3;j++){
        const a=indices[i+j],b=indices[i+(j+1)%3];
        let u=pos[3*a+2]>z,v=pos[3*b+2]>z;
        if(u===v)continue;
        if(u)from=cross(a,b);else to=cross(b,a)[0];
      }
      if(from!==undefined)graph.set(from[0],[to,from[1],from[2]])
    }
    const result=[];
    while(graph.size){
      const first=graph.keys().next().value,ring=[];
      let id=first;
      while(graph.has(id)){
        const [next,x,y]=graph.get(id);graph.delete(id);id=next;ring.push([x,y])
      }
      if(first===id&&ring.length>2)result.push(ring)
    }
    return result
  }
}
export function attach({geo,casts,select,current,profile,onOpen,onClose}){
 const $=id=>document.getElementById(id);
 const dialog=$('section'),out=$('axial'),ctx=out.getContext('2d');
 const slices=[],levels=[-1.65,.02,2.95,6.27,7.26,9.96,11.98];
 let ref,anim=0;
 function refresh(){
    ref=profile($('side'));
    [...$('types').children].forEach((el,k)=>el.setAttribute('aria-pressed',String(k===current())));
    update()
 }
 function update(){
    const d=Number($('depth').value),z=-d,w=out.width,k=w/13.7;
    const variant=current();
    const lookup=i=>(slices[i]||(slices[i]=buildSlicer([geo,...casts][i])))(z);
    const outer=lookup(0),inner=lookup(variant+1);
    ctx.clearRect(0,0,w,w);
    function paint(rings,pulp){
       ctx.save();ctx.translate(w/2,w/2);ctx.scale(k,-k);
       const grad=ctx.createLinearGradient(-3,4,4,-4);
       grad.addColorStop(0,pulp?'#d55842':'#fffdf4');
       grad.addColorStop(1,pulp?'#a02d24':'#ecd6b6');
       ctx.fillStyle=grad;ctx.strokeStyle=pulp?'#8f3227':'#b99b77';ctx.lineWidth=pulp?.018:.023;ctx.lineJoin='round';
       ctx.beginPath();
       for(const ring of rings){
          ctx.moveTo(...ring[0]);for(const [x,y] of ring)ctx.lineTo(x,y);ctx.closePath()
       }
       ctx.shadowColor=pulp?'#5e1e1720':'#72492028';ctx.shadowBlur=pulp?5:21;ctx.shadowOffsetY=pulp?2:6;
       ctx.fill('evenodd');ctx.shadowColor='transparent';ctx.stroke();ctx.restore()
    }
    paint(outer,false);paint(inner,true);
    $('ruler').style.width=out.getBoundingClientRect().width/13.7+'px';
    $('indicator').style.top=100*ref(z)+'%';
    $('height').textContent='Z '+(z>=0?'+':'−')+Math.abs(z).toFixed(2)+' mm';
    const chosen=levels.findIndex(level=>Math.abs(level-d)<.005);
    [...$('presets').children].forEach((el,i)=>el.setAttribute('aria-pressed',String(i===chosen)));
    let desc;
    if(d<2.1){
       desc=d<-.76?'切面穿过髓角。向牙冠移动切面，可比较各髓角的高度和粗细。':'红色为髓腔。向根尖移动切面，可见髓室底向中央隆起及根管口逐渐分离。';
    }else{
       let m=0,r=0;
       for(const ring of inner){
          let x=0;for(let p of ring)x+=p[0];
          if(x<0)m++;else r++;
       }
       desc='此层可见 '+m+' 个近中、'+r+' 个远中红色区域。';
       desc+=chosen===3?'近中两管由狭窄的峡部连成一片。':chosen===2?(variant?'远中有两个分开的管口。':'远中为一个扁长的管口。'):chosen===5?'两根各有一条主根管。':chosen===6?'近中根管再次分成颊、舌两支。':'移动切面可追踪分支、交通与汇合。';
    }
    $('interpret').textContent=desc
 }
 $('cross').onclick=()=>{
    onOpen();dialog.showModal();refresh();
 };
 $('dismiss').onclick=()=>dialog.close();
 dialog.onclose=()=>onClose();
 window.addEventListener('resize',()=>{if(dialog.open)requestAnimationFrame(update)});
 $('depth').oninput=()=>{cancelAnimationFrame(anim);anim=requestAnimationFrame(update)};
 [...$('types').children].forEach((btn,i)=>btn.onclick=()=>{select(i);refresh()});
 [...$('presets').children].forEach((btn,i)=>btn.onclick=()=>{$('depth').value=levels[i];update()})
}
