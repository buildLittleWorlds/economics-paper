# Outline — Where AI Still Keeps Humans In The Loop

**STATUS: DRAFT AND INTENTIONALLY OVER-BUDGET.** Locks at Session 3 (Gate 2); after that, changes need a dated reason in the session log. This is the full content inventory carried from the mentorship's First Monday plan. The provisional primary is now an Economics Bulletin note: seven printed pages excluding tables, figures, and references. At Session 3, compress this inventory into that form before drafting prose; the longer version remains the transfer source for Review of Economic Analysis or JDSR.

## Method lines (freeze at Session 3 — five dated lines, then deviations get labeled)

1. **Corpus boundary:** Anthropic Economic Index, 2025 release only (release_2025_02_10 broad file; release_2025_03_27 task files). The late-June 2026 release is cited as context [appel2025], never analyzed.
2. **Definitions:** augmentation = task iteration + learning + validation; automation = directive + feedback loop (Handa taxonomy); all margins computed among classified interactions.
3. **Transformations:** four relational task neighborhoods + one contrast group built by semantic retrieval over 3,514 O*NET task embeddings (all-MiniLM-L6-v2) using prompts frozen in `app/neighborhood_spec.json` before any results; prevalence weights from task_pct_v2; no hand-pruning — surprising members disclosed.
4. **Planned comparison:** per-neighborhood prevalence-weighted augmentation-minus-automation margin vs the software/debugging contrast and the all-classified baseline; headline k = 50.
5. **Robustness:** full grid = {semantic, keyword} × k ∈ {25, 50, 100} × prevalence floor {on, off}; every cell reported; a sign flip is a finding, not a failure.

After freezing, run the kit's hostile-methods-reviewer prompt (playbook S3) against these lines.

## Sections

### Abstract (~200 words)
**Job:** compress the wedge, the data, the method, the headline contrast, and the boundary of the claim into the venue's 4-sentence shape. States the 2025-release decision explicitly.

### 1. Introduction (~800 words) — no figure
**Job:** open the wedge between "Can AI do the task?" (capability exposure) and "How do humans actually use AI around the task?" (observed usage), and pose Imas's scarcity question as something measurable now. Sources: autor2015, eloundou2023, felten2023, imas2025, handa2025. Position against prior secondary analyses (alain2025 domain-driven; agarwal2025 dimension-driven) — this one is theory-driven. Contribution sentence: a measurable early indicator of whether relational task neighborhoods preserve human-in-the-loop patterns.

### 2. Background (~1,200 words) — no figure
**Job:** assemble the three literatures so the hypothesis is derivable, not asserted: (a) task-based automation/augmentation [acemoglu2019, acemoglu2018, autor2015]; (b) demand-side relational scarcity — nonhomothetic preferences shift spending toward human-intensive services [comin2021, deming2017, imas2025]; (c) behavioral preference for humans in subjective/identity-relevant tasks [castelo2019, morewedge2022]. Close by tying the AEI interaction taxonomy [handa2025] to the theory: why relational tasks might show more learning/validation/iteration than directive delegation.

### 3. Data (~800 words) — no figure
**Job:** make the dataset's provenance and limits precise enough that a skeptic trusts what follows. Claude.ai conversations → Clio privacy pipeline [tamkin2024] → O*NET task mapping [handa2025]. The four files (names, row counts — from `admin/data-contract.csv`). The explicit release statement [appel2025]. Known limits: privacy thresholds, platform-specificity, interaction labels ≠ workplace adoption [handa2025, tamkin2024, frank2019].

### 4. Methods (~900 words) — Table 1
**Job:** make the neighborhood construction reproducible and visibly pre-registered. Baseline reproduction (57.45/42.55 — regenerate, never hand-type). Semantic retrieval [reimers2019; name all-MiniLM-L6-v2]. The four neighborhoods + contrast (Table 1: prompts, k, example O*NET tasks, task counts). The freeze discipline: spec committed before results, enforced by the engine, SHA-256 stamped into results.json. Sensitivity design (the grid).

### 5. Results (~1,200 words) — Figures 1–3, Table 2
**Job:** present the margins and the grid without interpretation creep.
- Figure 1: broad automation vs augmentation split.
- Figure 2: augmentation-minus-automation margin by neighborhood vs contrast and baseline — **the money figure**; readable in ten seconds.
- Figure 3: top matched tasks per neighborhood with prevalence shares (surprising members visible).
- Table 1 (referenced from Methods): neighborhood definitions.
- Table 2: full sensitivity grid.
- **Pilot signals — MUST REGENERATE, never cite as-is:** education ≈ +28.6, care ≈ +47.9, hospitality ≈ +41.0, software ≈ +0.7 (keyword pilot, June 2026). These calibrate expectations only; every published number comes from `app/exports/results.json`.

### 6. Discussion (~900 words) — no new numbers
**Job:** read the results as exactly as much as they are: consistent with near-term complementarity in relational neighborhoods — a weak version of Imas, not long-run scarcity proof. Convergent experimental evidence: writing [noy2023], customer service [brynjolfsson2023], tutoring [wu2023]; software as the delegation-leaning contrast [cui2026]. The pre-planned failure-mode reading: any relational neighborhood that leans automation marks where "human element" and observed AI use separate — say so if found. Guard both directions: low usage ≠ safe; high augmentation ≠ durable.

### 7. Limitations (~400 words)
**Job:** name them plainly, once, without shrinking. Platform-specific, text-heavy usage; static and sometimes ambiguous O*NET wording; labels capture interaction pattern, not adoption; a task can be relational in consumption value while technical in O*NET wording; single release analyzed.

### 8. Conclusion (~300 words)
**Job:** land the methodological point — the scarcity question can be studied at the level of task-collaboration patterns, not only aggregate labor shares — and link the app + repo for reproducibility. End with implications, not a summary.

## Figure/table production rule

All figures and tables are exported by the engine (`app/relational_neighborhoods_analysis.py` → `app/exports/`); copies for submission go to `paper/figures/`. No manual chart edits; captions are full sentences stating what to see.

## Pre-decided primary cut list (Economics Bulletin 7-page note — lock at Session 3)

Keep Figure 2 + Table 2. Compress Background to one page, econ framing forward (task-based literature first, Imas bridge brief). Cut Figure 3 to an appendix-style mention if space demands. Reframe abstract sentence 4 for economists. The full outline above remains the transfer version for later rungs.
