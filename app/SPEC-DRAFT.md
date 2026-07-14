# App Spec — DRAFT (promote to SPEC.md at Session 2, with exactly 3 core features)

Adapted from the mentorship's paper-app afterlife plan (2026-07-03). One deliberate change for this run: the kit builds the app **in parallel** with the paper (hello-world at Session 1, freeze at Session 5, v1.0 + DOI at Session 6), not after submission. The afterlife plan's insight still holds and is why this is cheap: the paper's pipeline already produces everything the app needs — `results.json`, per-neighborhood task lists, SVG figures, the frozen spec.

**Working name:** *Where AI Still Keeps Humans In The Loop — explore the data behind the paper.*

## App thesis (T1 formula)

The app lets **a reader** **inspect and re-weight the task neighborhoods behind every number in the paper** so the claim that **relational neighborhoods lean augmentation** can be **checked and varied (k, prevalence floor) — not just believed**.

## Coupling pattern

**App as instrument.** The app renders the frozen analysis; the paper's figures come from the same exports. The app displays frozen results; it does not create new ones — every number rendered comes from `exports/results.json`. The app must *embody* the freeze discipline, not undermine it.

## Stack decision (Session 1)

- **v1: single-file HTML/JS + `results.json`, deployed on GitHub Pages.** The kit's most-durable branch; no server, no keys, no live model.
- The marimo engine (`relational_neighborhoods_analysis.py`) is the **pipeline**, run locally with `uv` — it is not the deployed app. Note for any WASM ambition: torch/transformers do **not** run under WebAssembly, so a `marimo export html-wasm` embed (stretch, v2) must read precomputed results only — no live embedding search unless via transformers.js, clearly labeled exploratory and outside the frozen spec.
- Hello-world page with the working title goes live at Session 1 regardless — deployment friction dies there.

## Candidate features (pick exactly 3 core at Session 2; the rest → out-of-scope list / FUTURE.md)

1. **Predict-then-reveal.** Reader ranks the five groups by expected augmentation lean; the real Figure 2 then reveals. The paper's thesis as an experience — and the same ritual the freeze worksheet imposes on the author (my Session 3 prediction sheet seeds the honest default ordering).
2. **Neighborhood explorer.** Pick a neighborhood, slide k across 25/50/100, toggle the prevalence floor, watch the margin move — rendered from the precomputed sensitivity grid in `results.json`. Makes the frozen-spec/sensitivity discipline visible: the app literally cannot show a cherry-picked number.
3. **Task inspector.** Click a neighborhood to see the actual O*NET tasks inside it with their augmentation/automation shares — including the surprising members the no-hand-pruning rule preserved.
4. **The receipts page.** Frozen spec + its SHA-256 (stamped in `results.json`), data release statement, commit history link, AI-use disclosure. *(May live as the About page rather than spending a feature slot — decide at Session 2.)*

## Out-of-scope (draft — make this list twice the feature list at Session 2)

Live embedding/semantic search in the browser · any number not present in `results.json` · the 2026 data release · user accounts or any data collection · server/backend of any kind · occupation/wage explorer (that's the Article-2 material — FUTURE.md) · mobile-app packaging · theming beyond legibility.

## Figures the app must produce (via the engine's export cell)

F1 broad split · F2 margin by neighborhood (money figure) · F3 top matched tasks — SVG+PNG into `exports/`, copied to `paper/figures/` for submission. Table 1 and Table 2 as CSVs.

## User story (60-second test)

A reader arrives from the paper (or the paper's reviewer arrives from the cover letter), makes a prediction, reveals the real ranking, clicks one neighborhood, and leaves having seen the actual tasks behind the headline number — in under a minute, on a phone, with no instructions.
