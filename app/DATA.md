# Data — Provenance and Access

## Release discipline (decision of record, 2026-07-03 — carried unchanged)

This paper analyzes the **original 2025 Anthropic Economic Index release** used by Handa et al. — a reproduction-and-extension study. The late-June 2026 release is cited as context only [appel2025]. State this in the abstract and the Data section. **Never blur releases.**

## What the engine loads (in order)

The engine (`relational_neighborhoods_analysis.py`) tries the hosted base first, then local fallbacks:

**Hosted base (works from anywhere):**
`https://raw.githubusercontent.com/buildLittleWorlds/aron-econ-index-data/main/`

| File | Rows | Release | Role |
|---|---|---|---|
| `automation_vs_augmentation.csv` | 6 categories | release_2025_02_10 | broad interaction split (Figure 1 baseline) |
| `automation_vs_augmentation_by_task.csv` | 3,364 tasks | release_2025_03_27 | task-level interaction shares (margins) |
| `task_pct_v2.csv` | 3,365 tasks | release_2025_03_27 | task prevalence (weights) |
| `semantic_task_embeddings.parquet` | 3,514 tasks | derived/cached | O*NET task embeddings (all-MiniLM-L6-v2) for retrieval |

**Local fallbacks, in order:** `app/data/<filename>` (this repo — copy the four files here if working offline), then the old mentorship-workspace paths under `…/aron-mentorship/01-course-sessions/session-03/materials/data/` (still on this machine; will not exist on any other).

## Upstream sources

- Hugging Face: <https://huggingface.co/datasets/Anthropic/EconomicIndex> (releases `release_2025_02_10`, `release_2025_03_27`)
- Paper page: <https://www.alphaxiv.org/overview/2503.04761>
- Full-release inventory CSVs (what every raw file contains) remain in the mentorship workspace: `session-03/materials/data/anthropic-economic-index-full-raw-{inventory,summary}.csv`
- BLS note carried from the source registry: direct download of the occupation-level OEWS table returned access-denied during the original build; the dataset therefore supports **major-group employment context only** — the paper must not claim occupation-level employment weighting (see claim rules).

## Verified baseline

Broad split among classified interactions: **57.45% augmentation / 42.55% automation** — reproduced 2026-07-03 against the real 2025-release files; `marimo check` passed; headless execution verified. Regenerate at Session 3; never hand-type.

## Engine outputs (the one source)

`app/exports/` — `results.json` (every number the paper cites, plus spec SHA-256, data-source records, per-neighborhood task lists and the full sensitivity grid), `table1_neighborhood_definitions.csv`, table 2 CSV, Figures 1–3 as SVG+PNG. The export cell runs **only** when `neighborhood_spec.json` has `frozen: true`.

## Running the engine

```
uv run marimo edit app/relational_neighborhoods_analysis.py   # interactive
uv run marimo check app/relational_neighborhoods_analysis.py  # lint/verify
```

Dependencies are declared in the notebook's inline script header (marimo, pandas, numpy, altair, pyarrow, torch, transformers, vl-convert-python; Python ≥3.12,<3.13). First run downloads the embedding model — do it before a working session, not during one.

## Related but unused (out of scope for this run)

`occupation_observed_exposure.csv`, `occupation_exposure_wage_join.csv`, `major_group_exposure_employment_context.csv` — the occupation/wage material belongs to the "Missing Middle" article idea (Article 2 in the mentorship outlines file). Sequel candidate; park in FUTURE.md at Session 8.
