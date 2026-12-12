const fs=require('node:fs'),path=require('node:path'),zlib=require('node:zlib');
const source=__dirname,base=process.env.FDI46_MODULES||path.join(source,'node_modules');
const lib=require('node:module').createRequire(path.join(base,'../package.json'))
const es=lib('esbuild'),React=lib('react'),render=lib('react-dom/server').renderToStaticMarkup
const read=(s)=>fs.readFileSync(path.join(source,s),'utf8').replace(/^\uFEFF/,'')
const icons={}
const ui=read('endo.tpl').replace(/\{\{([A-Za-z]+)\}\}/g,(_,name)=>{
 if(!icons[name]){
 const mod=require(path.join(base,'@phosphor-icons/react/dist/ssr/'+name+'.es.js'))[name]
 if(!mod)throw Error('Missing '+name)
 icons[name]=render(React.createElement(mod,{weight:['Play','Pause'].includes(name)?'fill':'regular',size:22,'aria-hidden':'true'}))
 }
 return icons[name]
})
const script=es.buildSync({entryPoints:[path.join(source,'endoview.js')],nodePaths:[base],platform:'browser',format:'iife',target:'es2020',bundle:true,write:false,minify:true,legalComments:'inline'}).outputFiles[0].text
const bin=path.join(source,'endo.bin'),dest=path.join(source,'..','index.html')
const data=fs.existsSync(bin)?zlib.gzipSync(fs.readFileSync(bin),{level:8}).toString('base64'):fs.readFileSync(dest,'utf8').match(/<script id="data" type="application\/octet-stream">([^<]+)<\/script>/)[1]
const mark=fs.readFileSync(path.join(source,'..','images','signature.png')).toString('base64')
const notice=['three','fflate','@phosphor-icons/react'].map(n=>{const dir=path.join(base,n);const f=fs.readdirSync(dir).find(z=>/^license/i.test(z));return f?fs.readFileSync(path.join(dir,f),'utf8'):n}).join('\n')
const page=ui.replace('__MARK__',()=>mark).replace('__DATA__',()=>data).replace('__SCRIPT__',()=>script.replace(/<\/script/gi,'<\\/script'))+'\n<!--\n'+notice.replace(/--/g,'- -')+'\n-->'
fs.writeFileSync(dest,page)
console.log('HTML bytes',Buffer.byteLength(page))
