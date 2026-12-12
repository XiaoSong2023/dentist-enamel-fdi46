window.outputImage=(idx,layer,w=480,h=670)=>{
 let yaw=45-15*idx,angle=10+6*Math.cos(idx/24*Math.PI*4);
 if(idx===24){yaw=-180;angle=90}
 if(idx===25){yaw=-344;angle=-82}
 if(idx===26){yaw=-350;angle=-48}
 const r=qu().setFromEuler(new T.Euler(angle*rad-PI*.5,0,PI+yaw*rad,'XYZ'));
 renderer.setPixelRatio(1);renderer.setSize(w,h,false);
 applyShell(geo,layer===0?1:layer===3?.16:0);
 applyCast(casts[layer===2?1:0],layer===0?0:1);
 fit(r,w,h,true);render();
 return el.toDataURL('image/webp',.89)
};