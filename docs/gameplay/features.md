# Gameplay & Toddler-Friendly Features

Source: [`src/template.html`](../../src/template.html). Dino talks and lip-syncs through a counting game and a letters game.

## Screens
- **Home:** pick **Numbers** or **Letters**. The game always opens here.
- **Letter levels:** pick level 1 to 5, or Free Play.
- **Home** and **Levels** buttons above the game lead back at any time.

## Numbers defaults (tuned for a 3-year-old)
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
Pick **Letters** on the home page. The card appears once the [letter voice clips](../audio/voices.md) are bundled.
- **Find It:** Dino says the letter's name, its sound and a word ("Find the letter S! sss, sss, sun!") and the child picks from 3 lowercase letters. A right tap gets "That's S!". After a miss, the right one glows.
- **Free Play:** all 26 letters, tap any to hear its name and sound.
- **Levels** set how many letters Find It uses. Each level keeps the earlier letters and adds more. All levels are always open.

| Level | Adds | Letters in play |
|-------|------|-----------------|
| 1 | `s a t` | 3 |
| 2 | `m p i n` | 7 |
| 3 | `c k e h r` | 12 |
| 4 | `d g o u l f` | 18 |
| 5 | `b j w v y z x q` | 26 |

- A letter counts as learned after at least 2 scored tries with about 4 in 5 of its last 5 first taps right. Learned letters turn green on the level cards.
- The suggested level has an orange border. When every letter in a level is learned, the win screen offers **Next Level**.
- New and missed letters come up more often. `c` and `k` never appear together, and lookalikes such as `b`/`d` are avoided where possible.
- Progress is saved on the device.

## Controls
- Tap blocks, or press keys `1`–`9` (and `0` for 10).
- Tap Dino or **Hear Dino** to hear the instructions again.
- Taps fire on first touch (`pointerdown`) so light toddler taps register.

Voice lines: [voices doc](../audio/voices.md). Music and chimes: [music doc](../audio/music-and-sfx.md).
