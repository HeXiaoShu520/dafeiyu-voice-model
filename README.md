# 🐟 大肥鱼开源语音模型包 (DaFeiYu Voice Model — Girl Edition)

一套可直接用于 **日常软萌对话（IndexTTS-2.5）** 与 **高纯净 AI 翻唱（RVC v2 少女版）** 的大肥鱼开源声音模型包，附带防爆破与录音棚级极净融合混音脚本，开箱即用。

---

## 📦 仓库内容一览（总计 ~98.6 MB）

| 目录 / 文件 | 大小 | 用途 |
| :--- | :---: | :--- |
| `speaking_indextts/dafeiyu_ref_merged.wav` | 0.49 MB | **说话主音色母带**（10.7s，`F0 ≈ 416 Hz`，锁死圆润软萌音色） |
| `speaking_indextts/dafeiyu_emo_lively.wav` | 0.65 MB | **说话语气驱动母带**（14.16s，注入元气俏皮与灵动语速，音色/情绪解耦） |
| `singing_rvc_v2_girl/my_dafeiyu_v2_80e_1440s.pth` | 52.62 MB | **唱歌少女版 RVC v2 权重**（40kHz / HiFi-GAN / RMVPE / ContentVec） |
| `singing_rvc_v2_girl/my_dafeiyu_v2.index` | 44.86 MB | **唱歌少女版 FAISS 检索索引** |
| `tools/vocal_mixer.py` | 7.6 KB | 软件防喷罩（消 `d/t/b/p` 爆破啪声）+ 自适应响度 + `crystal` 极净融合混音链 |
| `examples/speak_demo.py` | 1.5 KB | IndexTTS-2.5 双参考说话一键示例 |
| `examples/mix_song_demo.py` | 1.3 KB | RVC 翻唱干声 + 伴奏极净融合一键示例 |

---

## 💬 一、怎么用来“说话”？（IndexTTS-2.5）

日常对话**不需要任何训练**，直接使用开源的 [IndexTTS-2.5](https://github.com/index-tts/index-tts) 配合本仓库提供的 **双参考音频（音色/情绪解耦）** 即可获得最自然、最贴近大肥鱼的软萌元气声音。

### 方式 A：图形界面 WebUI（零代码，最简单）
1. 部署并启动官方 [IndexTTS-2.5](https://github.com/index-tts/index-tts) WebUI；
2. **Speaker Reference（音色参考）**：拖入 `speaking_indextts/dafeiyu_ref_merged.wav`；
3. **Emotion Reference（情绪参考）**：勾选启用并拖入 `speaking_indextts/dafeiyu_emo_lively.wav`，**Emotion Alpha 设为 `0.65`**；
   > 💡 如果想要更偏慢语速软糯撒娇感，可不填 Emotion Reference（或把 Alpha 调低到 `0.0 ~ 0.3`）。
4. 语言选 `zh`，输入任意中文文本点击生成即可。

### 方式 B：Python 代码调用
修改 [examples/speak_demo.py](examples/speak_demo.py) 顶部的本机 `INDEXTTS_REPO_DIR` 路径后直接运行：
```bash
python examples/speak_demo.py
```

---

## 🎵 二、怎么用来“唱歌翻唱”？（RVC v2 少女版）

本模型采用标准 **RVC v2 (40k / HiFi-GAN / ContentVec / RMVPE)** 架构，兼容 [Applio](https://github.com/IAHispano/Applio) 及任意 RVC v2 WebUI。

### 第 1 步：分离人声与伴奏
使用 UVR5 或 [Demucs](https://github.com/facebookresearch/demucs) 将原曲分成“人声干声 (`vocals.wav`)”和“纯伴奏 (`no_vocals.wav`)”：
```bash
python -m demucs --two-stems=vocals -n htdemucs 你的原曲.mp3
```

### 第 2 步：加载少女版 RVC 模型转换人声
1. 将 `singing_rvc_v2_girl/` 下的 `.pth` 和 `.index` 放入 Applio 的 `logs/my_dafeiyu_v2/` 目录（**路径中请勿包含中文，防止 Windows FAISS 报错**）；
2. 在 Inference（推理）界面选中模型与索引，填入以下 **实测黄金参数**：

| 参数项 | 推荐值 | 说明 |
| :--- | :---: | :--- |
| **F0 音高提取算法** | **`rmvpe`** | 唱功最稳、不跑调 |
| **Index Rate（索引占比）** | **`0.50`** | 兼顾软萌大肥鱼音色与自然咬字 |
| **Protect（辅音保护）** | **`0.45`** | 防止唱到 `d/t/b/p`（如 `dai/dao`）字头出现喇叭爆破“啪”声 |
| **Volume Envelope（响度包络）** | **`0.50`** | 贴合原唱强弱起伏 |
| **Pitch（变调半音）** | 女声/清唱 **`0`**<br>偏低女声 **`+2 ~ +3`**<br>低沉男声 **`+10 ~ +12`** | 按原唱性别和音域微调 |

### 第 3 步（强烈推荐）：极净融合混音（告别“人声浮在伴奏外”）
直接把 RVC 干声和伴奏简单叠加，常会出现人声发干、突兀比音乐高一截的问题。运行本仓库自带的极净融合混音脚本，0.4 秒即可获得录音棚级融合成品：

```bash
pip install soundfile numpy scipy librosa pedalboard
python examples/mix_song_demo.py rvc干声.wav no_vocals.wav 大肥鱼成品.mp3 vocals.wav crystal
```

支持 3 档混音预设（最后一个参数）：
- `crystal`（**默认推荐**）：软件防喷罩（5ms 爆破尖峰软吸收）+ 72% 侧链避让混响（唱歌时干爽清澈、字尾微浮空间感）+ 伴奏动态中频让位 + 自适应对齐原唱响度；
- `dreamy`：稍柔和梦幻，适合极简钢琴与古风慢歌；
- `dry`：纯干直混，仅做自适应响度平衡。

---

## ⚠️ 常见问题与避坑

1. **Windows 报 FAISS 读取索引失败**：请确保 `.index` 文件路径及待转换音频路径均为**纯英文/数字（无中文）**。
2. **为什么不用 RVC 做日常说话？**：RVC 只换音色不换韵律，拿普通 TTS 转 RVC 会保留播音腔；日常说话请直接用 `IndexTTS-2.5` + 本仓库的双参考母带。
3. **显存需求**：`IndexTTS-2.5` (BF16, `use_qwen_emo=False`) 约占 5.1 GB 显存；`RVC v2` 推理仅占 ~1.5 GB 显存，单卡 RTX 3060 / 4060 / 4070 均可流畅运行。

---

## 🙏 授权与声明

- **角色声音原创作授权**：本项目已征得原作者同意，以开源形式发布供学习与个人娱乐交流。
  - **B 站原作者**：[这个刀子真甜](https://space.bilibili.com/23315338)
  - **参考音频来源**：
    - [《大肥鱼怎么养了一堆小鱼》](https://www.bilibili.com/video/BV1nj4t6JER2)
    - [《大肥鱼蒸馏了》](https://www.bilibili.com/video/BV1gA1SzWEus)
- **使用规范**：请勿将本模型用于未经授权的商业牟利、冒充真人、造谣诽谤或任何违法违规用途；发布 AI 翻唱或二创视频时请遵守平台规范，主动标注 **AI 生成 / AI 翻唱** 并注明原曲及原作者出处。
- **底层开源致谢**：[IndexTTS-2.5](https://github.com/index-tts/index-tts)、[Applio / RVC v2](https://github.com/IAHispano/Applio)、[Demucs](https://github.com/facebookresearch/demucs)、[Pedalboard](https://github.com/spotify/pedalboard)。
