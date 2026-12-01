# coding: utf-8
"""IndexTTS-2.5 大肥鱼双参考（音色/情绪解耦）说话示例脚本。

用法：
  1. 激活你的 IndexTTS-2.5 虚拟环境
  2. 修改下方 INDEXTTS_REPO_DIR 与 MODEL_DIR 为本机路径
  3. 运行：python examples/speak_demo.py
"""

from __future__ import annotations

import sys
from pathlib import Path

# === 请修改为你本机的 IndexTTS-2.5 路径 ===
INDEXTTS_REPO_DIR = Path(r"D:\DaFeiYu_AI\index-tts")
MODEL_DIR = INDEXTTS_REPO_DIR / "checkpoints"

ROOT = Path(__file__).resolve().parents[1]
SPK_REF = ROOT / "speaking_indextts" / "dafeiyu_ref_merged.wav"   # 10.7s 软萌音色锁死
EMO_REF = ROOT / "speaking_indextts" / "dafeiyu_emo_lively.wav"   # 14.16s 元气语气驱动
OUT_WAV = ROOT / "out_dafeiyu_speak.wav"


def main() -> None:
    sys.path.insert(0, str(INDEXTTS_REPO_DIR))
    from indextts.infer_v2_5 import IndexTTS2

    engine = IndexTTS2(
        cfg_path=str(MODEL_DIR / "config.yaml"),
        model_dir=str(MODEL_DIR),
        use_bf16=True,        # RTX 30/40/50 显卡推荐 BF16
        use_qwen_emo=False,   # 不加载 0.6B 情感分类器，省 ~1.3GB 显存
    )

    text = "主人主人，你今天忙了一整天肯定累坏啦！快让我坐在你的桌面角落里，给你吐一串亮晶晶的小泡泡，陪你聊聊天吧！"

    engine.infer(
        spk_audio_prompt=str(SPK_REF),
        emo_audio_prompt=str(EMO_REF),
        emo_alpha=0.65,       # 0.0 = 纯软萌慢语速；0.65 = 软萌音色 + 元气俏皮（推荐）
        text=text,
        output_path=str(OUT_WAV),
        lang="zh",
        verbose=False,
    )
    print(f"生成完成：{OUT_WAV}")


if __name__ == "__main__":
    main()
