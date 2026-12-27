# Kids Game — Dino's Number Adventure

A kid-friendly educational counting game featuring **Dino**, an animated talking cartoon dinosaur voiced by **Sparky** (custom cartoon dragon voice powered by **Gemini 3.8 TTS**).

## Play on Your Phone
- **Web / GitHub Pages:** https://cwripley1.github.io/kids-game/ (supports "Add to Home Screen")
- **Android APK (Obtainium):** Add `https://github.com/cwripley1/kids-game` in **Obtainium** to install and auto-update signed `.apk` builds directly from [GitHub Releases](https://github.com/cwripley1/kids-game/releases).

## Lesson 1: Counting 1 to 10
- **Animated Talking Dinosaur:** SVG cartoon dinosaur whose mouth lip-syncs in real time with Gemini 3.8 TTS (Sparky) audio amplitude.
- **10 Number Squares (`1`–`10`):** Tap blocks (or type `1`–`9` & `0` for `10`) in order, in either **Shuffled** or **In Order** mode.
- **Instant Kid-Friendly Feedback:**
  - Correct next number: turns **green** with a star badge as Dino speaks the number out loud.
  - Wrong next number: **blinks red** while Dino says `"No, X isn't next!"`.
- **100% Offline Ready:** Zero external CDN dependencies—all styling and Sparky voice clips are embedded directly in `index.html` and the Android APK.

## Project Structure
- `index.html` — Self-contained playable build (HTML + CSS + SVG Dino + embedded Sparky MP3 clips)
- `src/template.html` — Source template for Lesson 1
- `android/` — Lightweight offline Android WebView app (`io.github.cwripley1.kidsgame`)
- `.github/workflows/release-apk.yml` — Builds signed release APKs on `v*` tags and uploads them to GitHub Releases
- `scripts/generate_voices.py` — Regenerates all 34 Dino voice clips using Gemini 3.8 TTS (Sparky, `voice_4sn1ogob93yf`) + `ffmpeg`
- `scripts/build.py` — Bundles `assets/audio/voices.json` into `index.html` and `android/app/src/main/assets/index.html`
- `assets/art/` — Mascot concept illustration and app icons
- `assets/audio/` — Generated MP3 voice clips and base64 manifest

## Rebuilding Locally
```bash
python3 scripts/generate_voices.py
python3 scripts/build.py
```
