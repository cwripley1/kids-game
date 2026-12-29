# Dino's Number Adventure

A toddler game shipped as one offline HTML file. See [README.md](README.md) for the layout and all docs.

- Edit `src/template.html`, never `index.html`. Then run `python3 scripts/build.py` and commit both rebuilt `index.html` files.
- Building needs no API key and no `ffmpeg`. Only making voice clips does.
- Before making voice clips, read [docs/audio/voices.md](docs/audio/voices.md). It covers setup on Windows, Linux and cloud sessions.
- Use `generate_voices.py --only-missing`. Without the flag it overwrites every clip, including ones approved by ear.
- After changing a letter sound, ask the user to listen to it before merging.
- Never print or commit `GEMINI_API_KEY`.
