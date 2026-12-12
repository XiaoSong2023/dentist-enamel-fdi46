# 小红书版本　·　Dentist enamel

请选择与你看到的入口相符的包。两份 ZIP 里分别以小工具文件和原生项目文件为根目录，不要把整个 GitHub 仓库当作上传包。

## 小工具入口

[下载 MiniTool ZIP](https://xiaosong2023.github.io/dentist-enamel-fdi46/downloads/FDI46-XHS-MiniTool.zip)　·　[浏览器预览](https://xiaosong2023.github.io/dentist-enamel-fdi46/xiaohongshu/MiniTool/)

这个版本最接近完整网页。将主模型和两种根管的网格简化为适合移动端的版本，用 Three.js 处理位置和几何，用本地 WebGL 绘制。程序保留自由旋转、缩放、材质、淡入淡出、七个横断面预设、连续移动切面与两种远中根构型。没有 WebGL 时使用预渲染图谱，保留分层与角度切换。脚本和数据均在包内，不依赖外部 CDN、登录或患者数据。

1. 进入创作页的「小工具」上传入口，查看「第一步」显示的当前改写与校验要求。按[小工具官方能力清单](https://miniapp-sandbox.xiaohongshu.com/minitool/doc)，手动上传要使用当前入口提供的改写指令进行版本校验。
2. 完成当前校验后在 ZIP 上传步骤提交相应产物。入口文件应在压缩包根目录，文件名为 `index.html`。仓库中的 1.0.0 版已完成本地审计和扫码预览确认。审核和上线状态请以平台为准。
3. 用真机检查模型载入、横断面、动画、手势和返回。平台审核结果由小红书决定。

## 原生小程序入口

[下载 MiniProgram ZIP](https://xiaosong2023.github.io/dentist-enamel-fdi46/downloads/FDI46-XHS-MiniProgram.zip)

解压后在小红书开发者工具中导入包含 `app.json`、`project.config.json` 和 `pages` 的文件夹，使用自己的小程序 AppID，预览、上传，随后按平台流程提交审核。包中未写任何 AppID、密钥或账户凭据。参阅[代码构成](https://miniapp.xiaohongshu.com/doc/DC451266)和[小程序协同工作和发布](https://miniapp.xiaohongshu.com/doc/DC980658)。

原生版本为低体积预渲染图谱。可左右滑动浏览 24 个环视角度，选择咬合面、根尖与分叉三个额外视角，控制透明度，切换两种根管，查看每种构型的七层横断面。横断面与角度都是离散的。若需实时任意角度和连续切面，请用小工具版或完整 HTML。项目文件约 1.35 MB，按[官方包体说明](https://miniapp.xiaohongshu.com/doc/DC052083)控制体积。

## 检查范围与重建

小工具版在 Chromium 中检查主画面、分层、两种远中根、七层横断面及 WebGL 不可用时的回退图谱。原生项目检查代码语法、JSON、触控处理、角度和切片资源映射。小工具 ZIP 采用 ES2017 与 Chrome 61 双构建目标。已在小红书扫码确认预览。原生图谱项目另行导入，未提交。

准备 Node.js 依赖后，在本目录运行 `npm install`、`npm run build`，可从仓库顶层 HTML 数据重建移动版网格和小工具脚本。`build` 包含移动端绘制、简化和预渲染脚本，已渲染的图谱位于两个项目各自的 assets 中。用于发布的包只需要对应目录里的运行文件。
