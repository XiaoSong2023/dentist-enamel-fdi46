const path=require('node:path'),fs=require('node:fs'),{pathToFileURL}=require('node:url');
const root=path.resolve(__dirname,'..');
const lib=require('node:module').createRequire(process.env.DS_PACKAGE || path.join(root,'package.json'));
const {chromium}=lib('playwright-core');
(async()=>{
 const browser=await chromium.launch({headless:true,args:['--enable-unsafe-swiftshader']});
 try{
  const p=await browser.newPage({viewport:{width:390,height:844},reducedMotion:'reduce'});
  p.on('console',m=>console.log(m.type(),m.text().slice(0,320)));
  p.on('pageerror',e=>console.log(e.message));
  await p.goto(pathToFileURL(path.join(root,'work/index.html')).href);
  console.log('ready',await p.getAttribute('body','data-ready'));
  await p.screenshot({path:path.join(root,'checks/capture.png')});
  if(!await p.getAttribute('body','data-ready'))throw Error('load failed');
  const save=(file,data)=>fs.writeFileSync(path.join(root,'MiniProgram/assets',file+'.webp'),Buffer.from(data.split(',')[1],'base64'));
  for(let i=0;i<27;i++)for(let layer=0;layer<=2;layer++){
    const data=await p.evaluate(([i,k])=>window.outputImage(i,k),[i,layer]);
    save(['t','a','b'][layer]+i,data)
  }
  await p.click('#cross');
  for(let v=0;v<2;v++){
    await p.locator('#types button').nth(v).click();
    for(let i=0;i<7;i++){
      await p.locator('#presets button').nth(i).click();
      const data=await p.evaluate(()=>{
        const original=document.getElementById('axial');
        const c=document.createElement('canvas');c.width=c.height=630;
        c.getContext('2d').drawImage(original,0,0,630,630);return c.toDataURL('image/webp',.90)
      });
      save('s'+v+i,data);
      console.log(v,i,await p.textContent('#interpret'))
    }
  }
  const bytes=fs.readdirSync(path.join(root,'MiniProgram/assets')).reduce((n,f)=>n+fs.statSync(path.join(root,'MiniProgram/assets',f)).size,0);console.log('Assets total',bytes)
 }finally{await browser.close()}
})().catch(e=>{console.error(e);process.exitCode=1})