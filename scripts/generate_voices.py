#!/usr/bin/env python3
"""Generate warm, kid-friendly dinosaur voice clips using Kokoro-82M (kokoro-onnx)."""

from __future__ import annotations

import argparse
import base64
import json
import subprocess
import urllib.request
from pathlib import Path

import soundfile as sf

MODEL_RELEASE_BASE = (
    "https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0"
)
MODEL_FILE = "kokoro-v1.0.onnx"
VOICES_FILE = "voices-v1.0.bin"

DEFAULT_VOICE = "am_puck"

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


def build_lines() -> dict[str, tuple[str, float]]:
    """Return mapping of clip key -> (text, speed)."""
    lines: dict[str, tuple[str, float]] = {
        "intro": ("Hi! I'm Dino! Tap the numbers in order, from one to ten!", 0.96),
        "intro_5": ("Hi! I'm Dino! Tap the numbers in order, from one to five!", 0.96),
        "win": ("Yay! You did it! One through ten! Great job!", 0.96),
        "win_5": ("Yay! You did it! One through five! Great job!", 0.96),
    }
    for n, word in NUMBER_WORDS.items():
        lines[f"num_{n}"] = (f"{word.capitalize()}!", 0.90)
        lines[f"correct_{n}"] = (f"{word.capitalize()}! Correct!", 0.94)
        lines[f"wrong_{n}"] = (f"No, {word} isn't next!", 0.95)
    return lines


def ensure_models(model_dir: Path) -> tuple[Path, Path]:
    model_dir.mkdir(parents=True, exist_ok=True)
    model_path = model_dir / MODEL_FILE
    voices_path = model_dir / VOICES_FILE

    for filename, target in [(MODEL_FILE, model_path), (VOICES_FILE, voices_path)]:
        if not target.exists() or target.stat().st_size == 0:
            url = f"{MODEL_RELEASE_BASE}/{filename}"
            print(f"Downloading {url} -> {target}", flush=True)
            urllib.request.urlretrieve(url, target)

    return model_path, voices_path


def synthesize_all(
    out_dir: Path,
    model_dir: Path,
    voice_name: str,
    only_missing: bool = False,
) -> None:
    raw_dir = out_dir / "wav_raw"
    mp3_dir = out_dir / "mp3"
    raw_dir.mkdir(parents=True, exist_ok=True)
    mp3_dir.mkdir(parents=True, exist_ok=True)

    lines = build_lines()
    need_generate = [
        key for key in lines if not (only_missing and (mp3_dir / f"{key}.mp3").exists())
    ]

    kokoro = None
    if need_generate:
        from kokoro_onnx import Kokoro

        model_path, voices_path = ensure_models(model_dir)
        kokoro = Kokoro(str(model_path), str(voices_path))

    manifest: dict[str, str] = {}

    for key, (text, speed) in lines.items():
        raw_wav = raw_dir / f"{key}.wav"
        mp3_file = mp3_dir / f"{key}.mp3"

        if key in need_generate and kokoro is not None:
            samples, sr = kokoro.create(
                text,
                voice=voice_name,
                speed=speed,
                lang="en-us",
                trim=True,
            )
            sf.write(str(raw_wav), samples, sr)

            # Clean loudness normalization only — no pitch/tempo distortion!
            subprocess.run(
                [
                    "ffmpeg",
                    "-y",
                    "-loglevel",
                    "error",
                    "-i",
                    str(raw_wav),
                    "-af",
                    "loudnorm=I=-16:TP=-1.5:LRA=11",
                    "-ac",
                    "1",
                    "-ar",
                    "24000",
                    "-b:a",
                    "64k",
                    str(mp3_file),
                ],
                check=True,
            )
            print(
                f"Generated {key} ({voice_name}): {mp3_file.stat().st_size} bytes — {text}",
                flush=True,
            )
        else:
            print(f"Kept existing {key}: {mp3_file.stat().st_size} bytes", flush=True)

        b64 = base64.b64encode(mp3_file.read_bytes()).decode("ascii")
        manifest[key] = f"data:audio/mpeg;base64,{b64}"

    manifest_path = out_dir / "voices.json"
    manifest_path.write_text(json.dumps(manifest, indent=2))
    print(f"Wrote {manifest_path} ({manifest_path.stat().st_size:,} bytes)", flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Generate Dino voice clips with Kokoro-82M.")
    parser.add_argument("--voice", default=DEFAULT_VOICE, help="Kokoro voice name (default: am_puck)")
    parser.add_argument(
        "--only-missing",
        action="store_true",
        help="Keep existing MP3 clips and only generate missing ones",
    )
    args = parser.parse_args()

    project_root = Path(__file__).resolve().parent.parent
    out_dir = project_root / "assets" / "audio"
    model_dir = Path("/home/antigravity/.cache/kokoro-onnx")
    synthesize_all(out_dir, model_dir, args.voice, only_missing=args.only_missing)
