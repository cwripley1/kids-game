#!/usr/bin/env python3
"""Generate kid-friendly cartoon dinosaur voice clips using Piper TTS + ffmpeg."""

from __future__ import annotations

import base64
import json
import subprocess
import sys
import urllib.request
import wave
from pathlib import Path

VOICE_NAME = "en_US-amy-medium"
HF_BASE = (
    "https://huggingface.co/rhasspy/piper-voices/resolve/main/"
    "en/en_US/amy/medium"
)

NUMBER_WORDS = {
    1: "one",
    2: "two",
    3: "three",
    4: "four",
    5: "five",
    6: "six",
    7: "seven",
    8: "eight",
    9: "nine",
    10: "ten",
}


def build_lines() -> dict[str, str]:
    lines: dict[str, str] = {
        "intro": "Hi! I am Dino! Tap the numbers in order, from one to ten!",
        "win": "Yay! You did it! One through ten! Great job!",
    }
    for n, word in NUMBER_WORDS.items():
        lines[f"num_{n}"] = f"{word.capitalize()}!"
        lines[f"wrong_{n}"] = f"No, {word} isn't next!"
    return lines


def ensure_voice_model(model_dir: Path) -> Path:
    model_dir.mkdir(parents=True, exist_ok=True)
    onnx_path = model_dir / f"{VOICE_NAME}.onnx"
    json_path = model_dir / f"{VOICE_NAME}.onnx.json"

    for filename, target in [
        (f"{VOICE_NAME}.onnx", onnx_path),
        (f"{VOICE_NAME}.onnx.json", json_path),
    ]:
        if not target.exists() or target.stat().st_size == 0:
            url = f"{HF_BASE}/{filename}"
            print(f"Downloading {url} -> {target}", flush=True)
            urllib.request.urlretrieve(url, target)

    return onnx_path


def synthesize_all(out_dir: Path, model_dir: Path) -> None:
    from piper import PiperVoice
    from piper.config import SynthesisConfig

    onnx_path = ensure_voice_model(model_dir)
    voice = PiperVoice.load(str(onnx_path))

    raw_dir = out_dir / "wav_raw"
    mp3_dir = out_dir / "mp3"
    raw_dir.mkdir(parents=True, exist_ok=True)
    mp3_dir.mkdir(parents=True, exist_ok=True)

    # Slightly upbeat, clear articulation for kids
    syn_cfg = SynthesisConfig(
        length_scale=1.02,
        noise_scale=0.667,
        noise_w_scale=0.8,
    )

    lines = build_lines()
    manifest: dict[str, str] = {}

    for key, text in lines.items():
        raw_wav = raw_dir / f"{key}.wav"
        mp3_file = mp3_dir / f"{key}.mp3"

        with wave.open(str(raw_wav), "wb") as wf:
            voice.synthesize_wav(text, wf, syn_config=syn_cfg)

        # Gentle playful dino pitch lift (+14% pitch, tempo compensated so speed stays natural)
        # Plus trim trailing silence and normalize volume.
        sr = voice.config.sample_rate
        pitch_factor = 1.14
        tempo_comp = 1.0 / pitch_factor
        af = (
            f"asetrate={int(sr * pitch_factor)},"
            f"aresample={sr},"
            f"atempo={tempo_comp:.4f},"
            "silenceremove=start_periods=1:start_silence=0.02:start_threshold=-45dB,"
            "areverse,silenceremove=start_periods=1:start_silence=0.05:start_threshold=-45dB,areverse,"
            "loudnorm=I=-16:TP=-1.5:LRA=11"
        )

        subprocess.run(
            [
                "ffmpeg",
                "-y",
                "-loglevel",
                "error",
                "-i",
                str(raw_wav),
                "-af",
                af,
                "-ac",
                "1",
                "-ar",
                "22050",
                "-b:a",
                "32k",
                str(mp3_file),
            ],
            check=True,
        )

        b64 = base64.b64encode(mp3_file.read_bytes()).decode("ascii")
        manifest[key] = f"data:audio/mpeg;base64,{b64}"
        print(f"Generated {key}: {mp3_file.stat().st_size} bytes ({text})", flush=True)

    manifest_path = out_dir / "voices.json"
    manifest_path.write_text(json.dumps(manifest, indent=2))
    print(f"Wrote {manifest_path} ({manifest_path.stat().st_size} bytes)", flush=True)


if __name__ == "__main__":
    project_root = Path(__file__).resolve().parent.parent
    out_dir = project_root / "assets" / "audio"
    model_dir = Path("/home/antigravity/.cache/piper-voices")
    synthesize_all(out_dir, model_dir)
