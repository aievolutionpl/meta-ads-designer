# 🎨 Graphic Craft — 3D Typography, Floating Depth, Product & Presenter Fidelity

> The operating guide behind **R56** (graphic designer craft), **R57** (presenter & product likeness fidelity) and **R58** (mandatory always-on audit). Use alongside [style-atlas-2026.md](style-atlas-2026.md) (dialects 37–41) and [qa-gate.md](qa-gate.md).

**Goal:** make AI-generated social media ads look as if a senior commercial graphic designer art-directed, lit, composited and typeset them — never like a generic AI picture or a flat Canva template.

---

## 1 · Precision typography craft

Good typography is the fastest giveaway of professional graphic design. Never leave type choices to model defaults.

### 1a · What separates senior typesetting from AI type
- **Named structure, not vague adjectives.** Never write `"modern sans-serif"`, `"clean font"` or `"cool lettering"`. Specify typeface class/family, weight, width, case, tracking, line height and optical alignment:
  - Example: `extra-bold condensed grotesk (Anton/Bebas Neue class), all caps, tight −2% tracking, 0.92 line-height, optically centered across the upper 45%`.
- **Intentional line-break rhythm.** Quote every line break explicitly (`"SKALUJ"` on line 1, `"REKLAMY"` on line 2). Avoid single-letter orphans (`"W"`, `"Z"`, `"I"`, `"A"`) hanging at the end of a line in Polish and English.
- **Scale contrast, not decoration.** Maximum 2 families and 3 sizes (`layout-system.md` §2a). Make the headline at least 2.5–3× larger than the support line or CTA.
- **Contrast protection.** Maintain ≥ 4.5:1 luminance contrast directly behind every glyph. When type sits near photography or gradients, carve a deliberate quiet zone, tonal vignette, solid backing pill, or crisp extruded 3D side wall so letters never dissolve into the background.

### 1b · Polish and multilingual diacritics (`ą ć ę ł ń ó ś ź ż`)
Image models drop or distort diacritics when leading is too tight or 3D extrusions collide across lines.
- **Give diacritics vertical breathing room:** when a headline uses `Ć`, `Ń`, `Ó`, `Ś`, `Ź`, `Ż`, `Ą`, `Ę`, increase line-height slightly (`1.02–1.08` instead of crushed `0.85`) so acute accents and ogonki never collide with the line above or below.
- **Keep `Ł` and `Ź`/`Ę` unobstructed:** never hide a diacritic mark behind a product edge, floating slice, or presenter's hair.
- **Quote exact Unicode characters** and append: `Preserve exact Polish diacritics (ą ć ę ł ń ó ś ź ż) cleanly and legibly; no other text.`
- **Verify every glyph in the post-render audit (R58):** transcribe verbatim. A missing tail on `Ę` or missing stroke on `Ł` is a `R56-type-break` fail.

### 1c · Depth-layered typography (the foreground/subject/background sandwich)
Placing massive display type *behind* a hero product or presenter's shoulders creates instant studio depth — when executed with discipline:
- **Occlusion budget:** the foreground subject may cover **at most 15–20%** of any individual letter, and only its structurally redundant stems/corners — never the distinguishing crossbar of `A`/`E`/`F`, the opening of `C`/`G`, or any diacritic (`Ł`, `Ź`, `Ę`).
- **Clean depth cues:** cast a soft, physically grounded shadow from the product or presenter onto the letters behind them, and give the subject subtle rim lighting so the separation reads immediately at 150px phone thumbnail width.

---

## 2 · Sculpted 3D lettering & dimensional type

3D typography elevates a social ad from flat banner to commercial campaign centerpiece when it obeys real material physics and studio lighting.

| 3D Material Finish | Visual Mechanics to Specify in Prompt | Best Fit | Watch Out For |
|---|---|---|---|
| **Extruded matte architectural block** | Thick solid extrusion, crisp 45° bevelled front edges, smooth matte finish, subtle ambient occlusion in letter recesses, shared directional studio shadow | Audio, tech, retail promos, bold performance ads | Over-thick extrusion turning narrow letters into illegible slabs |
| **Brushed metal / liquid chrome** | Smooth metallic sheen, controlled softbox reflections along bevels, high-contrast dark/light horizon reflections, crisp front face | Beverages, fragrance, nightlife, high-energy tech, fashion | Chaotic environment reflections that ruin letter contrast |
| **Inflated glossy vinyl / studio clay** | Soft rounded pillowy volume, clean broad specular highlight from upper-left softbox, warm bounce light, zero plastic noise | FMCG, drinks, youth brands, playful launches, apps | Balloon folds distorting thin strokes or diacritics |
| **Frosted / clear bevelled acrylic glass** | Subtle internal refraction, clean bright edge catchlights, soft caustic tint, high contrast against a dark or saturated solid ground | Skincare, cosmetics, SaaS, modern luxury | Translucent letters disappearing against busy backgrounds |
| **Layered die-cut graphic slab** | Crisp multi-ply colour side-wall (e.g. white face + lime or cobalt extruded side), sharp graphic shadow on backdrop | E-commerce sales, energy drinks, event posters | Mixing 3+ colours inside one headline |

**3D typography guardrails:**
- **Keep 3D strings short:** 1–3 words maximum (e.g. `"PEŁNA MOC"`, `"CZYSTY DŹWIĘK"`, `"NOWY STANDARD"`). Never render body copy or CTAs in 3D — pair 3D display type with a flat, ultra-clean sans-serif CTA pill or support line.
- **Unify the light source:** the 3D letters must be lit from the **exact same key-light direction** as the product or presenter. Mismatched lighting immediately exposes a fake composite.
- **Preserve letter geometry:** forbid melting, liquid dripping or distorted baselines unless the brief explicitly calls for an illustrative splash metaphor.

---

## 3 · Floating compositions & deliberate commercial graphic effects

Floating compositions and studio graphic effects stop the scroll when every floating object obeys **gravity-controlled choreography, Z-depth, and shared lighting**.

### 3a · The 3-plane floating blueprint
Describe floating scenes in three explicit Z-planes (prevents flat sticker clutter and Mode A texture artifacts):
1. **Foreground plane (soft bokeh):** 1–2 small real elements (a single citrus slice edge, a few sharp water droplets, a leaf or coffee bean) slightly out of focus near the frame corners to pull the viewer inside the scene.
2. **Hero midground plane (razor-sharp):** the exact unchanged product angled dynamically (8–18° tilt), lit with a crisp studio key light + subtle rim/kicker light separating every edge from the background.
3. **Background plane (clean & anchored):** a smooth tonal studio sweep, clean graphic geometry, or bold 3D/oversized headline — plus a **soft, distant ground shadow** beneath the levitating hero so the viewer's brain reads physical elevation in real space rather than a cut-out PNG.

### 3b · Deliberate graphic effects vs AI slop

| ✅ Senior Graphic Designer Craft (R56) | ❌ AI Slop to Reject (R05) |
|---|---|
| Directional studio rim light separating hair, shoulders or bottle edges from backdrop | Random purple/cyan neon glow halos around everything |
| 3–5 real floating ingredients, ice cubes or product parts along one rhythmic arc | Floating glitter, magical sparkles, glowing orbs or random confetti |
| Crisp high-speed liquid splash or mist frozen at 1/4000s with real backlighting | Muddy smoky haze obscuring the product label |
| One crisp floating spec/benefit pill (`"40 H"`, `"−20%"`) with subtle realistic drop shadow | Five competing stickers, fake HUD rings, glassmorphic dashboards |
| Clean architectural colour blocks, subtle diagonal graphic planes, or bold colour-gel studio sweeps | Generic purple-blue gradient background with zero structure |
| Tactile specular reflections on wet stone, acrylic podium or brushed metal | Everything equally glossy and plastic-looking |

---

## 4 · Studio-grade product fidelity (R03 + R57)

When advertising a physical product, the viewer must recognise the exact item they will receive — while feeling it looks campaign-worthy.

1. **Technical-document lock:** pass the cleanest real product photo as `Image A = exact product reference`. Lock silhouette, proportions, colourway, material finish (matte vs gloss vs brushed), buttons, seams, stitching, nozzle/cap geometry, and **every word on the real label**.
2. **Elevate lighting, never alter design:** upgrade a flat smartphone product shot into a commercial hero by changing **only** the studio lighting and environment:
   - **Key light:** large softbox or directional window light carving natural 3D form across the product body.
   - **Rim / kicker light:** thin crisp edge highlight separating dark products from dark backgrounds or glass bottles from bright sweeps.
   - **Ground contact:** realistic ambient occlusion right under the base + directional cast shadow (or soft reflection on stone/acrylic).
3. **Label & colour truth:** never let colour-gel lighting tint a white/beige product into a misleading colour, and never let the model invent extra buttons, ports, or gibberish micro-text on packaging.

---

## 5 · Presenter, founder & creator face likeness (R57)

Personal-brand ads, expert/course promotions, agency retainers, and founder-led Meta creatives live or die on **authentic human likeness and clean graphic integration**.

### 5a · Non-negotiable likeness lock
When a real presenter or founder photo is supplied (`Image A = exact presenter likeness`), include this preservation contract:
> `Preserve the supplied presenter's exact facial identity, bone structure, eye shape and spacing, nose, jawline, hairline, age, natural expression and authentic skin texture with visible pores and fine lines. Do not beautify, smooth into plastic skin, change ethnicity/age or substitute a generic model face.`

### 5b · Graphic designer integration rules
- **Clean studio edge masking:** hair strands, ears and shoulders must integrate seamlessly into the graphic backdrop with **zero white cutout halo, zero dark fringe, and zero smeared edge blur** (`R41-halo`).
- **Neutral skin tone protection:** even on a bold cobalt, emerald, orange or deep-navy graphic background, light the presenter's face with **neutral studio key light** so skin tones stay healthy and realistic; confine the background accent colour to a **thin crisp rim light along the shoulders, jaw edge and hair**.
- **Compositional gaze & posture:** frame chest-up or waist-up at a confident 3/4 turn. Direct the presenter's gaze either directly into the lens (trust/authority) or slightly toward the hero product/headline (guiding the viewer's eye path).
- **Hands and gestures:** if hands appear (holding the product, pointing, gesturing), inspect every finger count and joint at 100% (`R30-anatomy`). When a gesture does not clarify the offer, crop cleanly at the chest.
- **Authenticity boundary (R55):** never generate a fake "real customer" or fake "founder" from scratch and present them as real proof. Use the real person's reference photo, or clearly stage the visual as an illustrative campaign creative.

### 5c · Combining a face photo with a style reference (Face + Style Fusion)
When a user uploads **both** a face/presenter photo (`Image A`) and a style reference image (`Image B`) — or selects a strong graphic style such as 3D typography, cyberpunk/cobalt studio, editorial flash or comic/poster — image models frequently **blend the style reference's model face into the user's face** or over-stylize the skin until the person is unrecognizable. Prevent this with four mandatory rules:

1. **Strict reference order & role isolation:** Always pass the **face reference first** (`Image A` / `Image 1`) and the **style reference second** (`Image B` / `Image 2`). State explicitly:
   > `Image A = EXACT PRESENTER IDENTITY (preserve 100% of facial features, bone structure, eye shape/spacing, nose, lips, jawline, hairline, age and natural skin texture). Image B = VISUAL STYLE, COMPOSITION, COLOR PALETTE AND TYPOGRAPHY LAYOUT ONLY — strictly IGNORE and DO NOT copy, blend or average any face, hair or person from Image B.`
2. **Visibility & framing floor:** Keep the presenter's face clearly visible, sharp, front-facing or 3/4 toward camera, occupying at least 20–35% of the frame height in presenter-led ads. Never cross the face with headlines, 3D letters, badges or foreground props.
3. **Neutral face light, styled surroundings:** Apply the chosen style's palette, 3D typography, floating graphics and background geometry *around* the presenter, and confine strong brand colours to a **crisp rim light along hair and shoulders** while keeping the face itself lit by clean, neutral studio key light so likeness reads instantly.
4. **Side-by-side likeness audit (`R57`, `R58`):** Before shipping, view the generated ad next to the original face photo at 100%. Ask: *"Would a friend or colleague recognize this exact person in 1 second?"* If the answer is anything short of an immediate yes, reject as `R57-likeness`, strengthen the facial anchor description (e.g. eye colour, facial hair, glasses, hair parting) and regenerate.

---

## 6 · Mandatory graphic audit criteria (R58)

Every graphic-designed ad — especially those using 3D typography, floating objects, effects or presenters — **must pass this audit before delivery** (full protocol in [qa-gate.md](qa-gate.md) §2 & §7):

1. **Typography & diacritics:** transcribe every word verbatim. Check Polish/special characters (`ą ć ę ł ń ó ś ź ż`), kerning balance, 3D bevel legibility, occlusion ≤ 20%, and ≥ 4.5:1 contrast.
2. **Product & presenter fidelity:** compare side-by-side at 100% against reference assets. Zero label hallucination, zero silhouette drift, zero facial drift, zero waxy AI skin.
3. **Effects & floating physics:** verify single unified light direction across product/presenter/3D type/floating items, realistic contact or elevation shadows, zero cutout halos, zero slop clutter.
4. **1-second phone thumbnail test:** view scaled down (~150px wide). Headline, hero subject and CTA must read immediately inside 8% safe margins (or 9:16 top 14% / bottom 35% safe bands).
5. **Fix loop:** if score < 16/20 or **any** hard fail appears (`R30-*`, `R40-*`, `R41-*`, `R48-fake-ui`, `R56-type-break`, `R57-likeness`), name the exact failing decision, adjust the prompt (one targeted change per turn), regenerate, and re-audit. Never ship an unaudited image.
