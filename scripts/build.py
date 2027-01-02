#!/usr/bin/env python3
"""Build self-contained Lesson 1 HTML bundle with embedded Piper TTS audio clips."""

from __future__ import annotations

import base64
import json
import sys
from pathlib import Path

PLACEHOLDER = "/*__PIPER_VOICES_JSON__*/{}"
FONT_PLACEHOLDER = "/*__EMBEDDED_FONTS_CSS__*/"


def build_embedded_fonts_css(root: Path) -> str:
    fonts_dir = root / "assets" / "fonts"
    faces = []
    for weight, filename in ((400, "andika-400.woff2"), (700, "andika-700.woff2")):
        font_path = fonts_dir / filename
        data_b64 = base64.b64encode(font_path.read_bytes()).decode("ascii")
        faces.append(
            "    @font-face {\n"
            "      font-family: 'Andika';\n"
            "      font-style: normal;\n"
            f"      font-weight: {weight};\n"
            "      font-display: swap;\n"
            f"      src: url(data:font/woff2;base64,{data_b64}) format('woff2');\n"
            "    }"
        )
    return "\n".join(faces)


def build(targets: list[Path]) -> None:
    root = Path(__file__).resolve().parent.parent
    template = (root / "src" / "template.html").read_text(encoding="utf-8")
    voices_path = root / "assets" / "audio" / "voices.json"

    if PLACEHOLDER not in template:
        raise RuntimeError(f"Placeholder {PLACEHOLDER!r} not found in src/template.html")
    if FONT_PLACEHOLDER not in template:
        raise RuntimeError(f"Placeholder {FONT_PLACEHOLDER!r} not found in src/template.html")

    fonts_css = build_embedded_fonts_css(root)
    voices = json.loads(voices_path.read_text(encoding="utf-8"))
    compact_json = json.dumps(voices, separators=(",", ":"))
    bundled = template.replace(FONT_PLACEHOLDER, fonts_css, 1).replace(PLACEHOLDER, compact_json, 1)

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
