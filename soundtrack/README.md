# 折光 · Refraction

Dentist enamel 为 FDI 46 短片制作的 60 秒器乐配乐。音乐按画面转动和停留时长写作，00:46 进入五组短句，00:53 转到两页文献，00:57.87 在签名处收束。全曲使用数学合成的琴弦、琴槌、玻璃泛音和弦乐声部，无外部采样。

## 重建音轨

使用 Python 3.12、NumPy 2.3.5 与 SciPy 1.17.1，在本目录运行下列命令。输出为 48 kHz 双声道。合成和母带处理可能因版本产生细微差异。

```sh
python -m pip install numpy==2.3.5 scipy==1.17.1
python score.py
ffmpeg -i rough.wav -af "equalizer=f=238:t=q:w=1:g=-1.05,equalizer=f=1780:t=q:w=0.8:g=-0.65,volume=-1.9dB,aresample=48000:osf=s32:dither_method=triangular" -c:a pcm_s24le -metadata "artist=Dentist enamel" -metadata "title=折光" Refraction.wav
```
