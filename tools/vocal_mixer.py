# coding: utf-8
"""录音棚级人声极净融合与自适应响度混音模块。

支持 3 档混音预设 (preset)：
- crystal (默认): 极净融合 —— 100% 清脆干声本体 + 40ms 预延迟侧链避让混响 (Ducking Reverb)
                  + Abbey Road 550~4500Hz 混响裁剪 + 伴奏 2.2kHz 动态中频口袋让位，
                  兼顾纯净人声爽感与自然空间融合，适合 90% 流行/甜歌/ACG/民谣。
- dreamy:         柔和梦幻 —— 稍多一点立体声尾音空间感，适合极简钢琴/古风慢抒情。
- dry:            纯干直混 —— 仅做自适应响度配平与总线防削波，不加空间混响。
"""

from __future__ import annotations

import subprocess
from pathlib import Path

import numpy as np
import soundfile as sf
from scipy.ndimage import uniform_filter1d


def _active_rms(audio: np.ndarray, sr: int, db_thresh: float = -35.0) -> float:
    mono = audio.mean(axis=1) if audio.ndim > 1 else audio
    hop = max(1, int(sr * 0.05))
    n = len(mono) // hop
    if n <= 0:
        return float(np.sqrt(np.mean(mono**2) + 1e-12))
    frames = mono[: n * hop].reshape(n, hop)
    rms = np.sqrt(np.mean(frames**2, axis=1) + 1e-12)
    mask = 20.0 * np.log10(rms) > db_thresh
    if np.any(mask):
        return float(np.median(rms[mask]))
    return float(np.sqrt(np.mean(mono**2) + 1e-12))


def _resample_if_needed(audio: np.ndarray, orig_sr: int, target_sr: int) -> np.ndarray:
    if orig_sr == target_sr:
        return audio.astype(np.float32)
    import librosa

    if audio.ndim == 1:
        return librosa.resample(audio.astype(np.float32), orig_sr=orig_sr, target_sr=target_sr).astype(np.float32)
    chans = [
        librosa.resample(audio[:, c].astype(np.float32), orig_sr=orig_sr, target_sr=target_sr)
        for c in range(audio.shape[1])
    ]
    return np.stack(chans, axis=1).astype(np.float32)


def _to_stereo(audio: np.ndarray) -> np.ndarray:
    if audio.ndim == 1:
        return np.stack([audio, audio], axis=1)
    if audio.shape[1] == 1:
        return np.repeat(audio, 2, axis=1)
    return audio[:, :2]


def _tame_plosive_spikes(mono: np.ndarray, sr: int) -> np.ndarray:
    """瞬态防爆吸收器：仅对 d/t/b/p 等极窄 5ms 尖峰脉冲做平滑软压制，不损正常唱腔动态。"""
    # 计算局部 50ms 平滑 RMS 包络，找出远超正常语流包络 (>3.2x) 的瞬态尖刺
    local_rms = np.sqrt(uniform_filter1d(mono**2, size=max(1, int(sr * 0.05))) + 1e-10)
    ceiling = np.maximum(local_rms * 3.2, 0.12)
    abs_x = np.abs(mono)
    # 超过 ceiling 的部分走平滑 tanh 软饱和，避免硬截波失真，彻底消掉“喇叭啪一声”
    excess = np.maximum(0.0, abs_x - ceiling)
    soft_abs = np.where(abs_x > ceiling, ceiling + 0.35 * ceiling * np.tanh(excess / (0.35 * ceiling + 1e-8)), abs_x)
    return (np.sign(mono) * soft_abs).astype(np.float32)


def mix_vocal_with_bgm_adaptive(
    rvc_vocal_wav: str | Path,
    bgm_wav: str | Path,
    out_mp3: str | Path,
    orig_vocal_wav: str | Path | None = None,
    preset: str = "crystal",
    vocal_offset_db: float = -0.3,
    bitrate: str = "256k",
) -> Path:
    """将 RVC 干声以自适应响度 + 极净融合混音链自然融入伴奏并输出 MP3。"""
    from pedalboard import (
        Compressor,
        HighShelfFilter,
        HighpassFilter,
        Limiter,
        LowpassFilter,
        PeakFilter,
        Pedalboard,
        Reverb,
    )

    rvc_vocal_wav = Path(rvc_vocal_wav)
    bgm_wav = Path(bgm_wav)
    out_mp3 = Path(out_mp3)
    preset = (preset or "crystal").strip().lower()

    bgm, sr = sf.read(str(bgm_wav), dtype="float32")
    bgm = _to_stereo(bgm)

    v_raw, sr_v = sf.read(str(rvc_vocal_wav), dtype="float32")
    v_mono = v_raw.mean(axis=1) if v_raw.ndim > 1 else v_raw
    v_mono = _resample_if_needed(v_mono, sr_v, sr)

    n = min(len(v_mono), len(bgm))
    v_mono = v_mono[:n]
    bgm = bgm[:n]

    # 1. 干声本体：110Hz 高通去爆破气流 + 瞬态防爆吸收 + 快启动压缩 (1.5ms 压住 dai/dao 字头不啪)
    v_mono = _tame_plosive_spikes(v_mono, sr)
    dry_chain = Pedalboard(
        [
            HighpassFilter(cutoff_frequency_hz=110.0),
            Compressor(threshold_db=-18.0, ratio=2.8, attack_ms=1.5, release_ms=70.0),
            HighShelfFilter(cutoff_frequency_hz=10000.0, gain_db=1.3),
            Limiter(threshold_db=-2.0, release_ms=40.0),
        ]
    )
    v_dry = dry_chain(v_mono[None, :], sr)[0]  # (N,)
    v_dry_st = np.stack([v_dry, v_dry], axis=1)  # (N, 2)

    # 稳健动态包络（使用 85 分位，避免个别极端高音峰值拉偏整体避让比例）
    env = np.sqrt(uniform_filter1d(v_dry**2, size=max(1, int(sr * 0.08))) + 1e-10)
    ref_level = float(np.percentile(env, 85)) + 1e-6
    env_norm = np.clip(env / ref_level, 0.0, 1.0)

    if preset == "dry":
        v_final = v_dry_st
        bgm_final = bgm
    else:
        # 2. 独立立体声混响轨：预延迟 + Abbey Road 带通裁剪 + 侧链避让 (Ducking)
        if preset == "dreamy":
            pre_delay_s = 0.032
            room_size = 0.58
            damping = 0.50
            duck_depth = 0.48
            wet_mix = 0.22
            pocket_db = -1.4
        else:  # crystal (默认)
            pre_delay_s = 0.040
            room_size = 0.48
            damping = 0.65
            duck_depth = 0.72
            wet_mix = 0.14
            pocket_db = -1.8

        delay_samples = min(int(sr * pre_delay_s), max(0, n - 1))
        v_delayed = np.zeros((2, n), dtype=np.float32)
        if delay_samples < n:
            v_delayed[:, delay_samples:] = v_dry[: n - delay_samples]

        rev_chain = Pedalboard(
            [
                Reverb(room_size=room_size, damping=damping, wet_level=1.0, dry_level=0.0, width=1.0),
                HighpassFilter(cutoff_frequency_hz=550.0),
                LowpassFilter(cutoff_frequency_hz=4500.0),
            ]
        )
        v_wet = rev_chain(v_delayed, sr).T  # (N, 2)
        duck = (1.0 - duck_depth * env_norm)[:, None]
        v_final = v_dry_st + v_wet * duck * wet_mix

        # 3. 伴奏动态中频让位：间奏保持 100% 原伴奏，人声开口时在 2.2kHz 轻轻让出人声口袋
        bgm_carved = Pedalboard([PeakFilter(cutoff_frequency_hz=2200.0, gain_db=pocket_db, q=1.0)])(
            bgm.T, sr
        ).T
        carve_amt = (0.85 * env_norm)[:, None]
        bgm_final = bgm * (1.0 - carve_amt) + bgm_carved * carve_amt

    # 4. 自适应响度平衡：优先锚定原唱人声响度；否则按伴奏有效段 RMS 黄金比自动配平
    v_rms = _active_rms(v_final, sr)
    if orig_vocal_wav and Path(orig_vocal_wav).is_file():
        ov, sr_o = sf.read(str(orig_vocal_wav), dtype="float32")
        ov = _resample_if_needed(ov, sr_o, sr)
        target_v_rms = _active_rms(ov[:n], sr)
    else:
        bgm_rms = _active_rms(bgm_final, sr)
        target_v_rms = bgm_rms * 0.92

    offset_linear = 10.0 ** (vocal_offset_db / 20.0)
    gain = float(np.clip((target_v_rms / max(v_rms, 1e-6)) * offset_linear, 0.25, 2.5))
    mix = v_final * gain + bgm_final

    # 5. 总线轻度粘合压缩 + 防削波限幅
    master = Pedalboard(
        [
            Compressor(threshold_db=-10.0, ratio=1.6, attack_ms=15.0, release_ms=120.0),
            Limiter(threshold_db=-0.8, release_ms=80.0),
        ]
    )(mix.T, sr).T

    tmp_wav = out_mp3.with_suffix(".mix_tmp.wav")
    try:
        sf.write(str(tmp_wav), master, sr, subtype="PCM_16")
        subprocess.run(
            ["ffmpeg", "-y", "-loglevel", "error", "-i", str(tmp_wav), "-b:a", bitrate, str(out_mp3)],
            check=True,
        )
    finally:
        tmp_wav.unlink(missing_ok=True)
    return out_mp3
