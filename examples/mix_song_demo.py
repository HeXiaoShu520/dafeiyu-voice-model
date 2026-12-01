# coding: utf-8
"""将 RVC 转换后的大肥鱼干声与伴奏极净融合混音（带软件防喷罩 + 自适应响度对齐）。

依赖：pip install soundfile numpy scipy librosa pedalboard（系统需有 ffmpeg）

用法：
  python examples/mix_song_demo.py <rvc干声.wav> <伴奏.wav> <输出成品.mp3> [可选:原唱人声.wav] [preset:crystal|dreamy|dry]
"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

from vocal_mixer import mix_vocal_with_bgm_adaptive  # noqa: E402


def main() -> None:
    if len(sys.argv) < 4:
        print(
            "用法：python examples/mix_song_demo.py <rvc干声.wav> <伴奏.wav> <输出成品.mp3> "
            "[可选:原唱人声.wav] [crystal|dreamy|dry]"
        )
        sys.exit(1)

    rvc_vocal = Path(sys.argv[1])
    bgm = Path(sys.argv[2])
    out_mp3 = Path(sys.argv[3])
    orig_vocal = Path(sys.argv[4]) if len(sys.argv) >= 5 and sys.argv[4] else None
    preset = sys.argv[5] if len(sys.argv) >= 6 else "crystal"

    mix_vocal_with_bgm_adaptive(
        rvc_vocal_wav=rvc_vocal,
        bgm_wav=bgm,
        out_mp3=out_mp3,
        orig_vocal_wav=orig_vocal,
        preset=preset,
        vocal_offset_db=-0.3,
        bitrate="256k",
    )
    print(f"混音导出完成：{out_mp3} (preset={preset})")


if __name__ == "__main__":
    main()
