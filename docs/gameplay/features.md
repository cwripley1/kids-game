# Gameplay & Toddler-Friendly Features

Source: [`src/template.html`](../../src/template.html). Dino talks and lip-syncs through a counting game and a letters game.

## Screens
- **Home:** pick **Numbers** or **Letters**. The game always opens here.
- **Number levels:** count 1 to 5, 1 to 10 or 1 to 20.
- **Letter levels:** pick level 1 to 5, or Free Play.
- **Home** and **Levels** buttons above the game lead back at any time.
- The phone's back swipe or back button does nothing, so a pinned app can't be swiped out of the game. Use the on-screen buttons to move between screens.

## Numbers defaults (tuned for a 3-year-old)
| Feature | Default | Control |
|---------|---------|---------|
| Range | Level 1: `1–5` big tiles (3 + 2 layout). Level 2: `1–10`. Level 3: `1–20` (4 rows of 5) | Number levels menu |
| Order | In Order | `Mode: In Order` / `Mode: Shuffled` |
| Counting dots | Always shown under each number (grouped in rows of up to 5) | n/a |
| Glow hint | Next number softly glows | `Hint: On` / `Hint: Off` |
| Auto-hint | With hints off, the glow appears after 2 wrong taps in a row | n/a |
| Music | Background tune on | `Music: On` / `Music: Off` |
| Voice | Dino speaks | `Voice: On` / `Voice: Muted` |

## Number levels
| Level | Counts | Voice |
|-------|--------|-------|
| 1 | 1 to 5 | Dino says every number |
| 2 | 1 to 10 | Dino says every number |
| 3 | 1 to 20 | Dino says 1 to 10. 11 to 20 show their caption with no voice until their clips are made |

- The first level not yet finished has an orange border. Finished levels show a star.
- After a win, **Next Level** moves up to the next count. Progress is saved on the device.

## Feedback
- **Correct tap:** tile turns green with a star, Dino says "Three! Correct!"
- **Wrong tap:** tile wobbles red, Dino says "No, three isn't next!"
- **Round complete:** confetti, victory banner, and Dino's win line.
- Tapping a completed number just repeats it ("Three!").

## Letters lesson
Pick **Letters** on the home page. The card appears once the [letter voice clips](../audio/voices.md) are bundled.
- **Find It:** Dino says the letter's name, its sound and a word ("Find the letter S! sss, sss, sun!") and the child picks from 3 lowercase letters. A right tap gets "That's S!". After a miss, the right one glows.
- **Pictures:** while a letter is asked, a small cartoon of its word (a sun for s) shows beside Dino. The 26 drawings are inline SVG in `LETTER_PICTURES`, one per word in `LETTER_SOUNDS` in `scripts/generate_voices.py`; change both together.
- **Free Play:** all 26 letters, tap any to hear its name and sound and see its picture.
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
