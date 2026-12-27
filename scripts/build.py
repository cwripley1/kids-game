#!/usr/bin/env python3
"""Build self-contained Lesson 1 HTML bundle with embedded Piper TTS audio clips."""

from __future__ import annotations

import json
import sys
from pathlib import Path

PLACEHOLDER = "/*__PIPER_VOICES_JSON__*/{}"


def build(targets: list[Path]) -> None:
    root = Path(__file__).resolve().parent.parent
    template = (root / "src" / "template.html").read_text(encoding="utf-8")
    voices_path = root / "assets" / "audio" / "voices.json"

    if PLACEHOLDER not in template:
        raise RuntimeError(f"Placeholder {PLACEHOLDER!r} not found in src/template.html")

    voices = json.loads(voices_path.read_text(encoding="utf-8"))
    compact_json = json.dumps(voices, separators=(",", ":"))
    bundled = template.replace(PLACEHOLDER, compact_json, 1)

    for target in targets:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(bundled, encoding="utf-8")
        print(f"Built {target} ({target.stat().st_size:,} bytes, {len(voices)} clips)")


if __name__ == "__main__":
    root = Path(__file__).resolve().parent.parent
    targets = [
        root / "index.html",
        root / "android" / "app" / "src" / "main" / "assets" / "index.html",
    ]
    for extra in sys.argv[1:]:
        targets.append(Path(extra))
    build(targets)
