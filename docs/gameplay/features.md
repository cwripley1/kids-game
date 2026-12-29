# Gameplay & Toddler-Friendly Features

Source: [`src/template.html`](../../src/template.html). Tap number blocks in order while Dino talks and lip-syncs.

## Defaults (tuned for a 3-year-old)
| Feature | Default | Control |
|---------|---------|---------|
| Range | `1–5` big tiles (3 + 2 layout) | `1–5` / `1–10` button |
| Order | In Order | `Mode: In Order` / `Mode: Shuffled` |
| Counting dots | Always shown under each number (grouped in rows of up to 5) | n/a |
| Glow hint | Next number softly glows | `Hint: On` / `Hint: Off` |
| Auto-hint | With hints off, the glow appears after 2 wrong taps in a row | n/a |
| Music | Background tune on | `Music: On` / `Music: Off` |
| Voice | Dino speaks | `Voice: On` / `Voice: Muted` |

## Feedback
- **Correct tap:** tile turns green with a star, Dino says "Three! Correct!"
- **Wrong tap:** tile wobbles red, Dino says "No, three isn't next!"
- **Round complete:** confetti, victory banner, and Dino's win line.
- Tapping a completed number just repeats it ("Three!").

## Letters lesson
Pick **Letters** at the top. It appears once the [letter voice clips](../audio/voices.md) are bundled.
- **Find It:** Dino says the letter's name, its sound and a word ("Find the letter S! sss, sss, sun!") and the child picks from 3 lowercase letters. A right tap gets "That's S!". After a miss, the right one glows.
- **Free Play:** all 26 letters, tap any to hear its name and sound.
- Starts with `s a t`. Two new letters unlock after a round when every current one is right on the first tap about 4 times in 5.
- New and missed letters come up more often. `c` and `k` never appear together, and lookalikes such as `b`/`d` are avoided where possible.
- Progress is saved on the device.

## Controls
- Tap blocks, or press keys `1`–`9` (and `0` for 10).
- Tap Dino or **Hear Dino** to hear the instructions again.
- Taps fire on first touch (`pointerdown`) so light toddler taps register.

Voice lines: [voices doc](../audio/voices.md). Music and chimes: [music doc](../audio/music-and-sfx.md).
