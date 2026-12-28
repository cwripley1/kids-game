# Build & Deploy

## Build the offline bundle
```bash
python3 scripts/build.py
```
[`scripts/build.py`](../../scripts/build.py) injects `assets/audio/voices.json` into `src/template.html` and writes:
- `index.html` (web / GitHub Pages)
- `android/app/src/main/assets/index.html` (Android WebView app)

**Always edit `src/template.html`, never `index.html` directly.** Commit the rebuilt files.
No API key is needed for this step.

## Web (GitHub Pages)
Pages serves `index.html` from the `main` branch at https://cwripley1.github.io/kids-game/.
Merging to `main` redeploys automatically (about a minute). The site is a PWA (`manifest.webmanifest`), so it supports "Add to Home Screen".

## Android APK
[`.github/workflows/release-apk.yml`](../../.github/workflows/release-apk.yml) builds a signed APK when you push a `v*` tag:
```bash
git tag v0.3.0 && git push origin v0.3.0
```
The APK is uploaded to [GitHub Releases](https://github.com/cwripley1/kids-game/releases) and can be installed or auto-updated with **Obtainium** (add the repo URL).

The app is a WebView wrapper around the same offline `index.html` ([`android/`](../../android/), built by `android/build_apk.sh` with Android SDK tools, no Gradle needed).

### Signing secrets (GitHub repo → Settings → Secrets → Actions)
| Secret | Purpose |
|--------|---------|
| `ANDROID_KEYSTORE_BASE64` | Base64-encoded release keystore |
| `ANDROID_KEYSTORE_PASSWORD` | Keystore password |
| `ANDROID_KEY_ALIAS` | Key alias |
| `ANDROID_KEY_PASSWORD` | Key password |

Without them the workflow falls back to an ephemeral debug keystore. Such APKs install fine, but updates over a previous build will fail because the signature changes.
