function geometry(){
 const str=atob(window.DSmesh);
 window.DSmesh='';
 const bytes=new Uint8Array(str.length);
 for(let i=0;i<str.length;i++)bytes[i]=str.charCodeAt(i);
 const a=gunzipSync(bytes);let off=a.byteOffset;
 function read(C,n){const p=new C(a.buffer,off,n);off+=C.BYTES_PER_ELEMENT*n;return p}
 function decode(C,n,m,size){
   let src=read(C,n*m), result=size?new Float32Array(n*m):new Uint16Array(n*m);
   for(let c=0;c<m;c++){let t=0;for(let i=0;i<n;i++){
     t+=src[c*n+i];
     t=C===Int16Array?t<<16>>16:C===Uint16Array?t&65535:C===Int8Array?t<<24>>24:t&255;
     result[i*m+c]=size?t/size:t;
   }}
   return result
 }
 function part(){
   const [N,F]=read(Uint32Array,2)
   let p=decode(Int16Array,N,3,2000),tri=decode(Uint16Array,F,3,0);
   let norms=decode(Int8Array,N,3,127),paint=decode(Uint8Array,N,6,255);off=(off+3)&~3;
   const geo=new T.BufferGeometry();
   geo.setAttribute('position',new T.BufferAttribute(p,3));
   geo.setAttribute('normal',new T.BufferAttribute(norms,3));
   const ib=new T.InterleavedBuffer(paint,6);
   geo.setAttribute('tint',new T.InterleavedBufferAttribute(ib,3,0,false));
   geo.setAttribute('skin',new T.InterleavedBufferAttribute(ib,3,3,false));
   geo.setIndex(new T.BufferAttribute(tri,1));geo.computeBoundingSphere();
   return geo
 }
 return [part(),part(),part()]
}