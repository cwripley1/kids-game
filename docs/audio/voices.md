# Voice Clips (Gemini TTS)

Dino's voice ("Sparky", a playful baby dragon) is generated with the Gemini API by
[`scripts/generate_voices.py`](../../scripts/generate_voices.py).

## Requirements
- A `GEMINI_API_KEY`: see [Gemini API key setup](../setup/gemini-api-key.md)
- `ffmpeg` on your `PATH` (Windows: `winget install --id Gyan.FFmpeg --exact`, then open a new terminal)
- Python 3 (standard library only, no `pip install` needed)
- On Windows, set `PYTHONUTF8=1` first (PowerShell: `$env:PYTHONUTF8 = "1"`), because the script prints characters such as `ĕ`

## Generate
```bash
python3 scripts/generate_voices.py --only-missing   # only create clips that don't exist yet
python3 scripts/generate_voices.py                  # regenerate all clips
python3 scripts/build.py                            # embed clips into index.html + Android assets
```

Use `--only-missing` unless you want a whole new set. A full regenerate **overwrites every clip**, including letter sounds that were
picked by ear, and each run sounds a little different.

Options: `--model`, `--voice`, `--delay` (seconds between requests, default `6`).

## Cloud and Linux setup
Claude Code cloud sessions run Ubuntu and start from a fresh clone, so they have no `.env.local` and may not have `ffmpeg`.
Rebuilding the game with `build.py` needs neither. To make clips:

1. **Install ffmpeg:** `apt update && apt install -y ffmpeg` (add `sudo` if you aren't root). To have it ready in every session,
   put that line in the cloud environment's **Setup script**.
2. **Add the key:** the repo owner sets `GEMINI_API_KEY` under **Environment variables** in the cloud environment's settings.
   Anyone who uses that environment can read it. Never paste the key into chat or commit it.
3. **Network:** the default access level allows `*.googleapis.com`, which covers the Gemini API.

Cloud environments also have **Network secrets**, which keep a key off the machine. The script reads `GEMINI_API_KEY` itself, so that
isn't supported yet. See [cloud environments](https://code.claude.com/docs/en/cloud-environments).

## Limits and cost
The script sends one request per clip.
- **Free tier:** 10 requests a day for this model (seen December 2026), so all 119 clips would take about 12 days.
- **Paid tier (Tier 1):** 100 requests a day (seen December 2026), so all 119 clips take 2 days. They cost roughly 10 cents or less, but Google usually asks for a $5 minimum prepayment. See [pricing](https://aistudio.google.com/docs/pricing) and [billing](https://aistudio.google.com/docs/billing).

Short rate limits (429) are retried automatically. A daily limit stops the script. Finished clips are kept, so rerun with `--only-missing` later.

## How it works
| Step | Detail |
|------|--------|
| API | `POST https://generativelanguage.googleapis.com/v1beta/interactions` with header `x-goog-api-key` |
| Model | `gemini-3.8-flash-lite-tts` |
| Voice | Sparky: `voice_4sn1ogob93yf` |
| Style | Per-line `speech_metadata` style (e.g. "cheerful, playful, bubbly") |
| Post-process | `ffmpeg` loudness-normalizes to mono, 24 kHz, 64 kbps MP3 |
| Output | `assets/audio/mp3/*.mp3` + base64 manifest `assets/audio/voices.json` |

## Clip keys (179 total)
| Key | Said when |
|-----|-----------|
| `intro_5`, `intro`, `intro_20` | Round starts / tapping Dino (1–5, 1–10 or 1–20) |
| `win_5`, `win`, `win_20` | Round completed |
| `num_1`…`num_20` | Re-tapping an already-completed number |
| `correct_1`…`correct_20` | Correct tap, e.g. "Three! Correct!" |
| `wrong_1`…`wrong_20` | Wrong tap, e.g. "No, three isn't next!" |
| `menu_home`, `menu_levels` | Home page and level picker, e.g. "Pick a level!" |
| `letters_find`, `letters_yes`, `letters_new`, `letters_win`, `letters_explore` | Letters lesson phrases |
| `letter_a`…`letter_z` | Letter name, e.g. "That's M!" |
| `sound_a`…`sound_z` | Letter sound, e.g. "mmm, mmm, moon!" |
| `find_a`…`find_z` | Find It prompt, e.g. "Find the letter M!", played before `sound_m` |
| `sight_intro`, `sight_win` | Sight Words fallback prompt and win cheer |
| `word_*` | Single words in Sight Words (8 sight words + 5 nouns) |
| `find_word_*` | Sight Words prompt, e.g. "Tap the word the!" |
| `sent_1`…`sent_5` | Full Sight Words sentences (ready for future use) |

A right tap in Find It plays `letter_<letter>` ("That's M!"). If a letter has no `find_` clip yet, its prompt falls back to `letters_find` ("Find the letter that says...").

The Letters card on the home page stays hidden until every `letter_` and `sound_` clip is in `voices.json`.

## Fixing a letter sound
Always check letter sounds by ear. Common problems are an extra "uh" ("buh" instead of "b") and wrong short vowels.

1. Change the wording in `LETTER_SOUNDS`. If that isn't enough, give the letter its own direction in `LETTER_SOUND_STYLES`.
2. Delete `assets/audio/mp3/sound_<letter>.mp3`.
3. Run `generate_voices.py --only-missing`, listen, and repeat from step 2 until it sounds right. The same wording gives a different take each time.
4. Run `build.py`, then commit the MP3, `voices.json`, both `index.html` files and the script.

What worked for the short vowels: plain spellings (`aah, aah, apple!`, `uhh, uhh, umbrella!`) instead of `ă` and `ŭ`, plus a style that
names the vowel and an example word. The default style says "no 'uh'", which is wrong for `u`, so `u` needs its own.

### Recording a letter sound yourself
AI voices can add an "uh" to letter sounds ("muh" instead of "mmm"). To replace one, save your recording as
`assets/audio/mp3/sound_m.mp3`, then run `generate_voices.py --only-missing` and `build.py`.
Running without `--only-missing` overwrites your recordings.

## Changing other lines
Edit `build_lines()` in the script, delete the MP3s you changed, then run `--only-missing` and rebuild.
If a clip key is missing, the game falls back automatically (`correct_N` → `num_N`, `intro_5` → `intro`, `win_5` → `win`). A line with no clip at all, such as 11 to 20 before their clips are made, shows its caption with no voice and the game carries on.
