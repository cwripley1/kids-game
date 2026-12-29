# Gemini API Key Setup

Only needed to **regenerate Dino's voice clips** ([voices doc](../audio/voices.md)).
Editing the UI and running `python3 scripts/build.py` does **not** need a key, because the generated MP3s are already committed.

## 1. Get a key
1. Open https://aistudio.google.com/apikey and sign in with a Google account.
2. Click **Create API key**, name it (e.g. `kids-game-voices`), and copy it.
3. Save it in your password manager.

The free tier is enough for a few clips a day. To make many at once, click **Set up billing** next to the key's project on the
[API keys page](https://aistudio.google.com/api-keys). The key stays the same. See [limits and cost](../audio/voices.md#limits-and-cost).

## 2. Store it locally (never commit it)
```bash
cp .env.local.example .env.local   # .env.local is gitignored
# edit .env.local and set:
# GEMINI_API_KEY=your-key-here
```

## 3. Load it (optional, with direnv)
```bash
direnv allow     # .envrc loads .env.local automatically
```

`scripts/generate_voices.py` looks for `GEMINI_API_KEY` in this order:
environment variable → `.env.local` → `.env` → `.envrc`.

## Security notes
- `.env`, `.env.local`, and `.env.*.local` are in `.gitignore`.
- The key is only used by the generator script. It is **never** embedded in `index.html` or the Android APK.
- If a key is ever exposed, delete it in AI Studio and create a new one.
