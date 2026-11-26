"""Generate the English manuscript tables (docs/manuscript/music_manuscript_tables.md) from saved outputs.

No manual transcription: every number comes from results/music_*.csv, results/music_v3_*.csv, the
*_primary_assessment.json files, results/music_crosscheck.csv and the complete-case analysis table
(aggregated only).

Usage: python scripts/make_music_manuscript_tables.py
"""

from __future__ import annotations

import importlib.util
import json
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RES = ROOT / "results"
OUT = ROOT / "docs" / "manuscript" / "music_manuscript_tables.md"
A3 = ROOT / "data" / "derived" / "music" / "analysis_v3" / "analysis_table.csv"


def _rt():
    spec = importlib.util.spec_from_file_location("rt", Path(__file__).with_name("make_music_report_tables.py"))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def f3(v: float, d: int = 3) -> str:
    return "" if pd.isna(v) else f"{v:.{d}f}".replace("-", "−")


def ci(lo: float, hi: float, d: int = 3) -> str:
    return f"{f3(lo, d)} to {f3(hi, d)}"


def baseline(a: pd.DataFrame) -> pd.DataFrame:
    groups = {"All": a, "Alive": a[a.event_death == 0], "Died": a[a.event_death == 1]}
    num = _rt()._num
    cont = [("age", "Age, years"), ("lvef", "LVEF, %"), ("log_creatinine", "Creatinine, µmol/L"),
            ("sodium", "Sodium, mEq/L"), ("log_ntprobnp", "NT-proBNP, ng/L"), ("mean_rr", "Mean RR, ms"),
            ("sdnn", "SDNN, ms"), ("rmssd", "RMSSD, ms"), ("pfc_rms_multi", "PFC (pfc_rms_multi)"),
            ("otia_jsd", "OTIA (otia_jsd), bits"), ("time_days", "Follow-up, days")]
    binary = [("female", "Female"), ("nyha3", "NYHA class III"), ("ischemic", "Ischaemic aetiology"),
              ("diabetes", "Diabetes"), ("beta_blocker", "Beta-blocker"), ("amiodarone", "Amiodarone")]
    rows = [{"Characteristic": "n", **{g: str(len(x)) for g, x in groups.items()}}]
    for c, lab in cont:
        r = {"Characteristic": f"{lab}, median (IQR)"}
        for g, x in groups.items():
            v = np.exp(x[c]) if c.startswith("log_") else x[c]
            r[g] = f"{num(v.median())} ({num(v.quantile(.25))}–{num(v.quantile(.75))})"
        rows.append(r)
    for c, lab in binary:
        r = {"Characteristic": f"{lab}, n (%)"}
        for g, x in groups.items():
            r[g] = f"{int(x[c].sum())} ({100 * x[c].mean():.1f})"
        rows.append(r)
    return pd.DataFrame(rows)


def r1_tables(md) -> list[str]:
    """Supplementary tables added for reviewer round R1 (all post hoc; see docs/music_r1_ek_analizler_tanim.md)."""
    lab = {"v2_pfc": "PFC", "v3_otia": "OTIA", "M3_FullCombined": "M1 + index vs M1", "M2_ClinLinProposed": "M0 + index vs M0",
           "M3_pfc vs M1": ("PFC", "M1 + index vs M1"), "M2_pfc vs M0": ("PFC", "M0 + index vs M0"),
           "M3_otia vs M1": ("OTIA", "M1 + index vs M1"), "M2_otia vs M0": ("OTIA", "M0 + index vs M0")}
    parts: list[str] = []
    a = pd.read_csv(RES / "music_outcome_audit_reconciliation.csv")
    parts += ["## Supplementary Table S3. Outcome coding audit and reconciliation", "",
              "Generated from the raw exit and cause-of-death codes by `scripts/music_outcome_audit.py`. The two "
              "`invalid_run` rows reconstruct the invalid first PFC run, in which blank exit codes (survivors) were read as "
              "missing outcomes.", "", md(a), ""]
    t = pd.read_csv(RES / "music_otia_tie_audit.csv")
    keep = ["group", "n", "grid_triplet_tie_rate_median", "refined_frac_rr_on_grid_median", "refined_frac_rr_on_grid_q3",
            "refined_triplet_tie_rate_median", "saved_window_median_tie_rate_median", "saved_window_median_tie_rate_max"]
    parts += ["## Supplementary Table S4. Equal-RR (tie) audit for OTIA", "",
              "Subsample, not the whole cohort: all 82 analysed patients whose window-median tie rate was non-zero and 40 "
              "randomly selected patients whose window-median tie rate was zero (whole-cohort counts: Supplementary Table S12). "
              "`grid`: R peaks on the 200 Hz sample grid; `refined`: with parabolic refinement (analysis setting); `saved`: "
              "window medians after ectopic cleaning and interpolation. `frac_rr_on_grid`: share of RR intervals that are exact "
              "multiples of 5 ms, a proxy for unrefined peaks (peak-level flag in S12). Tie rate: share of length-3 patterns "
              "containing an equal pair.", "", md(t[keep], 4), ""]
    sc = pd.read_csv(RES / "music_index_synthetic_controls.csv")
    sc = sc[["generator", "n_beats", "sampling", "pfc_median", "pfc_p95", "pfc_auc_vs_AR2", "otia_median", "otia_p95",
             "otia_auc_vs_AR2"]]
    parts += ["## Supplementary Table S5. Synthetic negative and positive controls", "",
              "200 replicates per cell. Negative controls are time-reversible (white noise, linear Gaussian AR(2)); "
              "positive controls are a nonlinear asymmetric process (G3) and a 30:70 mixture of G3 and AR(2). AUC versus "
              "AR(2) of the same length and sampling. Values are single synthetic windows; they are not directly comparable "
              "with patient medians over several windows (window-matched comparison: Supplementary Tables S13–S14). "
              "Generators: G1 RRₙ = 850 + 40·εₙ; G2 xₙ = 1.1·xₙ₋₁ − 0.45·xₙ₋₂ + εₙ (300-beat burn-in), rescaled to mean 850, "
              "SD 45 ms; G3 asymmetric process with random abrupt shortenings and slower recoveries and state-dependent "
              "damping (code: `hrv_dynamics.synthetic.gen_asymmetric_autonomic`), rescaled to mean 850, SD 50 ms; MIX30: "
              "0.3·z(G3) + 0.7·z(G2), rescaled to mean 850, SD 45 ms; εₙ ~ N(0,1); quantisation: rounding to multiples of "
              "5 ms (200 Hz). Seeds fixed per cell.", "", md(sc, 4), ""]
    rp = pd.read_csv(RES / "music_index_window_reproducibility.csv")
    cr = pd.read_csv(RES / "music_index_correlations.csv")
    parts += ["## Supplementary Table S6. Within-patient reproducibility across night windows", "",
              "Patients with ≥ 4 windows; odd vs even windows, patient medians. ICC(2,1): two-way random, absolute agreement.",
              "", md(rp, 3), "",
              "## Supplementary Table S7. Spearman correlations of PFC and OTIA with comparator indices", "",
              "Patient level (analysed patients with ≥ 2 windows); `n_beats` at window level.", "", md(cr, 3), ""]
    c1 = pd.read_csv(RES / "music_r1_c1_summary.csv")
    c1 = pd.DataFrame({"Index": c1.analysis.map(lab), "Comparison": c1.model.map(lab),
                       "Pooled ΔC (primary)": c1.pooled_delta_c.map(lambda v: f3(v, 4)),
                       "Pair-weighted within-fold ΔC": c1.pair_weighted_delta_c.map(lambda v: f3(v, 4)),
                       "Folds with ΔC > 0 (of 5)": c1.folds_delta_c_gt_0})
    f1 = pd.read_csv(RES / "music_r1_c1_folds.csv")
    f1 = pd.DataFrame({"Index": f1.analysis.map(lab), "Comparison": f1.model.map(lab), "Fold": f1.fold, "n": f1.n,
                       "Deaths": f1.events, "Comparable pairs": f1.pairs, "C base": f1.c_base.map(lambda v: f3(v, 4)),
                       "C with index": f1.c_ext.map(lambda v: f3(v, 4)), "ΔC": f1.delta_c.map(lambda v: f3(v, 4))})
    parts += ["## Supplementary Table S8. Within-fold ΔC (post hoc)", "",
              "From the saved out-of-fold predictions; outer folds reconstructed with the analysis splitter "
              "(StratifiedKFold, 5 folds, seed 42) and checked against the saved fold-mean C (identical). "
              "Pair-weighted ΔC = Σ (pairs_k / Σ pairs) · ΔC_k.", "", md(c1), "", "Per fold:", "", md(f1), ""]
    c2 = pd.read_csv(RES / "music_r1_c2_summary.csv")
    c2 = c2[c2.aggregation == "pooled"]
    c2 = pd.DataFrame({"Index": [lab[x][0] for x in c2.comparison], "Comparison": [lab[x][1] for x in c2.comparison],
                       "Median ΔC": c2["median"].map(lambda v: f3(v, 4)),
                       "IQR": [f"{f3(a, 4)} to {f3(b, 4)}" for a, b in zip(c2.q1, c2.q3)],
                       "Range": [f"{f3(a, 4)} to {f3(b, 4)}" for a, b in zip(c2["min"], c2["max"])],
                       "Repeats with ΔC > 0": [f"{int(round(x * 20))}/20" for x in c2.frac_gt_0],
                       "Repeats with ΔC ≥ 0.01": c2.n_ge_benchmark})
    parts += ["## Supplementary Table S9. Repeated nested cross-validation, 20 split seeds (post hoc)", "",
              "Split sensitivity only; the spread across repeats is not a confidence interval.", "", md(c2), ""]
    c3 = pd.read_csv(RES / "music_r2_c3b_summary.csv")
    c3 = pd.DataFrame({"Index": [lab[x][0] for x in c3.comparison], "Comparison": [lab[x][1] for x in c3.comparison],
                       "Successful replicates": c3.n_ok, "Median ΔC": c3["median"].map(lambda v: f3(v, 4)),
                       "2.5th–97.5th percentile": [f"{f3(a, 4)} to {f3(b, 4)}" for a, b in zip(c3["pct_2.5"], c3["pct_97.5"])],
                       "MC 99% bounds, lower end": [f"{f3(a, 4)} to {f3(b, 4)}" for a, b in zip(c3["pct_2.5_mc99_low"], c3["pct_2.5_mc99_high"])],
                       "MC 99% bounds, upper end": [f"{f3(a, 4)} to {f3(b, 4)}" for a, b in zip(c3["pct_97.5_mc99_low"], c3["pct_97.5_mc99_high"])],
                       "Replicates with ΔC ≥ 0.01": c3.frac_ge_benchmark.map(lambda v: f"{v:.1%}")})
    c3_old = pd.read_csv(RES / "music_r1_c3_summary.csv")
    old_txt = "; ".join(f"{lab[c][0]} {lab[c][1]}: {f3(a, 4)} to {f3(b, 4)}"
                        for c, a, b in zip(c3_old.comparison, c3_old["pct_2.5"], c3_old["pct_97.5"]))
    parts += ["## Supplementary Table S10. Refit-inclusive bootstrap of the whole nested-CV procedure (post hoc)", "",
              "Approximate bootstrap percentile range. 1,000 subject-level bootstrap samples (unstratified, seed 20261126); in "
              "each, the full nested CV was rerun: outer 5 folds and inner 3 folds both by StratifiedGroupKFold (stratified on "
              "the event, groups = original patient; outer seed 42, inner seed 42 + fold, as in the analysis), standardisation, "
              "inner penalty selection and fitting refitted in every training partition. The code checked every outer and inner "
              "split (no patient in both training and test partitions; every row tested exactly once in the outer CV) and would "
              "have stopped otherwise. Harrell's C on the pooled out-of-fold predictions of the bootstrap sample; duplicated "
              "patients count with their multiplicity. Each 2.5% tail rests on about 25 replicates. MC 99% bounds: order-statistic "
              "bounds reflecting only the finite number of replicates. The range does not correct the bias of the "
              "cross-validation estimate. The first 200 samples are identical to an earlier 200-replicate run, whose values were "
              f"reproduced exactly (earlier ranges: {old_txt}).", "",
              md(c3), ""]
    c4 = pd.read_csv(RES / "music_r1_c4_uno.csv")
    c4 = pd.DataFrame({"Index": c4.analysis.map(lab), "Comparison": c4.model.map(lab),
                       "Uno C, base": c4.uno_c_base.map(lambda v: f3(v, 4)), "Uno C, with index": c4.uno_c_ext.map(lambda v: f3(v, 4)),
                       "ΔUno C": c4.delta_uno_c.map(lambda v: f3(v, 4)),
                       "95% CI (fixed OOF)": [f"{f3(a, 4)} to {f3(b, 4)}" for a, b in zip(c4.ci_low, c4.ci_high)],
                       "Harrell ΔC (primary)": c4.harrell_saved_delta_c.map(lambda v: f3(v, 4))})
    parts += ["## Supplementary Table S11. Uno's C truncated at τ = 1,095 days (post hoc)", "",
              "Censoring distribution by Kaplan–Meier; paired event-stratified bootstrap on fixed OOF predictions "
              "(1,000 resamples), which does not include refitting variability.", "", md(c4), ""]
    tc = pd.read_csv(RES / "music_r2_tie_cohort.csv").T.reset_index()
    tc.columns = ["Quantity", "Value"]
    parts += ["## Supplementary Table S12. Ties and peak refinement in the whole analysed cohort (n = 563)", "",
              "Recomputed by `scripts/music_r2_measurement_checks.py`, which rebuilt every analysis window with the pipeline "
              "functions (all 563 patients reproduced the saved window values exactly). `share_peaks_unrefined`: share of R "
              "peaks whose refined time lies exactly on the 200 Hz grid (parabolic refinement not applied).", "",
              md(tc, 4), ""]
    sf = pd.read_csv(RES / "music_r2_surrogate_floor.csv")
    parts += ["## Supplementary Table S13. Observed indices versus window-matched IAAFT surrogates", "",
              "Three IAAFT surrogates per analysis window (same length and value distribution, approximately the same "
              "power spectrum, time-reversible). Surrogate value = mean of the three; patient value = median over windows, "
              "as in the analysis. Exceeding the surrogate indicates structure beyond a linear Gaussian (reversible) process; "
              "it is not specific to time irreversibility.", "", md(sf, 4), ""]
    sb = pd.read_csv(RES / "music_r2_surrogate_by_length.csv")
    order = {"[0, 800)": 0, "[800, 1000)": 1, "[1000, 1200)": 2, "[1200, 1400)": 3, "[1400, 10000)": 4}
    sb = sb.assign(_o=sb.n_beats_bin.map(order)).sort_values(["index", "_o"]).drop(columns="_o")
    parts += ["## Supplementary Table S14. Window-level comparison with IAAFT surrogates by window length", "",
              md(sb, 4), ""]
    go = pd.read_csv(RES / "music_r2_c3b_grouped_original.csv")
    names = {"M0": "M0", "M1": "M1", "M2_pfc": "M2, PFC", "M3_pfc": "M3, PFC", "M2_otia": "M2, OTIA", "M3_otia": "M3, OTIA",
             "M3_pfc vs M1": "ΔC, PFC: M3 − M1", "M2_pfc vs M0": "ΔC, PFC: M2 − M0",
             "M3_otia vs M1": "ΔC, OTIA: M3 − M1", "M2_otia vs M0": "ΔC, OTIA: M2 − M0"}
    go = pd.DataFrame({"Quantity": go.model.map(names), "Primary split (StratifiedKFold)": go.c_primary_split.map(lambda v: f3(v, 4)),
                       "Grouped split (StratifiedGroupKFold)": go.c_grouped_split.map(lambda v: f3(v, 4)),
                       "Penalties chosen, grouped split": go.alphas_grouped.fillna("")})
    parts += ["## Supplementary Table S15. Grouped splitter applied to the original analysis cohort (post hoc)", "",
              "The nested CV of Supplementary Table S10 run once on the 508 patients without resampling (each patient its own "
              "group, seed 42), beside the saved primary results. Pooled out-of-fold Harrell's C. With single-patient groups "
              "the two splitters still form different folds, so the difference shows split dependence only. No intervals.", "",
              md(go), ""]
    return parts


def main() -> None:
    md = _rt().md
    flow = pd.read_csv(RES / "music_flow.csv")
    labels = {"all_subjects": "Enrolled in MUSIC", "holter_available_and_record_present": "Holter recording available",
              "sinus_holter_rhythm": "Sinus rhythm on Holter", "no_pacemaker_crt_unknown_device":
              "No pacemaker, CRT or unknown device", "night_span_in_recording": "00:00–06:00 span within recording",
              "min_2_clean_night_windows": "≥ 2 clean 15-min night windows", "consistent_outcome": "Consistent outcome coding",
              "complete_case": "Complete data (analysis cohort)"}
    fl = pd.DataFrame({"Step": flow.step.map(labels), "Patients": flow.n, "All-cause deaths": flow.n_events})

    v2 = lambda k: pd.read_csv(RES / f"music_{k}.csv").set_index("model")  # noqa: E731
    v3 = lambda k: pd.read_csv(RES / f"music_v3_{k}.csv").set_index("model")  # noqa: E731
    rows = []
    for idx, g in (("PFC", v2), ("OTIA", v3)):
        for an, k, model, base in (("All-cause death (primary)", "primary", "M3_FullCombined", "M1"),
                                   ("Multiple imputation, m = 20", "mi_pooled", "M3_FullCombined", "M1"),
                                   ("Cardiac death", "cardiac_main", "M3_FullCombined", "M1"),
                                   ("Death or heart transplantation", "d1_death_or_tx", "M3_FullCombined", "M1"),
                                   ("Index added to M0", "primary", "M2_ClinLinProposed", "M0")):
            r = g(k).loc[model]
            n = r.get("n", r.get("n_subjects"))
            rows.append({"Index": idx, "Analysis": an, "Comparison": f"{base} + index vs {base}",
                         "n": int(n), "Events": int(r["n_events"]), "ΔC": f3(r["delta_c"], 4),
                         "95% CI": ci(r["delta_c_ci_low"], r["delta_c_ci_high"], 4)})
    t2 = pd.DataFrame(rows)

    cm = []
    for idx, g in (("PFC", v2), ("OTIA", v3)):
        p = g("primary")
        for m, lab in (("M0_ClinLinear", "M0: clinical + linear HRV"), ("M1_ClinLinNonlin", "M1: M0 + nonlinear HRV"),
                       ("M2_ClinLinProposed", "M0 + index"), ("M3_FullCombined", "M1 + index")):
            cm.append({"Index": idx, "Model": lab, "Features": int(p.loc[m, "n_features"]),
                       "C (pooled OOF)": f3(p.loc[m, "c_index_pooled"], 4),
                       "C (mean of folds)": f3(p.loc[m, "c_index_fold_mean"], 4),
                       "Median selected ridge α": f3(p.loc[m, "median_alpha"], 0)})
    t3 = pd.DataFrame(cm)

    hr_rows = []
    for idx, k, term in (("PFC", "music_hr_log_pfc.csv", "log_pfc_rms_multi"), ("OTIA", "music_v3_hr_log_otia.csv", "log_otia_jsd")):
        h = pd.read_csv(RES / k).set_index("term")
        r = h.loc[term]
        g = h.loc["_global_ph"]
        hr_rows.append({"Index": idx, "HR per SD of log(index)": f3(r["hr"], 2),
                        "Wald 95% CI": ci(r["hr_wald_low"], r["hr_wald_high"], 2),
                        "Bootstrap 95% CI": ci(r["hr_boot_low"], r["hr_boot_high"], 2),
                        "Schoenfeld p (term)": f3(r["ph_p"], 2), "Schoenfeld p (global)": f3(g["ph_p"], 2)})
    t4 = pd.DataFrame(hr_rows)

    sens = pd.read_csv(RES / "music_sens_alpha_models.csv")
    sens = sens[sens.model == "M3_FullCombined"]
    ts = pd.DataFrame({"Index": sens.analysis.map({"v2_pfc": "PFC", "v3_otia": "OTIA"}),
                       "Penalty grid": sens.grid.map({"original": "0.01–100 (prespecified)",
                                                      "extended": "0.01–10,000 (post hoc)"}),
                       "Selected α per fold": sens.chosen_alphas, "ΔC (M3 − M1)": sens.delta_c.map(lambda v: f3(v, 4)),
                       "95% CI": [ci(a, b, 4) for a, b in zip(sens.delta_c_ci_low, sens.delta_c_ci_high)]})
    ck = pd.read_csv(RES / "music_crosscheck.csv")
    s2 = json.loads((RES / "music_primary_assessment.json").read_text())

    parts = ["# Manuscript tables (auto-generated)", "",
             "Generated by `scripts/make_music_manuscript_tables.py` from saved outputs; do not edit by hand.", "",
             "## Table 1. Baseline characteristics of the analysis cohort", "",
             "Creatinine and NT-proBNP entered the models on the log scale; back-transformed medians are shown.", "",
             md(baseline(pd.read_csv(A3))), "",
             "## Table 2. Participant flow", "", md(fl), "",
             f"No inconsistent outcome records; {s2['outcomes']['n_exit_blank_read_as_survivor']} blank exit codes "
             "read as survivors (cause of death = 0).", "",
             "## Table 3. Discrimination of the model hierarchy (all-cause death, complete case)", "",
             "Ridge Cox models, nested 5-fold cross-validation (outer folds stratified on the event, seed 42). "
             "C: Harrell's C of out-of-fold (OOF) linear predictors.", "", md(t3), "",
             "## Table 4. Incremental discrimination of PFC and OTIA", "",
             "ΔC: difference in Harrell's C (pooled OOF). 95% CI: paired, event-stratified subject bootstrap "
             "(1,000 resamples) on fixed OOF predictions; multiple-imputation rows pooled with Rubin's rules. "
             "The CIs do not include model-refitting variability.", "", md(t2), "",
             "## Table 5. Descriptive association (Cox model adjusted for M0 covariates)", "",
             "HR per SD of the log-transformed index; Wald CI and subject-level percentile bootstrap CI (2,000 resamples).",
             "", md(t4), "",
             "## Supplementary Table S1. Post hoc sensitivity analysis: extended ridge penalty grid", "", md(ts), "",
             "## Supplementary Table S2. Recomputation from saved OOF predictions using a separate implementation", "",
             "Second calculation by the same analyst (separate implementation of Harrell's C; unstratified bootstrap, "
             "different seed); not an independent review. `M2_Sensitivity` (PFC row only) is the sensitivity model of the "
             "protocol panel used by protocol v2: M0 + PFC + LH-PAC robust modulation index (`lhpac_robust_mi`); it is not "
             "part of protocol v3 and is shown only so that every saved C is recomputed.", "", md(ck, 5), ""]
    parts += r1_tables(md)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text("\n".join(parts) + "\n")
    print(f"wrote {OUT}")


if __name__ == "__main__":
    main()
