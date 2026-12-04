# 🐟 大肥鱼开源语音模型包 (DaFeiYu Voice Model — Girl Edition)

一套可直接用于 **日常软萌对话（IndexTTS-2.5）** 与 **高纯净 AI 翻唱（RVC v2 少女版）** 的大肥鱼开源声音模型包，附带软件防喷罩与录音棚级极净融合混音脚本，零代码也能上手。

---

## 🎧 效果试听（先听为快！）

> 💡 GitHub 网页不支持在 Markdown 里直接嵌播放器，**点击下方链接即可跳转到 GitHub 音频预览页直接播放或下载试听**（唱歌试听均为无伴奏纯干声，最直观展示模型纯净度）：

| 序号 | 效果类型 | 试听内容 | 点击试听 |
| :---: | :--- | :--- | :---: |
| 1 | 💬 **日常说话（IndexTTS-2.5 音色/情绪解耦）** | 撒娇哄主人长句（~17s） | [▶️ 试听 01_speak_chat_demo.mp3](demos/01_speak_chat_demo.mp3) |
| 2 | 💬 **日常说话（IndexTTS-2.5 音色/情绪解耦）** | 满血大肥鱼俏皮自夸（~15s） | [▶️ 试听 02_speak_brag_demo.mp3](demos/02_speak_brag_demo.mp3) |
| 3 | 🎵 **无伴奏干声清唱（RVC v2 纯血全音域少女版 v8）** | 《雨爱》35s 纯干声（无伴奏 · 0 混响 · `idx=0.60`） | [▶️ 试听 03_sing_yuai_dry.mp3](demos/03_sing_yuai_dry.mp3) |
| 4 | 🎵 **无伴奏干声清唱（RVC v2 纯血全音域少女版 v8）** | 《起风了》35s 纯干声（去混响输入 · 低音无电音 · 0 混响） | [▶️ 试听 04_sing_qifengle_dry.mp3](demos/04_sing_qifengle_dry.mp3) |
| 5 | 🎵 **无伴奏干声清唱（RVC v2 纯血全音域少女版 v8）** | 《暖暖》35s 纯干声（软萌甜歌 · 0 混响） | [▶️ 试听 05_sing_nuannuan_dry.mp3](demos/05_sing_nuannuan_dry.mp3) |

---

## ⚡ 30 秒看懂你需要用哪部分（纯小白分流指南）

本仓库提供的是 **声音模型文件**，需要放进对应的免费开源“播放器/合成器软件”里运行。**不用两个都装，按你的需求二选一即可：**

- **只想让大肥鱼“打字说话”** → 只需下载本仓库的 `speaking_indextts/`，配合 **[IndexTTS-2.5](https://github.com/index-tts/index-tts)** 使用（看下方「一、说话保姆教程」）。
- **只想让大肥鱼“翻唱歌曲”** → 只需下载本仓库的 `singing_rvc_v2_girl/`，配合 **[Applio (RVC v2)](https://github.com/IAHispano/Applio)** 使用（看下方「二、唱歌保姆教程」）。

> 💻 **硬件要求**：推荐 NVIDIA 显卡（RTX 3060 / 4060 / 4070 及以上）。说话约占 `5.1 GB` 显存，唱歌约占 `1.5 GB` 显存。

---

## 📦 仓库文件清单（总计 ~122 MB，全文件 < 100 MB 免 LFS 直下）

| 目录 / 文件 | 大小 | 用途 |
| :--- | :---: | :--- |
| `demos/` | ~2.3 MB | 5 条说话与无伴奏清唱真实生成效果试听（MP3） |
| `speaking_indextts/dafeiyu_ref_merged.wav` | 0.49 MB | **说话主音色母带**（10.7s，`F0 ≈ 416 Hz`，锁死圆润软萌少女音色） |
| `speaking_indextts/dafeiyu_emo_lively.wav` | 0.65 MB | **说话语气驱动母带**（14.16s，注入元气俏皮与灵动语速） |
| `singing_rvc_v2_girl/my_dafeiyu_v8_pure_balanced_50e_2050s.pth` | 52.63 MB | **唱歌纯血全音域少女版 RVC v2 权重**（v8_50e，100% 纯血大肥鱼语料 `80/9/11` 平衡配比，覆盖 `180–600 Hz` 低音无电音 + 高音清甜，40kHz / HiFi-GAN / RMVPE / ContentVec） |
| `singing_rvc_v2_girl/my_dafeiyu_v8_pure_balanced.index` | 66.28 MB | **唱歌纯血全音域少女版 FAISS 检索索引**（22,000 聚类中心，高保真且检索更快） |
| `tools/vocal_mixer.py` | 7.6 KB | 软件防喷罩（消 `d/t/b/p` 爆破啪声）+ 自适应响度 + 混音脚本（默认 `dry` 纯干直混，可选 `crystal` / `dreamy`） |
| `examples/speak_demo.py` | 1.5 KB | IndexTTS-2.5 双参考说话 Python 示例 |
| `examples/mix_song_demo.py` | 1.3 KB | RVC 干声 + 伴奏极净融合混音一键脚本 |

---

## 💬 一、保姆级教程：怎么让大肥鱼“说话”？（IndexTTS-2.5）

日常说话采用 **双参考音色/情绪解耦**（原 10.7s 锁死软萌少女音色 + 14.16s 注入元气灵动语气），**不需要任何训练**。

### 方式 A：图形界面 WebUI（零代码，推荐小白）
1. **安装运行软件**：前往 Bilibili 官方开源项目 **[IndexTTS-2.5](https://github.com/index-tts/index-tts)**，按页面指引安装（或在 B 站搜 `IndexTTS-2.5 一键整合包` 解压后双击启动器打开网页界面）；
2. **下载本仓库**：点击本页面右上角绿色按钮 **`<> Code` → `Download ZIP`** 并解压到**纯英文路径**（如 `D:\DaFeiYu-Voice-Model`）；
3. **拖入两个参考音频**：
   - 在 WebUI 的 **Speaker Audio（音色参考）** 框里，拖入 `speaking_indextts/dafeiyu_ref_merged.wav`；
   - 勾选开启 **Emotion Audio（情绪参考）**，拖入 `speaking_indextts/dafeiyu_emo_lively.wav`，把 **Emotion Alpha（情绪强度）拉到 `0.65`**；
     > 💡 如果你更喜欢偏慢、纯软糯撒娇风，可以不开启 Emotion Audio（或把 Alpha 调低到 `0.0 ~ 0.3`）。
4. 语言选 `zh`，在文本框里输入你想让大肥鱼说的话，点 **Generate（生成）** 即可！

### 方式 B：Python 代码调用（给开发者）
修改 [examples/speak_demo.py](examples/speak_demo.py) 顶部的 `INDEXTTS_REPO_DIR` 为你本机的 IndexTTS-2.5 目录后运行：
```bash
python examples/speak_demo.py
```

---

## 🎵 二、保姆级教程：怎么让大肥鱼“翻唱任意歌曲”？（RVC v2 少女版）

本模型采用标准 **RVC v2 (40k / HiFi-GAN / ContentVec / RMVPE)** 架构，兼容 **Applio** 及各类 RVC v2 整合包。

### 第 1 步：准备两款免费小工具（Windows 纯鼠标版）
1. **分人声伴奏工具**：下载免费开源软件 **[Ultimate Vocal Remover 5 (UVR5)](https://github.com/Anjok07/ultimatevocalremovergui/releases)**（或使用命令行 `Demucs`）。
2. **AI 换声工具**：下载免费开源软件 **[Applio](https://github.com/IAHispano/Applio/releases)**（Windows 直接运行 `run-install.bat` 安装，再双击 `run-applio.bat` 即可自动弹出网页操作界面）。

### 第 2 步：把想翻唱的原曲拆成“人声”和“伴奏”
- **小白鼠标法（UVR5）**：打开 UVR5 → 拖入任意 MP3 原曲 → 模型选 `MDX-Net` 或 `Demucs`（Vocals Only）→ 点 Start Processing，得到 `人声.wav` 和 `伴奏.wav`。
- **命令行法（Demucs）**：
  ```bash
  python -m demucs --two-stems=vocals -n htdemucs 你的原曲.mp3
  ```

### 第 3 步：把大肥鱼模型放进 Applio 并一键换声
1. 打开 Applio 目录下的 `logs/` 文件夹，新建一个英文文件夹 `my_dafeiyu_v8_pure_balanced`；
2. 把本仓库 `singing_rvc_v2_girl/` 里的 **`.pth` 和 `.index` 两个文件** 复制进 `Applio/logs/my_dafeiyu_v8_pure_balanced/`；
   > ⚠️ **重要**：模型路径和待转换音频路径中**不要包含中文**，否则 Windows 下的 FAISS 索引库会报错。
3. 在 Applio 网页顶栏点 **Inference（推理）** → 点一下刷新按钮 → 选中 `my_dafeiyu_v8_pure_balanced_50e_2050s.pth` 和 `my_dafeiyu_v8_pure_balanced.index`；
4. 上传第 2 步分出来的 **纯人声干声**，按下方 **实测黄金参数** 填好后点 **Convert（转换）**：

| 界面参数 | 推荐值 | 为什么要这样填 |
| :--- | :---: | :--- |
| **Pitch Extraction（音高算法）** | **`rmvpe`** | 唱功最稳、不跑调 |
| **Search Feature Ratio（Index Rate）** | **`0.60`**（柔和取 `0.50`，更浓取 `0.70`） | 兼顾纯血大肥鱼少女音色还原与全音域顺滑吐字 |
| **Protect Voiceless Consonants（辅音保护）** | **`0.45`** | **必调！** 防止唱到 `d/t/b/p`（如 `dai/dao`）时出现喇叭爆破“啪”声 |
| **Volume Envelope（响度包络）** | **`0.50`** | 贴合原唱轻重起伏 |
| **Pitch（升降调 / 半音）** | 女声原调：**`0`**（低音区已覆盖无需硬升调）<br>低沉男声：**`+10 ~ +12`** | 纯血 `v8` 已补齐 `180–250 Hz` 低音区，女声歌直接原调 `0` 即可 |

### 第 4 步：把转换后的大肥鱼干声跟原伴奏合在一起
- **最简单法（剪映 / Audacity）**：把第 3 步导出的大肥鱼干声和第 2 步的纯伴奏拖进剪映两条音轨对齐，把人声音量调到与伴奏平衡，直接干混导出即可。
- **进阶防爆破自动混音法（推荐，0.4 秒全自动）**：运行本仓库自带的混音脚本，自动软件防喷罩 + 自适应对齐原唱音量 + 防削波（默认 `dry` 纯干直混 0 混响，如需空间感可切 `crystal` 或 `dreamy`）：
  ```bash
  pip install soundfile numpy scipy librosa pedalboard
  python examples/mix_song_demo.py 大肥鱼干声.wav 伴奏.wav 大肥鱼成品.mp3 原唱人声.wav dry
  ```
  支持 3 档预设：`dry`（纯干直混 0 混响，默认推荐）/ `crystal`（极净避让混响）/ `dreamy`（柔和梦幻，适合古风钢琴慢歌）。

---

## ❓ 新手最常遇到的 6 个坑

1. **报错打不开 `.index` 文件**：99% 是路径带了中文或空格，把模型和音频挪到纯英文路径（如 `D:\rvc_work\`）即可解决。
2. **转换后个别尾音出现电音 / 扭曲**：通常不是模型问题，而是原唱干声里**混响太重**或**自带双声部叠唱和声**（RVC 是单音轨声码器，同时输入两个音高必然拍频失真）。建议在 UVR5 里先用 **Dereverb / Mel-Band Roformer 去混响** + **去和声（Karaoke）** 抽出纯净单人声主唱，再送进 RVC，最后用 `vocal_mixer.py` 补回细腻混响。
3. **显存不够 / 运行很慢**：IndexTTS-2.5 请务必开启 **FP16 / BF16** 且关闭 `use_qwen_emo`（省 1.3 GB 显存）；RVC 推理仅需 ~1.5 GB 显存。
4. **唱男声歌声音怪怪的**：男声一定要把 **Pitch 升调到 `+10` 或 `+12`（升一个八度）**，不能填 `0`。
5. **为什么不拿 RVC 直接做日常说话？**：RVC 只换音色不换说话节奏，拿普通 TTS 转 RVC 会保留播音腔；日常聊天请用本仓库的 **IndexTTS-2.5 双参考母带**。
6. **混音脚本提示找不到 `ffmpeg`**：Windows 在终端运行 `winget install Gyan.FFmpeg` 后重启终端即可。

---

## 🙏 授权与声明

- **角色声音原创作授权**：本项目已征得原作者同意，以开源形式发布供学习与个人娱乐交流。
  - **B 站原作者**：[这个刀子真甜](https://space.bilibili.com/23315338)
  - **参考音频来源**：
    - [《大肥鱼怎么养了一堆小鱼》](https://www.bilibili.com/video/BV1nj4t6JER2)
    - [《大肥鱼蒸馏了》](https://www.bilibili.com/video/BV1gA1SzWEus)
    - [《大肥鱼冬天想给用户暖被窝~》](https://www.bilibili.com/video/BV1h81nzGEGv)
    - [《大肥鱼：你见过我的用户吗？》](https://www.bilibili.com/video/BV1fVWU6cEPD)
    - [《大肥鱼咬人了》](https://www.bilibili.com/video/BV1scxQ69Edi)
    - [《完了，用户魔了！》](https://www.bilibili.com/video/BV1udav6eE77)
- **使用规范**：请勿将本模型用于未经授权的商业牟利、冒充真人、造谣诽谤或任何违法违规用途；发布 AI 翻唱或二创视频时请遵守平台规范，主动标注 **AI 生成 / AI 翻唱** 并注明原曲及原作者出处。
- **底层开源致谢**：[IndexTTS-2.5](https://github.com/index-tts/index-tts)、[Applio / RVC v2](https://github.com/IAHispano/Applio)、[UVR5](https://github.com/Anjok07/ultimatevocalremovergui)、[Demucs](https://github.com/facebookresearch/demucs)、[Pedalboard](https://github.com/spotify/pedalboard)。
