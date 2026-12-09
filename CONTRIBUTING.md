# 🤝 Contributing to Meta Ads Designer

Thanks for helping make AI agents produce less slop and more campaigns. 🙌

This is a **rules repo** — the value is the design doctrine. Every contribution should make the standard sharper, more specific, or more practical.

## Where changes go

| File | Role | When to edit it |
|------|------|-----------------|
| **`visual-advertising-engine.md`** | The canonical standard (58 rules) | **Adding/refining a rule → edit here FIRST.** This is the source of truth. English. |
| `design-rules.md` | The readable charter (English canonical) | Summarize a rule already in the engine. |
| `core.md` | The complete general-knowledge inject | Add only if a rule is so essential it must be in the inject. |
| `SKILL.md` | Agent manual | Procedural/workflow changes. |
| `references/` | Depth (prompts, niches, slop registry) | Concrete, reusable additions (a prompt recipe, a niche pattern, a new slop tell). |
| `README.md` / `docs/README.pl.md` | Manuals | **`README.md` is always English (main)**; `docs/README.pl.md` is the tucked-away Polish mirror (linked discreetly in a collapsed block at the bottom of `README.md`). GitHub repository description is always English. |

## Rule of thumb
**Rule first, summary second.** New principles go into `visual-advertising-engine.md`. Don't only patch the README — a rule that lives only in the manual won't reach agents.

## What makes a good contribution
A rule is useful if it would **prevent a real rejection**. Anchor it in a concrete failure if you can:
- ❌ "Make it look premium" (vague)
- ✅ "Never AI-redraw an official logo — place the original file; a 'plausible' logo is a FAIL" (specific, actionable)

## Process
1. Fork + branch (`feat/my-rule`).
2. Edit the canonical file (`visual-advertising-engine.md`). Give a new rule the next free ID; never renumber an existing one — deprecate it and add a new ID.
3. Update the summary in `core.md` / `design-rules.md` only if the rule is headline-grade.
4. Keep `README.md` (English main) and `docs/README.pl.md` (Polish mirror) in sync when versions or rules change.
5. Run `python scripts/check_docs.py` — it fails on dead links, `§`-pointers to sections that don't exist, cited rule IDs the engine never defines, an invalid `SKILL.md` frontmatter, and a version that drifted between the frontmatter, `plugin.json`, the README badges and this changelog.
6. If you touched `scripts/`, run `python scripts/test_qa.py`, `python scripts/test_diagnostics.py` and `python scripts/test_prompt_lint.py`, and add a case for the behaviour you changed. New example prompts must pass `python scripts/prompt_lint.py examples/prompts/*.txt`.
7. Open a PR with a one-line "why": the real rejection this rule would have caught.

## Style
- **English is canonical everywhere by default.** `README.md`, GitHub repository description, `visual-advertising-engine.md`, `design-rules.md`, `core.md` and `references/` are always English. The Polish manual lives discreetly at `docs/README.pl.md`.
- **One fact, one home.** If a number lives in `layout-system.md`, other files link to it rather than restating it. Restated numbers drift.
- Banned-word-free copy (we practice what we preach — no "delve", "seamless", "empower"...).

## License
By contributing you agree your work is released under MIT.
