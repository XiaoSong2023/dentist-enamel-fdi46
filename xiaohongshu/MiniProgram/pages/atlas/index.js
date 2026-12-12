// Dentist enamel · offline atlas of the original 46 model
const root='/assets/'
const sequence=[0,3,9,15,21,24,26,25]
const angles=['全貌','颊面','近中','舌面','远中','咬合面','分叉','根尖']
const levels=['髓角','髓室','管口下方','峡部','根中段','汇合段','再分支']
const depths=['+1.65','−0.02','−2.95','−6.27','−7.26','−9.96','−11.98']
const hints=['髓室向五个牙尖延伸，形成高低不同的髓角。','髓室底向内隆起，根管开口位于两侧。','切换远中根类型，对比单管口和双管口。','近中根两管间有狭窄的峡部，红色区域连成一片。','两侧各见两个红色区域。沿长轴追踪它们的去向。','本层近中与远中各有一条主根管。','近中根的共用主干再次分向颊侧和舌侧。']
Page({
 data:{angles,levels,modes:['牙体','透视','髓腔','横断面'],variants:['1-2-1','2-1'],tip:'',level:3,variant:0,mode:1,view:0,angle:0,spin:false,opacity:22,body:'',cast:'',cut:''},
 onLoad(){this.refresh({})},
 refresh(change){
  const next=Object.assign({},this.data,change)
  const i=next.angle,v=next.variant,l=next.level
  this.setData(Object.assign({},change,{view:sequence.indexOf(i),body:root+'t'+i+'.webp',cast:root+(v?'b':'a')+i+'.webp',cut:root+'s'+v+l+'.webp',height:depths[l],tip:next.mode===3?hints[l]:next.mode===0?'五个牙尖、两条牙根和三个主根尖孔。':v?'远中两个管口在根内汇成一条主干。':'远中根只有一个管口，中段分成两支后再汇合。'}))
 },
 stop(){clearInterval(this.clock);this.clock=null;if(this.data.spin)this.setData({spin:false})},
 change(e){
   this.stop()
   const k=e.currentTarget.dataset.key, n=Number(e.currentTarget.dataset.i)
   const change={}
   if(k==='view')change.angle=sequence[n];else change[k]=n
   if(k==='variant'&&this.data.mode===0)change.mode=1
   this.refresh(change)
 },
 step(n){this.refresh({angle:((this.data.angle>=24?0:this.data.angle)+n+24)%24})},
 toggle(){
   if(this.clock){this.stop();return}
   this.setData({spin:true});this.step(1)
   this.clock=setInterval(()=>this.step(1),650)
 },
 start(e){this.stop();this.x=e.touches[0].clientX},
 move(e){const x=e.touches[0].clientX,d=x-this.x;if(Math.abs(d)>18){this.step(d<0?1:-1);this.x=x}},
 fade(e){this.setData({opacity:100-e.detail.value})},
 onHide(){this.stop()},onUnload(){clearInterval(this.clock)}
})
