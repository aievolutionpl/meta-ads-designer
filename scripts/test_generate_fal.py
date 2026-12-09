#!/usr/bin/env python3
"""Self-test for scripts/generate_fal.py — reference ordering, data-URI encoding, role headers."""

from __future__ import annotations

import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import generate_fal as gf


def main() -> int:
    with tempfile.TemporaryDirectory() as raw:
        tmp = Path(raw)
        face = tmp / "founder.png"
        style = tmp / "poster.jpg"
        face.write_bytes(b"\x89PNG\r\n\x1a\nface")
        style.write_bytes(b"\xff\xd8\xff\xe0style")

        urls, manifest = gf.build_reference_bundle(
            faces=[str(face)],
            products=["https://example.com/bottle.png"],
            logos=[],
            styles=[str(style)],
            legacy_urls=[],
        )
        compiled = gf.apply_role_header("Create a 4:5 ad.", manifest)
        already_tagged = gf.apply_role_header("Image 1 = face. Create a 4:5 ad.", manifest)
        disabled = gf.apply_role_header("Create a 4:5 ad.", manifest, auto_header=False)
        legacy_only = gf.apply_role_header(
            "Create a 4:5 ad.",
            [{"index": "Image 1", "role": "reference", "source": "https://example.com/a.png"}],
        )

    checks = [
        ("local face file encodes as image/png data URI", urls[0].startswith("data:image/png;base64,")),
        ("remote product URL stays https", urls[1] == "https://example.com/bottle.png"),
        ("local style file encodes as image/jpeg data URI", urls[2].startswith("data:image/jpeg;base64,")),
        ("face is ordered first (Image 1)", manifest[0]["index"] == "Image 1" and manifest[0]["role"] == "face"),
        ("product follows identity refs (Image 2)", manifest[1]["index"] == "Image 2" and manifest[1]["role"] == "product"),
        ("style_only is ordered last (Image 3)", manifest[2]["index"] == "Image 3" and manifest[2]["role"] == "style_only"),
        ("role header protects face likeness", "EXACT PRESENTER FACE / IDENTITY" in compiled),
        ("role header forbids copying face from style ref", "Do NOT copy, blend or average any face" in compiled),
        ("role header skips when prompt already tags Image 1", already_tagged == "Image 1 = face. Create a 4:5 ad."),
        ("role header respects --no-role-header", disabled == "Create a 4:5 ad."),
        ("legacy --image-url alone adds no header", legacy_only == "Create a 4:5 ad."),
    ]

    fails = 0
    for name, ok in checks:
        print(f"  {'ok  ' if ok else 'FAIL'} {name}")
        fails += not ok
    print(f"\n{len(checks) - fails}/{len(checks)} cases passed")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
