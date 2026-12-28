# Background Music & Chimes (Web Audio)

The background tune and tap chimes are **synthesized live in the browser**. They need
**no API key, no audio files, and add nothing to the bundle size**.

All code lives in [`src/template.html`](../../src/template.html).

## Background tune
- 8-bar, C-major nursery-style melody at about 115 BPM: warm marimba plinks (triangle + sine overtone through a lowpass filter) over a soft bass line.
- Defined by `KIDS_TUNE_MELODY` and `KIDS_TUNE_BASS` (`[step, note, length]` arrays). Edit these to change the song; `MUSIC_STEP_SEC` sets the tempo.
- **Voice ducking:** music volume drops (`MUSIC_GAIN_DUCKED`) while Dino speaks, then fades back up (`MUSIC_GAIN_NORMAL`).
- **Autoplay:** browsers block audio until a user gesture, so the tune starts on the first tap or key press.
- Pauses automatically when the tab or app goes to the background.
- **`Music: On/Off`** button in the top bar toggles it.

## Chimes
`playMiniChime(isCorrect)` plays a short rising chime for a correct tap and a soft falling tone for a wrong tap. These respect the **`Voice`** toggle.
