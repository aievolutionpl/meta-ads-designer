![Meta Ads Designer v6.8 — agency-grade social media ads: 3D typography, floating depth, product and presenter fidelity, mandatory audit](assets/showcase/hero-pro-showcase.jpg)

# Meta Ads Designer

### From a brief to agency-grade social ads — with a mandatory audit.

An AI agent skill that turns a brief into **studio-quality social media ads**: precision typography with clean diacritics, sculpted 3D lettering, floating depth compositions, deliberate graphic effects, exact product or presenter face fidelity — and a **mandatory audit before every delivery**.

[Polski](README.md) · [Agent instructions](SKILL.md) · [Quick start](#quick-start) · [Examples](examples/README.md)

![Version](https://img.shields.io/badge/version-6.8.0-222222)
![License](https://img.shields.io/badge/license-MIT-222222)
![Model independent](https://img.shields.io/badge/prompts-model_independent-222222)
[![CI](https://github.com/aievolutionpl/meta-ads-designer/actions/workflows/ci.yml/badge.svg)](https://github.com/aievolutionpl/meta-ads-designer/actions/workflows/ci.yml)

## What the skill does

It teaches an agent to direct like a **senior art director and commercial graphic designer**: pick one clear message, commit to one of **41 visual languages**, engineer crisp flat or 3D typography, build Z-depth (floating levitation, depth-sandwich, high-speed splash), lock product and presenter likeness to the real reference — and **always run an adversarial audit (`R58`)** before shipping.

Use it for Meta/Instagram/TikTok ads, personal-brand creatives, posters, product photography and campaign concepts. Request a prompt alone or pair it with any image model. The craft guidance is model-independent.

## See the decisions behind the result

The showcase board above demonstrates four distinct commercial graphic directions verified across a two-round `R58` audit ([worked walkthrough and prompts](examples/10-graphic-craft-3d-and-presenter.md)):

| Ad | Style Dialect (Atlas 2026) | What makes it look senior-designed |
|---|---|---|
| **01 · Beverage (“PEŁNA MOC”)** | `37` Sculpted 3D type + `38` Floating studio levitation | Levitating can across 3 depth planes, fresh lime slices & droplets, bevelled 3D extruded lettering unified under one studio key light, crisp Polish `Ł` and a clean flat CTA pill |
| **02 · Personal brand (“SKALUJ REKLAMY”)** | `39` Presenter-led graphic hero | Authentic skin texture & exact facial geometry (`R57`), neutral face key light + cool shoulder rim light, zero cutout halo and oversized display type layered cleanly behind the shoulders |
| **03 · Headphones (“CZYSTY DŹWIĘK”)** | `40` Depth-sandwich product poster | Unchanged product anchored in front of extruded yellow 3D type, real shadow cast onto the letters, unobstructed `Ź` and `Ę`, and one crisp floating spec pill (`40 H`) |
| **04 · Serum (“BLASK W 7 DNI”)** | `41` High-speed motion freeze & splash | Backlit golden liquid splash frozen at 1/4000s crispness, tack-sharp frosted glass bottle and clean serif headline breathing in the quiet upper third |

The same skill also directs quieter editorial campaigns when the brand calls for restraint:

![Editorial variation with natural light, quieter colours and clear hierarchy](assets/meta-ads-designer-editorial.png)

*A second demonstration board (editorial direction). The skill matches the visual language to the brand — from bold 3D graphic craft and levitation to quiet editorial.*

### Anti-slop in practice: before vs after

| Dimension | Default AI prompt (before) | Meta Ads Designer 6.8 (after) |
|---|---|---|
| **Copy & typography** | “Best coffee in town! 🔥 Discover [BRAND]!” with default fonts & broken diacritics *(blocked by `prompt_lint.py`)* | Named typeface class or 3D finish, short quoted headline with exact diacritics (`Ł`, `Ź`, `Ę`, `Ó`) + explicit `no other text` |
| **Effects & depth** | Random neon glow, glowing orbs, flat pasted packshot | 3-plane floating choreography, unified studio key+rim light, grounded shadows and high-speed frozen splashes (`R56`) |
| **Product & presenter fidelity** | Hallucinated product shape, waxy plastic AI face | 1:1 product geometry/label lock (`R03`) + exact presenter bone structure, natural skin pores and zero cutout halo (`R57`) |
| **Verification** | Eyeballed “looks good” | **Mandatory `R58` audit** pre- and post-render: `prompt_lint.py` + verbatim transcription, 100% fidelity inspection, thumbnail test, `/20` rubric & fix loop |

## New in 6.8: commercial graphic craft & mandatory always-on audit

- **`R56` · Graphic designer craft (3D typography, floating depth & deliberate effects).** Dedicated guide [graphic-craft-3d-and-fidelity.md](references/graphic-craft-3d-and-fidelity.md) covering optical kerning & diacritic protection, five studio 3D lettering finishes (extruded matte block, brushed chrome, inflated vinyl, bevelled acrylic, layered die-cut), 3-plane floating choreography and the exact boundary between commercial studio effects and AI slop.
- **`R57` · Presenter & product likeness fidelity.** Hard preservation contracts for 1:1 physical products (geometry, materials, labels) and real presenters/founders (facial structure, natural skin pores, neutral key light on skin tones, colour-matched edge rim light, zero cutout halo).
- **`R58` · Always audit before delivery.** No creative ships unaudited: pre-flight prompt lint (`scripts/prompt_lint.py` now also catches vague `"modern sans-serif"` under `R17`), followed by a mandatory 6-point post-render audit block (verbatim transcription & diacritics, 100% product/presenter fidelity, lighting/effect physics, 150px thumbnail test, `R56-type-break` / `R57-likeness` hard fails, `/20` score and one-decision fix loop below 16/20).
- **Five new commercial graphic dialects (styles 37–41)** in [Style atlas 2026](references/style-atlas-2026.md): *Sculpted 3D type hero (37)*, *Floating studio levitation (38)*, *Presenter-led graphic hero (39)*, *Depth-sandwich dynamic product poster (40)* and *High-speed motion freeze & splash (41)* — **41 visual languages** total.
- **Worked examples & real audit log:** [10-graphic-craft-3d-and-presenter.md](examples/10-graphic-craft-3d-and-presenter.md) and ready-to-lint prompts [graphic-craft-3d-and-presenter.txt](examples/prompts/graphic-craft-3d-and-presenter.txt).

### Core foundations from 6.0–6.7

- **Always generated by AI from scratch (`R50`) + research & ask first (`R51`).** Research the brand, Meta Ad Library, competitors and reviews, ask 3–6 sharp questions once with defaults, and generate the complete ad (imagery, headline and layout) natively.
- **The words must sell (`R52`).** Five-question sell test on every headline — concrete benefit and proof over generic mood lines.
- **41-style atlas + 15 static persuasion formats (`R45`–`R48`).** One committed visual language per creative, formats gated by real proof, unified 2026 Reels/Stories safe zones (14% top, 35% bottom) and 4:5 export at 1440×1800.
- **Signal decay, machine remix & EU AI Act (`R53`–`R55`).** Check the Ad Library before borrowing trend cues, design layered central compositions that survive Advantage+ remix, and never pass generated images off as real records.

## How it works

```mermaid
flowchart LR
    A["Brief & research"] --> B["Format + style (1 of 41)"]
    B --> C["Prompt + pre-flight lint"]
    C --> D["AI generation"]
    D --> E["Mandatory R58 audit"]
    E -->|"< 16/20 or fail"| C
    E -->|"≥ 16/20 · 0 fails"| F["Ready ad"]
```

1. **Research and questions (`R51`)** — study the brand, Ad Library and competitors, ask 3–6 questions, write a decision note.
2. **Format and style (`R45`, `R46`)** — pick a persuasion skeleton supported by real proof and one of 41 visual languages (including 3D type, floating levitation, presenter hero, editorial, craft).
3. **Craft and fidelity (`R56`, `R57`)** — specify exact typography & diacritics, 3D/floating depth planes, unified studio light and preservation locks for product or presenter likeness.
4. **Prompt + pre-flight (`R50`)** — compile exact quoted copy and run `scripts/prompt_lint.py`.
5. **Mandatory audit & fix loop (`R58`)** — transcribe every visible word, inspect product/presenter fidelity at 100%, check shadows/effects and thumbnail readability, score `/20`, and iterate one decision at a time until clean PASS.

Prompt-only requests stop at pre-flight prompt audit. The agent never scores an image it has not seen.

## Quick start

### In a chat

Paste [core.md](core.md) as an instruction or add it as conversation material. Then give a short brief:

> Design a 4:5 Instagram ad for my craft lime tonic. Attached is the exact can photo (preserve 1:1). Style: floating studio levitation + sculpted 3D typography. Headline: “PEŁNA MOC”, CTA pill: “ZAMÓW TERAZ”. Protect the Polish “Ł”, keep studio lighting unified, and run a full R58 audit before delivering.

### As an agent skill

Clone the repository and place the whole directory in your agent's skills folder:

```bash
git clone https://github.com/aievolutionpl/meta-ads-designer.git
```

[SKILL.md](SKILL.md) is the entrypoint. See [INSTALL.md](INSTALL.md) for host-specific setup.

## What eliminates AI-slop

- **One focal anchor & crisp depth.** Product, presenter or sculpted 3D headline commands the eye in one second.
- **Precision typography.** Named class/weight/width or 3D material finish, balanced breaks and protected diacritics (`ą ć ę ł ń ó ś ź ż`).
- **True product & presenter fidelity (`R03`, `R57`).** References act as technical documents — zero warped labels and zero waxy AI faces.
- **Deliberate studio effects (`R56`).** One shared key light, grounded shadows and 3 depth planes instead of random neon glow or sparkles.
- **Always audited (`R58`).** Verbatim transcription, 100% inspection and thumbnail test on every creative before delivery.

## Repository guide

| Resource | Purpose |
|---|---|
| [SKILL.md](SKILL.md) | Agent instructions and resource routing |
| [core.md](core.md) | Self-contained chat instruction |
| [Graphic craft, 3D & fidelity](references/graphic-craft-3d-and-fidelity.md) | Typography craft, sculpted 3D lettering, floating depth, studio effects, product & presenter fidelity |
| [Art direction](references/art-direction.md) | Marketing goal to composition and typography |
| [Prompt craft](references/prompt-craft.md) | Writing and pre-flight auditing prompts |
| [Discovery and research](references/discovery-and-research.md) | Research, pre-generation questions, decision note, mandatory post-render audit |
| [Style atlas 2026](references/style-atlas-2026.md) | 41 visual languages (including 37–41: 3D type, floating, presenter, depth-sandwich, splash) |
| [Static ad formats](references/static-ad-formats.md) | Persuasion skeletons, proof, funnel and vertical fit |
| [Visual Advertising Engine](visual-advertising-engine.md) | Canonical rules R01–R58 |
| [QA gate](references/qa-gate.md) | Prompt linter (`scripts/prompt_lint.py`), 3 QA layers & mandatory `R58` audit card |
| [3D, floating & presenter examples](examples/10-graphic-craft-3d-and-presenter.md) | Four studio briefs, ready prompts and a real two-round `R58` audit |
| [Layout system](references/layout-system.md) | Starting values for grids, margins and type |
| [Creative diagnostics](references/creative-diagnostics.md) | From an Ads Manager export to the next brief (`scripts/creative_diagnostics.py`) |
| [Platform guidance](references/platform-compliance.md) | Safe zones, text limits, Advantage+ remix, AI labels, EU AI Act |
| [More examples](examples/README.md) | Briefs, prompts and design decisions |

## Validation and contributions

```bash
pip install -r requirements.txt
python scripts/check_docs.py
python scripts/test_qa.py
python scripts/test_diagnostics.py
python scripts/test_prompt_lint.py
python scripts/prompt_lint.py examples/prompts/*.txt
```

Documentation checks validate links (including images), rule references, frontmatter and version parity (`SKILL.md`, `plugin.json`, README badges and `CHANGELOG.md`). Image QA measures technical properties; full composition, spelling and fidelity verification runs through the `R58` visual audit.

See [CONTRIBUTING.md](CONTRIBUTING.md) and [CHANGELOG.md](CHANGELOG.md).

---

Created by **AI Evolution Labs** · [MIT License](LICENSE) · [aievolutionlabs.io](https://aievolutionlabs.io/)
