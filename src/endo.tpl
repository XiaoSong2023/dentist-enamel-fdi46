<!doctype html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="color-scheme" content="light"><link rel="icon" href="data:,">
<title>46 · 右下第一磨牙 | 髓腔与根管解剖 · Dentist enamel</title><meta name="author" content="Dentist enamel">
<style>
*{box-sizing:border-box} :root{--accent:#973f32;--fg:#302a25;--muted:#786d60;--line:#5636202b;--edge:clamp(20px,3.8vw,72px);--font:"Segoe UI","Microsoft YaHei UI","PingFang SC",sans-serif}
html,body{height:100%;margin:0;overscroll-behavior:none;overflow:hidden;font-family:var(--font);color:var(--fg);font-size:14px;background:#f9f6ec}
body{user-select:none;display:flex;flex-direction:column;height:100dvh;background:radial-gradient(ellipse at 53% 44%,#fffdf7 0%,#faf7ee 56%,#f6f1e7 100%)}
button,input,select{font:inherit;color:inherit;cursor:pointer;touch-action:manipulation;accent-color:var(--accent)}
button{border:none;background:none;display:inline-flex;gap:8px;align-items:center;justify-content:center;white-space:nowrap;transition:background .22s,color .22s,transform .15s;border-radius:10px;padding:0;line-height:1.35}
button:hover{background:#68442a0d;color:#782b20}button:active{transform:scale(.97)}button:focus-visible,input:focus-visible,select:focus-visible{outline:2px solid var(--accent);outline-offset:3px}
svg{display:block;width:21px;height:21px} [hidden]{display:none!important}
header{display:flex;align-items:center;justify-content:space-between;margin:0 var(--edge);padding-top:max(18px,env(safe-area-inset-top));padding-bottom:8px;position:relative;z-index:5}
.brand{display:flex;align-items:center;gap:15px}
#num{display:flex;flex-direction:column;justify-content:center;align-items:center;color:var(--accent);border-top:1.5px solid currentColor;border-right:1.5px solid currentColor;padding:2px 12px 0 0;font:500 32px/1 "Segoe UI",sans-serif;font-variant-numeric:tabular-nums;letter-spacing:-.7px}
#num small{font-size:10px;letter-spacing:2px;margin-top:3px;font-weight:600}
h1{font-size:clamp(19px,1.66vw,26px);font-weight:550;letter-spacing:.045em;line-height:1.38;margin:0}
.subtitle{color:var(--muted);font-size:13px;letter-spacing:.015em;margin-top:3px}
.tools,.group{display:flex;align-items:center;gap:6px}.tools button,.group button,.sub button{height:40px;padding:0 12px;color:#4c4038}
.tools button[aria-pressed=true],button.on{color:var(--accent);background:#f0e2d6}
button.icon{padding:0;width:40px}
.div{display:block;height:18px;border-left:1px solid var(--line);margin:0 7px}
main{flex:1;position:relative;min-height:0}
#canvas{position:absolute;inset:0;display:block;width:100%;height:100%;cursor:grab;outline:0;touch-action:none}
#canvas:active{cursor:grabbing}
#labels{pointer-events:none;position:absolute;inset:0;width:100%;height:100%;overflow:visible}
#labels text{fill:#392d25;font-size:14px;font-weight:500;paint-order:stroke;stroke:#fffcf2;stroke-linejoin:round;stroke-width:3px;letter-spacing:.04em}
#labels path{fill:none;stroke:#754e3cd0;stroke-width:1}
#labels circle{fill:var(--accent);stroke:#fffaef;stroke-width:1.5}
#views{position:absolute;right:var(--edge);top:50%;transform:translateY(-50%);display:flex;flex-direction:column;gap:clamp(3px,.67vh,12px)}
#views button{width:111px;height:clamp(42px,6.85vh,74px);justify-content:flex-start;gap:10px;color:#564b41;border:1px solid transparent;padding:2px 10px 2px 6px}
#views button.active{background:#f1e4d7;border-color:#c3928369;color:var(--accent)}
#views img{height:100%;width:41px;object-fit:contain;opacity:.81;pointer-events:none}
#views button.active img,#views button:hover img{opacity:1}
#caption{position:absolute;left:var(--edge);bottom:5%;width:clamp(185px,21vw,310px);pointer-events:none}
#caption strong{font-weight:530;font-size:20px;letter-spacing:.04em}
#caption p{color:#675b51;line-height:1.82;margin:9px 0 0;text-wrap:pretty;font-size:14px}
#scale{display:flex;align-items:center;gap:10px;color:#766657;position:absolute;top:6%;left:var(--edge);pointer-events:none;font-size:12px;font-variant-numeric:tabular-nums}
#scale i{height:7px;background:linear-gradient(to bottom,transparent 3px,#765e4cdc 3px,#765e4cdc 4px,transparent 4px);border-inline:1px solid #765e4cdc}
#loading,#error{position:absolute;inset:35% 12%;display:grid;place-items:center;line-height:1.8;text-align:center;pointer-events:none}
#tone,.sub{position:absolute;z-index:4;right:var(--edge);top:calc(100% + 6px);border:1px solid var(--line);background:#fffbf3fb;box-shadow:0 14px 40px #62482d1c;border-radius:14px;padding:18px;width:272px}
.sub{padding:4px;width:auto;right:calc(var(--edge) + 115px);display:flex}
.sub button{height:34px;font-size:13px}
#tone{display:grid;gap:18px}
#tone label{display:flex;align-items:center;justify-content:space-between}
#tone label output{color:var(--accent);font-variant-numeric:tabular-nums}
#tone input[type=range]{display:block;width:100%;margin:12px 0 0;height:6px}
#tone button{height:32px;padding:0 10px;border:1px solid var(--line);font-size:13px}
#tone>div:last-child{display:flex;justify-content:space-between}
footer{padding:0 var(--edge) max(18px,env(safe-area-inset-bottom))}
#player{display:flex;align-items:center;gap:18px;border-top:1px solid var(--line);padding-top:17px}
#play{width:44px;height:44px;border-radius:50%;background:var(--accent);color:#fffbf2;flex:none}
#play:hover{background:#743328}
#clock{font-family:Consolas,monospace;font-size:14px;font-variant-numeric:tabular-nums;white-space:nowrap}
#clock span{color:var(--muted)}
#progress{position:relative;height:34px;flex:1;display:grid;align-items:center;min-width:40px}
#progress:before{content:"";height:3px;background:linear-gradient(to right,var(--accent) var(--pct,0%),#ded4c6 var(--pct,0%));border-radius:1.5px}
#progress i{position:absolute;top:50%;transform:translate(-50%,-50%);width:6px;height:6px;border-radius:50%;background:#baa895;pointer-events:none}
#seek{appearance:none;position:absolute;inset:0;width:100%;height:100%;background:none;margin:0;z-index:2;cursor:ew-resize}
#seek::-webkit-slider-thumb{-webkit-appearance:none;width:12px;height:12px;background:var(--accent);border-radius:100%}
#seek::-moz-range-thumb{width:12px;height:12px;border:0;background:var(--accent);border-radius:100%}
#speed{border:0;background:#0000;padding:6px;color:#56493d;font-variant-numeric:tabular-nums}
option{background:#fcf8ef}
#percent{font-size:13px;width:49px;justify-content:center;text-align:center;color:#635444;font-variant-numeric:tabular-nums}
#helper{font-size:12px;line-height:1.8;color:var(--muted);text-align:center;position:absolute;bottom:2.1%;left:50%;transform:translateX(-50%);width:max-content;pointer-events:none;letter-spacing:.03em}
dialog{background:#fffcf4;color:#372a24;max-width:min(445px,94vw);max-height:86dvh;border:1px solid var(--line);border-radius:18px;padding:25px;box-shadow:0 15px 70px #0005}
dialog::backdrop{background:#48352552;backdrop-filter:blur(4px)}
dialog h2{margin:0;font-size:21px;font-weight:550}
dialog p,dialog li{font-size:14px;color:#56463d;line-height:1.83}dialog a{color:var(--accent);text-underline-offset:4px}
dialog button{position:absolute;right:12px;top:12px;height:38px}
dialog ul{padding-left:20px;margin-bottom:0}
@media(min-width:1600px){header{padding-top:32px}footer{padding-bottom:32px}#player{padding-top:24px}#caption p{font-size:16px}#caption strong{font-size:24px}}
@media(max-height:700px){#helper{display:none}header{padding-block:10px 4px}#player{padding-top:10px}footer{padding-bottom:10px}#views{gap:2px}#views button{height:clamp(30px,8.5vh,48px)}#caption{bottom:4%}}
@media(max-width:950px){.subtitle{font-size:11px}#caption{width:155px}#caption p{font-size:13px}.tools,.group{gap:2px}#player{gap:10px}#views button{width:94px;gap:6px;padding:2px 6px}#views img{width:32px}#helper{display:none}.tools button{padding:0 8px}#caption strong{font-size:17px}}
@media(max-width:740px){
:root{--edge:16px}header{padding-top:max(14px,env(safe-area-inset-top));padding-bottom:5px}
h1{font-size:17px}.brand{gap:10px}#num{font-size:25px;padding-right:8px}#num small{font-size:8px}
.subtitle{display:none}.tools span,.div,#percent,.tools #full{display:none}.tools button,.group button{width:34px;height:36px;padding:0}.tools{gap:1px}.tools svg{width:20px}
#views{right:10px;left:10px;bottom:7px;top:auto;transform:none;display:grid;grid-template-columns:repeat(8,1fr);gap:2px}
#views button{padding:4px 0;flex-direction:column;height:66px;gap:3px;width:100%;font-size:12px;border-radius:9px;justify-content:center}
#views img{width:32px;height:34px}
#caption{width:auto;right:var(--edge);bottom:88px;display:flex;align-items:baseline;gap:10px;justify-content:center}
#caption strong{font-size:15px;white-space:nowrap}#caption p{font-size:12px;line-height:1.6;margin:0;max-width:250px}
#scale{top:14px;font-size:11px}#labels text{font-size:11.5px}#player{gap:9px;padding-top:12px}
#clock{font-size:12px}#clock span{display:none}#speed{padding:3px 1px;font-size:13px}#play{width:36px;height:36px}
.group{gap:0}.group button{width:31px}footer{padding-bottom:max(12px,env(safe-area-inset-bottom))}
.sub{right:var(--edge)}.sub button{padding-inline:10px}
}
@media(max-height:550px) and (orientation:landscape){
header{padding-top:5px}footer{padding-bottom:5px}#caption,#scale,.subtitle,#helper{display:none}
#views{display:grid;grid-template-columns:1fr 1fr;width:152px;top:50%;bottom:auto;left:auto;right:12px;transform:translateY(-50%);gap:2px}#views button{width:100%;height:39px;font-size:12px;flex-direction:row}#views img{width:24px}#player{padding-top:5px}#play{height:34px;width:34px}#num{font-size:21px}#num small{display:none}.tools span{display:none}
}
@media(prefers-reduced-motion:reduce){*{transition:none!important}}

#apex{right:auto;left:50%;transform:translateX(-50%);white-space:nowrap;box-shadow:0 3px 14px #482b171c}
body.detail #caption{padding:10px 12px;border-radius:10px;background:#fffbf1f0}
body.detail #helper{visibility:hidden}
body.detail #scale{padding:6px 9px;border-radius:8px;background:#fff9edf1}
body.detail #views{background:#fffbf1f0;border-radius:10px}
#labels path{filter:drop-shadow(0 1px 1px #fff9ee85)}
@media(max-width:740px){#views button{font-size:clamp(10px,2.7vw,12px);min-width:0}#apex button{padding-inline:11px}body.detail #scale{top:58px}#apex{top:calc(100% + 4px)}}
#layers{position:absolute;top:15.5%;left:var(--edge);width:clamp(210px,17.4vw,276px);display:flex;flex-direction:column;gap:20px;z-index:2}
#fold{font-size:16px;justify-content:space-between;font-weight:550;letter-spacing:.04em;min-height:32px}
#fold svg{width:17px;height:17px;color:var(--accent)}
#fold span{display:flex;align-items:center;gap:9px}
#fold span svg{width:21px;height:21px}
#fold[aria-expanded=false]>svg{transform:rotate(180deg)}
#controls{display:grid;gap:19px}
#controls label,#controls .row{display:flex;align-items:center;justify-content:space-between;gap:10px;font-size:13px;color:#56493d}
#controls output{font-variant-numeric:tabular-nums;color:#51392d;font-size:14px}
#controls input{accent-color:#aa8862;display:block;width:100%;margin:7px 0 0;height:10px}
#controls #inner{accent-color:#b94133}
#controls label:before{content:'';width:8px;height:8px;background:#b49871;border-radius:50%;margin-right:-2px}
#controls label[for=inner]:before{background:#c33c34}
#controls label output{margin-left:auto}
#controls .seg{border:1px solid var(--line);display:flex;background:#e9e1d580;border-radius:9px;padding:3px;gap:3px}
#controls .seg button{height:30px;font-size:13px;color:#65574c;flex:1;border-radius:6px;min-width:50px;letter-spacing:.03em}
#controls .seg button[aria-pressed=true]{color:var(--accent);background:#fffdf7}
#controls .row{border-top:1px solid var(--line);padding-top:16px}
#controls .row+.row{padding:0;border:none;margin-top:-10px}
#controls .row b{font-weight:500;letter-spacing:.08em;padding-right:15px}
#controls .row .seg{min-width:112px}
#follow{justify-self:start;gap:7px;font-size:13px;color:#726354;text-align:left;line-height:24px}
#follow[aria-pressed=true]{color:var(--accent)}
#follow svg{width:16px;height:16px}
#follow[aria-pressed=false] svg{opacity:.55}
#layers.folded{width:118px}
#layers.folded #controls{display:none}
#layers.folded #fold{background:#fffaf0f0;border:1px solid var(--line);padding:5px 9px;font-size:13px}
#layers.folded #fold span{gap:5px}
body.inside #labels circle{fill:#ac3226}
#caption{width:clamp(215px,22vw,314px)}
@media(max-height:870px){
 #layers{top:12%;gap:12px}#controls{gap:14px}
 #scale{top:3.4%}#caption{bottom:3.2%}
 #controls .row{padding-top:12px}#controls .row+.row{margin-top:-7px}
}
@media(max-height:765px){
 #controls{gap:11px}#layers{top:10%;gap:8px}#controls .seg button{height:24px}
 #controls .row{padding-top:8px}#controls .row+.row{margin-top:-5px}
 #caption p{margin:4px 0 0;line-height:1.55}
}
@media(max-width:1020px),(max-height:675px){
 #layers{top:2.5%;gap:12px;width:232px;background:#fffcf4fc;border:1px solid var(--line);padding:12px 15px 16px;border-radius:14px;max-height:95%;overflow:auto}
 #layers.folded{background:none;border:none;padding:0;top:2%;overflow:visible}
 #scale{display:none}
}
@media(max-width:740px){
 #caption{bottom:87px;width:auto}#caption p{line-height:1.43}
 #layers.folded{width:103px}#layers.folded #fold{font-size:12px;min-height:29px;padding:3px 6px}
 #layers.folded #fold span svg{width:17px}
 .sub{right:12px}
 #apex button{padding-inline:7px}
}
@media(max-width:390px){#apex button,.sub button{padding-inline:5px;font-size:12px}}
@media(max-height:550px) and (orientation:landscape){#layers{left:10px}}
/* Warm paper and print-like labels */
:root{--book:Georgia,"Songti SC","STSong","SimSun","Noto Serif CJK SC",serif}
h1,#caption strong{font-family:var(--book);font-weight:700}
#num{font-family:Georgia,serif;font-size:35px;font-weight:400;padding-top:0;letter-spacing:-.03em}
#num small{font-family:var(--font);font-weight:550;margin-top:3px;letter-spacing:.2em}
.subtitle{letter-spacing:.075em;font-size:12px}
#caption strong{color:#51382a}
#views img{opacity:.98;filter:drop-shadow(0 1px 1px #4c321734)}
#views button.active{font-weight:600}
#controls .seg button[aria-pressed=true]{box-shadow:0 1px 5px #4b30231a;font-weight:600}
#controls input[type=range]{appearance:none;background:linear-gradient(to right,var(--ink) var(--val),#ded6ca var(--val)) center/100% 4px no-repeat;height:16px;margin:4px 0 0;--ink:#a28560}
#controls input#inner{--ink:#ba4637}
#controls input::-webkit-slider-thumb{appearance:none;box-shadow:0 1px 2px #55382436;background:var(--ink);border:2px solid #fffaf0;border-radius:50%;width:15px;height:15px}
#controls input::-moz-range-thumb{background:var(--ink);border:2px solid #fffaf0;border-radius:50%;width:11px;height:11px}
#follow[aria-pressed=true]{font-weight:550}
#layers:not(.folded) #fold{border-radius:0;padding:0 0 6px;border-bottom:1px solid var(--line);font-size:15px}
body.detail #layers:not(.folded){background:#fffbf1f2;box-shadow:0 0 0 14px #fffbf1f2;border-radius:4px}
#clock{font-family:var(--font);font-size:13px}
#helper{color:#796957}
@media(min-width:741px){header{border-bottom:1px solid var(--line);padding-bottom:14px}}
@media(max-height:700px){header{padding-bottom:5px}}
@media(max-width:740px){#num{font-size:26px}#controls{gap:14px}}
#section{width:min(840px,94vw);max-width:94vw;max-height:94dvh;padding:24px clamp(16px,3vw,36px) 25px;background:#fcf9f1}
#section h2{font-family:var(--book);font-weight:bold;font-size:23px}
#section button{position:static}
#section #dismiss{position:absolute;top:15px;right:16px}
#section-tools,#types,#presets,#section-slider{display:flex;align-items:center;font-size:13px;gap:8px;color:#625042}
#section-tools{position:absolute;right:72px;top:21px}
#section-tools span:first-child{padding-right:16px;border-right:1px solid var(--line);margin-right:8px}
#presets{justify-content:center;flex-wrap:wrap;gap:3px}
#types{gap:3px}
#types button,#presets button{height:32px;padding:0 12px;border-radius:6px;color:#5e4738}
#types button[aria-pressed=true],#presets button[aria-pressed=true]{color:#923d2c;background:#f2dfd3;font-weight:600}
.plates{margin:21px 0 14px;display:grid;grid-template-columns:37% 63%;align-items:center;height:min(51vh,436px);border-block:1px solid var(--line);position:relative;background:linear-gradient(90deg,transparent 37%,#f4ede0 37%)}
#locator,#slice{position:relative;height:min(51vh - 2px,434px);display:flex;align-items:center;justify-content:center}
#locator{height:auto;max-height:100%;aspect-ratio:3/4;max-width:95%;margin:auto}
#side,#axial{display:block;max-height:100%;max-width:100%;object-fit:contain}
#side{width:100%;height:100%}
#indicator{position:absolute;width:94%;height:1.5px;background:#a03928;box-shadow:0 1px 0 #fff7;transform:translateY(-.75px)}
#indicator:before,#indicator:after{content:'';position:absolute;top:50%;width:5px;height:5px;transform:translateY(-50%);border-radius:100%;background:#a03928}
#indicator:after{right:0}
#axial{width:min(90%,47vh,393px);height:auto}
#slice span,#ruler{position:absolute;font-size:12px;color:#826b58;line-height:1.4}
#slice span:first-of-type{top:2%}#slice span:nth-of-type(2){bottom:2%}#slice span:nth-of-type(3){left:3%}#slice span:nth-of-type(4){right:3%}
#ruler{bottom:4%;right:5%;white-space:nowrap;border-bottom:1px solid #6d5949;text-align:center;padding-bottom:3px}
#section-slider{margin:10px 0 12px}
#depth{flex:1;min-width:45px}
#height{min-width:92px;text-align:right;font-variant-numeric:tabular-nums;color:#893325;font-size:14px}
#interpret{font-size:14px;text-align:center;margin:14px auto 0;min-height:1.8em;line-height:1.65;color:#554132}
@media(max-width:740px){
 #section-tools{position:static;margin-top:12px}
 #section{padding:18px 13px}#section h2{font-size:20px}
 #section #dismiss{top:11px;right:9px}
 #types button,#presets button{padding-inline:7px}
 #section-tools span:first-child{padding-right:10px;margin-right:2px}
 .plates{margin-top:11px;height:clamp(207px,60vw,320px);grid-template-columns:32% 68%;background:linear-gradient(90deg,transparent 32%,#f4ede0 32%)}
 #slice{height:clamp(205px,60vw - 2px,318px)}
 #slice span,#ruler{font-size:10px}#ruler{right:9%;bottom:3%}
 #interpret{font-size:13px;min-height:3.3em}#section-slider{gap:4px}#height{font-size:12px;min-width:79px}
}
@media(max-width:425px){.tools button,.tools button.icon{width:32px;padding:0 4px}.tools .div{display:none}.tools svg{width:19px}}
@media(max-width:365px){#full{display:none}#section-tools{font-size:12px}#types button{padding-inline:5px}}
.signature{margin:0 auto 0 25px;border-left:1px solid var(--line);padding-left:24px}.signature img{display:block;width:clamp(150px,13vw,206px);height:auto}
@media(max-width:1100px){.subtitle{display:none}.signature{position:absolute;border:0;left:62px;bottom:15px;margin:0;padding:0}.signature img{width:125px}.brand{align-items:flex-start}h1{font-size:18px}}
@media(max-width:740px){h1{font-size:16px}.signature{bottom:4px;left:49px}.signature img{width:103px}.brand{padding-bottom:3px}}
@media(max-height:700px) and (min-width:741px) and (max-width:1100px){.signature{bottom:6px}}
@media(max-height:550px) and (orientation:landscape){.signature{display:none}}
</style>
</head>
<body>
<header>
<div class="brand"><div id="num">46<small>FDI</small></div><div><h1>右下第一磨牙</h1><div class="subtitle" lang="zh-CN">髓腔与根管系统　/　双根型</div></div></div>
<div class="signature"><img src="data:image/png;base64,__MARK__" alt="Dentist enamel"></div><div class="tools">
<button id="cross" title="查看横断面 (C)" aria-label="横断面">{{StackSimple}}<span>横断面</span></button>
<button id="mark" aria-label="解剖标注" title="显示或隐藏解剖标注 (L)" aria-pressed="false">{{LineSegments}}<span>解剖标注</span></button>
<button id="material" aria-label="调节材质" title="调节材质" aria-pressed="false">{{DropHalf}}<span>材质</span></button>
<i class="div"></i>
<button id="help" class="icon" title="模型与操作说明" aria-label="说明">{{Info}}</button>
<button id="full" class="icon" title="全屏" aria-label="全屏">{{CornersOut}}</button>
</div>
<div class="sub" hidden id="sub"><button data-set="0" class="on">牙尖</button><button data-set="1">窝沟</button><button data-set="2">嵴</button></div>
<div class="sub" hidden id="apex"><button class="on">双根</button><button>近中根</button><button>远中根</button></div>
<div id="tone" hidden>
<div><label for="dye">窝沟着色<output id="dyeText">100%</output></label><input id="dye" type="range" min="0" max="160" value="100"></div>
<div><label for="softness">漫射柔和度<output id="softnessText">55%</output></label><input id="softness" type="range" min="0" max="100" value="55"></div>
<div><button id="plaster" aria-pressed="false">石膏模式</button><button id="natural">恢复默认</button></div>
</div>
</header>
<main id="viewer">
<canvas id="canvas" tabindex="0" aria-label="右下第一磨牙三维模型。拖动旋转，滚轮缩放，右键平移，双击复位。"></canvas>
<svg xmlns="http://www.w3.org/2000/svg" id="labels" aria-label="解剖标注"></svg>
<div id="loading">正在载入牙体与髓腔…</div>
<div id="error" hidden>当前浏览器无法运行三维视图，请启用硬件加速后使用 Chrome 或 Edge 打开。</div>
<div id="scale"><i></i><span>2 mm</span></div>
<aside id="layers" aria-label="透视设置">
<button id="fold" aria-expanded="true" aria-controls="controls"><span>{{Stack}}分层观察</span>{{CaretUp}}</button>
<div id="controls">
<div class="seg" id="modes" role="group" aria-label="分层模式"><button>牙体</button><button>透视</button><button>髓腔</button></div>
<div><label for="outer">牙体透明度<output id="ot">84%</output></label><input id="outer" type="range" min="0" max="100" step="1" value="84"></div>
<div><label for="inner">髓腔透明度<output id="it">0%</output></label><input id="inner" type="range" min="0" max="100" step="1" value="0"></div>
<div class="row"><span>近中根</span><b>2-1-2</b></div>
<div class="row"><span>远中根</span><div class="seg" id="variant" role="group" aria-label="远中根形态"><button aria-pressed="true" title="一条根管分成两支后再汇合">1-2-1</button><button aria-pressed="false" title="两条根管汇合成一条">2-1</button></div></div>
<button id="follow" aria-pressed="true" title="控制动画中的自动透视">{{ArrowsClockwise}}跟随动画</button>
</div></aside>
<nav id="views" aria-label="观察角度"></nav>
<div id="caption"><strong id="face">全貌</strong><p id="note">牙冠有五个牙尖，根干向下分为近中根和远中根。</p></div>
<div id="helper">拖动旋转　·　滚轮缩放　·　右键平移</div>
</main>
<footer><div id="player">
<button id="play" title="播放或暂停 (空格)" aria-label="播放环视">{{Play}}</button>
<div id="clock"><b style="font-weight:400">00:00</b><span> / 00:46</span></div>
<div id="progress"><input id="seek" type="range" aria-label="动画进度" min="0" max="46" step="0.01" value="0"></div>
<select id="speed" title="播放速度" aria-label="播放速度"><option value=".5">0.5×</option><option value=".75">0.75×</option><option value="1" selected>1.0×</option><option value="1.5">1.5×</option></select>
<div class="group"><i class="div"></i><button id="less" class="icon" title="缩小" aria-label="缩小">{{Minus}}</button><span id="percent">100%</span><button id="more" class="icon" title="放大" aria-label="放大">{{Plus}}</button>
<button id="reset" class="icon" title="恢复全貌 (R)" aria-label="恢复全貌">{{ArrowCounterClockwise}}</button></div>
</div></footer>
<dialog id="section" aria-labelledby="section-head">
<button id="dismiss" class="icon" aria-label="关闭横断面">{{X}}</button>
<h2 id="section-head">髓腔横断面</h2>
<div id="section-tools"><span>近中根　2-1-2</span><span>远中根</span><div id="types"><button>1-2-1</button><button>2-1</button></div></div>
<div class="plates">
<div id="locator"><canvas id="side" width="600" height="800"></canvas><div id="indicator"></div></div>
<div id="slice"><canvas id="axial" width="1024" height="1024"></canvas><span>颊侧</span><span>舌侧</span><span>近<br>中</span><span>远<br>中</span><small id="ruler">1 mm</small></div>
</div>
<div id="section-slider"><span>牙冠</span><input aria-label="横断面位置" type="range" min="-2.6" max="12.1" value="6.27" step=".01" id="depth"><span>根尖</span><output id="height"></output></div>
<div id="presets"><button>髓角</button><button>髓室</button><button>根管口下方</button><button>峡部</button><button>根中段</button><button>汇合段</button><button>再分支</button></div>
<p id="interpret"></p>
</dialog>
<dialog id="about"><button id="close" class="icon" aria-label="关闭">{{X}}</button>
<h2>右下第一恒磨牙</h2>
<p>Dentist enamel　·　FDI 46　·　牙体与髓腔解剖教学模型</p>
<p>冠高 7.5 mm，近远中径 11.0 mm，颊舌径 10.5 mm，近中根长约 14.0 mm。咬合面预设视角中，上方为颊侧，左方为近中。</p>
<p>模型展示一种常见的五尖双根形态。窝沟色调为仿真设定。根尖示意为近中根两孔、远中根一孔。可在根尖孔视角分别放大观察。红色代表髓室与根管空间。近中根两条主根管汇合后再分开，管间有峡部和交通支。远中根可对比一分二再汇合（1-2-1）和二合一（2-1）。这里选择了复杂变异的组合，个体形态会有差异。模型未使用患者影像，不能用于临床诊断或治疗设计。</p>
<p>拖动旋转，滚轮缩放，按住右键或 Shift 拖动平移。触屏可双指缩放和平移。双击复位，空格播放或暂停，数字键 1–8 切换视角。</p>
<p>点击“横断面”可沿模型长轴移动切面。Z 为模型坐标，原点位于牙颈附近，向牙冠为正。切面轮廓由三维模型求交得到，颜色用于区分牙体与髓腔。</p><p>“跟随动画”让牙体逐渐透明。调节任一透明度会暂停并固定透视状态。再次点亮“跟随动画”可恢复自动渐变。可在转动模型前打开解剖标注，透视状态显示内部解剖，选择“牙体”后切到咬合面可查看牙尖、窝沟和嵴。牙冠和牙根均采用哑光漫射材质。通过“材质”可调整窝沟着色与明暗过渡，或切换石膏模式。</p>
<ul><li><a href="https://doi.org/10.1186/s12903-023-03036-5" rel="noopener" target="_blank">下颌第一磨牙的显微 CT 系统综述</a></li><li><a href="https://pubmed.ncbi.nlm.nih.gov/19489251/" rel="noopener" target="_blank">近中根峡部的显微 CT 研究</a></li><li><a href="https://pubmed.ncbi.nlm.nih.gov/25146010/" rel="noopener" target="_blank">髓室与根分叉的测量</a></li><li><a href="https://mhcc.pressbooks.pub/app/uploads/sites/33/2021/09/4.15-Drawing-mandibular-1st-molar.pdf#page=4" target="_blank" rel="noopener">牙冠与牙根参考尺寸 · 第 4 页</a></li>
<li><a href="https://downloads.lww.com/wolterskluwer_vitalstream_com/sample-content/9781608317462_Scheid/samples/Chapter05.pdf#page=15" target="_blank" rel="noopener">Woelfel’s Dental Anatomy · 第 5 章</a></li>
<li><a href="https://pubmed.ncbi.nlm.nih.gov/29681478/" target="_blank" rel="noopener">近中根根尖孔的位置与偏移</a></li>
<li><a href="https://pubmed.ncbi.nlm.nih.gov/36057963/" target="_blank" rel="noopener">远中根的孔径与形态</a></li></ul></dialog>
<template id="pauseI">{{Pause}}</template><template id="playI">{{Play}}</template><template id="inI">{{CornersIn}}</template><template id="outI">{{CornersOut}}</template>
<script id="data" type="application/octet-stream">__DATA__</script>
<script>__SCRIPT__</script>
</body></html>
