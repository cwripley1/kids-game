# Dino's Number Adventure 🦖

A toddler counting game voiced by Sparky, using Gemini TTS. It runs offline as a single HTML file. It also ships as an Android app.

- **Play on the web:** https://cwripley1.github.io/kids-game/ (use "Add to Home Screen" on a phone)
- **Android:** download the APK from [Releases](https://github.com/cwripley1/kids-game/releases), or follow them with Obtainium.

## Features

- Numbers lesson: count 1 to 5, 1 to 10 or 1 to 20, one level each.
- Letters lesson: find the lowercase letter Dino says across 5 levels, or explore the alphabet.
- Counting dots, glow hints, and a spoken "3! Correct!".
- Background music with an on/off toggle.
- Works offline.

## Quick start

```bash
python3 scripts/build.py   # rebuilds index.html and the Android asset; no API key needed
```

Edit `src/template.html`, never `index.html`.

## Regenerate voices (optional)

This needs `ffmpeg` and a `GEMINI_API_KEY`. Keep the key in `.env.local`, which is gitignored and never bundled.

```bash
cp .env.local.example .env.local   # then add your key
python3 scripts/generate_voices.py --only-missing   # leave off the flag to redo every clip
python3 scripts/build.py
```

## Docs

| Topic | Doc |
|---|---|
| Get and store the API key | [docs/setup/gemini-api-key.md](docs/setup/gemini-api-key.md) |
| Voice generation | [docs/audio/voices.md](docs/audio/voices.md) |
| Music and sound effects | [docs/audio/music-and-sfx.md](docs/audio/music-and-sfx.md) |
| Gameplay and controls | [docs/gameplay/features.md](docs/gameplay/features.md) |
| Build, deploy, and release | [docs/release/build-and-deploy.md](docs/release/build-and-deploy.md) |

## Layout

```
src/         game template (edit this)
scripts/     build.py, generate_voices.py
assets/      generated audio
android/     WebView app
docs/        reference docs
```
