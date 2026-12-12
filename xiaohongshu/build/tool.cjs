// Dentist enamel · build a standalone, offline interactive MiniTool.
const path=require('node:path'),fs=require('node:fs');
const root=path.resolve(__dirname,'..'),source=path.resolve(root,'../src');
const lib=require('node:module').createRequire(process.env.DS_PACKAGE || path.join(root,'package.json'));
const capture=process.argv.includes('--capture');
const modPath=path.dirname(path.dirname(lib.resolve('three'))),base=path.dirname(modPath);
const es=lib('esbuild'),React=lib('react'),render=lib('react-dom/server').renderToStaticMarkup;
const read=p=>fs.readFileSync(p,'utf8').replace(/^\uFEFF/,'').replace(/\r\n/g,'\n');
const src=p=>read(path.join(source,p));
const dir=path.join(root,capture?'work':'MiniTool');
const write=(k,s)=>fs.writeFileSync(path.join(dir,k),s);
const icons={};
let page=src('endo.tpl').replace(/\{\{([A-Za-z]+)\}\}/g,(_,name)=>{
 if(!icons[name]){
   const m=require(path.join(base,'@phosphor-icons/react/dist/ssr/'+name+'.es.js'))[name];
   if(!m)throw Error('Missing '+name);
   icons[name]=render(React.createElement(m,{weight:['Play','Pause'].includes(name)?'fill':'regular',size:22,'aria-hidden':'true'}))
 }
 return icons[name];
});
page=page.replace(/<div class="signature">.*?<\/div>/,'').replace(' · Dentist enamel</title>','</title>');
let code=read(path.join(__dirname,'viewer.js'));
let readModel=read(path.join(__dirname,'loader.js'));
code="import {LocalRenderer} from './local-render.js';\n"+code.slice(0,code.indexOf('function geometry()'))+readModel+'\n'+code.slice(code.indexOf('function material('));
code=code.replace("new T.WebGLRenderer(","new LocalRenderer(").replace("i+=3*107","i+=3*9").replace("pixelRatio,2","pixelRatio,1.8");
code=code.replace("powerPreference:'high-performance'","powerPreference:'default'").replace('window.devicePixelRatio,2','window.devicePixelRatio,1.8');
code=code.replace(/ \$\('full'\).onclick=[\s\S]*?\n \$\('help'\).onclick=/," $('full').hidden=true;\n $('help').onclick=");
code=code.replace(/try\{init\(\)\}catch[\s\S]+$/, "try{init()}catch(e){window.DSAtlas.show();console.warn('3D',e.message)}\n");
code=code.replace("function loop(now){","function loop(now){if(document.hidden||window.DSAtlas.active){last=0;requestAnimationFrame(loop);return}");
code=code.replace("body.dataset.ready='true';","body.dataset.ready='true';");
code=code.replace("preserveDrawingBuffer:false","preserveDrawingBuffer:false");
const resolveMap={
  './section.js':path.join(source,'section.js'),'./fade.json':path.join(source,'fade.json'),'./endo-tour.json':path.join(source,'endo-tour.json')
};
if(capture)code=code.replace(" thumbs();resize();",read(path.join(__dirname,'capture.js'))+"\n thumbs();resize();");
const opts={
 stdin:{contents:code,resolveDir:__dirname,loader:'js',sourcefile:'viewer.js'},
 nodePaths:[base],platform:'browser',format:'iife',target:['es2017','chrome61'],bundle:true,write:false,minify:true,legalComments:'inline',
 define:{'process.env.NODE_ENV':'"production"'}
};
for(const [k,v] of Object.entries(resolveMap)){
 const name=path.basename(k);fs.copyFileSync(v,path.join(root,'work',name));
 opts.stdin.contents=opts.stdin.contents.replaceAll("'"+k+"'","'../work/"+name+"'");
}
const built=es.buildSync(opts).outputFiles[0].text;
const notice=['three','fflate','@phosphor-icons/react'].map(n=>{
 const d=path.join(base,n),f=fs.readdirSync(d).find(a=>/^license/i.test(a));
 return f?fs.readFileSync(path.join(d,f),'utf8'):n
}).join('\n');
write('app.js', '/*! Dentist enamel • FDI 46\n'+notice.replaceAll('*/','* /')+'\n*/\n'+built);
write('data.js',"window.DSmesh='"+fs.readFileSync(path.join(root,'work','mesh.gz')).toString('base64')+"';");
const refs='<ul><li>下颌第一磨牙的显微 CT 系统综述，BMC Oral Health，2023，DOI 10.1186/s12903-023-03036-5</li><li>近中根峡部的显微 CT 研究，PMID 19489251</li><li>髓室与根分叉标志测量，PMID 25146010</li><li>Woelfel’s Dental Anatomy，第五章</li><li>近、远中根尖孔的形态与位置，PMID 29681478、36057963</li></ul>';
page=page.replace(/<ul><li><a href="https:[\s\S]*?<\/ul>/,refs)
 .replace('<title>','<title>Dentist enamel · ')
 .replace('<div class="subtitle" lang="zh-CN">髓腔与根管系统　/　双根型</div>','<img class="byline" src="./signature.png" alt="Dentist enamel">')
 .replace('<h2>右下第一恒磨牙</h2>','<h2>右下第一恒磨牙</h2><p>解剖模型与设计　Dentist enamel</p>')
 .replace('<i class="div"></i>\n<button id="help"','<button id="help"')
 .replace('<button id="full"', '<button hidden id="full"')
 .replace('<meta name="viewport"', '<meta name="viewport"')
 .replace(/<script id="data"[\s\S]*?<\/body>/,read(path.join(__dirname,'fallback.html'))+'\n<script src="./host.js"></script>\n<script src="./atlas.js"></script>\n<script src="./data.js"></script>\n<script src="./app.js"></script>\n</body>')
 .replace('</style>',read(path.join(__dirname,'mobile.css'))+'\n</style>')
 .replace('lang="en"','lang="zh-CN"')
 .replace('"Songti SC","STSong",','');
if(page.includes('__DATA__')||page.includes('__SCRIPT__'))throw Error('placeholder');
write('index.html',page);
write('host.js',read(path.join(__dirname,'host.js')));
write('atlas.js',read(path.join(__dirname,'fallback.js')));
fs.copyFileSync(path.join(root,'../images/signature.png'),path.join(dir,'signature.png'));
console.log('HTML',page.length,'script bytes',built.length);
