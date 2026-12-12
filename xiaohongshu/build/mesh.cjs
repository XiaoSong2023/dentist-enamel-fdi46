// Dentist enamel • reduce FDI46 Blender output for the offline viewer; never bundled into it.
const fs=require('node:fs'),path=require('node:path');
const lib=require('node:module').createRequire(process.env.DS_PACKAGE || path.resolve(__dirname,'../package.json'));
const {MeshoptSimplifier:S}=lib('meshoptimizer');
const zlib=require('node:zlib');
const source=path.resolve(__dirname,'../../src'),out=path.resolve(__dirname,'../work');
fs.mkdirSync(out,{recursive:true});
const input=fs.existsSync(path.join(source,'endo.bin'))?fs.readFileSync(path.join(source,'endo.bin')):zlib.gunzipSync(Buffer.from(fs.readFileSync(path.join(source,'../index.html'),'utf8').match(/<script id="data"[^>]*>([^<]+)<\/script>/)[1],'base64'));
let off=input.byteOffset;
const chunks=[];
function array(C,n){const a=new C(input.buffer,off,n);off+=C.BYTES_PER_ELEMENT*n;return a}
function unpack(C,n,m,size){
 const src=array(C,n*m), arr=size?new Float32Array(n*m):new Uint32Array(n*m);
 for(let c=0;c<m;c++){
  let t=0;
  for(let i=0;i<n;i++){
   t+=src[c*n+i];
   t=C===Int16Array?t<<16>>16:C===Uint8Array?t&255:t|0;
   arr[i*m+c]=size?t/size:t;
  }
 }
 return arr
}
function pack(C,arr,n,m,scale){
 const data=new C(arr.length);
 for(let c=0;c<m;c++){
    let last=0;
    for(let i=0;i<n;i++){
        const val=Math.round(arr[i*m+c]*scale);
        data[c*n+i]=val-last;last=val;
    }
 }
 chunks.push(Buffer.from(data.buffer))
}
function model(index,target){
 const [N,F]=array(Uint32Array,2)
 const pos=unpack(Int16Array,N,3,2000),norm=unpack(Int16Array,N,3,32766),paint=unpack(Uint8Array,N,6,255);
 off=(off+3)&~3;
 const q=unpack(Int32Array,F,4,0);
 const tri=new Uint32Array(F*6);
 for(let i=0,j=0;i<q.length;i+=4){
   tri[j++]=q[i];tri[j++]=q[i+1];tri[j++]=q[i+2];tri[j++]=q[i];tri[j++]=q[i+2];tri[j++]=q[i+3];
 }
 const attrs=new Float32Array(N*9);
 for(let i=0;i<N;i++){
   for(let c=0;c<3;c++)attrs[i*9+c]=norm[i*3+c];
   for(let c=0;c<6;c++)attrs[i*9+3+c]=paint[i*6+c]
 }
 const [idx,err]=S.simplifyWithAttributes(tri,pos,3,attrs,9,[.005,.005,.005,.002,.003,.003,.001,.005,.006],null,target*3,.02,['LockBorder']);
 const [map,n]=S.compactMesh(idx);if(n>=65535)throw Error('16-bit index overflow');
 const v=new Float32Array(n*3),u=new Float32Array(n*3),a=new Float32Array(n*6);
 for(let i=0;i<N;i++){
   const k=map[i];if(k>=n)continue;
   for(let c=0;c<3;c++){v[k*3+c]=pos[i*3+c];u[k*3+c]=norm[i*3+c]}
   for(let c=0;c<6;c++)a[k*6+c]=paint[i*6+c]
 }
 const info=Buffer.alloc(8);info.writeUInt32LE(n,0);info.writeUInt32LE(idx.length/3,4);
 chunks.push(info);
 pack(Int16Array,v,n,3,2000);
 pack(Uint16Array,idx,idx.length/3,3,1);
 pack(Int8Array,u,n,3,127);
 pack(Uint8Array,a,n,6,255);
 const size=n*15+idx.length*2;
 if(size%4)chunks.push(Buffer.alloc(4-size%4));
 console.log({index,N,n,faces:idx.length/3,err});
}
async function run(){
 await S.ready;
 model(0,30400);model(1,18300);model(2,18300);
 const all=Buffer.concat(chunks),tiny=zlib.gzipSync(all,{level:9});
 fs.writeFileSync(path.join(out,'mesh.gz'),tiny);
 console.log('Reduced binary',all.length,tiny.length)
}
run().catch(e=>{console.error(e);process.exitCode=1})