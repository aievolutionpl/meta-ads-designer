# Changelog

All notable changes to Meta Ads Designer. Versions follow [SemVer](https://semver.org/): a MAJOR bump means the file layout or rule identifiers changed in a way that affects anyone who installed or forked the plugin.

---

## [6.8.0] · 2026-12-09

Commercial graphic craft upgrade: precision typography, sculpted 3D lettering, floating studio depth, exact product & presenter face fidelity, mandatory always-on audit, and a brand-new README showcase.

### Added
- **`R56` Graphic designer craft (3D typography, floating depth & deliberate effects):** precision kerning/alignment, Polish & European diacritic breathing room (`ą ć ę ł ń ó ś ź ż`), sculpted 3D lettering finishes (extruded matte block, brushed chrome, inflated vinyl, bevelled acrylic), depth-layered type occlusion budget (≤ 15–20%), 3-plane floating choreography and deliberate commercial effects unified by one shared light direction. Adds hard-fail ID `R56-type-break`.
- **`R57` Presenter & product likeness fidelity:** locks 1:1 product geometry, finish and labels alongside strict facial likeness preservation for real presenters/founders (bone structure, eye spacing, hairline, natural skin pores, neutral face key light, crisp edge rim separation and zero cutout halo). Adds hard-fail ID `R57-likeness`.
- **`R58` Always audit before delivery:** enforces a mandatory two-stage audit (pre-generation linter + post-generation 6-point structured audit card with verbatim transcription, diacritic verification, likeness/product check, effects physics, thumbnail test and one-decision fix loop below 16/20).
- **`references/graphic-craft-3d-and-fidelity.md`:** complete studio craft reference for typography, 3D lettering materials, 3-plane floating compositions, effects vs AI slop, product lighting elevation and presenter integration.
- **Five new commercial graphic dialects (styles 37–41)** in `references/style-atlas-2026.md`: Sculpted 3D type hero (37), Floating studio levitation (38), Presenter-led graphic hero (39), Depth-sandwich dynamic product poster (40), and High-speed motion freeze & splash (41) — bringing the atlas to 41 visual languages.
- **`examples/10-graphic-craft-3d-and-presenter.md`** and **`examples/prompts/graphic-craft-3d-and-presenter.txt`**: four worked commercial graphic briefs with ready-to-lint prompts and a real two-round R58 audit walkthrough.
- **New README hero showcase (`assets/showcase/hero-pro-showcase.jpg`):** four agency-grade 4:5 social media ads demonstrating 3D typography, floating depth, presenter likeness, depth-sandwich product hero and high-speed splash (audited across two rounds under R58).

### Changed
- **`references/qa-gate.md`:** expanded Layer 2 vision JSON with `diacritics_intact`, `typography_craft_issues`, `presenter_likeness_matches_reference`, `presenter_issues_observed` and `graphic_effects_coherence`; added §7 Mandatory Always-On Audit Block (`R58`).
- **`scripts/prompt_lint.py` & `scripts/test_prompt_lint.py`:** added `R17` vague-typography warning (`modern sans-serif`, `clean font`, etc.) and updated `R05` exception wording to include styles 37–41.
- **`scripts/check_docs.py`:** extended link checker to verify `.jpg`/`.jpeg`/`.webp` image links and check `.claude-plugin/plugin.json` version parity against `SKILL.md`.
- **`SKILL.md`, `core.md`, `design-rules.md`, `references/discovery-and-research.md`, `references/prompt-craft.md`, `references/anti-slop-registry.md`, `README.md`, `README.en.md`, `examples/README.md`, `.claude-plugin/plugin.json`.**

### Fixed
- Removed a stray `undefined` code block in `examples/06-readme-showcase.md`.

## [6.7.0] · 2026-11-10

### Added

- Seven reference-led styles, 30–36, for furniture, physical retail and social service ads. Each includes a selection cue, composition, prompt fragment and failure mode.
- Style routing for both the agent skill and the standalone core, plus ready-to-lint examples for retail, lifestyle and single-frame social compositions.

## [6.6.0] — 2026-10-29

The October 2026 refresh: what changed in the feed, in Meta's machinery and in EU law since September, and a linter that catches failed prompts before they cost a render. Researched from October 2026 trade coverage of Meta's ad updates, 2027 design-trend forecasts and practitioner summaries of the EU AI Act. Secondhand facts are labelled as such.

### Added
- **`R53` Check the signal before you borrow it.** A trend cue that three competitors already run in the Ad Library has decayed. The October 2026 list: serif on warm paper (the AI-company look), dithering, ASCII, pixel grids, scanlines, grain and halftone overlays.
- **`R54` Design for machine remix.** Advantage+ expands, re-texts, generates variants and turns statics into video (static-to-video reported GA on 6 October 2026). Layers, central critical content, extendable edges, a still that works as a first frame, named enhancement controls and Restricted Words.
- **`R55` Never let a generated image pass as a record.** No generated customers, staff, events, places, before/afters or making-of presented as real. Visible disclosure when a photoreal scene could pass as authentic (EU AI Act Article 50, from 2 August 2026), and a generation log with every ad.
- **Styles 27–29** in `style-atlas-2026.md`: proof of process (with a provenance strip), cut-paper collage, contact sheet with mark-up. New §1a, the October 2026 refresh: proof of process, base-and-spike colour, poster-scale type touching two edges, scanned texture, collage and surreal humour.
- **`scripts/prompt_lint.py`**: lints prompt files before generation. FAIL on placeholders, quoted copy without "no other text", copy slop and fake functional UI; WARN on long headlines, questions, em dashes, density adjectives, decayed cues, visual slop, evidence words and a missing ratio. Negated mentions pass. Self-test `scripts/test_prompt_lint.py`; CI lints the repo's own example prompts.
- **`examples/09-october-2026-craft-styles.md`** and `examples/prompts/craft-collage-styles.txt`: three worked briefs for the new styles.

### Changed
- `platform-compliance.md` §6: October 2026 status (static-to-video, Muse Image variants, Generative Recommender, Creator Marketing Hub, Reels inventory), the EU AI Act disclosure, and a machine remix checklist (§6e). Sources move to §6f.
- `variation-matrix.md` §6: practice notes on similarity indicators, ads per ad set and carousels as a distinct format.
- `discovery-and-research.md`: research now checks the planned trend cue and the availability of real process photos.
- `SKILL.md`, `core.md` §20, both READMEs, `qa-gate.md` §5, `anti-slop-registry.md` §4, `CONTRIBUTING.md`, CI.

### Fixed
- The quick-start headline in both READMEs and example 05 used a mood line that fails the R52 sell test. They now use the sell-test rewrite.

`R01`–`R52` are unchanged — additive, no renumbering.

---

## [6.5.0] — 2026-09-24

### Added
- **Styles 24–26:**
  - geometric promo banner, the classic retail/real-estate template done well: one offer, one CTA pill, no placeholder text, the product breaking out of its colour block;
  - tonal product launch, with everything tuned to the product's colour, two product views and ghost model letters, plus reseller trademark guardrails;
  - screen spill, a carousel or lookbook unfolding out of an isometric phone.
- Brief-need rows for sales, launches and carousels.

---

## [6.4.0] — 2026-09-24

### Added
- **Mockup dialects, styles 17–23** in `style-atlas-2026.md`: floating device stack, laptop/desktop hero, billboard in situ, printed piece, isometric feed grid, before/after phone pair, packaging/merch. They come with **mockup craft rules**: real inner content, one hero object, tilt plus one light plus a contact shadow, readable at thumbnail size, no device logos, headline outside the device. Integrity notes cover billboard visualisations and fair before/after comparisons.
- Three more skill-promo prompts (device stack, before/after, billboard) in `examples/prompts/skill-promo-styles.txt`.

---

## [6.3.0] — 2026-09-24

### Added
- **Social-service dialects, styles 13–16** in `style-atlas-2026.md`: 3D clay platform mockup, phone-in-hand with giant ghost type, script accent with frame shape, and 3D service promo (dark and light variants). Each has its DNA, fit, prompt fragment and failure mode, plus guardrails: official platform logos only and never implied endorsement, obvious mockups instead of fake tappable UI, real inner content, no uncanny faces.
- **Format 3.16 Service promo (benefit chips)** and an agency row in format-by-vertical.
- **`examples/prompts/skill-promo-styles.txt`**: four prompts promoting this skill, one per new style.

### Changed
- `anti-slop-registry.md` §1b marks the new styles as a deliberate R42 exception; `core.md`, `SKILL.md` step 3 and both READMEs now list sixteen languages.

---

## [6.2.0] — 2026-09-24

### Added
- **`R52` The words must sell.** A five-question sell test (what is it · why me · why believe it · why now · only we could say it) runs on every on-image string. Mood lines, unproven superlatives and generic questions count as copy slop and a hard fail. Added to `headline-system.md` §0 with before/after rewrites, `core.md` §11a and the `SKILL.md` decision steps.
- **AI-generated README showcase** (`assets/showcase/`): a hero and three ads generated from the skill's prompts, analysed in `examples/08-generated-showcase.md`. The analysis covers text transcription, defects and R52 copy failures, and `prompts/readme-showcase-v2.txt` carries the round-2 selling hooks.

---

## [6.1.0] — 2026-09-24

### Fixed
- **5.11.0 and 6.0.0 now reach `main`.** The previous merge only carried 5.10.0.
- **R50 contradictions removed.** Older guidance in core, the engine, the charter, headline system, model routing, prompt library, QA gate, layout system, hospitality and niche playbooks, style atlas and static formats told the agent to typeset text or compose logos in code (Mode B). It now says to generate with quoted copy, pass references and transcribe the result. Mode B survives only as an explicit-request fallback, and examples 00, 01 and 04 carry the R50 note.

### Added
- **`scripts/generate_fal.py`**: generates ads through fal.ai's queue API from a prompt file, saves the images and a reproducibility log (model, prompt, seed, request id). Standard library only; needs `FAL_KEY`.
- **`examples/08-generated-showcase.md`** and `examples/prompts/readme-showcase.txt`: the full R51 loop and three ready prompts for the README showcase.

---

## [6.0.0] — 2026-09-24

Doctrine change, hence the major version: final ads are always generated by an AI image model, and the agent researches and asks before it generates.

### Added
- **`R50` Generated, never coded.** Every final ad (imagery, headline, copy, layout) comes out of an image model: an API model, Codex or the host's tool. HTML, code or programmatic overlays are used only on explicit request. It overrides every earlier "Mode B / deterministic composition / typesetting handoff" instruction. Text reliability now comes from quoted copy with diacritics, "no other text", hierarchy and position, reference images with roles, post-render transcription, and regeneration or targeted model edits.
- **`R51` Research and ask before generating.** Research the brand site, Meta Ad Library, competitors, reviews and season. Ask 3–6 questions in one message, each with a default. Write a decision note, then prompt, generate and analyse each result.
- **`references/discovery-and-research.md`**: research table, question bank, decision-note template and the post-generation analysis order.

### Changed
- `SKILL.md` (new first section, generation-first text contract, analysis step, description), `core.md` §0 and §12, `prompt-craft.md` §2, the engine's precedence note, `design-rules.md` §4, both READMEs, and notes on examples 02, 03, 05 and 07.

### Removed
- The HTML-typeset Style Atlas board (`assets/style-atlas-2026.png`, `assets/generated/style-atlas.html`). A coded board contradicted R50.

---

## [5.11.0] — 2026-09-24

Skills as repeatable jobs, following Metaflow's overview of Claude skills for Meta ads (CPA diagnostics, creative fatigue detection, competitor creative analysis).

### Added
- **`R49` Diagnose before you redesign**: read results first, stop at the first broken funnel step, and change only the creative decision it points to.
- **`references/creative-diagnostics.md`**: input and output contracts, a symptom → cause → change table, and guardrails against claiming causation.
- **`scripts/creative_diagnostics.py`**: reads an Ads Manager CSV export (comma, semicolon or tab; Polish decimal commas), compares each ad with the account median, flags fatigue, weak hook, weak hold, low CTR, high CPM, high CPA and winners, and prints the next-brief action for each. Standard library only; `scripts/test_diagnostics.py` in CI.

### Changed
- **`SKILL.md`**: campaign requests deliver a package (working note, prompt, typesetting handoff, per-placement output, landing continuity line); results route to diagnostics first.
- **`core.md`** §19a, the engine, both READMEs, the charter and CI.

---

## [5.10.0] — 2026-09-24

The 2026 feed layer: what current Meta ads look like, which structures persuade, and what changed on the platform. Researched from Behance and Dribbble portfolio patterns, Penji's Meta design guidance, Meta's Ads Guide and about thirty 2026 sources on creative performance, trends and placement changes. Third-party figures are labelled as such and never presented as promised results.

### Added
- **`R45` Commit to one visual language** — a style is a complete language (type, colour, image treatment, layout, one signature device). One per creative; brand identity outranks trend; imperfection is a process choice, not a filter; a portfolio board is not an ad.
- **`R46` Format follows proof and funnel** — choose the persuasion skeleton before the style. A format exists only when its proof exists: no verified number, no stat drop; no real review, no review card.
- **`R47` Diversity is delivery** — Meta's Andromeda retrieval groups near-identical creatives. Campaign sets vary persona, motivation, hook, format and style; controlled tests still rotate one variable.
- **`R48` Design for the 2026 placement system** — the unified March 2026 Stories/Reels safe zone (top 14%, bottom 35%, sides 6%), 4:5 export at 1440×1800, text-field truncation, Advantage+ enhancements including image expansion and generated backgrounds, "AI info" labels, and a new hard fail, `R48-fake-ui`, for fake play buttons, close icons and notification badges.
- **`references/style-atlas-2026.md`** — twelve visual languages (oversized type, colour-block still life, direct-flash editorial, cinematic coloured light, quiet minimal, documentary phone-real, native interface, performance sticker, tactile zine, reality warp, seasonal world, device-in-hand), each with DNA, fit, a model-independent prompt fragment and its typical failure; format pairings; trend slop; a method for reading reference boards, worked on the Behance "meta advertising" page.
- **`references/static-ad-formats.md`** — fifteen static formats with 4:5 skeletons, copy budgets, proof requirements and integrity rules; funnel fit; format by vertical; hook-to-format pairings; carousel sequencing.
- **`examples/07-2026-style-directions.md`** — five fictional format-plus-style briefs with prompts and typesetting handoffs, and one Andromeda-ready campaign set.
- **`assets/style-atlas-2026.png`** and its source `assets/generated/style-atlas.html` — six deterministic, typeset demonstration ads for the README.

### Changed
- **`scripts/qa.py`** — the 9:16 keep-out now follows Meta's unified safe zone, expressed as a share of height and measured from the canvas edge (the stricter of margin and chrome wins). Previously the fixed 250px/320px values were added on top of the margin, which both over-restricted the top and let copy sit in the Reels action area at the bottom. The format check accepts Meta's recommended 1440×1800 (4:5) and 1440×2560 (9:16) exports. Three new self-tests.
- **`references/qa-gate.md`** — the vision pass returns `visual_language` (flags `"mixed"`, R45) and `fake_functional_ui` (`R48-fake-ui`).
- **`references/platform-compliance.md`** — new §6: text fields, text-on-image guidance, Advantage+ design consequences, AI disclosure and misleading formats, with sources.
- **`references/variation-matrix.md`** — new §6 on concept diversity for delivery, with a persona × motivation concept grid.
- **`references/creative-performance-loop.md`** — fatigue signals and refresh rhythm from 2026 benchmarks.
- **`references/hook-engineering.md`**, **`references/anti-slop-registry.md`** (§1b, 2026 tells), **`references/niche-playbooks.md`**, **`references/layout-system.md`**, **`core.md`** (§20), **`design-rules.md`**, **`SKILL.md`** — the new layer wired into the workflow, the routing table and the paste-in inject.

`R01`–`R44` are unchanged — additive, no renumbering.

---

## [5.9.0] — 2026-09-09

Model-independent art direction and prompt craft.

- Reworked the entrypoint around marketing intent, composition, prompt writing and actual-output critique with progressive reference loading.
- Added R42–R44: contextual design taste, marketing-to-visual decisions and separate prompt/image quality checks.
- Added art-direction and prompt-craft references and fictional worked prompts for typography, food and services.
- Qualified older style bans and photographic defaults; graphic flyers and deliberate brand palettes are valid.
- Distinguished concept exploration from controlled tests and clarified image-QA heuristic limits.
- Corrected the universal headline-ratio assumption: hierarchy must fit actual copy.

## [5.8.0] — 2026-08-24

An **edit-discipline** pass, and the second half of the artifact story. `5.7.0` covered artifacts you generate; this covers the ones you *edit* into existence — which is most of them, because most commercial image work is changing an image that already exists rather than making a new one.

The dominant failure in that work is not a dirty texture. It is the model rebuilding what nobody asked it to touch: replace the stove, get a redesigned room; change the clothing, get a different face. An edit instruction with no preservation contract reads as a licence to re-solve the whole frame.

### Added
- **`R41` Minimal Effective Edit** — preserve what already works, change only what was requested. Every edit prompt carries two slots and never one: `EDIT INSTRUCTIONS` and `PRESERVE`. Defines the default preserve-list, one-element-per-turn, integration as part of the instruction (scale, perspective, contact shadows, reflections), and the edit priority order in which **reference accuracy outranks creative improvement**.
- **Four new artifact modes, E–H**, in `references/artifact-control.md` §7 — **reference drift**, **edge halo / texture bleed**, **duplication / warped geometry**, and **overload**. All four are one failure at bottom: too much requested in one turn.
- **`references/artifact-control.md` §8 — the preservation contract**, with copy-paste blocks for scenes/interiors, faces and products, plus an integration block for placing an object into an existing scene.
- **`references/artifact-control.md` §11 — failure recovery**, a symptom→remedy table covering all eight modes, so a dirty output is diagnosed rather than re-rolled.
- **`references/prompt-library.md`** — a full reference-image edit template built on the preservation contract, the three preservation blocks as a lookup table, and the four rules that govern edits.

### Changed
- **`R40` mode C is now the image-family model.** The `5.7.0` rule ("one image per fresh session") was too blunt — it forbade the legitimate case of iterating on the image you just made. The accurate rule is **one concept = one image family = one session**: direct iterations (angle, lighting, framing, one object, a text fix) stay in the session; a new concept, scene or campaign direction opens a fresh one. The failure everyone actually hits is running a *new family inside an old one*.
- **`references/artifact-control.md`** — restructured into two families, generation artifacts (A–D) and edit artifacts (E–H); sections renumbered to 13; the pre-flight checklist gains an edit branch.
- **`references/qa-gate.md`** — the vision pass returns `edge_halo_or_bleed`, `duplicated_or_warped` and `unrequested_changes`; two new hard fails, `R41-drift` and `R41-halo`. On an edit, the image is diffed against its reference: whatever changed beyond the one requested thing is a defect.
- **`SKILL.md`** — core rules grow to 24; step 4 gains the edit branch; step 5 diffs edits against the reference and routes failures through the recovery table.
- **`visual-advertising-engine.md`** — 40 rules → 41.
- **Constraint discipline** — use only the negatives a scene can actually produce. Every possible constraint in one prompt dilutes the ones that matter; there is no point banning malformed hands in a packshot with no people.
- **Micro-detail: reduce rather than ban.** Where an atmospheric element belongs, ask for less of it — "a small number of subtle natural sparks", not "thousands of glowing sparks". Quantity is what dissolves into noise, not the element.
- **`design-rules.md`** / **`core.md`** — edit discipline folded into the map, workflow, slop check and hard-fail list, keeping the standalone chat inject self-contained.

`R01`–`R40` are untouched — additive, no renumbering of rule IDs.

---

## [5.7.0] — 2026-08-24

An **artifact-control** pass. Every rule in this skill assumed the render came back clean; this release covers the renders that don't. Artifacting is reframed from bad luck into four named failure modes with four named causes — all of them decided at setup, before any spend.

### Added
- **`R40` Artifact Control** — the four modes and their fixes: **texture dissolution** (bound the detail — layout-specification prompting, one sharp zone, materials not density adjectives, explicit negative constraints), **style collision** (two descriptors that can't coexist render as noise; one artist, one medium), **context bleed** (the in-chat editing memory ghosts earlier images into later ones — the largest single cause, fixed by one image per fresh session), and **quality tier** (draft cheap, ship high).
- **`references/artifact-control.md`** — the full tool behind `R40`: the high-risk subject register mapped onto this repo's actual briefs (food, fashion, hotel, pets, home & garden, jewellery), bounded-vs-atmospheric prompting, the style-collision table, session hygiene, reference anchoring for e-commerce and brand consistency, repair-vs-regenerate, artifact QA and a pre-flight checklist.

### Changed
- **`SKILL.md`** — core rules grow to 23; the load table routes to `artifact-control.md`; step 4 opens with the artifact pre-flight and extends "one ad per generation" to **one ad per session**, capping references at 2–3; step 5 gains a 100% artifact inspection.
- **`visual-advertising-engine.md`** — 39 rules → 40 (`R01`–`R40`).
- **`references/qa-gate.md`** — the vision pass now inspects at full resolution and returns `texture_artifacts`, `unbriefed_elements` and `style_coherence`; two new hard fails, `R40-texture` and `R40-ghosting`, each routed to the mode that causes it. Documents why artifacting is deliberately **not** scripted.
- **`references/prompt-library.md`** — new anti-artifact constraint block for fine-texture briefs, plus the density-adjective ban and session hygiene.
- **`references/anti-slop-registry.md`** — new §1a "Artifact slop": the slop nobody chose, listed by cause.
- **`references/model-routing.md`** — a fourth pre-spend question (is the setup clean?), draft-cheap/ship-high, API-over-chat-thread at scale, and an artifacted-output fallback that diagnoses instead of re-rolling.
- **`design-rules.md`** / **`core.md`** — artifact control folded into the doctrine, the workflow, the slop check and the hard-fail list, so the standalone chat inject stays self-contained.

### Not changed
`scripts/qa.py` is untouched, deliberately. A deterministic artifact check was built and rejected during this release: sensor grain, fabric weave and Voronoi webbing are the same high-frequency energy, so every threshold strict enough to catch webbing also rejected legitimate high-ISO photography, and a structure-based variant scored the repo's own canonical layout worse than pure noise. Artifacting is called by eye at 100% in layer 2, where the distinction is actually decidable. `R01`–`R39` are untouched — this is a purely additive release.

---

## [5.6.0] — 2026-08-21

A **creative-systems** pass: the skill now treats an ad as one cell in a testable campaign that *learns*, not a one-off picture. Adds the variation matrix, the hook gate, the performance loop, platform compliance, and a video/UGC track — five new canonical rules and seven new reference docs.

### Added
- **`R35` Creative Variation Matrix** — a campaign is a test-ready set: lock the brand, rotate one axis per variant, never two. New `references/variation-matrix.md`.
- **`R36` Hook & Headline First** — the 20→3 hook gate: decide the message before the visual. New `references/hook-engineering.md`.
- **`R37` Performance Feedback Loop** — publish → measure → feed the winner into the next brief; creative → landing continuity. New `references/creative-performance-loop.md`.
- **`R38` Platform Compliance & Multi-Ratio** — per-platform safe zones; every ratio via re-layout, never a dumb crop. New `references/platform-compliance.md`.
- **`R39` Video & Motion Track** — static-first; motion serves the hook; model per motion job. New `references/video-ugc-track.md`.
- **`references/model-routing.md`** — generator + cost decision table (static & video), iteration budget before spend.
- **`references/competitor-ad-teardown.md`** — turn winning competitor ads into testable briefs (research step).

### Changed
- **`SKILL.md`** — the load table now routes to all seven new references with their rule IDs; workflow gained the variation-matrix/hook steps in §3, model routing + a video route in §4, a platform-compliance check in §5, native-per-placement + continuity-note delivery in §6, and a new **§6.5 Performance loop** step. Core rules list grows to 22 (adds `R35`–`R39`).
- **`visual-advertising-engine.md`** — canonical standard grows from 34 to 39 rules (`R01`–`R39`); the links table routes to the new references.
- **`README.md` / `README.en.md`** — version badge, "39 rules", and the new references in the structure tree and file map.

The QA gate, the scripts, and the `R01`–`R34` IDs are untouched — this is a purely additive release (no renumbering, no layout change).

---

## [5.5.0] — 2026-08-19

A structure pass over the skill itself. The rules were fine; the wrapper around them sent the agent to sections that don't exist, to a script path that doesn't resolve, and through ~730 lines of doctrine before it had heard the brief.

### Fixed
- **`SKILL.md` pointed at three sections that were never there.** `design-rules.md §10.5` (two production modes) and `§12` (the QA rule list) do not exist — that file stops at §9 — and the slop check was cited as `§9`, which is the platform-dimensions table. An agent following step 3.6 or the mandatory QA step in 5 found nothing. They now resolve to §4, §8 and §6, each quoted by title so a renumber is visible rather than silent.
- **The QA step told the agent to run `python scripts/qa.py`.** Installed to `~/.claude/skills/meta-ads-designer`, that path resolves against the user's project, where it does not exist. The step now resolves the skill's own directory first and names the dependency install.
- **`visual-advertising-engine.md §25` is a rule ID, not a section number** — cited as `R25` now, like everywhere else.

### Changed
- **`SKILL.md` no longer front-loads the doctrine.** "Load first (in order)" asked for the engine, the charter and the inject — about 730 lines — before the brief was even taken. It is now a load-when table: this file runs the brief, everything else opens at the step that needs it. `core.md` is marked as what it is, the paste-in for chat hosts with no skill loader, and taken off the agent's path.
- **The load table routes to all seven references.** `layout-system.md`, `headline-system.md`, `qa-gate.md`, `anti-slop-registry.md` and `niche-playbooks.md` previously appeared only inside the repo-structure tree, with no cue for when to open them.
- **Frontmatter is a valid Agent Skills header.** `version`, `author` and `url` are not spec keys and a strict loader rejects them; they moved under `metadata`. The description now leads with what the skill does and states its trigger, instead of opening on "Universal plugin that teaches agents…".
- **The 17 quick rules carry their canonical IDs** (`R02`, `R03`, …). The summary and the standard can now be diffed instead of trusted.

### Added
- **`scripts/check_docs.py`** — dead relative links, `§`-pointers to sections that don't exist, rule IDs no rule defines, an invalid `SKILL.md` frontmatter, and version drift between the frontmatter, the README badges and this file. Run against the previous commit it reports 8 problems, including every pointer fixed above.
- **`.github/workflows/ci.yml`** — `check_docs.py` and `test_qa.py` on every push and PR. `test_qa.py` has been in the repo since 5.4.0 with nothing running it.
- **`requirements.txt`** — `pillow`, `numpy`. `INSTALL.md` asked for a bare `pip install pillow numpy` with no pinned floor.
- **`.claude-plugin/plugin.json`** — installable through a Claude Code marketplace, not only by `cp -r`.

---

## [5.4.0] — 2026-08-19

An audit pass over the whole skill. The gate was making ship/no-ship calls it could not actually support, and the docs had drifted from the code and from each other.

### Fixed
- **`scripts/qa.py` — the contrast check reported 1.0 on correctly-set type.** It read the glyph population at the 95th percentile and the backdrop at the 20th, which assumes glyphs cover more than 5% of the text box. A well-set 88px headline on a roomy panel covers far less, so the check compared the panel against itself and failed the repo's own canonical layout. It now anchors on the box median and takes whichever luminance extreme lies further from it, which measures light-on-dark and dark-on-light alike.
- **`scripts/qa.py` — the safe-area check passed a headline sitting 5px from the edge.** The intrusion was expressed as a share of the whole canvas, then compared against 0.4%, a bar a blatant violation never reached. Worse, the metric can't be made to work: a busy full-bleed photograph puts as much edge energy in the margin band as a headline crossing it. `safe_area` is now an exact geometric check on the boxes you declare (`--text-box`, new `--logo-box`), and the old heuristic survives as `margin_activity`, reported and explicitly advisory.
- **`scripts/qa.py` — a PASS without `--text-box` looked like a full PASS.** Four of the seven checks measure the copy block. The report now carries a `note`, and the CLI warns on stderr, when they were skipped.
- **Version drift, again.** `SKILL.md` frontmatter still said 3.0.0 — the exact drift 5.0.0 claimed to have fixed — while the README badges said 5.0.0 and the release history had reached 5.3.0. All now 5.4.0. The 5.1–5.3 entries were also sitting below 3.0.0 at the bottom of this file; the history is now ordered newest-first throughout.
- **`core.md` gave 16:9 as 1080×608**, against 1920×1080 in `design-rules.md` §9 and in `qa.py`. An agent following the inject would have produced a canvas the gate rejects.
- **`layout-system.md` contradicted itself on the 4:5 bottom zone.** §1b listed a 120px keep-out; §3a's canonical panel layout deliberately runs its CTA/logo row 64px from the bottom. The zone is placement-dependent advice, not chrome, and is now labelled as such — only the 9:16 chrome zones are gated.
- **Headline budget mismatch:** `layout-system.md` §2a allowed `2 × 22` on a two-line headline, `headline-system.md` §3 capped the same headline at 40 characters total. Reconciled to ≤22 per line, ≤40 total.
- **The stop-slop grep printed `0` and `CLEAN` together** in both `qa-gate.md` and `anti-slop-registry.md` — `grep -c` exits non-zero on no matches, so the `|| echo` fired on the clean path. Rewritten with `-q`.
- **`INSTALL.md`'s file table listed `layout-system.md`, `headline-system.md` and `qa-gate.md` twice each.**
- **`CONTRIBUTING.md` still told contributors PL was canonical** and to "sync the EN mirror" — a mirror 5.0.0 deleted for having drifted. It now matches reality and states the no-duplication rule.
- **`extract_wordmark.py`'s docstring** claimed it keeps the original pixels. It keeps the original *shapes* (from the source alpha) and flattens colour to pure white or black — fine for a mono wordmark, wrong for a multi-colour mark. Documented, with the multi-colour case pointed back at the original file.

### Added
- **`scripts/test_qa.py`** — thirteen synthetic cases over `qa.py`: the canonical photo+panel layout passes, sparse white-on-navy type measures as high contrast, grey-on-grey fails, boxes crossing the margin or the 9:16 chrome fail, the photo/panel seam is not read as a collage, a 2×2 grid is, and the contact sheet builds. No test framework, same two dependencies as the gate. The 4:5 keep-out contradiction above surfaced here rather than in review.
- **`qa.py --logo-box`** — the logo is checked against the safe area alongside the copy.
- **`qa.py` `margin_activity`** — the advisory margin metric, with a plain-language note on whether the band is quiet or busy.

### Changed
- **`references/qa-gate.md`** rewritten around what the script actually emits: per-check "Needs" column, correct key names (`scrim_uniformity`, not `scrim_alpha`), a truthful sample JSON, and the partial-PASS warning up front.
- **`SKILL.md`** load order now includes `core.md`, the QA step names the exact command, and the repo map lists `CONTRIBUTING.md`, `assets/` and `test_qa.py`.

---

## [5.3.0] — niches expanded to a full per-industry encyclopedia
- `references/niche-playbooks.md` grew from 5 to **15 niches** (added fitness/gym, beauty/spa, real estate, automotive, education, health/clinic/supplements, finance/professional, tech/SaaS, fashion, pets/vet, creative services, wellness/retreats; enriched café, café-coffee, e-commerce retail). Each: What works / What to avoid / Headline archetypes / Typical CTA.
- `core.md` §11 expanded with a niche quick-map (food, hotel, services, retail, fitness, beauty, real estate, tech, finance) + pointers to the deep file.
- Updated niche-playbooks descriptions in README (PL/EN), SKILL, INSTALL.

---

## [5.2.0] — core.md expanded into complete general-knowledge guide
- `core.md` rebuilt from a 1-page rule digest into a self-contained general-knowledge guide for generating beautiful social-media ads: the law, per-platform formats (default 4:5), creative process, composition & hierarchy, real typography, colour, product-first + source of truth, lighting & camera, layouts, copy & headlines (specificity test), niche playbooks (food/hotel/services/retail), two production modes, prompt architecture, anti-slop, series & variation, hard fails, QA gate.
- Updated core.md descriptions across README (PL/EN), SKILL, INSTALL, design-rules, CONTRIBUTING.

---

## [5.1.0] — README overhaul
- Expanded **Problem** section: weak typography, same-look AI, clip-art icons, too much text, AI-slop, altered reference photos, hallucinated dishes/facades/logos, no hierarchy + what the skill changes.
- Added a readable **rules list** (10 core + 8 depth rules: commercial realism, lighting, depth, three angles, series consistency, hard fails).
- Reworked **How the skill works** (layers + two production modes + workflow).
- Added **Agent instructions** section — how an agent given the repo should navigate (core → SKILL → references, 4 pre-generation questions, routing table, QA, delivery).
- PL main (`README.md`) and EN extra (`README.en.md`) kept in sync.

---

## [5.0.1] — README language layout
- `README.md` is now the **Polish** main manual; English moved to **`README.en.md`** (extra).
- Updated language-switcher links and all internal references (`SKILL.md`, `INSTALL.md`, `CONTRIBUTING.md`).

---

## [5.0.0] — 2026-08-18

The plugin knew what good design *is*. This release makes it executable: numbers instead of adjectives, a copy system instead of a word ban, a scored gate instead of a checklist, and finished examples instead of placeholders.

### Added
- **`references/layout-system.md`** — the numbers. 12-column grid, 8% safe areas per placement, a type scale in px with character budgets, named font pairings with fallbacks and licence notes, starter palettes per category, three canonical layouts with exact panel heights and scrim values, and the two production modes as a decision table.
- **`references/headline-system.md`** — the words. The specificity test, ten headline archetypes with real examples, character budgets locked to the type scale, CTAs per category in EN/PL, a Polish-diacritics strategy, a banned-constructions list, and an eight-step generation routine with a worked example.
- **`references/qa-gate.md`** — the pass mark. Three layers: `scripts/qa.py`, a copy-paste vision prompt returning structured JSON, and a 10-criteria rubric scored 0/1/2 with a shipping threshold of ≥16/20 and zero hard fails.
- **`scripts/qa.py`** — deterministic QA: dimensions, safe-area intrusion, WCAG text contrast, collage/grid detection, thumbnail legibility, focal dispersion, scrim uniformity, plus contact-sheet building. Exits non-zero on failure, so it drops into CI.
- **`scripts/extract_wordmark.py`** — extracts a white (or dark) wordmark from a solid-colour logo by masking the original pixels, never redrawing them. Warns below the 180px legibility minimum.
- **`examples/`** — five files. Four end-to-end cases (restaurant Mode A, hotel Mode B, services Problem→Effect, retail series) each running brief → creative work → headline drafting → finished prompt → QA score → the fix, plus `00-anti-examples.md` showing the same brief written weakly and properly.
- **`CHANGELOG.md`** — this file.

### Changed
- **Rules now have stable IDs.** `visual-advertising-engine.md` numbers every rule `R01`–`R34`, with sub-ids for hard fails (`R30-logo`, `R30-text`). Cite them in QA verdicts. IDs are permanent and never renumbered.
- **`design-rules.md` stopped restating the rules** and became the readable charter plus the index to every other file. It was one of four places the same 17 rules were written out.
- **`SKILL.md`** rewritten around the new load order, with mode selection and the scored gate as explicit workflow steps.
- **`core.md`** rewritten: the same doctrine plus the layout numbers, the headline method and the pass mark, still one page.
- **`references/anti-slop-registry.md`** and **`references/niche-playbooks.md`** translated to English and extended with headline archetypes per niche.
- **`references/prompt-library.md`** reframed as skeletons that point at the finished examples, with the model-selection table de-hardcoded (capability changes faster than this repo).
- **`references/hospitality-food-services-playbook.md`** de-duplicated against the new system files, client names removed, scrim values reconciled with `layout-system.md`, and the inline Python replaced by `scripts/extract_wordmark.py`.
- **`INSTALL.md`** points chat hosts at `core.md` rather than the charter, and documents the scripts.
- **`CONTRIBUTING.md`** documents the rule-ID policy and the no-duplication rule.

### Removed
- **`visual-advertising-engine.en.md`** — it was byte-identical to the file it was supposedly mirroring.
- **`design-rules.en.md`** — the two copies had already drifted (the EN version carried a workflow step the PL one didn't). English is now canonical for the rules; `README.md` is the Polish main manual and `README.en.md` the English extra.

### Fixed
- Version drift between `SKILL.md` frontmatter (3.0.0), the README badges (4.0.0) and the release history (v4.1) — all now 5.0.0.
- Contradictory scrim values between the playbook (`alpha 220 / 530px`) and its own legibility section (`alpha 255 / ≥720px`) — reconciled to one value in `layout-system.md`.
- Type sizing given in `pt` in one file and `px` in another.

### Migration notes
- Anyone linking to `visual-advertising-engine.en.md` or `design-rules.en.md` should point at `visual-advertising-engine.md` / `design-rules.md`.
- Skill installs: re-copy the folder; the new `examples/` and `scripts/` directories are part of the plugin.
- `pip install pillow numpy` if you want the deterministic QA layer. Everything else stays dependency-free Markdown.

---

## [4.2] — merged banner + README polish
- README (EN + PL) rewritten to explain how the skill works (layers: standard → charter → manual → core → references).
- Banner replaced with the client-supplied artwork (`assets/meta-ads-designer-banner.png`).
- Removed redundant `visual-advertising-engine.en.md` (engine is a single English canonical file) and `assets/make_banner.py`.
- Rebased/merged with the v5.0.0 PR (examples/, scripts/, layout/headline/qa references, CHANGELOG).

---

## [4.1.0] — 2026-08

- Hospitality / food / services playbook from production campaigns: real-food hero layout, dark studio recipe, native in-render text guidance, font sizing, logo handling, service angles. Two production modes and routing by brief type wired into the skill.

---

## [4.0.0]

- Renamed to **meta-ads-designer**; content rebranded (EN/PL). **4:5 (1080×1350) became the default format** across every file. New social preview banner.

---

## [3.1.0]

- Renamed to `art-director`; English flagship files (engine, charter, core); `CONTRIBUTING.md`; EN/PL READMEs.

---

## [3.0.0]

- **Visual Advertising Engine** introduced as the main standard: 34 rules covering Product First, Reference = Source of Truth, Prompt Architecture and Hard Fails.
