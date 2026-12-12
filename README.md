<img src="images/signature.png" width="226" alt="Dentist enamel">

# 右下第一恒磨牙 · FDI 46

[**在线旋转与横切**](https://dentist-enamel-fdi46.netlify.app/)　 ·　[GitHub Pages 备用站](https://xiaosong2023.github.io/dentist-enamel-fdi46/)　 ·　[离线 HTML](https://xiaosong2023.github.io/dentist-enamel-fdi46/downloads/Dentist-enamel-HTML.zip)　 ·　[图解与文献](https://xiaosong2023.github.io/dentist-enamel-fdi46/docs/Dentist-enamel-FDI46.pdf)　 ·　[小红书版本](xiaohongshu/README.md)

从五个牙尖沿髓角进入髓室，沿近中根追踪两条主根管怎样汇合、再分开。远中根提供两种构型，可在相同高度逐层比较。

![牙体与髓腔透视，浅色牙体内显示红色主根管与峡部](images/viewer.png)

## 观察路线

1. **牙体外形**　选择「牙体」，按 5 切到咬合面，按 L 查看牙尖、窝沟及嵴。按 8 观察三个主根尖孔。
2. **髓腔透视**　选择「透视」或「髓腔」。可独立调整内外两层的透明度，切换两种远中根形态。空格播放，勾选「跟随动画」可恢复自动渐变。
3. **横断面对照**　按 C，在「管口下方」「峡部」「汇合段」「再分支」间移动。注意近中两管间的细桥，观察它与共用主干的差别。上方为颊侧，左边为近中。

| 部位 | 由髓室至根尖的主干走向 | 主根尖孔 |
| --- | --- | --- |
| 近中根 | 2-1-2，伴有峡部、鳍状延伸和管间交通支 | 两个 |
| 远中根 A | 1-2-1，单管口在中段分为两支 | 一个 |
| 远中根 B | 2-1，两个管口最后汇合 | 一个 |

![峡部横断面与切面定位](images/section.png)

## 观看与下载

| 内容 | 文件与说明 |
| --- | --- |
| 46 秒完整 Blender 界面录制 | [观看 MP4](https://xiaosong2023.github.io/dentist-enamel-fdi46/downloads/Dentist-enamel-Blender-46s.mp4)　2560 × 1494，30 fps，保留工具栏和时间轴 |
| 60 秒建模短片 · 配乐版 | [观看 MP4](https://xiaosong2023.github.io/dentist-enamel-fdi46/downloads/Dentist-enamel-FDI46.mp4)　[Netlify 观看](https://dentist-enamel-fdi46.netlify.app/downloads/Dentist-enamel-FDI46.mp4)　完整录屏后，00:46 快速展示五组建模要点，00:53 列出 12 条参考文献。60 秒版配有原创音乐《折光》，46 秒版保留无声录屏 |
| 制作依据 | [13 页图解](https://xiaosong2023.github.io/dentist-enamel-fdi46/docs/atlas.html)　·　[逐项测量、颜色、光学与参考文献](docs/measurements.md) |
| Blender 5.1 | [外形工程](models/FDI46-Matte.blend)　·　[带髓腔和内壁的双场景工程](models/FDI46-Endo.blend) |
| 小红书小工具 | [实时 3D 包](https://xiaosong2023.github.io/dentist-enamel-fdi46/downloads/FDI46-XHS-MiniTool.zip)　·　[手机浏览器预览](https://xiaosong2023.github.io/dentist-enamel-fdi46/xiaohongshu/MiniTool/) |
| 小红书原生小程序 | [轻量图谱项目](https://xiaosong2023.github.io/dentist-enamel-fdi46/downloads/FDI46-XHS-MiniProgram.zip)　·　[导入、校验与发布说明](xiaohongshu/README.md) |
| 全部项目资产 | [下载仓库 ZIP](https://github.com/XiaoSong2023/dentist-enamel-fdi46/archive/refs/heads/main.zip) |

离线浏览只需把 HTML 压缩包解压后双击网页。使用支持 WebGL 2 的浏览器。Blender 工程请选择材质预览，顶部场景菜单切换 A 与 B，小键盘 0 切换环视相机。单纯外形版的根尖孔只有短段，髓腔版才有贯通的管壁和独立红色铸型。红色表示髓腔占据的空间，未逐条模拟神经、血管或显微组织。

## 建模与复核

项目按解剖资料和原牙根外形进行参数化建模。文献所述尺寸、最终网格读数与视觉设置分开记录。本例组合较复杂的变异，未使用患者影像，不能用于诊疗或制作修复体。分型背景见 [显微 CT 系统综述](https://doi.org/10.1186/s12903-023-03036-5) 和 [近中根管研究](https://doi.org/10.5624/isd.20210038)。

- [模型脚本与网页源码](src) 可单独重建 HTML，已有数据嵌入仓库根目录的 `index.html`。进入 `src`，安装 Node.js 依赖后执行 `npm run pack`。
- 完整重建使用 Python 3.12、NumPy 和 Blender 5.1。在独立工作副本的 `src` 目录依次运行下列命令。生成的工程位于上一级，原始归档位于 `models` 中。发布新的工程前请自行核对保存路径和文件元数据。

```sh
python mesh.py 0.049 8
python lumen.py casts
python wall.py
python dimensions.py
python serial.py
blender --factory-startup -b --python-exit-code 1 -P finish.py
blender --factory-startup -b --python-exit-code 1 -P finish_endo.py
npm install
npm run pack
```

网页包含 Three.js、fflate 和 Phosphor 图标的许可说明。署名 **Dentist enamel**。模型、代码和图文整理有 AI 辅助。
