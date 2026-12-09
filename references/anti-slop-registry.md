# 🚫 Anti-Slop Registry — the full compendium

> Compiled from production campaigns plus the widely-known anti-slop registries (visual/design + copy). This is the long form of `design-rules.md` §6 and R05 in the engine. Visual bans below; copy bans in §3.

---

## 1 · Visual slop — never in an image prompt

### Gradients / effects
| Banned | Instead |
|--------|---------|
| purple gradient / blue-to-purple | brand palette, one accent |
| glassmorphism / frosted glass / glass card | flat surface or a real texture |
| neon glow / glowing accents / glowing orbs | directional light, real sources |
| gradient text | a solid brand colour |
| dark mode with glowing accents | brand palette, a considered dark neutral |

### Background / decoration
| Banned | Instead |
|--------|---------|
| cream / sand / beige / ivory (with no reason) | true white, a saturated brand colour, a dark neutral |
| floating particles / magical sparkles | nothing, or real detail |
| geometric abstract shapes | a concrete scene / a real texture |
| isometric illustration (unless the brand is expressly built on it) | photography / the brand's actual style |

### Composition / UI
| Banned | Instead |
|--------|---------|
| over-round cards (24px+ on small elements) | 12–16px max; pills only for tags and buttons |
| repeating gradient stripes | a clean surface or a considered texture |
| hairline border + wide soft shadow together | pick ONE: a defined edge OR soft elevation |
| cards inside cards | one level, maximum |
| icons larger than the content they introduce | icon ≤ the content it introduces |
| six text sizes on one graphic | three, maximum (layout-system §2a) |

---

## 1a · Artifact slop — the render itself is broken

Distinct from designed slop: nobody chose these, the model produced them. They are the clearest possible tell that an ad was machine-made, and they are all preventable at setup (`R40`, [`artifact-control.md`](artifact-control.md)).

| Banned | Cause | Instead |
|--------|-------|---------|
| cellular / Voronoi texture, webbing, netting over fur, knit, foliage, crumb | fine repeating detail asked for at scale | bound the detail: one sharp zone, the rest defocused |
| noise clusters or speckle across a flat wall, sky or panel | same | name the material, keep flat surfaces genuinely flat |
| a tiled or repeating texture fill | same | a real surface, or clean negative space |
| a muddy render matching neither style asked for | two colliding style descriptors | one artist, one medium — pick one style |
| a shape, object or colour cast nobody briefed | ghosting from an earlier image in the session | one image per fresh session |
| soft, dirty, mushy output on a final asset | draft-tier quality settings | draft cheap, ship at full quality |

**Density adjectives are prompt slop.** `ultra-detailed` · `hyper-detailed` · `intricate` · `rich texture everywhere` · `8k detail` — these request unbounded micro-repetition and are the direct trigger for texture dissolution. Describe the **material** instead (`R40`).

## 1b · 2026 tells: trend slop and the synthetic look

> **Deliberate exception (R42, R56):** the social-service dialects (13–16) and commercial graphic craft dialects (37–41) in [`style-atlas-2026.md`](style-atlas-2026.md) use sculpted 3D typography, controlled studio levitation, high-speed splashes, directional rim lighting and crisp floating spec pills on purpose. They are valid when unified by one shared light direction, grounded shadows, high typography legibility and one selling headline (R52) — see [`graphic-craft-3d-and-fidelity.md`](graphic-craft-3d-and-fidelity.md). The bans below target random neon glow, floating sparkles, waxy AI faces and clutter without a job.

Audiences now report that they spot AI-generated ads on sight and trust them less. These are the tells they react to, and the trend versions of decoration without a decision. Full style guidance: [`style-atlas-2026.md`](style-atlas-2026.md) §5.

| Tell | Instead |
|--------|---------|
| plastic, poreless skin; perfect symmetrical faces; stock-perfect smiles | real people or documentary casting, natural skin texture, asymmetry |
| everything glossy: every surface a highlight, every colour saturated | one sharp material, the rest honestly matte or soft |
| the teal-and-orange "cinematic" grade on every subject | a palette from the brand, the product or the real place |
| gibberish micro-text on packaging, signs and screens | blank or real composited text (R18) |
| grain, scratches or doodles laid over a sterile render as "authenticity" | imperfection from a real process: print, film, a phone photo, a hand mark |
| two or three style dialects in one frame | one visual language per creative (R45) |
| a Behance-style board of tilted ad cards shipped as one ad | extract one card's language and build one ad (R06) |
| a sticker, an arrow and an emoji on every element | one sticker for the one key fact |
| an invented interface, listing or app screen | the real screenshot passed as a reference image and preserved exactly |
| a play button, close icon or notification badge on a still | nothing that pretends to be tappable (R48) |
| an outpainted edge that invents product or architecture | supply native ratios; keep extendable edges clean ([`platform-compliance.md`](platform-compliance.md) §6) |

---

## 2 · Ad-specific slop — never in a creative

- ❌ Tiny icons / clip-art / thumbnail-style graphics instead of a real composition
- ❌ Text-on-photo Canva template (a box with a caption stuck onto a photo) — **the #1 rejection**
- ❌ AI-invented food when the client has real dish photos
- ❌ AI-redrawn logo (mangled wordmarks, invented crests) — place the original file
- ❌ Two focal points, or none
- ❌ A tiny footer of fake contact details or invented phone numbers
- ❌ Floating product on a gradient with a glow — the classic product-ad slop
- ❌ A beautiful photograph with no structure (no headline, no CTA, no brand cue) — that's wallpaper, not an ad
- ❌ A landscape photo force-cropped to 4:5 with the subject clipped — use the photo+panel layout instead
- ❌ Script or handwriting fonts at subline size on a busy photo — unreadable
- ❌ An interchangeable headline (`AUTHENTIC FLAVOURS`) — see the specificity test in `headline-system.md` §1

---

## 3 · Copy slop — never in an image or a caption

| Banned | Instead |
|--------|---------|
| delve, delved | look at / explore / cut |
| seamless, seamlessly | be specific: "works without friction" |
| robust | name the actual failure mode |
| elevate | improve / raise / sharpen |
| empower | "lets you" / "makes it possible" |
| tapestry | cut it |
| revolutionary / game-changer | the concrete claim |
| unlock / unleash | the actual verb |
| 🚀 in a headline | a concrete benefit |
| "Powered by AI" | what it does |
| "Join the waitlist" (on a product that isn't real) | a real CTA |
| fake company logos | the real one, or none |

**Copy rules:** open with force, take a position, use names and numbers, lead with verbs, vary sentence length, no em dashes, end on the strongest sentence. Full method: [`headline-system.md`](headline-system.md).

---

## 4 · Programmatic gate

Prompts — run the linter before spending credits (`python scripts/prompt_lint.py prompts.txt`; [`qa-gate.md`](qa-gate.md) §5). Captions and prose — run before publishing:

```bash
# 1. Visual-slop vocabulary leaking into prompts
grep -Eiq "purple gradient|glassmorphism|neon glow|glowing orbs|floating particles|isometric" "$f" \
  && echo "SLOP" || echo "CLEAN"

# 2. AI copy tells
grep -Eiq "delve|seamless|empower|elevate|robust|tapestry|game-changer|revolutionary|unlock|unleash|🚀" "$f" \
  && echo "SLOP" || echo "CLEAN"
```

Images — the grep above cannot see them. Use the real gate:

```bash
python scripts/qa.py out/*.png --format 4:5 --text-box 86,900,994,1264
```

→ [`qa-gate.md`](qa-gate.md) for all three layers.

> ⚠️ **False positives:** CSS variables and class names (`--purple`, `.card-lp`) are legitimate. Check context before blocking.
> ⚠️ **Meta note:** don't quote banned words in a file's own QA section — the grep will catch them. Write "stop-slop gate — PASS" instead.
