# 🐟 大肥鱼开源语音模型包 (DaFeiYu Voice Model — Girl Edition)

一套开箱即用、零代码上手的大肥鱼开源声音模型包，包含 **日常软萌说话（IndexTTS-2.5 参考母带）** 与 **纯血全音域 AI 翻唱（RVC v2 少女版 v8）**。

---

## 🎧 效果试听（先听为快！）

> 💡 GitHub 网页不支持在 Markdown 里直接嵌播放器，**点击下方链接即可跳转到 GitHub 音频预览页直接播放或下载试听**（唱歌试听均为无伴奏纯干声，最直观展示模型纯净度）：

| 序号 | 效果类型 | 试听内容 | 点击试听 |
| :---: | :--- | :--- | :---: |
| 1 | 💬 **日常说话（IndexTTS-2.5 音色/情绪解耦）** | 撒娇哄主人长句（~17s） | [▶️ 试听 01_speak_chat_demo.mp3](demos/01_speak_chat_demo.mp3) |
| 2 | 💬 **日常说话（IndexTTS-2.5 音色/情绪解耦）** | 满血大肥鱼俏皮自夸（~15s） | [▶️ 试听 02_speak_brag_demo.mp3](demos/02_speak_brag_demo.mp3) |
| 3 | 🎵 **无伴奏干声清唱（RVC v2 纯血少女版 v8）** | 《雨爱》35s 纯干声（无伴奏 · 0 混响） | [▶️ 试听 03_sing_yuai_dry.mp3](demos/03_sing_yuai_dry.mp3) |
| 4 | 🎵 **无伴奏干声清唱（RVC v2 纯血少女版 v8）** | 《起风了》35s 纯干声（低音无电音 · 0 混响） | [▶️ 试听 04_sing_qifengle_dry.mp3](demos/04_sing_qifengle_dry.mp3) |
| 5 | 🎵 **无伴奏干声清唱（RVC v2 纯血少女版 v8）** | 《暖暖》35s 纯干声（软萌甜歌 · 0 混响） | [▶️ 试听 05_sing_nuannuan_dry.mp3](demos/05_sing_nuannuan_dry.mp3) |

---

## ⚡ 30 秒看懂你需要用哪部分

本仓库只放**最精简的声音模型与参考音频**，配合对应免费开源软件的图形界面就能直接用，**不用写任何代码、按需二选一即可**：

- **只想让大肥鱼“打字说话”** → 用 `speaking_indextts/` + **[IndexTTS-2.5](https://github.com/index-tts/index-tts)**（看下方「一、说话教程」）。
- **只想让大肥鱼“翻唱歌曲”** → 用 `singing_rvc_v2_girl/` + **[Applio (RVC v2)](https://github.com/IAHispano/Applio)**（看下方「二、唱歌教程」）。

> 💻 **硬件要求**：推荐 NVIDIA 显卡（RTX 3060 / 4060 / 4070 及以上）。说话约占 `5.1 GB` 显存，唱歌约占 `1.5 GB` 显存。

---

## 📦 仓库文件清单（纯模型包，总计 ~122 MB）

| 目录 / 文件 | 大小 | 用途 |
| :--- | :---: | :--- |
| `demos/` | ~2.3 MB | 5 条说话与无伴奏清唱真实生成效果试听（MP3） |
| `speaking_indextts/dafeiyu_ref_merged.wav` | 0.49 MB | **说话主音色母带**（10.7s，锁死圆润软萌少女音色） |
| `speaking_indextts/dafeiyu_emo_lively.wav` | 0.65 MB | **说话语气驱动母带**（14.16s，注入元气俏皮与灵动语速） |
| `singing_rvc_v2_girl/my_dafeiyu_v8_pure_balanced_50e_2050s.pth` | 52.63 MB | **唱歌纯血全音域少女版 RVC v2 权重**（v8_50e，100% 纯血大肥鱼语料，覆盖 `180–600 Hz` 低音无电音 + 高音清甜，40kHz / HiFi-GAN / RMVPE / ContentVec） |
| `singing_rvc_v2_girl/my_dafeiyu_v8_pure_balanced.index` | 66.28 MB | **唱歌纯血全音域少女版 FAISS 检索索引** |

---

## 💬 一、零代码教程：让大肥鱼“说话”（IndexTTS-2.5）

日常说话采用 **双参考音色/情绪解耦**，不需要任何训练：

1. **下载运行软件**：前往 Bilibili 官方开源项目 **[IndexTTS-2.5](https://github.com/index-tts/index-tts)** 安装（或在 B 站搜 `IndexTTS-2.5 一键整合包`，解压后双击启动器打开网页界面）；
2. **下载本仓库**：点击页面右上角 **`<> Code` → `Download ZIP`** 并解压到**纯英文路径**（如 `D:\DaFeiYu-Voice-Model`）；
3. **拖入两个参考音频**：
   - 在 WebUI 的 **Speaker Audio（音色参考）** 框里，拖入 `speaking_indextts/dafeiyu_ref_merged.wav`；
   - 勾选开启 **Emotion Audio（情绪参考）**，拖入 `speaking_indextts/dafeiyu_emo_lively.wav`，把 **Emotion Alpha（情绪强度）拉到 `0.65`**；
     > 💡 如果更喜欢偏慢、纯软糯撒娇风，可以不开启 Emotion Audio（或把 Alpha 调低到 `0.0 ~ 0.3`）。
4. 语言选 `zh`，输入想让大肥鱼说的话，点 **Generate（生成）** 即可！

---

## 🎵 二、零代码教程：让大肥鱼“翻唱歌曲”（RVC v2 少女版）

本模型采用标准 **RVC v2 (40k / HiFi-GAN / ContentVec / RMVPE)** 架构，兼容 **Applio** 及各类 RVC v2 整合包。

### 第 1 步：准备两款免费开源小工具（纯鼠标操作）
1. **分人声伴奏**：**[Ultimate Vocal Remover 5 (UVR5)](https://github.com/Anjok07/ultimatevocalremovergui/releases)**
2. **AI 换声**：**[Applio](https://github.com/IAHispano/Applio/releases)**（Windows 解压后运行 `run-install.bat`，再双击 `run-applio.bat` 自动打开网页界面）

### 第 2 步：把原曲拆成“纯人声”和“伴奏”
打开 UVR5 → 拖入原曲 MP3 → 模型选 `MDX-Net` 或 `Demucs`（Vocals Only）→ 点 Start Processing，得到 `人声.wav` 和 `伴奏.wav`。
> 💡 如果原唱人声混响较重，可在 UVR5 里再过一遍去混响（Dereverb），换声会更贴耳干净。

### 第 3 步：放进大肥鱼模型并一键换声
1. 在 Applio 的 `logs/` 目录下新建英文文件夹 `my_dafeiyu_v8_pure_balanced`；
2. 把本仓库 `singing_rvc_v2_girl/` 里的 **`.pth` 和 `.index` 两个文件** 复制进去；
   > ⚠️ **注意**：模型路径和歌曲路径都**不要包含中文**，否则 Windows 下加载 `.index` 容易报错。
3. 打开 Applio 网页顶栏 **Inference（推理）** → 点刷新 → 选中 `my_dafeiyu_v8_pure_balanced_50e_2050s.pth` 和 `my_dafeiyu_v8_pure_balanced.index`；
4. 上传第 2 步分出的 **纯人声干声**，按以下推荐参数填好，点 **Convert（转换）**：

| 界面参数 | 推荐值 | 说明 |
| :--- | :---: | :--- |
| **Pitch Extraction（音高算法）** | **`rmvpe`** | 唱功最稳、不跑调 |
| **Search Feature Ratio（Index Rate）** | **`0.60`**（柔和选 `0.50`，更浓选 `0.70`） | 兼顾纯血少女音色还原与顺滑吐字 |
| **Protect Voiceless Consonants（辅音保护）** | **`0.45`** | 防止 `d/t/b/p` 等字头爆破啪声 |
| **Volume Envelope（响度包络）** | **`0.50`** | 贴合原唱轻重起伏 |
| **Pitch（升降调 / 半音）** | 女声原调：**`0`**<br>低沉男声：**`+10 ~ +12`** | 女声歌直接原调 `0` 即可，无需改动伴奏音调 |

### 第 4 步：直接干混导出成品
用**剪映 / Audacity / 任意音频剪辑软件**，把第 3 步导出的大肥鱼干声和第 2 步的纯伴奏放到两条音轨对齐，把人声音量调到与伴奏舒服平衡，**直接干混导出**就非常好听（不需要额外叠重混响，干混最清脆贴耳）。

---

## ❓ 新手常见问题

1. **报错打不开 `.index` 文件**：99% 是路径带了中文或空格，把模型和音频移到纯英文路径（如 `D:\rvc_work\`）即可。
2. **个别句尾出现轻微电音或发颤**：通常是原唱人声里**混响太重**或**自带双声部和声叠唱**（RVC 是单音轨模型，同时输入两个音高会产生拍频失真）。用 UVR5 先做一次去混响 / 去和声再换声即可大幅改善。
3. **显存不够 / 运行很慢**：IndexTTS-2.5 请务必开启 **FP16 / BF16** 且关闭 `use_qwen_emo`（可省 ~1.3 GB 显存）；RVC 推理仅需 ~1.5 GB 显存。
4. **唱男声歌声音怪怪的**：男声一定要把 **Pitch 升调到 `+10` 或 `+12`（升一个八度）**，不要填 `0`。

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
- **底层开源致谢**：[IndexTTS-2.5](https://github.com/index-tts/index-tts)、[Applio / RVC v2](https://github.com/IAHispano/Applio)、[UVR5](https://github.com/Anjok07/ultimatevocalremovergui)。
