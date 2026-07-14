# /// script
# requires-python = ">=3.12,<3.13"
# dependencies = [
#     "marimo>=0.23.5",
#     "pandas>=2.2.3,<3",
#     "numpy>=1.26",
#     "altair>=5.5.0",
#     "pyarrow>=18.1.0",
#     "torch>=2.3",
#     "transformers>=4.41,<5",
#     "vl-convert-python>=1.6",
# ]
# ///

import marimo

__generated_with = "0.23.5"
app = marimo.App(width="medium")


@app.cell
def _():
    import marimo as mo

    return (mo,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(
        """
    # Relational Task Neighborhoods — Analysis Engine

    This notebook is the analysis engine for the paper *Where AI Still Keeps Humans
    In The Loop: Relational Task Neighborhoods In Observed Claude Usage*.

    It is driven entirely by `neighborhood_spec.json` — the frozen spec created in
    Session 5. The notebook:

    1. Reproduces the broad augmentation/automation baseline from the 2025 release.
    2. Builds each relational task neighborhood by semantic search over the
       3,514 O*NET task embeddings, using the frozen prompts.
    3. Computes prevalence-weighted augmentation-minus-automation margins.
    4. Runs the full sensitivity grid: method × k × prevalence floor.
    5. Writes every number to `exports/results.json` and exports the paper figures.

    **The rules:** no number in the paper is ever typed by hand — it comes from
    `results.json`. No task is ever hand-removed from a neighborhood — surprising
    members are disclosed, not deleted. The spec file is frozen; if results look
    strange, we report strange results.
    """
    )
    return


@app.cell
def _():
    import hashlib
    import json
    import platform
    from datetime import datetime, timezone
    from pathlib import Path

    import altair as alt
    import numpy as np
    import pandas as pd

    alt.data_transformers.disable_max_rows()
    pd.set_option("display.max_colwidth", 120)

    NOTEBOOK_DIR = Path(__file__).resolve().parent
    EXPORT_DIR = NOTEBOOK_DIR / "exports"

    DATA_BASE_URL = (
        "https://raw.githubusercontent.com/buildLittleWorlds/aron-econ-index-data/main/"
    )

    # Local fallbacks: first a data/ folder next to this notebook (Aron's repo
    # layout), then the course-workspace session-03 folders (Daniel's layout).
    _COURSE_S03 = NOTEBOOK_DIR.parents[2] / "session-03" / "materials" / "data"
    _RAW = _COURSE_S03 / "anthropic-economic-index-full-raw"
    _CURATED = _COURSE_S03 / "anthropic-economic-index"

    LOCAL_FALLBACKS = {
        "automation_vs_augmentation.csv": [
            NOTEBOOK_DIR / "data" / "automation_vs_augmentation.csv",
            _RAW / "release_2025_02_10" / "automation_vs_augmentation.csv",
        ],
        "automation_vs_augmentation_by_task.csv": [
            NOTEBOOK_DIR / "data" / "automation_vs_augmentation_by_task.csv",
            _RAW / "release_2025_03_27" / "automation_vs_augmentation_by_task.csv",
        ],
        "task_pct_v2.csv": [
            NOTEBOOK_DIR / "data" / "task_pct_v2.csv",
            _RAW / "release_2025_03_27" / "task_pct_v2.csv",
        ],
        "semantic_task_embeddings.parquet": [
            NOTEBOOK_DIR / "data" / "semantic_task_embeddings.parquet",
            _CURATED / "semantic_task_embeddings.parquet",
        ],
    }

    def _load(filename, reader):
        try:
            return reader(f"{DATA_BASE_URL}{filename}"), f"{DATA_BASE_URL}{filename}"
        except Exception:
            for _candidate in LOCAL_FALLBACKS[filename]:
                if _candidate.exists():
                    return reader(_candidate), str(_candidate)
            raise FileNotFoundError(
                f"Could not load {filename} from the hosted URL or any local fallback."
            )

    broad_raw, BROAD_PATH = _load("automation_vs_augmentation.csv", pd.read_csv)
    task_raw, TASK_PATH = _load("automation_vs_augmentation_by_task.csv", pd.read_csv)
    task_pct_raw, PCT_PATH = _load("task_pct_v2.csv", pd.read_csv)
    task_emb, EMB_PATH = _load("semantic_task_embeddings.parquet", pd.read_parquet)

    EMB_COLS = [
        _c
        for _c in task_emb.columns
        if _c.startswith("embedding_") and _c != "embedding_dim"
    ]

    DATA_SOURCES = {
        "automation_vs_augmentation.csv": BROAD_PATH,
        "automation_vs_augmentation_by_task.csv": TASK_PATH,
        "task_pct_v2.csv": PCT_PATH,
        "semantic_task_embeddings.parquet": EMB_PATH,
    }
    return (
        DATA_SOURCES,
        EMB_COLS,
        EXPORT_DIR,
        NOTEBOOK_DIR,
        alt,
        broad_raw,
        datetime,
        hashlib,
        json,
        np,
        pd,
        platform,
        task_emb,
        task_pct_raw,
        task_raw,
        timezone,
    )


@app.cell
def _(NOTEBOOK_DIR, hashlib, json):
    spec_path = NOTEBOOK_DIR / "neighborhood_spec.json"
    spec_template_path = NOTEBOOK_DIR / "neighborhood_spec_TEMPLATE.json"

    if spec_path.exists():
        spec_active_path = spec_path
    else:
        spec_active_path = spec_template_path

    spec_text = spec_active_path.read_text(encoding="utf-8")
    spec = json.loads(spec_text)
    spec_sha256 = hashlib.sha256(spec_text.encode("utf-8")).hexdigest()
    spec_frozen = bool(spec.get("frozen", False))
    spec_groups = list(spec["neighborhoods"]) + [spec["contrast_group"]]
    spec_params = spec["parameters"]
    return spec, spec_active_path, spec_frozen, spec_groups, spec_params, spec_sha256


@app.cell
def _(mo, spec_active_path, spec_frozen, spec_groups, spec_params):
    if spec_frozen:
        _banner = mo.callout(
            mo.md(
                f"**SPEC IS FROZEN** ({spec_active_path.name}, frozen — results from this "
                f"run may be exported to `results.json`). Prompts, parameters, and "
                f"edge-case rules must not change without a dated amendment note."
            ),
            kind="success",
        )
    else:
        _banner = mo.callout(
            mo.md(
                f"**EXPLORATORY MODE — SPEC NOT FROZEN** (loaded `{spec_active_path.name}`). "
                f"The notebook will run, but it will REFUSE to write `results.json`. "
                f"Freeze the spec first: copy the template to `neighborhood_spec.json`, "
                f"keep only the chosen prompts, fill in the rules, set `frozen: true`, "
                f"commit — then run."
            ),
            kind="warn",
        )

    _group_lines = "\n".join(
        f"- **{_g['label']}** — {len(_g['prompts'])} prompt(s), "
        f"{len(_g.get('keywords', []))} keyword(s)"
        for _g in spec_groups
    )
    mo.vstack(
        [
            _banner,
            mo.md(
                f"""
    ### Loaded spec

    {_group_lines}

    Parameters: k grid = {spec_params["k_grid"]}, headline k = {spec_params["headline_k"]},
    prevalence floor = `{spec_params["prevalence_floor"]["mode"]}`,
    overlap rule = `{spec_params["overlap_rule"]["mode"]}`.
    """
            ),
        ],
        gap=1,
    )
    return


@app.cell
def _(broad_raw, pd):
    BASE_MODE_LOOKUP = {
        "directive": "Automation",
        "feedback loop": "Automation",
        "task iteration": "Augmentation",
        "learning": "Augmentation",
        "validation": "Augmentation",
    }
    base_data = broad_raw[broad_raw["interaction_type"].isin(BASE_MODE_LOOKUP)].copy()
    base_data["mode"] = base_data["interaction_type"].map(BASE_MODE_LOOKUP)
    base_mode_summary = (
        base_data.groupby("mode", as_index=False)["pct"]
        .sum()
        .assign(
            display_pct=lambda _df: 100 * _df["pct"] / _df["pct"].sum()
        )
        .sort_values("display_pct", ascending=False)
        .reset_index(drop=True)
    )
    base_aug_pct = float(
        base_mode_summary.loc[
            base_mode_summary["mode"] == "Augmentation", "display_pct"
        ].iloc[0]
    )
    base_auto_pct = float(
        base_mode_summary.loc[
            base_mode_summary["mode"] == "Automation", "display_pct"
        ].iloc[0]
    )
    _ = pd  # keep dependency explicit
    return base_aug_pct, base_auto_pct, base_mode_summary


@app.cell
def _(alt, base_aug_pct, base_auto_pct, base_mode_summary, mo):
    fig1_chart = (
        alt.Chart(base_mode_summary)
        .mark_bar(cornerRadiusEnd=4)
        .encode(
            x=alt.X("display_pct:Q", title="Share of classified interactions (%)"),
            y=alt.Y("mode:N", title=None, sort="-x"),
            color=alt.Color(
                "mode:N",
                legend=None,
                scale=alt.Scale(
                    domain=["Augmentation", "Automation"],
                    range=["#2f6f73", "#c26a3a"],
                ),
            ),
            tooltip=[
                alt.Tooltip("mode:N", title="Mode"),
                alt.Tooltip("display_pct:Q", title="Share", format=".2f"),
            ],
        )
        .properties(height=140, width=520, title="Figure 1: Broad classified split")
    )
    mo.vstack(
        [
            mo.md("## 1. Baseline: the broad split (computed, never typed)"),
            mo.md(
                f"Classified interactions: **{base_aug_pct:.2f}% augmentation**, "
                f"**{base_auto_pct:.2f}% automation** (2025 release)."
            ),
            fig1_chart,
        ],
        gap=1,
    )
    return (fig1_chart,)


@app.cell
def _(task_pct_raw, task_raw):
    tlv = task_raw.merge(task_pct_raw, on="task_name", how="left", validate="one_to_one")
    tlv["automation_share"] = tlv["directive"] + tlv["feedback_loop"]
    tlv["augmentation_share"] = (
        tlv["task_iteration"] + tlv["validation"] + tlv["learning"]
    )
    tlv["classified_share"] = tlv["automation_share"] + tlv["augmentation_share"]
    tlv = tlv[tlv["classified_share"] > 0].copy()
    tlv["aug_pct"] = 100 * tlv["augmentation_share"] / tlv["classified_share"]
    tlv["auto_pct"] = 100 * tlv["automation_share"] / tlv["classified_share"]
    tlv["margin"] = tlv["aug_pct"] - tlv["auto_pct"]
    tlv["lean"] = tlv["margin"].map(
        lambda _v: "Augmentation-leaning" if _v >= 0 else "Automation-leaning"
    )
    tlv_floor_value = float(tlv["pct"].quantile(0.10))
    return tlv, tlv_floor_value


@app.cell
def _(mo, tlv, tlv_floor_value):
    mo.vstack(
        [
            mo.md("## 2. Task-level table"),
            mo.md(
                f"""
    Task rows with classified automation/augmentation data: **{len(tlv):,}**.
    Bottom-decile prevalence floor (used by the sensitivity grid):
    `pct < {tlv_floor_value:.6f}`.

    Per task: automation share = `directive + feedback_loop`; augmentation share =
    `task_iteration + validation + learning`; margin = augmentation% − automation%
    among classified interactions; weights come from `task_pct_v2.csv`.
    """
            ),
        ],
        gap=1,
    )
    return


@app.cell
def _():
    SEMANTIC_MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"

    def semantic_device_label():
        import torch

        return "cuda" if torch.cuda.is_available() else "cpu"

    def encode_semantic_texts(texts, device, batch_size=128):
        import numpy as _np
        import torch
        from transformers.models.auto.modeling_auto import AutoModel
        from transformers.models.auto.tokenization_auto import AutoTokenizer

        _cache = globals().setdefault("_semantic_model_cache", {})
        _cache_key = (SEMANTIC_MODEL_NAME, device)
        if _cache_key not in _cache:
            _tokenizer = AutoTokenizer.from_pretrained(SEMANTIC_MODEL_NAME)
            _model = AutoModel.from_pretrained(SEMANTIC_MODEL_NAME)
            _model.to(device)
            _model.eval()
            _cache[_cache_key] = (_tokenizer, _model)

        _tokenizer, _model = _cache[_cache_key]
        _all = []
        for _start in range(0, len(texts), batch_size):
            _batch = texts[_start : _start + batch_size]
            _encoded = _tokenizer(
                _batch, padding=True, truncation=True, return_tensors="pt"
            )
            _encoded = {_k: _v.to(device) for _k, _v in _encoded.items()}
            with torch.no_grad():
                _outputs = _model(**_encoded)
            _token_embeddings = _outputs.last_hidden_state
            _attention_mask = _encoded["attention_mask"].unsqueeze(-1)
            _pooled = (_token_embeddings * _attention_mask).sum(dim=1) / _attention_mask.sum(
                dim=1
            ).clamp(min=1)
            _pooled = torch.nn.functional.normalize(_pooled, p=2, dim=1)
            _all.append(_pooled.cpu().numpy().astype("float32"))
        return _np.vstack(_all)

    return SEMANTIC_MODEL_NAME, encode_semantic_texts, semantic_device_label


@app.cell
def _(
    EMB_COLS,
    encode_semantic_texts,
    np,
    pd,
    semantic_device_label,
    spec_groups,
    spec_params,
    task_emb,
):
    nb_device = "unavailable"
    nb_retrieval_error = ""
    _rows = []
    _k_max = int(max(spec_params["k_grid"]))
    try:
        nb_device = semantic_device_label()
        _emb_matrix = task_emb[EMB_COLS].to_numpy(dtype="float32")
        _task_names = task_emb["task_name"].tolist()
        for _g in spec_groups:
            _prompt_vectors = encode_semantic_texts(list(_g["prompts"]), nb_device)
            for _prompt, _pv in zip(_g["prompts"], _prompt_vectors):
                _sims = _emb_matrix @ _pv.astype("float32")
                _order = np.argsort(-_sims)[:_k_max]
                for _rank, _idx in enumerate(_order, start=1):
                    _rows.append(
                        {
                            "group": _g["name"],
                            "group_label": _g["label"],
                            "prompt": _prompt,
                            "task_name": _task_names[_idx],
                            "similarity": float(_sims[_idx]),
                            "rank": _rank,
                        }
                    )
    except Exception as _exc:
        nb_retrieval_error = f"{type(_exc).__name__}: {_exc}"

    nb_matches_long = pd.DataFrame(
        _rows,
        columns=["group", "group_label", "prompt", "task_name", "similarity", "rank"],
    )
    return nb_device, nb_matches_long, nb_retrieval_error


@app.cell
def _(SEMANTIC_MODEL_NAME, mo, nb_device, nb_matches_long, nb_retrieval_error):
    if nb_retrieval_error:
        _status = mo.callout(
            mo.md(
                f"**Semantic retrieval failed:** `{nb_retrieval_error}`. "
                f"The keyword sensitivity rows still work, but the headline analysis "
                f"needs the model. Check that `torch` and `transformers` are installed "
                f"and the machine can download `{SEMANTIC_MODEL_NAME}` once."
            ),
            kind="danger",
        )
    else:
        _status = mo.callout(
            mo.md(
                f"Semantic retrieval ran on `{nb_device}` with `{SEMANTIC_MODEL_NAME}`: "
                f"**{nb_matches_long['task_name'].nunique():,} unique tasks** matched "
                f"across all prompts (before k-cuts, overlap rule, and joins)."
            ),
            kind="success",
        )
    mo.vstack([mo.md("## 3. Neighborhood retrieval (frozen prompts)"), _status], gap=1)
    return


@app.cell
def _(nb_matches_long, np, pd, spec_groups, spec_params, tlv, tlv_floor_value):
    def _group_members_semantic(k):
        """Union of top-k matches per prompt within each group; best similarity kept."""
        _m = nb_matches_long[nb_matches_long["rank"] <= k]
        return (
            _m.groupby(["group", "group_label", "task_name"], as_index=False)[
                "similarity"
            ].max()
        )

    def _apply_overlap_rule(members):
        _mode = spec_params["overlap_rule"]["mode"]
        if _mode == "assign_highest_similarity":
            _best = members.sort_values("similarity", ascending=False).drop_duplicates(
                "task_name", keep="first"
            )
            return _best, "assign_highest_similarity"
        return members, "allow_overlap_and_disclose"

    def _weighted_block(joined):
        _w = joined["pct"].fillna(0)
        if len(joined) == 0 or _w.sum() == 0:
            return {
                "n_tasks_joined": int(len(joined)),
                "total_task_share": 0.0,
                "weighted_aug_pct": None,
                "weighted_auto_pct": None,
                "weighted_margin": None,
            }
        return {
            "n_tasks_joined": int(len(joined)),
            "total_task_share": float(_w.sum()),
            "weighted_aug_pct": float(np.average(joined["aug_pct"], weights=_w)),
            "weighted_auto_pct": float(np.average(joined["auto_pct"], weights=_w)),
            "weighted_margin": float(np.average(joined["margin"], weights=_w)),
        }

    def _grid_rows_semantic():
        _rows_out = []
        _tasklists = {}
        _overlap_info = {}
        for _k in spec_params["k_grid"]:
            _members = _group_members_semantic(int(_k))
            _assigned, _rule = _apply_overlap_rule(_members)
            _n_overlap = len(_members) - len(_assigned)
            for _floor_on in (False, True):
                for _g in spec_groups:
                    _gm = _assigned[_assigned["group"] == _g["name"]]
                    _joined = _gm.merge(tlv, on="task_name", how="inner")
                    if _floor_on:
                        _joined = _joined[_joined["pct"] >= tlv_floor_value]
                    _block = _weighted_block(_joined)
                    _rows_out.append(
                        {
                            "method": "semantic",
                            "k": int(_k),
                            "prevalence_floor": "bottom_decile" if _floor_on else "none",
                            "group": _g["name"],
                            "group_label": _g["label"],
                            "n_tasks_matched": int(len(_gm)),
                            **_block,
                        }
                    )
                    _is_headline = (
                        int(_k) == int(spec_params["headline_k"]) and not _floor_on
                    )
                    if _is_headline:
                        _tasklists[_g["name"]] = _joined.sort_values(
                            "pct", ascending=False
                        )[
                            [
                                "task_name",
                                "similarity",
                                "pct",
                                "aug_pct",
                                "auto_pct",
                                "margin",
                                "lean",
                            ]
                        ].reset_index(drop=True)
            _overlap_info[str(_k)] = {
                "rule": _rule,
                "tasks_reassigned_or_shared": int(_n_overlap),
            }
        return _rows_out, _tasklists, _overlap_info

    def _grid_rows_keyword():
        _rows_out = []
        for _g in spec_groups:
            _kws = [str(_kw).lower() for _kw in _g.get("keywords", [])]
            if not _kws:
                continue
            _mask = tlv["task_name"].str.lower().map(
                lambda _t: any(_kw in _t for _kw in _kws)
            )
            for _floor_on in (False, True):
                _joined = tlv[_mask]
                if _floor_on:
                    _joined = _joined[_joined["pct"] >= tlv_floor_value]
                _block = _weighted_block(_joined)
                _rows_out.append(
                    {
                        "method": "keyword",
                        "k": None,
                        "prevalence_floor": "bottom_decile" if _floor_on else "none",
                        "group": _g["name"],
                        "group_label": _g["label"],
                        "n_tasks_matched": int(_mask.sum()),
                        **_block,
                    }
                )
        return _rows_out

    _sem_rows, grid_tasklists, grid_overlap_info = (
        _grid_rows_semantic() if not nb_matches_long.empty else ([], {}, {})
    )
    _kw_rows = _grid_rows_keyword()
    grid_df = pd.DataFrame(_sem_rows + _kw_rows)

    _baseline_block = _weighted_block(tlv)
    grid_baseline_row = {
        "method": "baseline",
        "k": None,
        "prevalence_floor": "none",
        "group": "all_classified_tasks",
        "group_label": "All classified tasks (baseline)",
        "n_tasks_matched": int(len(tlv)),
        **_baseline_block,
    }

    headline_df = (
        grid_df[
            (grid_df["method"] == "semantic")
            & (grid_df["k"] == int(spec_params["headline_k"]))
            & (grid_df["prevalence_floor"] == "none")
        ].copy()
        if not grid_df.empty
        else pd.DataFrame()
    )
    return grid_baseline_row, grid_df, grid_overlap_info, grid_tasklists, headline_df


@app.cell
def _(grid_baseline_row, grid_df, headline_df, mo, spec_params):
    if headline_df.empty:
        _headline_view = mo.callout(
            mo.md(
                "No semantic headline results yet — the grid below may contain only "
                "keyword rows. Fix the retrieval error above and re-run."
            ),
            kind="warn",
        )
    else:
        _headline_view = headline_df[
            [
                "group_label",
                "n_tasks_matched",
                "n_tasks_joined",
                "total_task_share",
                "weighted_aug_pct",
                "weighted_auto_pct",
                "weighted_margin",
            ]
        ].sort_values("weighted_margin", ascending=False)

    mo.vstack(
        [
            mo.md(
                f"## 4. Headline results (semantic, k = {spec_params['headline_k']}, no floor)"
            ),
            _headline_view,
            mo.md(
                f"Baseline for comparison: weighted margin "
                f"**{grid_baseline_row['weighted_margin']:+.1f}** across all "
                f"{grid_baseline_row['n_tasks_matched']:,} classified tasks."
            ),
            mo.md("### Full sensitivity grid (method × k × floor)"),
            grid_df,
        ],
        gap=1,
    )
    return


@app.cell
def _(alt, grid_baseline_row, headline_df, mo):
    if headline_df.empty:
        fig2_chart = None
        _fig2_out = mo.md("*Figure 2 will render once semantic results exist.*")
    else:
        _f2 = headline_df.copy()
        _f2["lean"] = _f2["weighted_margin"].map(
            lambda _v: "Augmentation-leaning" if _v >= 0 else "Automation-leaning"
        )
        _bars = (
            alt.Chart(_f2)
            .mark_bar(cornerRadiusEnd=4)
            .encode(
                x=alt.X(
                    "weighted_margin:Q",
                    title="Weighted augmentation − automation margin (points)",
                ),
                y=alt.Y("group_label:N", title=None, sort="x"),
                color=alt.Color(
                    "lean:N",
                    title=None,
                    scale=alt.Scale(
                        domain=["Augmentation-leaning", "Automation-leaning"],
                        range=["#2f6f73", "#c26a3a"],
                    ),
                ),
                tooltip=[
                    alt.Tooltip("group_label:N", title="Neighborhood"),
                    alt.Tooltip("weighted_margin:Q", title="Margin", format="+.1f"),
                    alt.Tooltip("n_tasks_joined:Q", title="Tasks"),
                    alt.Tooltip("total_task_share:Q", title="Task share", format=".2f"),
                ],
            )
        )
        _zero = alt.Chart(_f2).mark_rule(color="#444").encode(x=alt.datum(0))
        _base_rule = (
            alt.Chart(_f2)
            .mark_rule(color="#888", strokeDash=[4, 3])
            .encode(x=alt.datum(grid_baseline_row["weighted_margin"]))
        )
        fig2_chart = (_bars + _zero + _base_rule).properties(
            height=220,
            width=560,
            title="Figure 2: Margin by neighborhood (dashed line = all-task baseline)",
        )
        _fig2_out = fig2_chart
    _fig2_out
    return (fig2_chart,)


@app.cell
def _(grid_tasklists, mo):
    fig3_group_picker = mo.ui.dropdown(
        options=sorted(grid_tasklists.keys()) if grid_tasklists else ["(none)"],
        value=sorted(grid_tasklists.keys())[0] if grid_tasklists else "(none)",
        label="Neighborhood to inspect",
    )
    mo.vstack(
        [
            mo.md("## 5. Inside the neighborhoods (headline config)"),
            mo.md(
                "Read the matched task lists. Which members surprise you? They stay in "
                "— the spec's no-hand-pruning rule — and the surprising ones become "
                "material for the paper's Results and Limitations sections."
            ),
            fig3_group_picker,
        ],
        gap=1,
    )
    return (fig3_group_picker,)


@app.cell
def _(alt, fig3_group_picker, grid_tasklists, mo):
    _sel = fig3_group_picker.value
    if not grid_tasklists or _sel not in grid_tasklists:
        fig3_chart = None
        _fig3_out = mo.md("*Task lists will render once semantic results exist.*")
    else:
        _tl3 = grid_tasklists[_sel].head(20).copy()
        _tl3["task_label"] = _tl3["task_name"].map(
            lambda _t: _t if len(_t) <= 70 else _t[:67] + "..."
        )
        fig3_chart = (
            alt.Chart(_tl3)
            .mark_bar(cornerRadiusEnd=3)
            .encode(
                x=alt.X("margin:Q", title="Aug − Auto margin (points)"),
                y=alt.Y("task_label:N", title=None, sort="x"),
                color=alt.Color(
                    "lean:N",
                    title=None,
                    scale=alt.Scale(
                        domain=["Augmentation-leaning", "Automation-leaning"],
                        range=["#2f6f73", "#c26a3a"],
                    ),
                ),
                tooltip=[
                    alt.Tooltip("task_name:N", title="Task"),
                    alt.Tooltip("similarity:Q", title="Similarity", format=".3f"),
                    alt.Tooltip("pct:Q", title="Task share", format=".4f"),
                    alt.Tooltip("margin:Q", title="Margin", format="+.1f"),
                ],
            )
            .properties(
                height=380,
                width=560,
                title=f"Figure 3: Top-prevalence tasks — {_sel}",
            )
        )
        _fig3_out = mo.vstack([fig3_chart, grid_tasklists[_sel]], gap=1)
    _fig3_out
    return (fig3_chart,)


@app.cell
def _(mo):
    export_button = mo.ui.run_button(label="Write results.json + figures + tables")
    mo.vstack(
        [
            mo.md("## 6. Export (only when the spec is frozen)"),
            mo.md(
                "Writes `exports/results.json`, `exports/table1_neighborhood_definitions.csv`, "
                "`exports/table2_sensitivity_grid.csv`, and SVG/PNG figures. Every number "
                "cited in the paper must come from these files."
            ),
            export_button,
        ],
        gap=1,
    )
    return (export_button,)


@app.cell
def _(
    DATA_SOURCES,
    EXPORT_DIR,
    SEMANTIC_MODEL_NAME,
    base_aug_pct,
    base_auto_pct,
    datetime,
    export_button,
    fig1_chart,
    fig2_chart,
    fig3_chart,
    grid_baseline_row,
    grid_df,
    grid_overlap_info,
    grid_tasklists,
    headline_df,
    json,
    mo,
    nb_device,
    pd,
    platform,
    spec,
    spec_frozen,
    spec_params,
    spec_sha256,
    timezone,
    tlv,
    tlv_floor_value,
):
    export_message = "Not exported yet. Press the button above after freezing the spec."
    export_kind = "info"

    if export_button.value:
        if not spec_frozen:
            export_message = (
                "**Export refused: the spec is not frozen.** Set `frozen: true` in "
                "`neighborhood_spec.json` (after the freeze meeting) and re-run."
            )
            export_kind = "danger"
        elif headline_df.empty:
            export_message = (
                "**Export refused: no semantic results.** Fix the retrieval error and re-run."
            )
            export_kind = "danger"
        else:
            EXPORT_DIR.mkdir(parents=True, exist_ok=True)

            _results = {
                "generated_utc": datetime.now(timezone.utc).isoformat(),
                "spec_sha256": spec_sha256,
                "spec": spec,
                "data_sources": DATA_SOURCES,
                "environment": {
                    "python": platform.python_version(),
                    "pandas": pd.__version__,
                    "embedding_model": SEMANTIC_MODEL_NAME,
                    "device": nb_device,
                },
                "baseline": {
                    "augmentation_pct_classified": base_aug_pct,
                    "automation_pct_classified": base_auto_pct,
                    "n_task_rows_classified": int(len(tlv)),
                    "weighted_margin_all_tasks": grid_baseline_row["weighted_margin"],
                    "prevalence_floor_value_bottom_decile": tlv_floor_value,
                },
                "headline": {
                    "method": "semantic",
                    "k": int(spec_params["headline_k"]),
                    "prevalence_floor": "none",
                    "groups": headline_df.to_dict(orient="records"),
                },
                "sensitivity_grid": grid_df.to_dict(orient="records"),
                "overlap_disclosure": grid_overlap_info,
                "task_lists_headline": {
                    _name: _frame.to_dict(orient="records")
                    for _name, _frame in grid_tasklists.items()
                },
            }
            _results_path = EXPORT_DIR / "results.json"
            _results_path.write_text(
                json.dumps(_results, indent=2, default=str), encoding="utf-8"
            )

            _table1 = pd.DataFrame(
                [
                    {
                        "group": _g["name"],
                        "label": _g["label"],
                        "prompts": " | ".join(_g["prompts"]),
                        "keywords": " | ".join(_g.get("keywords", [])),
                        "n_tasks_headline": len(grid_tasklists.get(_g["name"], [])),
                        "example_tasks": "; ".join(
                            grid_tasklists.get(_g["name"], pd.DataFrame())
                            .head(3)
                            .get("task_name", pd.Series(dtype=str))
                            .tolist()
                        ),
                    }
                    for _g in (spec["neighborhoods"] + [spec["contrast_group"]])
                ]
            )
            _table1.to_csv(
                EXPORT_DIR / "table1_neighborhood_definitions.csv", index=False
            )
            grid_df.to_csv(EXPORT_DIR / "table2_sensitivity_grid.csv", index=False)

            _figure_notes = []
            for _fig, _stem in [
                (fig1_chart, "figure1_broad_split"),
                (fig2_chart, "figure2_margins_by_neighborhood"),
                (fig3_chart, "figure3_top_tasks_selected"),
            ]:
                if _fig is None:
                    continue
                try:
                    _fig.save(str(EXPORT_DIR / f"{_stem}.svg"))
                    _fig.save(str(EXPORT_DIR / f"{_stem}.png"), scale_factor=2)
                    _figure_notes.append(f"`{_stem}` (svg+png)")
                except Exception as _fig_exc:
                    _figure_notes.append(
                        f"`{_stem}` FAILED: {type(_fig_exc).__name__} "
                        f"(is `vl-convert-python` installed?)"
                    )

            export_message = (
                f"**Exported to `{EXPORT_DIR}`**: `results.json`, table1, table2, "
                f"figures: {', '.join(_figure_notes) if _figure_notes else 'none'}. "
                f"Commit these files. Spec SHA-256: `{spec_sha256[:12]}...`"
            )
            export_kind = "success"

    mo.callout(mo.md(export_message), kind=export_kind)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(
        """
    ## 7. Your write-up prompts (Aron)

    Answer in `session-05/student-work/` files — not in this notebook:

    1. **Prediction check.** Compare Figure 2's ranking with your frozen prediction
       sheet. Which neighborhood most surprised you? (Three sentences.)
    2. **Surprising members.** Pick the two strangest tasks Figure 3 put inside a
       neighborhood. Why did semantic search pull them in? Do they weaken or
       sharpen the neighborhood's meaning?
    3. **Stability.** Does any neighborhood's margin change sign anywhere in the
       sensitivity grid? If yes, that is a *finding* — describe it plainly.
    4. **The claim rules.** Draft one sentence reporting the headline result that a
       skeptical reviewer could not object to. (Check it against the banned-phrase
       list in the paper plan.)
    """
    )
    return


if __name__ == "__main__":
    app.run()
