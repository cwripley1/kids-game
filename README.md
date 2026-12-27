# Kids Game — Dino's Number Adventure

A kid-friendly educational counting game featuring **Dino**, an animated talking cartoon dinosaur powered by open-source **Piper TTS**.

## Lesson 1: Counting 1 to 10
- **Animated Talking Dinosaur:** SVG cartoon dinosaur whose mouth lip-syncs in real time with Piper TTS audio amplitude.
- **10 Number Squares (`1`–`10`):** Tap blocks (or type `1`–`9` & `0` for `10`) in order, in either **Shuffled** or **In Order** mode.
- **Instant Kid-Friendly Feedback:**
  - Correct next number: turns **green** with a star badge as Dino speaks the number out loud.
  - Wrong next number: **blinks red** while Dino says `"No, X isn't next!"`.

## Project Structure
- `index.html` — Self-contained playable build (HTML + SVG Dino + embedded Piper TTS MP3 clips)
- `src/template.html` — Source template for Lesson 1
- `scripts/generate_voices.py` — Regenerates all 22 Dino voice clips using Piper (`en_US-amy-medium`) + `ffmpeg`
- `scripts/build.py` — Bundles `assets/audio/voices.json` into `index.html`
- `assets/art/cartoon_dinosaur_mascot.jpg` — Mascot concept illustration
- `assets/audio/` — Generated MP3 voice clips and base64 manifest

## Rebuilding Locally
```bash
python3 scripts/generate_voices.py
python3 scripts/build.py
```
