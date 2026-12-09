#!/usr/bin/env python3
"""Generate ad images with a fal.ai image model (R50: ads are generated, never coded).

Reads a prompt file (one prompt; or several separated by a line with `---`),
submits each to fal.ai's queue API, waits, and saves the images next to a JSON
log of prompt, model, reference roles, request id and seed so every render is
reproducible.

Role-labelled references (R03, R57):
    Pass local file paths OR https:// URLs. Identity references (--face, --product,
    --logo) are always ordered BEFORE --style-ref so Image 1 / Image A anchors the
    real face or product and Image B governs style/layout/palette ONLY.

Usage:
    export FAL_KEY=...                       # never commit the key
    python scripts/generate_fal.py prompts.txt --model fal-ai/<model-id> --out assets/generated
    python scripts/generate_fal.py prompts.txt --model fal-ai/<edit-model-id> \
        --face refs/founder.jpg --style-ref refs/poster-style.jpg --aspect 4:5
    python scripts/generate_fal.py prompts.txt --model fal-ai/<edit-model-id> --image-url https://...

Model ids and accepted parameters differ per model; check the model page on
fal.ai. Extra parameters can be passed as --param key=value (repeatable).
Standard library only. Needs network access to queue.fal.run and fal.media.
"""

from __future__ import annotations

import argparse
import base64
import json
import mimetypes
import os
import re
import sys
import time
import urllib.request
from pathlib import Path

QUEUE = "https://queue.fal.run"
SIZES = {"4:5": "portrait_4_3", "9:16": "portrait_16_9", "1:1": "square_hd", "16:9": "landscape_16_9"}
ROLE_TAG_RE = re.compile(r"\bImage\s+(1|A)\b", re.I)


def resolve_image_input(source: str) -> str:
    """Return an https/data URI as-is, or base64-encode a local image file."""
    if source.startswith(("http://", "https://", "data:")):
        return source
    path = Path(source)
    if not path.is_file():
        raise FileNotFoundError(f"Reference image not found: {source}")
    mime, _ = mimetypes.guess_type(path.name)
    if not mime or not mime.startswith("image/"):
        mime = "image/png"
    encoded = base64.b64encode(path.read_bytes()).decode("ascii")
    return f"data:{mime};base64,{encoded}"


def build_reference_bundle(
    faces: list[str],
    products: list[str],
    logos: list[str],
    styles: list[str],
    legacy_urls: list[str],
) -> tuple[list[str], list[dict[str, str]]]:
    """Order identity refs first (face -> product -> logo -> legacy) and style refs last."""
    ordered: list[tuple[str, str]] = (
        [("face", s) for s in faces]
        + [("product", s) for s in products]
        + [("logo", s) for s in logos]
        + [("reference", s) for s in legacy_urls]
        + [("style_only", s) for s in styles]
    )
    resolved_urls: list[str] = []
    manifest: list[dict[str, str]] = []
    for idx, (role, src) in enumerate(ordered, 1):
        resolved_urls.append(resolve_image_input(src))
        manifest.append({"index": f"Image {idx}", "role": role, "source": src})
    return resolved_urls, manifest


def build_role_header(manifest: list[dict[str, str]]) -> str:
    """Build an explicit role-isolation directive when labelled references are supplied."""
    if not manifest or all(item["role"] == "reference" for item in manifest):
        return ""
    lines = ["REFERENCE ROLES (strictly follow):"]
    has_face = any(item["role"] == "face" for item in manifest)
    for item in manifest:
        idx, role = item["index"], item["role"]
        if role == "face":
            lines.append(
                f"- {idx} = EXACT PRESENTER FACE / IDENTITY: preserve 100% of facial bone structure, "
                "eye shape/spacing, nose, lips, jawline, hairline, age and natural skin texture. "
                "Keep the face clearly visible and lit with neutral studio key light."
            )
        elif role == "product":
            lines.append(
                f"- {idx} = EXACT PRODUCT: preserve 100% of shape, proportions, colourway, materials and label text."
            )
        elif role == "logo":
            lines.append(
                f"- {idx} = OFFICIAL LOGO: place cleanly without redrawing or distorting lettering."
            )
        elif role == "style_only":
            guard = (
                " Do NOT copy, blend or average any face, hair or person from this image."
                if has_face
                else ""
            )
            lines.append(
                f"- {idx} = STYLE, COMPOSITION, LIGHTING & COLOR PALETTE ONLY.{guard}"
            )
    return "\n".join(lines)


def apply_role_header(prompt: str, manifest: list[dict[str, str]], auto_header: bool = True) -> str:
    """Prepend the role-isolation header unless disabled or already explicitly mapped."""
    if not auto_header:
        return prompt
    header = build_role_header(manifest)
    if not header or ROLE_TAG_RE.search(prompt):
        return prompt
    return f"{header}\n\n{prompt}"


def call(url: str, key: str, payload: dict | None = None) -> dict:
    data = json.dumps(payload).encode() if payload is not None else None
    req = urllib.request.Request(url, data=data, method="POST" if data else "GET",
                                 headers={"Authorization": f"Key {key}", "Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=120) as r:
        return json.loads(r.read())


def generate(model: str, key: str, args: dict, timeout: int = 600) -> dict:
    job = call(f"{QUEUE}/{model}", key, args)
    status_url, response_url = job["status_url"], job["response_url"]
    start = time.time()
    while time.time() - start < timeout:
        st = call(status_url, key)
        if st.get("status") == "COMPLETED":
            res = call(response_url, key)
            res["_request_id"] = job.get("request_id")
            return res
        if st.get("status") in {"FAILED", "ERROR"}:
            raise RuntimeError(f"fal job failed: {st}")
        time.sleep(3)
    raise TimeoutError("fal job did not finish in time")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("prompts", type=Path)
    ap.add_argument("--model", required=True, help="fal model id, e.g. fal-ai/<model>")
    ap.add_argument("--out", type=Path, default=Path("out"))
    ap.add_argument("--aspect", default="4:5", choices=sorted(SIZES))
    ap.add_argument("--n", type=int, default=1, help="images per prompt")
    ap.add_argument("--face", action="append", default=[], help="presenter face photo (path or URL) — ordered first")
    ap.add_argument("--product", action="append", default=[], help="exact product photo (path or URL)")
    ap.add_argument("--logo", action="append", default=[], help="official logo file (path or URL)")
    ap.add_argument("--style-ref", action="append", default=[], help="style/layout reference only (path or URL)")
    ap.add_argument("--image-url", action="append", default=[], help="generic reference image URL/path")
    ap.add_argument("--no-role-header", action="store_true", help="do not prepend automatic REFERENCE ROLES header")
    ap.add_argument("--param", action="append", default=[], help="extra model parameter key=value")
    a = ap.parse_args()

    key = os.environ.get("FAL_KEY")
    if not key:
        print("generate_fal: set FAL_KEY in the environment", file=sys.stderr)
        return 2

    image_urls, manifest = build_reference_bundle(a.face, a.product, a.logo, a.style_ref, a.image_url)
    prompts = [p.strip() for p in a.prompts.read_text(encoding="utf-8").split("\n---\n") if p.strip()]
    a.out.mkdir(parents=True, exist_ok=True)
    log = []
    for i, raw_prompt in enumerate(prompts, 1):
        prompt = apply_role_header(raw_prompt, manifest, auto_header=not a.no_role_header)
        args = {"prompt": prompt, "num_images": a.n, "image_size": SIZES[a.aspect], "aspect_ratio": a.aspect}
        if image_urls:
            args["image_urls"] = image_urls
        for kv in a.param:
            k, _, v = kv.partition("=")
            args[k] = json.loads(v) if v[:1] in "[{0123456789tfn" and v not in {"", "none"} else v
        print(f"[{i}/{len(prompts)}] generating…", file=sys.stderr)
        res = generate(a.model, key, args)
        for j, img in enumerate(res.get("images", []), 1):
            path = a.out / f"{a.prompts.stem}-{i:02d}-{j}.png"
            urllib.request.urlretrieve(img["url"], path)
            log.append({"file": path.name, "model": a.model, "prompt": prompt,
                        "references": manifest,
                        "seed": res.get("seed"), "request_id": res.get("_request_id")})
            print(path)
    (a.out / f"{a.prompts.stem}.log.json").write_text(json.dumps(log, indent=2, ensure_ascii=False), encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
