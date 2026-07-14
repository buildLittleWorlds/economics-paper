# Worksheet: Freezing the Relational Task Neighborhoods (Session 3, before ANY results)

Adapted from the mentorship's Session-05 worksheet; the ritual is unchanged, now self-administered. Before computing any results, lock exactly how the four relational task neighborhoods are defined — search prompts, parameters, edge-case rules. After the freeze: strange results get reported, not redefined. This is what lets the Methods section say, truthfully: *"Neighborhood definitions were fixed before any results were computed."* The engine enforces it — no `results.json` until `frozen: true` — and stamps the spec's SHA-256 into every export.

## Step 1 — Predictions first (before anything else)

Rank these five groups from highest to lowest expected augmentation-minus-automation margin, one sentence of reasoning each. Save to `admin/predictions-{date}.md` BEFORE opening any output. This is on record so predictions can be compared with results — and it seeds the app's predict-then-reveal interaction.

1. Learning and tutoring
2. Counseling, guidance, and care
3. Hospitality, food, and personal services
4. Creative revision and human-facing communication
5. Software and debugging (contrast group)

## Step 2 — Choose 2–3 prompts per neighborhood

Prompts drive semantic search over the 3,514 O*NET task embeddings — matching by meaning, not keywords. Pick the 2–3 per neighborhood that best capture the *relational core* (a human being helped, guided, hosted, or heard). Candidate menus (from `app/neighborhood_spec_TEMPLATE.json`):

- **Learning and tutoring:** "help someone learn a new concept" · "tutor a student through a problem step by step" · "explain an idea so a beginner can understand it" · "help someone prepare for a test or exam"
- **Counseling, guidance, and care:** "guide a client through a personal problem" · "provide care or emotional support" · "counsel someone facing a difficult decision" · "support a patient managing a health condition"
- **Hospitality, food, and personal services:** "create a welcoming experience for a guest" · "plan a meal or menu for a client" · "help a traveler plan a trip" · "provide a personal service to a customer"
- **Creative revision and human-facing communication:** "revise writing with a person in the loop" · "give feedback on someone's draft" · "help someone communicate a message to an audience" · "edit a document to match what the author wants"
- **Contrast — software and debugging:** "debug a software error" · "fix code that is not working" · "write a program to automate a task"

## Step 3 — Decide the edge cases (record the rationale)

- Nutrition/dietetics tasks: care neighborhood or hospitality/food? Pick one; note why.
- Tutoring vs doing-the-homework: if a matched task is "complete assignments for students," does it stay in learning? Suggested rule: the prompt match defines membership — no hand-removal; surprising members are disclosed in the paper.
- Customer service vs sales: keep and flag (same rule).
- A task matching TWO neighborhoods: assign to the higher-similarity one, or allow overlap and record it. Decide once, apply everywhere.

## Step 4 — Freeze the parameters

- Top-k per prompt: report k = 25, 50, 100. Headline figure uses k = 50.
- Prevalence floor: none, bottom decile, or sensitivity-row (report with and without). Decide.
- Weighting: margins weighted by task prevalence (`task_pct_v2`).
- Baselines: all classified tasks, plus the software/debugging contrast group.

## Step 5 — Prose freeze record

Copy final choices into `admin/neighborhood-spec-FROZEN-{date}.md` with this header:

```
# Neighborhood Spec — FROZEN {date}
Frozen before any results were computed. Changes after this date
require a dated amendment note and a new output version.

## Neighborhood 1: [name]
Prompts: ...
## (etc.)
## Edge-case rules: ...
## Parameters: k grid, headline k, prevalence floor, weighting, overlap rule
## Frozen record: date, file version, commit hash
```

## Step 6 — The machine-readable twin

Copy `app/neighborhood_spec_TEMPLATE.json` → `app/neighborhood_spec.json`; delete the prompts not chosen; record edge-case rules and parameters; set `"frozen": true` and the date; **commit before running any results**. The engine refuses to export while `frozen` is false.

## Immediately after the freeze (same session)

Run the engine on the frozen spec → `app/exports/results.json`, Tables 1–2, Figures 1–3. That run produces the only numbers the paper and the app may cite (one-source rule). Then: compare Figure 2's ranking against Step 1's predictions, and write the three-sentence surprise note — it usually becomes Discussion material.
