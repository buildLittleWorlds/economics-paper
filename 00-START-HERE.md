# Economics Paper — Run 1 of the Paper + App Kit

**Working title:** *Where AI Still Keeps Humans In The Loop: Relational Task Neighborhoods in Observed Claude Usage*
**Author:** Daniel Plate (sole author — this is a solo run of the kit)
**Process:** `~/paper-app-8-wk-plan/` — 8 sessions, 4 gates, gate-driven rather than calendar-driven. This folder is the run folder the kit's README prescribes: `project-name/{paper, app, admin}`.
**Assembled:** 2026-07-14, from the strongest paper idea in the Aron mentorship workspace.

## Why this paper

It was the unanimous recommendation across the mentorship's own July 2026 planning documents (`publication-target-recommendations-2026-07-03.md`, the Session 4 outlines file), and it is the only candidate with a complete working package: a paper plan with word budgets, a 21-source annotated reference list, a spec-driven marimo analysis engine that already runs end-to-end against the real data, a pre-registration (freeze) instrument, a researched venue ladder, and an app design. Sessions 1–3 of the kit are therefore substantially pre-done; this run's job is to verify, freeze, run, draft, and submit.

**Thesis (one sentence):** The Anthropic Economic Index cannot show whether human labor stays scarce, but its task-level collaboration labels can test a nearer question: the most relational task neighborhoods in observed Claude usage already lean augmentation rather than automation.

**Gap statement (draft, finalize at Session 2):** Existing secondary analyses of the AEI are domain-driven (healthcare) or dimension-driven (task characteristics); none tests a theory-driven grouping — Imas's relational-scarcity argument — against the dataset's collaboration labels, and capability-exposure studies cannot see usage at all.

## Provenance

Everything here was pulled or condensed from
`~/work/side-gigs/level-3-youth-horizons/aging-statistics-research/aron-mentorship/`.
That workspace remains untouched; the mentorship's own future (including whether Aron later runs his own version of this or another question) is a separate decision and nothing in this run depends on it.

| In this folder | Carried from |
|---|---|
| `paper/outline.md` | `02-shared-course-assets/paper-plan-first-monday-2026-07-03.md` + Session 4 outlines file |
| `paper/references.md`, `admin/literature-matrix.csv` | `02-shared-course-assets/references-where-ai-keeps-humans-in-the-loop-2026-07-03.md` |
| `paper/claim-rules.md` | shared claim rules in the Session 4 outlines file |
| `admin/venue-ladder.md` | `publication-venue-alternatives-2026-07-03.md` + `publication-target-recommendations-2026-07-03.md` |
| `admin/freeze-worksheet.md` | `01-course-sessions/session-05/student-facing/neighborhood-freeze-worksheet.md` |
| `app/relational_neighborhoods_analysis.py` | `01-course-sessions/session-05/materials/notebooks/` (verbatim copy — the engine) |
| `app/neighborhood_spec_TEMPLATE.json` | same folder (readme lines updated for this run) |
| `app/SPEC-DRAFT.md` | `paper-app-afterlife-plan-2026-07-03.md` (app moved from post-submission to the kit's parallel track) |
| `app/DATA.md` | `source-registry.md`, session-03 data-hosting notes, engine header |
| other `admin/` files | kit master templates (`~/paper-app-8-wk-plan/templates/`), seeded where honest |

## Where this run already stands (head start vs. the kit's done-when lists)

Already in hand: a venue ladder researched in July 2026 and live-revetted on 2026-07-14; a pitch paragraph slot that still needs to be written in my own words — the kit says don't delegate that one; 21 collected and annotated sources (the matrix is seeded — **none verified yet**; the verification log is empty on purpose); a drafted outline with word budgets; an analysis engine whose core loop already runs (baseline reproduced 2026-07-03: 57.45% augmentation / 42.55% automation among classified interactions); an app spec draft with the coupling pattern chosen.

**Session 1 venue correction:** the live check found that First Monday ceased publication after its May 2026 issue and no longer accepts submissions. It is retired from this run's ladder. The provisional replacement order is Economics Bulletin → Review of Economic Analysis → Journal of Digital Social Research; Daniel must approve that order before Gate 1 locks.

Not done, and honestly so: the hello-world deploy (Session 1 — deployment friction dies there, even with the app designed), source verification (Session 2's real work), the freeze (Session 3 — the spec template is unfrozen on purpose; predictions come first), all results (`results.json` does not exist yet — the pilot numbers in the outline are flagged MUST-REGENERATE), every word of manuscript prose, and the entire deployed app.

## The eight sessions, mapped to this run

| Session | Paper track (this run) | App track (this run) | Gate |
|---|---|---|---|
| 1 | Rewrite pitch in my own words; T2-vet the repaired ladder; skim 2 recent Economics Bulletin AI articles | Create repo; deploy hello-world page; paste URL into one-pager | G1: pitch locked |
| 2 | Verify sources (matrix → verification log); finalize gap statement; confirm data contract against hosted CSVs | Promote `SPEC-DRAFT.md` → `SPEC.md` (exactly 3 core features); start feature 1 | |
| 3 | Lock the seven-page Economics Bulletin cut map; **freeze the spec** (predictions first, then `frozen: true`) | Run engine on frozen spec → `exports/results.json` v1; deploy ugly core loop | G2: outline locked + freeze committed |
| 4 | Draft Introduction + Background | Features 2–3; first publication-resolution screenshots | |
| 5 | Draft Data / Methods / Results — every number from `results.json`; go/narrow/pivot call | Feature freeze; polish; public beta | G3: freeze |
| 6 | Discussion, Limitations, Conclusion, abstract, title | About/README/CITATION.cff; tag v1.0; Zenodo DOI | |
| 7 | Three-pass revision; citation log + claim ledger 100%; Economics Bulletin formatting | Consistency audit (paper ↔ app); final checks | G4: submission-ready |
| 8 | **Submit Economics Bulletin** + post SSRN/OSF preprint same day; log it | Transfer pack: Review of Economic Analysis full article, then JDSR social-research reframe; public blurb | |

Note: the analysis freeze happens at Session 3 in this run (the kit's "method lines" moment), not at the kit's Session 5 app feature-freeze — two different freezes, both logged.

## Rules in force

Claim rules: `paper/claim-rules.md` — run the banned-phrase search on the final draft. Freeze discipline: definitions locked before results; the engine refuses to export while `frozen: false`, and stamps the spec's SHA-256 into `results.json`. One-source rule: every number in the manuscript and the app traces to `app/exports/results.json`; no hand-typed numbers; no hand-pruned tasks — surprising neighborhood members are disclosed, not removed. Data-release discipline: the 2025 AEI release only (2026 release cited as context [3]); state the release in the abstract and Data section; never blur. Kit economics: every ladder rung ≤ $50. IRB-free: public released dataset only. A null or flipped-sign result is a finding, not a failure — pre-decided.

## This folder

```
00-START-HERE.md            ← you are here
.gitignore
admin/                      ← run administration (kit T-templates, filled or ready)
  project-one-pager.md      T1 — pitch, ladder, app thesis (DRAFT until Gate 1)
  venue-ladder.md           repaired ladder + completed T2 audit + dropped venues
  venue-evidence.csv        dated, sourced Session 1 venue evidence
  freeze-worksheet.md       the Session 3 pre-registration ritual
  session-log.md            two sentences per session (Session 0 logged)
  literature-matrix.csv     T3 — seeded with all 21 sources, unverified
  source-verification-log.csv  T4 — empty until Session 2
  claim-evidence-ledger.csv T14 — empty until Session 3
  ai-use-log.csv            T6 feeder — first row logged
  data-contract.csv         T16 — seeded; confirm at Session 2
  venue-scorecard.csv       T15 — optional tie-breaker
  reviewer-response-matrix.csv  T7 — for the R&R, later
  app-release-checklist.md  kit master copy
paper/
  outline.md                structure + budgets + method lines (locks at Gate 2)
  references.md             the 21 sources with roles and verification notes
  claim-rules.md            allowed / banned phrasings
  figures/                  engine-exported figures land here for the manuscript
app/
  relational_neighborhoods_analysis.py   the engine (marimo; spec-driven)
  neighborhood_spec_TEMPLATE.json        becomes neighborhood_spec.json at the freeze
  SPEC-DRAFT.md             app thesis, stack decision, candidate features
  DATA.md                   data provenance, hosted URLs, release discipline
```

## Session 1 — first actions

1. Open `admin/project-one-pager.md` and rewrite the PITCH paragraph from scratch, without looking at the draft.
2. Review the completed T2 evidence in `admin/venue-ladder.md` and `admin/venue-evidence.csv`; approve or revise the provisional ladder. Two recent Economics Bulletin AI articles have been skimmed and their shape notes are recorded in the ladder.
3. Create the repo (this folder), deploy a hello-world page with the working title to GitHub Pages, paste the URL into the one-pager.
4. Wrap: log Session 1 in `admin/session-log.md`; Gate 1 check.
