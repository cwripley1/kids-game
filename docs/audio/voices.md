# Voice Clips (Gemini TTS)

Dino's voice ("Sparky", a playful baby dragon) is generated with the Gemini API by
[`scripts/generate_voices.py`](../../scripts/generate_voices.py).

## Requirements
- A `GEMINI_API_KEY`: see [Gemini API key setup](../setup/gemini-api-key.md)
- `ffmpeg` on your `PATH`
- Python 3 (standard library only, no `pip install` needed)

## Generate
```bash
python3 scripts/generate_voices.py                  # regenerate all clips
python3 scripts/generate_voices.py --only-missing   # only create clips that don't exist yet
python3 scripts/build.py                            # embed clips into index.html + Android assets
```

Options: `--model`, `--voice`, `--delay` (seconds between requests, default `6` to respect free-tier rate limits).

## How it works
| Step | Detail |
|------|--------|
| API | `POST https://generativelanguage.googleapis.com/v1beta/interactions` with header `x-goog-api-key` |
| Model | `gemini-3.8-flash-lite-tts` |
| Voice | Sparky: `voice_4sn1ogob93yf` |
| Style | Per-line `speech_metadata` style (e.g. "cheerful, playful, bubbly") |
| Post-process | `ffmpeg` loudness-normalizes to mono, 24 kHz, 64 kbps MP3 |
| Output | `assets/audio/mp3/*.mp3` + base64 manifest `assets/audio/voices.json` |

429 rate-limit responses are retried automatically.

## Clip keys (34 total)
| Key | Said when |
|-----|-----------|
| `intro`, `intro_5` | Round starts / tapping Dino (1–10 or 1–5) |
| `win`, `win_5` | Round completed |
| `num_1`…`num_10` | Re-tapping an already-completed number |
| `correct_1`…`correct_10` | Correct tap, e.g. "Three! Correct!" |
| `wrong_1`…`wrong_10` | Wrong tap, e.g. "No, three isn't next!" |

To change wording or style, edit `build_lines()` in the script, then regenerate and rebuild.
If a clip key is missing, the game falls back automatically (`correct_N` → `num_N`, `intro_5` → `intro`, `win_5` → `win`).
