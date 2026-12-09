# Face Likeness + Style Reference Fusion (`R57` + `R58`)

> Combining an uploaded **presenter face photo (`Image 1`)** with a **style reference (`Image 2`)** — even when the style reference contains a completely different person — without losing facial likeness or blending the two faces.

## 1 · The visual test

| `Image 1` · Supplied Face Reference | `Image 2` · Style Reference (different person!) | Output · Face + Style Fusion |
|---|---|---|
| ![Supplied presenter face reference](../assets/showcase/face-ref.jpg) | ![Style reference with different model](../assets/showcase/style-ref.jpg) | ![Final ad preserving Image 1 face in Image 2 style](../assets/showcase/face-style-result.jpg) |

## 2 · Why this works (`R57` protocol)

1. **Identity first, style second:** `Image 1` is always passed before `Image 2` (`--face` before `--style-ref` in `scripts/generate_fal.py`).
2. **Explicit role isolation:** the prompt locks `Image 1` as the exact facial identity (bone structure, eyes, freckles, natural pores, curly bob, tortoise-shell glasses) and forbids copying, blending or averaging the man's face, hair or clothing from `Image 2`.
3. **Neutral face key light, styled surroundings:** the face is lit with neutral studio key light so likeness stays 100% recognizable, while the cobalt backdrop, glossy 3D lime lettering and lime shoulder rim light carry `Image 2`'s graphic style.
4. **Zero occlusion on the face:** oversized 3D type (`"BRAND"` / `"CLARITY"`) sits behind her hair with <10% overlap.

Prompt file: [`prompts/face-likeness-and-style-transfer.txt`](prompts/face-likeness-and-style-transfer.txt) (passes `scripts/prompt_lint.py --strict`).

## 3 · CLI usage with `scripts/generate_fal.py`

```bash
python scripts/generate_fal.py examples/prompts/face-likeness-and-style-transfer.txt \
  --model fal-ai/<edit-model-id> \
  --face assets/showcase/face-ref.jpg \
  --style-ref assets/showcase/style-ref.jpg \
  --aspect 4:5 \
  --out out/face-style
```

`generate_fal.py` automatically orders `--face` as `Image 1` and `--style-ref` as `Image 2`, base64-encodes local files, and records the `references` role manifest in `.log.json`.

## 4 · `R58` Audit Result

```text
AUDIT (R58) — face-style-result (4:5)
1. TEXT & TYPOGRAPHY : transcribed verbatim ["BRAND", "CLARITY", "BOOK A CALL"] · 3D bevels crisp · <10% hair overlap · contrast ≥4.5:1 OK
2. FIDELITY          : presenter 100% recognizable as Image 1 (bone structure, eyes, freckles, natural pores, curly bob, tortoise-shell glasses) · zero blending with Image 2's male model OK
3. EFFECTS & PHYSICS : neutral studio face key light + electric-lime shoulder/hair rim light matching 3D lettering · zero cutout halo OK
4. THUMBNAIL & SAFE  : strong 1-second scan at 150px · 8% margins clear OK
5. HARD FAILS        : none
6. SCORE & VERDICT   : 19/20 — SHIP
```
