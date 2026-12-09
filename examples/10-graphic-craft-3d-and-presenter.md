# Commercial graphic craft: 3D typography, floating depth, presenter fidelity & mandatory audit

> Worked examples for **R56** (graphic designer craft), **R57** (presenter & product likeness fidelity), **R58** (mandatory always-on audit) and **styles 37–41** from [style-atlas-2026.md](../references/style-atlas-2026.md). Prompts live in [`prompts/graphic-craft-3d-and-presenter.txt`](prompts/graphic-craft-3d-and-presenter.txt) and pass `scripts/prompt_lint.py` cleanly.

All brands and offers below (`SOLA`, craft tonic, studio headphones, personal-brand course) are fictional demonstration briefs.

---

## 1 · The four directions at a glance

![Meta Ads Designer v6.8 — cztery profesjonalne reklamy: typografia 3D, prezenter, depth-sandwich, high-speed splash](../assets/showcase/hero-pro-showcase.jpg)

| # | Style Dialect | Visual Mechanism | Core Craft Guardrail |
|---|---|---|---|
| **01** | **37 + 38** · Sculpted 3D type + floating studio levitation | Levitating craft tonic can surrounded by real lime slices & droplets in 3 Z-planes, paired with extruded 3D white-and-lime `"PEŁNA MOC"` | Unified upper-left key light on can and 3D letters; clean Polish `Ł`; grounded distant shadow; zero neon glow |
| **02** | **39** · Presenter-led graphic hero | Real founder framed chest-up over deep obsidian-navy geometry with oversized `"SKALUJ REKLAMY"` layered cleanly behind his shoulders | Strict `R57` facial geometry + natural skin texture lock; neutral face key light + cool shoulder rim; zero cutout halo; ≤ 15% occlusion |
| **03** | **40** · Depth-sandwich dynamic product poster | Matte-black wireless headphones anchored in front of massive yellow 3D `"CZYSTY DŹWIĘK"` + one floating `"40 H"` spec pill | Generous vertical line spacing protecting `Ź` and `Ę`; real shadow cast onto the 3D letters; one verified spec pill only |
| **04** | **41** · High-speed motion freeze & splash | Frosted amber glass serum bottle suspended over a tack-sharp backlit golden liquid splash crown with quiet upper serif `"BLASK W 7 DNI"` | High-speed strobe crispness; breathing room above dropper cap; `R40` Mode A texture negatives so liquid never turns into Voronoi noise |

---

## 2 · Real R58 Audit in Action (Round 1 → Round 2)

This is how **R58 (Always Audit Before Delivery)** catches subtle graphic defects before anything ships — using the actual two-round audit performed on the v6.8 showcase board above:

### Round 1 Audit (rejected for polish)

```text
AUDIT (R58) — hero-pro-showcase (Round 1)
1. TEXT & TYPOGRAPHY : transcribed ["META ADS DESIGNER", "v6.8", "3D TYPE · FLOATING · FIDELITY · AUDIT",
                       "PEŁNA MOC", "ZAMÓW TERAZ", "SKALUJ", "REKLAMY", "SPRAWDŹ",
                       "CZYSTY", "DŹWIĘK", "40 H", "BLASK", "W 7 DNI", "SOLA"]
                       · diacritics mostly OK, BUT acute accent on "Ź" in "DŹWIĘK" sits too close to "Y" above
                       · "W 7 DNI" touches the top of the serum dropper cap
2. FIDELITY          : product shapes crisp OK · presenter face & natural skin texture OK · zero cutout halo OK
3. EFFECTS & PHYSICS : unified lighting OK · DEFECT: "v6.8" top pill has a faint green neon outer glow (R05)
                       · Card 3 "CZYSTY DŹWIĘK" sits in front of headphones instead of depth-layered behind
4. THUMBNAIL & SAFE  : strong 1s hierarchy at 150px · margins clean OK
5. HARD FAILS        : none (minor R05 glow + minor typography spacing collisions)
6. SCORE & VERDICT   : 15/20 — FIX BEFORE SHIPPING: remove glow on "v6.8", increase vertical leading on
                       "CZYSTY / DŹWIĘK" & layer headphones in front, deepen 3D bevels on "PEŁNA MOC",
                       lift "BLASK W 7 DNI" cleanly above dropper cap.
```

### Round 2 Audit (shipped)

Targeted `R41` edit applied with an explicit `PRESERVE` block holding Card 2 and the board grid untouched while fixing only the four flagged graphic details:

```text
AUDIT (R58) — hero-pro-showcase (Round 2)
1. TEXT & TYPOGRAPHY : transcribed verbatim — all 14 strings match 100% · Polish diacritics (Ł, Ó, Ź, Ę) sharp
                       and unobstructed · 3D extrusions crisp · "W 7 DNI" clear of dropper cap · contrast ≥4.5:1 OK
2. FIDELITY          : product silhouettes, materials and reflections studio-grade OK · presenter skin pores,
                       gaze, rim separation and zero halo OK
3. EFFECTS & PHYSICS : flat matte "v6.8" pill (zero glow) · unified upper-left studio key light across cans,
                       headphones, 3D lettering and splash · grounded elevation shadows OK
4. THUMBNAIL & SAFE  : instant 1-second scan at 150px across all 4 cards · 8% internal margins clean OK
5. HARD FAILS        : none
6. SCORE & VERDICT   : 19/20 — SHIP
```

---

## 3 · What to steal for your own briefs

- **Pair 3D display type with flat UI pills.** Extruded 3D lettering carries energy on 1–3 words; a crisp flat sans-serif CTA pill keeps the action effortless to tap and read.
- **Name your three floating Z-planes.** Foreground blur → tack-sharp angled hero → clean sweep with distant shadow beats `"floating aesthetic"` every time.
- **Protect skin tones on colourful backdrops.** Keep the presenter's face under neutral studio key light and confine the brand colour to a crisp edge rim light along hair and shoulders.
- **Run the R58 audit even when Round 1 looks great.** Tight diacritic collisions, faint neon glows and micro-overlaps are invisible at a glance and instantly obvious once you run the 6-point audit.
