#!/usr/bin/env python3
"""Generate warm, kid-friendly cartoon dragon voice clips using Gemini 3.8 Flash TTS (Sparky)."""

from __future__ import annotations

import argparse
import base64
import json
import os
import re
import subprocess
import time
import urllib.error
import urllib.request
from pathlib import Path

MODEL = "gemini-3.8-flash-lite-tts"
DEFAULT_VOICE = "voice_4sn1ogob93yf"  # Sparky (Playful Baby Dragon)
API_URL = "https://generativelanguage.googleapis.com/v1beta/interactions"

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
    11: "eleven",
    12: "twelve",
    13: "thirteen",
    14: "fourteen",
    15: "fifteen",
    16: "sixteen",
    17: "seventeen",
    18: "eighteen",
    19: "nineteen",
    20: "twenty",
}

# Phonics sound for each letter, with a keyword so the voice model reads it as a sound, not a name.
LETTER_SOUNDS = {
    "a": "aah, aah, apple!",
    "b": "b, b, ball!",
    "c": "k, k, cat!",
    "d": "d, d, dog!",
    "e": "ĕ, ĕ, egg!",
    "f": "fff, fff, fish!",
    "g": "g, g, goat!",
    "h": "h, h, hat!",
    "i": "ĭ, ĭ, igloo!",
    "j": "j, j, jam!",
    "k": "k, k, kite!",
    "l": "lll, lll, lion!",
    "m": "mmm, mmm, moon!",
    "n": "nnn, nnn, nest!",
    "o": "ŏ, ŏ, octopus!",
    "p": "p, p, pig!",
    "q": "kw, kw, queen!",
    "r": "rrr, rrr, rabbit!",
    "s": "sss, sss, sun!",
    "t": "t, t, turtle!",
    "u": "uhh, uhh, umbrella!",
    "v": "vvv, vvv, van!",
    "w": "w, w, water!",
    "x": "ks, ks, fox!",
    "y": "y, y, yellow!",
    "z": "zzz, zzz, zebra!",
}

LETTER_SOUND_STYLE = (
    "slow, clear phonics teacher: say the short pure letter sound twice with no 'uh' after it, then the word"
)
# Letters whose sound needs its own direction.
LETTER_SOUND_STYLES = {
    "a": (
        "American English phonics teacher, slow and clear: say the short A vowel /æ/ twice, "
        "a bright, flat, wide-mouthed sound exactly like the start of 'apple' and 'ask', "
        "never 'uh' and never 'ahh' as in 'father', then the word"
    ),
    "u": (
        "American English phonics teacher, slow and clear: say the short U vowel /ʌ/ twice, "
        "a plain relaxed 'uh' exactly as in 'up' and 'umbrella', then the word"
    ),
}


def build_lines() -> dict[str, tuple[str, str]]:
    """Return mapping of clip key -> (text, speech_metadata style)."""
    lines: dict[str, tuple[str, str]] = {
        "intro": (
            "Hi! I'm Dino! Tap the numbers in order, from one to ten!",
            "cheerful, playful, bubbly, and welcoming for little kids",
        ),
        "intro_5": (
            "Hi! I'm Dino! Tap the numbers in order, from one to five!",
            "cheerful, playful, bubbly, and welcoming for little kids",
        ),
        "intro_20": (
            "Hi! I'm Dino! Tap the numbers in order, from one to twenty!",
            "cheerful, playful, bubbly, and welcoming for little kids",
        ),
        "win": (
            "Yay! You did it! One through ten! Great job!",
            "excited, joyful, celebratory, and encouraging for little kids",
        ),
        "win_5": (
            "Yay! You did it! One through five! Great job!",
            "excited, joyful, celebratory, and encouraging for little kids",
        ),
        "win_20": (
            "Yay! You did it! One through twenty! Great job!",
            "excited, joyful, celebratory, and encouraging for little kids",
        ),
    }
    for n, word in NUMBER_WORDS.items():
        lines[f"num_{n}"] = (
            f"{word.capitalize()}!",
            "bright, cheerful, crisp, and enthusiastic for little kids",
        )
        lines[f"correct_{n}"] = (
            f"{word.capitalize()}! Correct!",
            "bright, cheerful, crisp, and celebratory for little kids",
        )
        lines[f"wrong_{n}"] = (
            f"No, {word} isn't next!",
            "playful, gentle, friendly, and encouraging, never stern",
        )

    phrase_style = "cheerful, playful, warm, and encouraging for little kids"
    lines["menu_home"] = ("What do you want to play?", phrase_style)
    lines["menu_levels"] = ("Pick a level!", phrase_style)
    lines["letters_find"] = ("Find the letter that says...", phrase_style)
    lines["letters_yes"] = ("Yes! You found it!", phrase_style)
    lines["letters_new"] = ("Look! A new letter!", phrase_style)
    lines["letters_explore"] = ("Tap any letter to hear it!", phrase_style)
    lines["letters_win"] = ("Yay! You found the letters! Great job!", phrase_style)
    for letter, sound in LETTER_SOUNDS.items():
        lines[f"letter_{letter}"] = (
            f"That's {letter.upper()}!",
            "bright, friendly, and clear, saying the letter's name",
        )
        lines[f"find_{letter}"] = (
            f"Find the letter {letter.upper()}!",
            "cheerful, clear, and encouraging for little kids, saying the letter's name",
        )
        lines[f"sound_{letter}"] = (
            sound,
            LETTER_SOUND_STYLES.get(letter, LETTER_SOUND_STYLE),
        )

    # Sight Words V1 starter pack (8 sight words + 5 short nouns across 5 sentences)
    lines["sight_intro"] = ("Tap the sight word in the sentence!", phrase_style)
    lines["sight_win"] = ("Yay! You read all the sight words! Great job!", phrase_style)
    sight_words = ["i", "a", "the", "see", "is", "can", "go", "on"]
    sentence_words = sight_words + ["cat", "dog", "big", "bug", "hat"]
    for word in sentence_words:
        spoken = "I" if word == "i" else word
        style = "bright, warm, crisp, and clear, reading a single word aloud for a four-year-old"
        if word == "a":
            spoken = "uh"
            style = (
                "American English, warm, crisp, and clear: say the indefinite article 'a' "
                "as the relaxed short schwa sound 'uh' (/ə/), exactly as in 'a cat' and 'a dog', "
                "never the letter name 'ay' (/eɪ/)"
            )
        lines[f"word_{word}"] = (spoken, style)
    for word in sight_words:
        spoken = "I" if word == "i" else word
        style = "cheerful, clear, and encouraging for little kids"
        if word == "a":
            spoken = "uh"
            style = (
                "American English, cheerful, clear, and encouraging for little kids: "
                "pronounce the final word as the indefinite article 'a' — the relaxed short schwa 'uh' (/ə/), "
                "exactly as in 'a cat' and 'a dog', never the letter name 'ay' (/eɪ/)"
            )
        lines[f"find_word_{word}"] = (f"Tap the word {spoken}!", style)
    sight_sentences = [
        (1, "I see a cat."),
        (2, "I see a dog."),
        (3, "The cat is big."),
        (4, "The dog can go."),
        (5, "A bug is on the hat."),
    ]
    for idx, text in sight_sentences:
        lines[f"sent_{idx}"] = (
            text,
            "warm, slow, clear, and joyful, reading a short sentence aloud for a beginning reader",
        )
    return lines


def load_api_key(project_root: Path) -> str:
    key = os.environ.get("GEMINI_API_KEY", "").strip()
    if key:
        return key
    for filename in (".env.local", ".env", ".envrc"):
        env_path = project_root / filename
        if not env_path.exists():
            continue
        for raw_line in env_path.read_text(encoding="utf-8").splitlines():
            line = raw_line.strip()
            if not line or line.startswith("#"):
                continue
            match = re.match(r"^(?:export\s+)?GEMINI_API_KEY\s*=\s*(.+)$", line)
            if match:
                val = match.group(1).strip().strip('"').strip("'")
                if val:
                    return val
    raise RuntimeError("GEMINI_API_KEY not found in environment, .env.local, .env, or .envrc")


def extract_audio_b64(interaction: dict) -> str:
    if isinstance(interaction.get("output_audio"), dict) and interaction["output_audio"].get("data"):
        return interaction["output_audio"]["data"]
    for item in reversed(interaction.get("outputs") or []):
        if item.get("type") == "audio" and item.get("data"):
            return item["data"]
    for step in reversed(interaction.get("steps") or []):
        for item in reversed(step.get("content") or []):
            if item.get("type") == "audio" and item.get("data"):
                return item["data"]
    raise RuntimeError(f"No audio block found in Gemini response: {list(interaction.keys())}")


def synthesize_clip(api_key: str, model: str, voice_id: str, text: str, style: str) -> bytes:
    payload = json.dumps({
        "model": model,
        "input": [{
            "type": "user_input",
            "content": [{
                "type": "text",
                "text": text,
                "annotations": [{
                    "type": "speech_metadata",
                    "style": style,
                }],
            }],
        }],
        "response_format": {"type": "audio"},
        "generation_config": {
            "speech_config": [{"voice": voice_id}],
        },
    }).encode("utf-8")

    for attempt in range(1, 7):
        req = urllib.request.Request(
            API_URL,
            data=payload,
            headers={
                "x-goog-api-key": api_key,
                "Content-Type": "application/json",
            },
            method="POST",
        )
        try:
            with urllib.request.urlopen(req, timeout=90) as resp:
                data = json.loads(resp.read().decode("utf-8"))
                return base64.b64decode(extract_audio_b64(data))
        except urllib.error.HTTPError as exc:
            body = exc.read().decode("utf-8", errors="replace")
            if exc.code == 429 and "per day" not in body.lower() and attempt < 6:
                m = re.search(r"retry in\s+(\d+(?:\.\d+)?)s", body, re.I)
                wait_sec = (int(float(m.group(1))) + 2) if m else 22
                print(f"Rate limited (429), retrying in {wait_sec}s (attempt {attempt}/6)...", flush=True)
                time.sleep(wait_sec)
                continue
            raise RuntimeError(f"Gemini TTS error ({exc.code}): {body[:400]}") from exc

    raise RuntimeError("Exceeded retry attempts for Gemini TTS")


def synthesize_all(
    out_dir: Path,
    api_key: str,
    model: str,
    voice_id: str,
    delay_sec: float,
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

    manifest: dict[str, str] = {}

    for idx, (key, (text, style)) in enumerate(lines.items()):
        raw_wav = raw_dir / f"{key}.wav"
        mp3_file = mp3_dir / f"{key}.mp3"

        if key in need_generate:
            wav_bytes = synthesize_clip(api_key, model, voice_id, text, style)
            raw_wav.write_bytes(wav_bytes)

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
            print(f"Generated {key} ({voice_id}): {mp3_file.stat().st_size} bytes — {text}", flush=True)
            if delay_sec > 0 and idx < len(lines) - 1:
                time.sleep(delay_sec)
        else:
            print(f"Kept existing {key}: {mp3_file.stat().st_size} bytes", flush=True)

        b64 = base64.b64encode(mp3_file.read_bytes()).decode("ascii")
        manifest[key] = f"data:audio/mpeg;base64,{b64}"

    manifest_path = out_dir / "voices.json"
    manifest_path.write_text(json.dumps(manifest, indent=2), encoding="utf-8")
    print(f"Wrote {manifest_path} ({manifest_path.stat().st_size:,} bytes)", flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Generate Dino voice clips with Gemini 3.8 TTS.")
    parser.add_argument("--model", default=MODEL, help=f"Gemini TTS model (default: {MODEL})")
    parser.add_argument("--voice", default=DEFAULT_VOICE, help=f"Gemini voice ID (default: {DEFAULT_VOICE})")
    parser.add_argument("--delay", type=float, default=6.0, help="Seconds between requests (default: 6)")
    parser.add_argument(
        "--only-missing",
        action="store_true",
        help="Keep existing MP3 clips and only generate missing ones",
    )
    args = parser.parse_args()

    project_root = Path(__file__).resolve().parent.parent
    api_key = load_api_key(project_root)
    out_dir = project_root / "assets" / "audio"
    synthesize_all(out_dir, api_key, args.model, args.voice, args.delay, only_missing=args.only_missing)
