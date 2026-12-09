![Meta Ads Designer v6.8 — agency-grade social media ads: 3D typography, floating depth, product and presenter fidelity, mandatory audit](assets/showcase/hero-pro-showcase-en.jpg)

# Meta Ads Designer

### From a brief to agency-grade social ads — with a mandatory audit on every render.

An open-source AI agent skill that turns any product, brand or campaign brief into **studio-quality social media advertisements**: precision typography, sculpted 3D lettering, floating depth compositions, deliberate commercial effects, exact product or presenter face fidelity — and a **mandatory two-stage audit (`R58`) before delivery**.

[Agent Instructions](SKILL.md) · [Paste-in Chat Core](core.md) · [Quick Start](#quick-start) · [Style Atlas (41)](references/style-atlas-2026.md) · [Examples](examples/README.md)

![Version](https://img.shields.io/badge/version-6.8.0-222222)
![License](https://img.shields.io/badge/license-MIT-222222)
![Styles](https://img.shields.io/badge/styles-41_visual_languages-222222)
![Model independent](https://img.shields.io/badge/prompts-model_independent-222222)
[![CI](https://github.com/aievolutionpl/meta-ads-designer/actions/workflows/ci.yml/badge.svg)](https://github.com/aievolutionpl/meta-ads-designer/actions/workflows/ci.yml)

---

## Why this exists

Left to their defaults, image models produce recognizable AI slop: generic fonts, mangled logos, waxy AI faces, floating neon orbs, invented product details and text slapped on top of busy photos.

**Meta Ads Designer** teaches your AI agent (Claude Code, Codex, Cursor, Hermes, ChatGPT, Gemini) to direct like a **senior art director and commercial graphic designer**:

- **Research & clarify first (`R51`)** — inspects the brand, Meta Ad Library, competitors and reviews, asks 3–6 sharp questions once, then locks a decision note.
- **Commit to one of 41 visual languages (`R45`)** — from sculpted 3D type, floating studio levitation, presenter-led graphic heroes and high-speed splashes (`37–41`) to quiet editorial, proof of process and performance stickers.
- **Lock real product & presenter identity (`R03`, `R57`)** — preserves exact product geometry, materials and labels 1:1, and locks real presenter bone structure, natural skin pores, neutral face lighting and zero cutout halos.
- **Always audit before delivery (`R58`)** — lints prompts before spending credits (`scripts/prompt_lint.py`), then runs a mandatory 6-point post-render audit (verbatim text & diacritics transcription, 100% fidelity check, lighting/effect coherence, 150 px phone thumbnail test, `/20` rubric and one-decision fix loop).

---

## See the craft behind the result

The showcase above demonstrates four distinct commercial graphic directions verified across a two-round `R58` audit ([worked walkthrough & prompts](examples/10-graphic-craft-3d-and-presenter.md)):

| Ad | Visual Dialect ([Style Atlas](references/style-atlas-2026.md)) | Studio graphic decisions |
|---|---|---|
| **01 · Beverage (`PURE ENERGY`)** | `37` Sculpted 3D type + `38` Floating studio levitation | Levitating can across 3 Z-depth planes, real lime slices & crisp droplets, bevelled 3D extruded lettering unified under one studio key light and a flat high-contrast CTA pill |
| **02 · Personal Brand (`SCALE YOUR ADS`)** | `39` Presenter-led graphic hero | Authentic skin texture & exact facial geometry (`R57`), neutral face key light + cool shoulder rim light, zero cutout halo and oversized condensed headline layered cleanly behind the shoulders |
| **03 · Headphones (`PURE SOUND`)** | `40` Depth-sandwich product poster | Unchanged product anchored in front of extruded matte-yellow 3D block letters, realistic shadow cast onto the type and one clean floating spec pill (`40 H`) |
| **04 · Serum (`GLOW IN 7 DAYS`)** | `41` High-speed motion freeze & splash | Backlit golden liquid splash frozen at 1/4000s crispness, tack-sharp satin amber bottle and quiet upper serif headline well clear of the dropper cap |

The same system directs restrained editorial campaigns whenever the brand calls for calm precision:

![Editorial variation with natural light, quieter colours and clear hierarchy](assets/meta-ads-designer-editorial.png)

*Second demonstration board (editorial direction). Brand identity always outranks trend — from bold 3D graphic craft and levitation to quiet studio editorial.*

---

### Before vs. After: eliminating AI slop

| Dimension | Default AI prompt (before) | Meta Ads Designer 6.8 (after) |
|---|---|---|
| **Copy & typography** | “Best coffee in town! 🔥 Discover [BRAND]!” with generic default fonts *(blocked by `prompt_lint.py`)* | Named typeface class/weight or 3D material finish, short selling headline (`R52`), protected diacritics + explicit `no other text` |
| **Effects & depth** | Random neon glow, glowing orbs, flat pasted packshot | 3-plane floating choreography, unified studio key + rim light, grounded shadows and frozen high-speed splashes (`R56`) |
| **Product & presenter fidelity** | Hallucinated product shape, waxy plastic AI face | 1:1 product geometry/label lock (`R03`) + exact presenter facial identity, natural skin pores and zero cutout halo (`R57`) |
| **Verification** | Eyeballed “looks fine” | **Mandatory `R58` audit** pre- and post-render: `prompt_lint.py` + verbatim transcription, 100% fidelity inspection, 150 px thumbnail test, `/20` score & fix loop |

---

## How it works

```mermaid
flowchart LR
    A["Brief & research (R51)"] --> B["Format + style (1 of 41)"]
    B --> C["Prompt + pre-flight lint"]
    C --> D["AI image generation (R50)"]
    D --> E["Mandatory R58 audit"]
    E -->|"< 16/20 or hard fail"| C
    E -->|"≥ 16/20 · 0 hard fails"| F["Ship-ready creative"]
```

1. **Research & questions (`R51`)** — study the brand, Meta Ad Library, 2–3 competitors and reviews; ask 3–6 sharp questions once with defaults; write a decision note.
2. **Format & visual language (`R45`, `R46`)** — pick a persuasion skeleton backed by real proof and commit to one of **41 visual languages** (never mix two dialects in one frame).
3. **Graphic craft & fidelity (`R56`, `R57`)** — direct exact typography & diacritics, 3D/floating depth planes, unified studio light and strict reference locks for product or presenter likeness.
4. **Prompt & pre-flight audit (`R50`)** — compile exact quoted copy and run `scripts/prompt_lint.py` before spending credits.
5. **Mandatory post-render audit (`R58`)** — transcribe every visible word verbatim, inspect product/presenter fidelity at 100%, verify lighting/shadows and 150 px thumbnail readability, score `/20`, and iterate one decision at a time until clean PASS.

Prompt-only requests finish with the pre-flight prompt audit. The agent never scores an image it has not seen.

---

## Quick start

### Option 1 — As an AI agent skill (Claude Code, Codex, Cursor, Hermes, Antigravity)

Clone the repository into your agent's skills directory:

```bash
git clone https://github.com/aievolutionpl/meta-ads-designer.git
```

The entrypoint is [SKILL.md](SKILL.md). See [INSTALL.md](INSTALL.md) for host-specific setup.

### Option 2 — In any AI chat (ChatGPT, Claude, Gemini)

Paste [core.md](core.md) as custom instructions (or attach it to the chat), then send your brief:

> Design a 4:5 Instagram ad for my craft lime energy drink. Attached is the exact can photo (preserve 1:1). Style: floating studio levitation + sculpted 3D typography. Headline: “PURE ENERGY”, CTA pill: “SHOP NOW”. Keep studio lighting unified, avoid neon glow, and run a full R58 audit before delivering.

---

## What's new in 6.8

- **`R56` · Commercial graphic craft** — dedicated studio guide [graphic-craft-3d-and-fidelity.md](references/graphic-craft-3d-and-fidelity.md) covering optical kerning, multilingual diacritic protection, 5 sculpted 3D lettering finishes (extruded matte block, brushed chrome, inflated vinyl, bevelled acrylic, layered die-cut), 3-plane floating choreography and commercial effects vs. AI slop.
- **`R57` · Product & presenter face fidelity** — strict reference preservation blocks for 1:1 physical products and real founders/presenters (facial geometry, natural skin texture, neutral skin key light, edge rim separation, zero cutout halo).
- **`R58` · Mandatory always-on audit** — structured 6-point audit block in [qa-gate.md](references/qa-gate.md) §7, new hard fails (`R56-type-break`, `R57-likeness`), and vague-typography detection (`R17`) in `scripts/prompt_lint.py`.
- **5 new visual dialects (`37–41`)** in [Style Atlas 2026](references/style-atlas-2026.md): *Sculpted 3D type hero*, *Floating studio levitation*, *Presenter-led graphic hero*, *Depth-sandwich dynamic product poster*, and *High-speed motion freeze & splash* (**41 total**).
- **2026 platform readiness (`R45`–`R55`)** — 4:5 default (1440×1800), unified 9:16 safe zones (14% top / 35% bottom), Advantage+ machine remix protection, Andromeda concept diversity, Ad Library signal-decay checks and EU AI Act Art. 50 provenance discipline.

---

## Repository map

| Resource | Purpose |
|---|---|
| [SKILL.md](SKILL.md) | Agent entrypoint, workflow and resource routing |
| [core.md](core.md) | Self-contained instruction file for any AI chat |
| [Visual Advertising Engine](visual-advertising-engine.md) | Canonical rules `R01`–`R58` (single source of truth) |
| [Graphic craft, 3D & fidelity](references/graphic-craft-3d-and-fidelity.md) | Precision typography, 3D lettering, floating depth, studio effects, product & presenter likeness |
| [Style atlas 2026](references/style-atlas-2026.md) | 41 visual languages, signal-decay check and reference-board DNA |
| [QA gate & R58 audit](references/qa-gate.md) | Prompt linter (`scripts/prompt_lint.py`), 3 QA layers & mandatory `R58` audit card |
| [Discovery & research](references/discovery-and-research.md) | Brand/Ad Library research, discovery questions, decision note & audit loop |
| [Art direction](references/art-direction.md) | Turning a marketing claim into a visible visual mechanism |
| [Prompt craft](references/prompt-craft.md) | Model-independent prompt structure & pre-flight checklist |
| [Static ad formats](references/static-ad-formats.md) | 15 persuasion skeletons matched to real proof and funnel stage |
| [Layout system](references/layout-system.md) | Grids, 8% safe margins, type scale and contrast specs |
| [Creative diagnostics](references/creative-diagnostics.md) | Ads Manager CSV diagnostics (`scripts/creative_diagnostics.py`) → next brief |
| [Platform compliance](references/platform-compliance.md) | Safe zones, Advantage+ remix controls, AI info labels & EU AI Act |
| [Worked examples](examples/README.md) | Real-structure briefs, linted prompts & two-round `R58` audit walkthroughs |

---

## Verification & development

```bash
pip install -r requirements.txt
python scripts/check_docs.py
python scripts/test_qa.py
python scripts/test_diagnostics.py
python scripts/test_prompt_lint.py
python scripts/prompt_lint.py examples/prompts/*.txt
```

See [CONTRIBUTING.md](CONTRIBUTING.md) and [CHANGELOG.md](CHANGELOG.md).

---

Created by **AI Evolution Labs** · [MIT License](LICENSE) · [aievolutionlabs.io](https://aievolutionlabs.io/)

<details>
<summary>🇵🇱 Polish documentation</summary>

Polska wersja dokumentacji znajduje się w [docs/README.pl.md](docs/README.pl.md).

</details>
