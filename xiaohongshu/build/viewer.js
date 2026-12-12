import {attach} from './section.js';
import * as T from 'three';
import {gunzipSync} from 'fflate';
import tour from './endo-tour.json';
import fade from './fade.json';
const $=id=>document.getElementById(id);
const clamp=(x,a,b)=>Math.max(a,Math.min(x,b)), PI=Math.PI,rad=PI/180;
const vec=(...a)=>new T.Vector3(...a),qu=()=>new T.Quaternion();
const ease=x=>x*x*x*(10-15*x+6*x*x);
const reduce=window.matchMedia('(prefers-reduced-motion: reduce)').matches;
const views=[
 ['全貌',0,'牙冠有五个牙尖，根干向下分为近中根和远中根。'],
 ['颊面',4,'两条颊沟分隔三个牙尖。远中尖最小，近颊沟末端可见颊面点隙。'],
 ['近中面',10.7,'牙冠向舌侧倾斜。近中根颊舌向较宽，根面有纵向凹陷。'],
 ['舌面',17.2,'舌沟分隔两个舌尖。近中舌尖略高，两个舌尖都比颊尖锐。'],
 ['咬合面',25,'颊侧在上，近中在左。中央沟曲折，近颊沟与舌沟错开。'],
 ['远中面',32.7,'远中边缘嵴较低，能看到更多咬合面。远中根较窄，根尖略偏远中。'],
 ['根分叉',37.65,'根干分成近中根和远中根。近中根先向近中膨出，根尖回弯。'],
 ['根尖孔',41,'本例近中根有颊、舌侧两个孔，远中根有一个孔。可在上方选择单根放大。']
]
function geometry(){
 let bytes=Uint8Array.from(atob($('data').textContent.trim()),s=>s.charCodeAt(0));
 $('data').remove();
 let a=gunzipSync(bytes),off=a.byteOffset;
 function read(C,n){const p=new C(a.buffer,off,n);off+=C.BYTES_PER_ELEMENT*n;return p}
 function part(){
 const [N,F]=read(Uint32Array,2)
 function decode(C,n,m,size){
   let src=read(C,n*m), result=size?new Float32Array(n*m):new Uint32Array(n*m);
   for(let c=0;c<m;c++){let t=0;for(let i=0;i<n;i++){
     t+=src[c*n+i];
     t=C===Int16Array?t<<16>>16:C===Uint8Array?t&255:t|0;
     result[i*m+c]=size?t/size:t;
   }}
   return result
 }
 let v=decode(Int16Array,N,3,2000),norms=decode(Int16Array,N,3,32766),paint=decode(Uint8Array,N,6,255);off=(off+3)&~3;const quad=decode(Int32Array,F,4,0)
 let tri=new Uint32Array(F*6);
 for(let i=0,k=0;i<F*4;i+=4){
   tri[k++]=quad[i];tri[k++]=quad[i+1];tri[k++]=quad[i+2];tri[k++]=quad[i];tri[k++]=quad[i+2];tri[k++]=quad[i+3];
 }
 const geo=new T.BufferGeometry();
 geo.setAttribute('position',new T.BufferAttribute(v,3));
 geo.setAttribute('normal',new T.BufferAttribute(norms,3));
 const ib=new T.InterleavedBuffer(paint,6);
 geo.setAttribute('tint',new T.InterleavedBufferAttribute(ib,3,0,false));
 geo.setAttribute('skin',new T.InterleavedBufferAttribute(ib,3,3,false));
 geo.setIndex(new T.BufferAttribute(tri,1));geo.computeBoundingSphere();
 return geo;}
 return [part(),part(),part()]
}
function material(red=false){
 return new T.ShaderMaterial({transparent:true,depthWrite:false,depthFunc:T.EqualDepth,uniforms:{alpha:{value:1},red:{value:red?1:0},dye:{value:1},softness:{value:.55},plaster:{value:0}},vertexShader:`
    attribute vec3 tint,skin;
    varying vec3 vN,C,S;
    void main(){C=tint;S=skin;vN=normalMatrix*normal;
      gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}
 `,fragmentShader:`
    varying vec3 vN,C,S;
    uniform float dye,softness,plaster,alpha,red;
    // Wide, diffuse sources. Softness only changes how the lit planes meet the shadow.
    float broad(float d,float w){
      float a=(d+w)/(1.+w);
      return max(0.,(a+sqrt(a*a+.023))*.5);
    }
    void main(){
      float enamel=S.x;float ao=clamp(S.y,0.,1.);float stain=S.z;
      vec3 n=normalize(vN);
      // Very subtle, non-periodic variation comes from the vertex tint and normals.
      vec3 base=C;
      vec3 honey=vec3(.482,.263,.122);
      float ratio=(1.-dye)*min(.88*stain,.91)/max(1.-.88*stain,.09);
      base+=clamp(ratio,-.8,2.4)*(base-honey);
      base=min(base,vec3(1.,.949,.873)+.06*vec3(1.-stain));
      base=mix(base,vec3(.901,.925,.934),plaster);

      float hemi=clamp(.5+.5*n.y,0.,1.);
      float wrap=.05+.50*softness+.035*enamel;
      float key=broad(dot(n,normalize(vec3(-.72,.84,.82))),wrap);
      float fill=broad(dot(n,normalize(vec3(.94,.11,.44))),.32+.34*softness);
      float floorLight=broad(dot(n,normalize(vec3(.09,-.98,-.25))),.26);
      float k=.357+.118*softness+(.513-.122*softness)*key+.155*fill+.063*hemi+.123*floorLight;
      vec3 lit=base*k*mix(vec3(1.,.964,.932),vec3(.997,1.,1.014),hemi);
      lit*=1.-ao*(.55-.095*softness-.03*enamel);
      float opacity=alpha;
      if(red>.5){
         float key2=broad(dot(n,normalize(vec3(-.72,.74,.58))),.24);
         float edge=pow(1.-clamp(n.z,0.,1.),2.);
         float bright=.48+.50*key2+.148*fill+.075*hemi+.052*floorLight;
         lit=C*bright*vec3(.936,.69,.486)*(1.-.53*ao)+vec3(.026,.151,.117)*key2*key2*(1.-ao)+vec3(.13,.017,.024)*edge;
      } else {
         float edge=pow(1.-clamp(n.z,0.,1.),2.3);
         float ghost=1.-smoothstep(.15,.98,alpha);
         vec3 film=mix(lit*.85,vec3(.43,.34,.25)*(.4+.65*k),.66);
         film=mix(film,vec3(.265,.193,.139),edge*.74);
         lit=mix(lit,film,ghost);
         opacity=min(1.,alpha*(1.+ghost*(.34+2.35*edge+ao*.68)));
      }
      gl_FragColor=vec4(clamp(lit,0.,1.),opacity);
    }
 `})
}
function pose(t){
 let i=1;while(t>tour[i][0]&&i<tour.length-1)i++;
 let [a,y1,e1]=tour[i-1],[b,y2,e2]=tour[i];
 let k=ease(clamp((t-a)/(b-a),0,1));
 let y=y1+(y2-y1)*k,p=e1+(e2-e1)*k;
 if(Math.abs(y1-y2)>50&&e1===0&&e2===0)p+=13.18*Math.sin(k*PI)**2;
 return qu().setFromEuler(new T.Euler(p*rad-PI*.5,0,PI+y*rad,'XYZ'));
}
function init(){
 const el=$('canvas'),renderer=new T.WebGLRenderer({canvas:el,alpha:true,antialias:true,powerPreference:'high-performance',preserveDrawingBuffer:false});
 const [geo,...casts]=geometry(),mat=material(),red=material(true),model=new T.Group(),scene=new T.Scene(),cam=new T.OrthographicCamera(-1,1,1,-1,.1,120);
 scene.add(model);cam.position.z=54;
 // One front surface per layer, even when both layers are translucent.
 function pair(mesh,paint,index){
   const onlyDepth=new T.ShaderMaterial({vertexShader:paint.vertexShader,fragmentShader:'void main(){gl_FragColor=vec4(0.);}',transparent:true,depthWrite:true,colorWrite:false});
   const pre=new T.Mesh(mesh,onlyDepth),fill=new T.Mesh(mesh,paint);
   pre.renderOrder=index;fill.renderOrder=index+1;model.add(pre,fill);
   return (g,alpha)=>{
     fill.geometry=pre.geometry=g;
     pre.visible=alpha>0&&alpha<.99999;fill.visible=alpha>0;
     paint.depthWrite=alpha>=.99999;paint.depthFunc=pre.visible?T.EqualDepth:T.LessEqualDepth;paint.uniforms.alpha.value=alpha;
   }
 }
 const applyShell=pair(geo,mat,3),applyCast=pair(casts[0],red,1);
 let variant=0,auto=true,shell=.165,pulp=1,inside=true;
 function faded(t){
    let i=1;while(i<fade.length-1&&t>fade[i][0])i++;
    const [a,l]=fade[i-1],[b,h]=fade[i];
    return l+(h-l)*ease(clamp((t-a)/(b-a),0,1))
 }
 function layers(){
    if(auto){shell=faded(time);pulp=1}
    applyShell(geo,shell);applyCast(casts[variant],pulp);
    const inner=Math.round(100-pulp*100),outer=Math.round(100-shell*100);
    $('outer').style.setProperty('--val',outer+'%');$('inner').style.setProperty('--val',inner+'%');
    $('outer').value=outer;$('inner').value=inner;$('it').value=inner+'%';$('ot').value=outer+'%';
    inside=shell<.68&&pulp>.01;
    document.body.classList.toggle('inside',inside);
    $('follow').setAttribute('aria-pressed',String(auto));
    Array.from($('modes').children).forEach((el,k)=>el.setAttribute('aria-pressed',String(k===(shell<.01?2:inside?1:0))));
    Array.from($('variant').children).forEach((el,k)=>el.setAttribute('aria-pressed',String(k===variant)))
 }
 function fold(val){
   $('layers').classList.toggle('folded',val);$('fold').setAttribute('aria-expanded',String(!val))
 }
 const smallPanel=matchMedia('(max-width:1020px),(max-height:675px)');
 const updatePanel=()=>fold(smallPanel.matches||annotated);if(smallPanel.addEventListener)smallPanel.addEventListener('change',updatePanel);else if(smallPanel.addListener)smallPanel.addListener(updatePanel);
 fold(smallPanel.matches);
 $('fold').onclick=()=>fold(!$('layers').classList.contains('folded'));
 $('outer').oninput=$('inner').oninput=e=>{
   stop();auto=false;
   shell=1-Number($('outer').value)/100;pulp=1-Number($('inner').value)/100;
   if(pulp===0&&shell===0){
      if(e.target.id==='outer')pulp=1;else shell=1
   }
   dirty=true
 };
 $('follow').onclick=()=>{auto=!auto;dirty=true};
 Array.from($('modes').children).forEach((el,k)=>el.onclick=()=>{
    stop();auto=false;[shell,pulp]=[[1,0],[.165,1],[0,1]][k];dirty=true
 });
 Array.from($('variant').children).forEach((el,k)=>el.onclick=()=>{
    stop();variant=k;
    if(!inside){auto=false;shell=.16;pulp=1}
    if(detail||[1,3,4,5,7].includes(closest()))goto(35.3);
    dirty=true
 });
 
 const verts=geo.attributes.position.array,samples=[];
 for(let i=0;i<verts.length;i+=3*107)samples.push(vec(verts[i],verts[i+1],verts[i+2]));
 let smallGPU=false,lag=0,frameId=0;let W=1,H=1,compact=false,landscape=false,zoom=1,dx=0,dy=0,q=pose(0),time=0,playing=!reduce,anim=null,dirty=true,last=0;
 let detail=0,focus=vec(0,0,0);
 const targets=[vec(0,0,0),vec(-2.04,.27,-13.87),vec(5.51,.12,-13.22)];
 let annotated=false,set=0,plaster=false,manual=false;
 const piv=vec(),tmp=vec(),orient=views.map(v=>pose(v[1])),dirs=orient.map(rot=>vec(0,0,1).applyQuaternion(rot.clone().invert()));
 function fit(rot,width,height,mini=false){
   let lowX=Infinity,hiX=-Infinity,lowY=Infinity,hiY=-Infinity;
   for(let v of samples){tmp.copy(v).applyQuaternion(rot);
     lowX=Math.min(lowX,tmp.x);hiX=Math.max(hiX,tmp.x);lowY=Math.min(lowY,tmp.y);hiY=Math.max(hiY,tmp.y)}
   let w=width,h=height,ox=0,oy=0;
   if(!mini){h-=compact?150:landscape?12:42;oy=compact? -50:-4;
     if(!compact){let left=landscape?125:smallPanel.matches?125:Math.max(240,Math.min(332,width*.214)),right=landscape?176:Math.max(145,width*.12);w-=left+right;ox=landscape?-48:(left-right)/2}
     if(annotated)w-=compact?120:160;
   }
   let pp=Math.max(2,Math.min(Math.max(100,w)/(hiX-lowX),Math.max(128,h)/(hiY-lowY)))*(mini?.92:.928)*(mini?1:zoom);
   const focusK=mini?0:Math.min(1,focus.x+focus.y);
   const detailPx=Math.max(90,Math.min(w,h))*zoom;
   pp=pp*(1-focusK)+detailPx*(focus.x/3.6+focus.y/3.05);
   cam.left=-width/(2*pp);cam.right=-cam.left;cam.top=height/(2*pp);cam.bottom=-cam.top;cam.updateProjectionMatrix()
   model.quaternion.copy(rot);
   piv.set(-(hiX+lowX)/2+(ox+(mini?0:dx))/pp,-(hiY+lowY)/2-(oy+(mini?0:dy))/pp,0)
   if(focusK>0){
     const center=vec().addScaledVector(targets[1],focus.x).addScaledVector(targets[2],focus.y).divideScalar(focusK).applyQuaternion(rot);
     piv.x+=focusK*(-center.x+(ox+dx)/pp-piv.x);
     piv.y+=focusK*(-center.y-(oy+dy)/pp-piv.y);
   }
   model.position.copy(piv);return pp;
 }
 function render(){renderer.render(scene,cam)}
 function thumbs(){
   applyShell(geo,1);applyCast(casts[0],0);
   renderer.setSize(112,126,false);
   views.forEach(([name,t],i)=>{
     fit(orient[i],112,126,true);render();
     const thumb=el.toDataURL('image/png'),btn=document.createElement('button');
     btn.innerHTML='<img alt="" src="'+thumb+'"><span>'+name+'</span>';
     btn.title=name+' ('+(i+1)+')';btn.onclick=()=>jump(i);btn.dataset.view=i;
     $('views').append(btn);
   })
 }
 function resize(){
   W=el.clientWidth;H=el.clientHeight;
   landscape=innerHeight<=550&&innerWidth>innerHeight;compact=innerWidth<=740&&!landscape;
   const cap=smallGPU?970000:1980000;
   renderer.setPixelRatio(Math.min(window.devicePixelRatio||1,smallGPU?1:1.5,Math.sqrt(cap/(W*H))));renderer.setSize(W,H,false);dirty=true;
 }
 function closest(){
   const eye=vec(0,0,1).applyQuaternion(q.clone().invert());
   if(eye.z<-.929||detail>0)return 7;
   if(eye.z<-.5)return 6;
   if(eye.z>.764)return 4;
   if(eye.z>.18&&eye.y>.26)return 0;
   return Math.abs(eye.x)>Math.abs(eye.y)?eye.x<0?2:5:eye.y>0?1:3;
 }
 function caption(i){
   
   const dText=variant?'远中根有两个管口，两条根管向根尖汇成一条。':'远中根只有一个管口，中段分成两支，近根尖处再汇合。';
   const tips=[variant?'远中两个管口在根内汇合。近中两管汇合后再分开，各有一个出口。':'五个髓角伸向牙尖。近中两管汇合后再分开，远中一管分成两支后又汇合。','近中根在画面右侧，远中根在左侧。斜向旋转可分辨颊、舌侧的根管。','近中两管间有薄片状峡部及交通支。两管汇合后又分开，各有一个出口。','舌侧观察时近中根在左侧。两条主根管之间有细小的交通支。','髓室顶向五个牙尖延伸，近中两个髓角较高。',dText,'从根分叉向上观察，可见髓室底向内隆起，根管从两侧向下延伸。',views[7][2]];
   $('face').textContent=inside&&i===0?'髓腔全貌':views[i][0];
   $('note').textContent=inside?tips[i]:views[i][2];
   Array.from($('views').children).forEach((btn,j)=>{btn.classList.toggle('active',i===j);btn.setAttribute('aria-pressed',String(i===j))});
 }

 // Landmark coordinates in the same frame and unit as the mesh.
 const cusp=[['近中颊尖',-3.08,2,7],['远中颊尖',1.15,1.92,6.82],['远中尖',3.67,.85,6.42],['近中舌尖',-2.49,-3.59,7.5],['远中舌尖',1.99,-3.29,7.33]]
 const grooves=[['近颊沟',-.75,1.14,5.64],['远颊沟',2.75,.97,5.48],['近中三角窝',-3.59,-.69,5.14],['中央窝',-.42,-.64,4.76],['中央沟',1.52,-1.03,5.43],['远中三角窝',3.36,-1.1,4.98],['舌沟',-.12,-2.87,5.83]]
 const ridges=[['近中边缘嵴',-4.58,-.16,6.21],['远中边缘嵴',4.28,-1.4,5.8],['近颊尖三角嵴',-2.55,.65,6.85],['远颊尖三角嵴',1.2,.81,6.68],['近舌尖三角嵴',-2.4,-2.4,7.1],['远舌尖三角嵴',1.79,-2.45,6.98]]
 const roots=[['近中根',-3.6,2.95,-8.1],['远中根',3.88,2.39,-8.3],['根分叉',-.07,.82,-3.47]]
 const sets=[
 [cusp[0],cusp[2],['颊面点隙',-1.04,4.4,2.86],['釉牙骨质界',2.78,3.98,.11],...roots.slice(0,2)],
 [['近颊沟',-.93,4.08,4.55],['远颊沟',3.21,3.01,4.76],['颊面点隙',-1.04,4.4,2.86],['颊颈嵴',-2.29,4.86,1.64],['根干',1.18,3.99,-1.57],...roots.slice(0,2)],
 [cusp[0],cusp[3],ridges[0],['釉牙骨质界',-4.49,-.12,.96],['近中根纵凹',-5.01,.22,-7.42],['近中根尖',-2.44,-.14,-13.68]],
 [cusp[3],cusp[4],['舌沟',-.35,-4.88,5.11],['釉牙骨质界',-1.77,-4.33,.44],['近中根',-3.94,-3.1,-7.75],['远中根',3.87,-2.38,-8.11]],
 cusp,
 [cusp[2],cusp[4],ridges[1],['远中接触区',5.38,.13,4.15],['远中根',5.19,.06,-8.05],['远中根尖',5.45,.12,-13.02]],
 [['近中根尖',-2.13,.19,-13.95],['远中根尖',5.25,.25,-13.18],roots[2],['近中根',-3.51,3.26,-6.46],['远中根',3.31,2.81,-6.39]]]
 const holes=[['近中颊侧孔',-2.026,.851,-13.876],['近中舌侧孔',-2.045,-.296,-13.86],['远中根尖孔',5.51,.12,-13.22]];
 const tips=[['近中颊髓角',-2.36,1.65,3.43],['近中舌髓角',-2.05,-2.52,3.25],['远中颊髓角',.85,1.60,2.95],['远中舌髓角',1.39,-2.26,2.76],['远中髓角',2.60,.54,2.31]];
 function coreLabels(i){
   const M=[['近中颊根管',-2.96,1.88,-3.55],['近中舌根管',-2.54,-1.94,-3.5],['交通支',-3.33,0,-5.43],['峡部',-3.77,0,-6.27],['汇合段',-3.83,-.055,-9.42],['再分支',-3.67,-.032,-10.33]];
   const D=[variant?['远中颊根管',2.76,1.42,-2.96]:['远中根管',2.24,-.17,-2.31],variant?['远中舌根管',2.12,-1.59,-2.93]:['分支处',2.71,-.082,-4.47],['颊侧支',3.65,1.1,-6.68],['舌侧支',3.26,-1.19,-7.41],['远中汇合段',4.27,.169,-9.86]];
   const chamber=['髓室',-.78,.52,-.22];
   if(i===4)return tips;
   if(i===2)return [tips[0],tips[1],...M];
   if(i===5)return [tips[4],chamber,...D];
   if(i===6)return [['髓室底',.12,.1,-1.24],M[4],D[4],...holes];
   return [tips[1],chamber,M[3],M[5],D[0],D[4]]
 }
 function labels(pp,i){
   $('apex').hidden=i!==7||!$('tone').hidden;
   document.body.classList.toggle('detail',detail>0);
   Array.from($('apex').children).forEach((btn,idx)=>{btn.classList.toggle('on',idx===detail);btn.setAttribute('aria-pressed',String(idx===detail))});
   if(i===7){
     $('face').textContent=['根尖孔','近中根','远中根'][detail];
     $('note').textContent=[views[7][2],'上方为颊侧孔，下方为舌侧孔。两个开口略偏离根尖顶点。','本例远中根有一个较大的椭圆形开口。'][detail];
   }
   $('sub').hidden=!(annotated&&i===4&&!inside)||!$('tone').hidden;
   if(!annotated){$('labels').innerHTML='';return}
   const group=i===7?(detail===1?holes.slice(0,2):detail===2?holes.slice(2):holes):inside?coreLabels(i):i===4?[cusp,grooves,ridges][set]:sets[i];
   let mid=W/2+(landscape?-48:compact||smallPanel.matches?0:(Math.max(240,Math.min(332,W*.214))-Math.max(145,W*.12))/2)+dx;
   const columns=[[],[]],xgap=compact?5:12,font=compact?11.5:14;
   const top=compact?46:32,bot=H-(compact?156:28);
   for(const [name,x,y,z] of group){
      let point=vec(x,y,z).applyQuaternion(q).add(piv);
      const X=W/2+point.x*pp,Y=H/2-point.y*pp;
      if(X<5||X>W-5||Y<6||Y>bot+16)continue;
      let s=X>mid?1:0;
      if(i===7&&detail===0)s=name.startsWith("远")?0:1;
      if(i===4&&name==='中央窝')s=0;
      if(inside&&i===0&&!manual)s=name.startsWith('远')||name==='髓室'?0:1;
      columns[s].push({name,X,Y});
   }
   let html='';
   for(let j=0;j<2;j++){
     let items=columns[j].sort((a,b)=>a.Y-b.Y);
     let space=Math.min(compact?35:43,(bot-top)/Math.max(items.length-1,1));
     let prev=top-space;
     const size=Math.max(...items.map(a=>a.name.length))*font+4;
     const edge=j?W-(compact?6:landscape?171:Math.max(145,W*.13)):compact?6:W*.045;
     const distance=Math.min(W*.335,pp*(i===4?6.6:6.9)+24)
     const end=j?Math.min(edge-size,mid+distance):Math.max(edge+size,mid-distance);
     for(const [k,a] of items.entries()){
        const {name,X,Y}=a,sign=j?1:-1;
        const ty=clamp(Y,prev+space,bot-(items.length-1-k)*space);
        if(sign*(end-X)<-6&&i!==7)continue;
        prev=ty;
        const elbow=X+.48*(end-X);
        html+='<path d="M'+X+' '+Y+' L'+elbow+' '+ty+' H'+end+'"/><circle cx="'+X+'" cy="'+Y+'" r="3.3"/><text text-anchor="'+(j?'start':'end')+'" x="'+(end+sign*xgap)+'" y="'+(ty+font*.34)+'">'+name+'</text>';
     }
   }
   $('labels').innerHTML=html;
 }
 function draw(){
   layers();const i=closest(),pp=fit(q,W,H);
   render();caption(i);labels(pp,i);
   $('percent').textContent=Math.round(zoom*100)+'%';
   const unit=pp>310?.2:pp>120?.5:pp>68?1:pp<20?5:2;
   $('scale').firstElementChild.style.width=(unit*pp)+'px';
   $('scale').lastElementChild.textContent=unit+' mm';
   $('clock').firstElementChild.textContent='00:'+String(Math.floor(time)).padStart(2,'0');
   $('seek').value=time;$('progress').style.setProperty('--pct',(time/46*100)+'%');
   dirty=false;
 }
 function showPlay(val){
    playing=val;$('play').innerHTML=$(val?'pauseI':'playI').innerHTML;
    $('play').setAttribute('aria-label',val?'暂停环视':'播放环视');dirty=true;
 }
 function goto(t,continuePlaying=false,nextDetail=0){
    detail=nextDetail;
    const target=pose(t);time=t;manual=false;showPlay(false);
    anim={from:q.clone(),to:target,focusFrom:focus.clone(),focusTo:vec(detail===1?1:0,detail===2?1:0,0),zoom,dx,dy,start:performance.now(),duration:reduce?1:Math.max(520,260+q.angleTo(target)*300),resume:continuePlaying};
    dirty=true;
 }
 function stop(){anim=null;showPlay(false)}
 function jump(i){if(smallPanel.matches)fold(true);goto(views[i][1]);$('tone').hidden=true;$('material').setAttribute('aria-pressed','false')}
 Array.from($('apex').children).forEach((btn,i)=>btn.onclick=()=>goto(views[7][1],false,i));
 function toggle(){
    if(playing||anim?.resume){stop();return}
    if(detail||focus.lengthSq()>0||manual||zoom!==1||dx||dy||anim){goto(time,true);return}
    showPlay(true);
 }
 function animateFrame(now){
   if(document.hidden||window.DSAtlas.active)return;
   if(last&&now-last<(smallGPU?40:32)){frameId=requestAnimationFrame(animateFrame);return}
   if(last&&playing&&now-last>72){lag++}else{lag=Math.max(0,lag-1)}
   if(lag>25&&!smallGPU){smallGPU=true;lag=0;resize()}
   if(smallGPU&&lag>65){window.DSAtlas.show();return}
   let dt=last?Math.min((now-last)/1000,.25):0;last=now;
   if(anim){
      const t=clamp((now-anim.start)/anim.duration,0,1),k=ease(t);
      focus.lerpVectors(anim.focusFrom,anim.focusTo,k);q.slerpQuaternions(anim.from,anim.to,k);zoom=anim.zoom+(1-anim.zoom)*k;dx=anim.dx*(1-k);dy=anim.dy*(1-k);
      if(t>=1){showPlay(anim.resume);anim=null}
      dirty=true;
   }else if(playing){
      time=(time+dt*Number($('speed').value))%46;q.copy(pose(time));dirty=true;
   }
   if(dirty)draw();frameId=requestAnimationFrame(animateFrame)
 }
 function scale(m,x=W/2,y=H/2){
   stop();const z=clamp(zoom*m,.5,5),r=z/zoom;zoom=z;
   dx=r*dx+(1-r)*(x-W/2+(landscape?48:0));dy=r*dy+(1-r)*(y-H/2+(compact?50:4));dirty=true;
 }
 const pointers=new Map();
 function xy(e){let r=el.getBoundingClientRect();return [e.clientX-r.left,e.clientY-r.top]}
 function arc([x,y]){
    let r=Math.max(110,Math.min(W,H)*.49),a=(x-W/2-dx)/r,b=(H/2-y+dy-(compact?50:4))/r;
    let s=a*a+b*b;
    return vec(a,b,s<.5?Math.sqrt(1-s):.5/Math.sqrt(s)).normalize()
 }
 el.onpointerdown=e=>{
    closeTools();if(smallPanel.matches)fold(true);el.setPointerCapture(e.pointerId);pointers.set(e.pointerId,xy(e));stop()
 };
 el.onpointermove=e=>{
   if(!pointers.has(e.pointerId))return;
   const a=pointers.get(e.pointerId),b=xy(e);pointers.set(e.pointerId,b);
   if(pointers.size>=2){
     const c=[...pointers.entries()].find(([id])=>id!==e.pointerId)[1];
     const dist=t=>Math.max(10,Math.hypot(t[0]-c[0],t[1]-c[1]));
     scale(dist(b)/dist(a),(a[0]+c[0])/2,(a[1]+c[1])/2);
     dx+=(b[0]-a[0])/2;dy+=(b[1]-a[1])/2;
   }else if(e.buttons===2||e.shiftKey||e.buttons===4){dx+=b[0]-a[0];dy+=b[1]-a[1]}
   else{const delta=qu().setFromUnitVectors(arc(a),arc(b));q.premultiply(delta).normalize();manual=true}
   dirty=true
 };
 el.onpointerup=el.onlostpointercapture=el.onpointercancel=e=>pointers.delete(e.pointerId);
 el.oncontextmenu=e=>e.preventDefault();
 el.addEventListener('wheel',e=>{e.preventDefault();scale(Math.exp(-clamp(e.deltaY*(e.deltaMode===1?22:1),-300,300)*.00155),...xy(e))},{passive:false});
 el.ondblclick=()=>jump(0);
 $('more').onclick=()=>scale(1.22);$('less').onclick=()=>scale(1/1.22);$('reset').onclick=()=>{auto=true;jump(0)};
 $('play').onclick=toggle;
 $('seek').oninput=e=>{stop();detail=0;focus.set(0,0,0);manual=false;time=+e.target.value;q.copy(pose(time));zoom=1;dx=dy=0;dirty=true}
 for(let [,t] of views.slice(1)){const tick=document.createElement('i');tick.style.left=(t/46*100)+'%';$('progress').append(tick)}
 function closeTools(){dirty=true;$('tone').hidden=true;$('material').setAttribute('aria-pressed','false')}
 $('mark').onclick=()=>{closeTools();annotated=!annotated;fold(annotated||smallPanel.matches);$('mark').setAttribute('aria-pressed',String(annotated));if(annotated&&playing)stop();dirty=true}
 for(let btn of $('sub').children)btn.onclick=()=>{set=+btn.dataset.set;for(let b of $('sub').children)b.classList.toggle('on',b===btn);dirty=true}
 $('material').onclick=()=>{$('tone').hidden=!$('tone').hidden;$('material').setAttribute('aria-pressed',String(!$('tone').hidden));if(!$('tone').hidden)stop();dirty=true}
 function finish(){
    $('plaster').setAttribute('aria-pressed',String(plaster));$('plaster').classList.toggle('on',plaster)
    mat.uniforms.plaster.value=plaster?1:0;
    for(let id of ['dye','softness']){
      $(id).disabled=plaster;$(id+'Text').textContent=$(id).value+'%';
      mat.uniforms[id].value=+$(id).value/100
    }
    dirty=true
 }
 $('plaster').onclick=()=>{plaster=!plaster;finish()};
 $('natural').onclick=()=>{plaster=false;$('dye').value=100;$('softness').value=55;finish()};
 $('dye').oninput=$('softness').oninput=finish;
 $('full').onclick=async()=>{try{if(document.fullscreenElement)await document.exitFullscreen();else await document.documentElement.requestFullscreen()}catch{$('full').hidden=true}};
 if(!document.fullscreenEnabled)$('full').hidden=true;
 document.onfullscreenchange=()=>{$('full').innerHTML=$(document.fullscreenElement?'inI':'outI').innerHTML;resize()};
 $('help').onclick=()=>{stop();closeTools();$('about').showModal()};
 $('close').onclick=()=>$('about').close();
 document.addEventListener('keydown',e=>{
    if($('about').open||$('section').open)return;
    if(e.key==='Escape'){closeTools();return}
    if(e.target.tagName==='SELECT'||e.target.tagName==='INPUT'||e.ctrlKey||e.metaKey||e.altKey)return;
    if(e.code==='Space'){e.preventDefault();toggle()}
    else if(/^[1-8]$/.test(e.key))jump(+e.key-1);
    else if(e.code==='KeyC')$('cross').click();
    else if(e.code==='KeyR')$('reset').click();
    else if(e.code==='KeyL')$('mark').click();
    else if(e.key==='+'||e.key==='=')scale(1.2);
    else if(e.key==='-')scale(1/1.2)
 })
 function wake(){cancelAnimationFrame(frameId);last=0;lag=0;if(!document.hidden&&!window.DSAtlas.active)frameId=requestAnimationFrame(animateFrame)}
 document.addEventListener('visibilitychange',wake);el.addEventListener('webglcontextrestored',wake);
 window.addEventListener('hostlayout',resize);
 window.addEventListener('resize',resize);
 attach({geo,casts,select:i=>{variant=i;dirty=true},current:()=>variant,
    onOpen:()=>{stop();closeTools();if(smallPanel.matches)fold(true)},onClose:()=>{dirty=true},
    profile:c=>{
      const w=c.width,h=c.height,ct=c.getContext('2d');
      renderer.setPixelRatio(1);renderer.setSize(w,h,false);
      applyCast(casts[variant],1);applyShell(geo,.23);
      const pp=fit(pose(17.2),w,h,true),y=model.position.y;
      render();ct.clearRect(0,0,w,h);ct.drawImage(el,0,0);
      resize();draw();
      return z=>.5-(y+z)*pp/h
    }
 });
 thumbs();resize();showPlay(playing);draw();$('loading').hidden=true;
 document.body.dataset.ready='true';frameId=requestAnimationFrame(animateFrame)
}
try{init()}catch(e){$('loading').hidden=true;$('error').hidden=false;console.error(e)}
