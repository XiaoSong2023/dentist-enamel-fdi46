// Dentist enamel • local drawing adapter, WebGL 1 or 2 with 16-bit indices.
// Three.js supplies vector math, transforms, BufferGeometry and the material graph.
import {EqualDepth} from 'three';
export class LocalRenderer{
 constructor(options){
   this.el=options.canvas;
   this.pixelRatio=1;
   this.gl=this.el.getContext('webgl',options)||this.el.getContext('webgl2',options);
   if(!this.gl)throw Error('WebGL unavailable');
   this.programs=new Map();this.meshes=new Map();
   this.el.addEventListener('webglcontextlost',event=>{
     event.preventDefault();this.lost=true;
     this.timer=setTimeout(()=>{if(this.lost)window.DSAtlas.show()},2800)
   });
   this.el.addEventListener('webglcontextrestored',()=>{
     clearTimeout(this.timer);this.lost=false;this.programs.clear();this.meshes.clear();
     window.DSAtlas.hide();window.dispatchEvent(new Event('resize'))
   })
 }
 setSize(w,h){this.el.width=Math.round(w*this.pixelRatio);this.el.height=Math.round(h*this.pixelRatio)}
 setPixelRatio(k){this.pixelRatio=k}
 compile(mat){
    const gl=this.gl,shader=(kind,src)=>{
      const s=gl.createShader(kind);gl.shaderSource(s,src);gl.compileShader(s);
      if(!gl.getShaderParameter(s,gl.COMPILE_STATUS))throw Error(gl.getShaderInfoLog(s));
      return s
    };
    const program=gl.createProgram();
    const prefix='precision highp float; attribute vec3 position,normal; uniform mat4 projectionMatrix, modelViewMatrix; uniform mat3 normalMatrix;\n';
    const vs=shader(gl.VERTEX_SHADER,prefix+mat.vertexShader),fs=shader(gl.FRAGMENT_SHADER,'precision highp float;\n'+mat.fragmentShader);
    gl.attachShader(program,vs);gl.attachShader(program,fs);gl.linkProgram(program);
    if(!gl.getProgramParameter(program,gl.LINK_STATUS))throw Error(gl.getProgramInfoLog(program));
    gl.deleteShader(vs);gl.deleteShader(fs);
    const uniforms={},attrs={};
    for(const n of ['projectionMatrix','modelViewMatrix','normalMatrix',...Object.keys(mat.uniforms)])uniforms[n]=gl.getUniformLocation(program,n);
    for(const n of ['position','normal','tint','skin'])attrs[n]=gl.getAttribLocation(program,n);
    const info={program,uniforms,attrs};this.programs.set(mat,info);return info;
 }
 prepare(g){
   const gl=this.gl,buffer=(arr,t=gl.ARRAY_BUFFER)=>{
     const b=gl.createBuffer();gl.bindBuffer(t,b);gl.bufferData(t,arr,gl.STATIC_DRAW);return b
   };
   const colour=buffer(g.attributes.tint.data.array);
   const v={position:buffer(g.attributes.position.array),normal:buffer(g.attributes.normal.array),tint:colour,skin:colour,index:buffer(g.index.array,gl.ELEMENT_ARRAY_BUFFER)};
   this.meshes.set(g,v);return v
 }
 render(scene,camera){
   if(this.lost)return;
   const gl=this.gl;
   scene.updateMatrixWorld();camera.updateMatrixWorld();
   gl.viewport(0,0,this.el.width,this.el.height);gl.depthMask(true);gl.colorMask(true,true,true,true);
   gl.clearColor(0,0,0,0);gl.clear(gl.COLOR_BUFFER_BIT|gl.DEPTH_BUFFER_BIT);
   gl.enable(gl.DEPTH_TEST);gl.enable(gl.CULL_FACE);gl.enable(gl.BLEND);
   gl.blendFuncSeparate(gl.SRC_ALPHA,gl.ONE_MINUS_SRC_ALPHA,gl.ONE,gl.ONE_MINUS_SRC_ALPHA);
   for(const mesh of scene.children[0].children.slice().sort((a,b)=>a.renderOrder-b.renderOrder)){
     if(!mesh.visible)continue;
     const mat=mesh.material,g=mesh.geometry;
     const {program,attrs,uniforms:u}=this.programs.get(mat)||this.compile(mat),v=this.meshes.get(g)||this.prepare(g);
     gl.useProgram(program);
     gl.depthMask(mat.depthWrite);gl.colorMask(mat.colorWrite,mat.colorWrite,mat.colorWrite,mat.colorWrite);
     gl.depthFunc(mat.depthFunc===EqualDepth?gl.EQUAL:gl.LEQUAL);
     const mv=mesh.modelViewMatrix.multiplyMatrices(camera.matrixWorldInverse,mesh.matrixWorld);
     gl.uniformMatrix4fv(u.projectionMatrix,false,camera.projectionMatrix.elements);
     gl.uniformMatrix4fv(u.modelViewMatrix,false,mv.elements);
     if(u.normalMatrix)gl.uniformMatrix3fv(u.normalMatrix,false,mesh.normalMatrix.getNormalMatrix(mv).elements);
     for(const name in mat.uniforms)gl.uniform1f(u[name],mat.uniforms[name].value);
     for(const n in attrs){
       const i=attrs[n];if(i<0)continue;
       gl.bindBuffer(gl.ARRAY_BUFFER,v[n]);gl.enableVertexAttribArray(i);
       gl.vertexAttribPointer(i,3,gl.FLOAT,false,n==='tint'||n==='skin'?24:0,n==='skin'?12:0)
     }
     gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER,v.index);
     gl.drawElements(gl.TRIANGLES,g.index.count,gl.UNSIGNED_SHORT,0)
   }
 }
}