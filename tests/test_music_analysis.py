"""MUSIC protocol v2 analysis stage on synthetic data only (no real MUSIC rows)."""

from __future__ import annotations

import hashlib
import importlib.util
import json
from pathlib import Path

import numpy as np
import pandas as pd
import pytest

from hrv_dynamics import music_analysis as ana
from hrv_dynamics.music_protocol import CORE_COVARIATES, NTPROBNP_COVARIATE

ROOT = Path(__file__).parents[1]


def _runner():
    spec = importlib.util.spec_from_file_location("run_music_cohort", ROOT / "scripts" / "run_music_cohort.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def _synthetic(n: int = 160, seed: int = 0, n_inconsistent: int = 0):
    rng = np.random.default_rng(seed)
    ids = [f"P{i:04d}" for i in range(1, n + 1)]
    man = pd.DataFrame({"subject_id": ids, "holter_available": 1, "has_record": True, "excl_rhythm": 0,
                        "excl_device": 0, "read_duration_sec": 21600.0})
    # Hand-set exclusions: 0-3 no Holter, 4-7 non-sinus, 8-11 device, 12-13 no night span.
    man.loc[0:3, "holter_available"] = 0
    man.loc[4:7, "excl_rhythm"] = 1
    man.loc[8:11, "excl_device"] = 1
    man.loc[12:13, "read_duration_sec"] = 0.0
    man["age"] = rng.normal(65, 10, n)
    man["female"] = rng.integers(0, 2, n).astype(float)
    man["nyha3"] = rng.integers(0, 2, n).astype(float)
    man["lvef"] = rng.normal(35, 8, n)
    man["ischemic"] = rng.integers(0, 2, n).astype(float)
    man["diabetes"] = rng.integers(0, 2, n).astype(float)
    man["log_creatinine"] = rng.normal(4.6, 0.3, n)
    man["sodium"] = rng.normal(139, 3, n)
    man["beta_blocker"] = rng.integers(0, 2, n).astype(float)
    man["amiodarone"] = rng.integers(0, 2, n).astype(float)
    man[NTPROBNP_COVARIATE] = rng.normal(7, 1, n)
    man.loc[20:39, NTPROBNP_COVARIATE] = np.nan  # 20 / 146 eligible = 13.7% > 10% -> not in M0, D2 runs
    man.loc[40, "lvef"] = np.nan  # one complete-case loss
    qc = pd.DataFrame({"subject_id": ids, "n_selected_windows": 12, "ecg_channel": "X"})
    qc.loc[14:15, "n_selected_windows"] = 1  # fail the window rule
    subj = pd.DataFrame({"subject_id": ids})
    for c in (*ana.HRV_PANEL, ana.V3_FOCUS):
        subj[c] = rng.lognormal(0, 0.4, n)
    risk = 0.03 * (man["age"] - 65) + 0.5 * man["nyha3"]
    t = rng.exponential(1500 * np.exp(-risk))
    cens = rng.uniform(300, 1800, n)
    dead = t < cens
    time = np.minimum(t, cens).round()
    exit_ = np.where(dead, 3, 0)
    cause = np.where(dead, rng.choice([1, 3, 6], n), 0).astype(object)
    exit_[50:53] = 2  # transplants
    cause[50:53] = 0
    dead_idx = np.flatnonzero(exit_ == 3)
    cause[dead_idx[dead_idx > 70][:3]] = ""  # deaths with unknown cause, inside the eligible cohort
    for j in range(n_inconsistent):
        k = 60 + j
        exit_[k], cause[k] = 0, 3
    info = pd.DataFrame({"Patient ID": ids, "Follow-up period from enrollment (days)": time,
                         "days_4years": time, "Exit of the study": exit_, "Cause of death": cause,
                         "Age": man["age"].round()})
    return man, qc, subj, info


def test_outcome_free_cohort_flow_counts() -> None:
    man, qc, subj, _ = _synthetic()
    cohort, flow = ana.outcome_free_cohort(man, qc, subj)
    assert [f["n"] for f in flow] == [160, 156, 152, 148, 146, 144]
    assert len(cohort) == 144 and not any(c.startswith(("event_", "time_")) for c in cohort.columns)


def test_outcome_columns_before_merge_raise() -> None:
    man, qc, subj, _ = _synthetic()
    man["event_death"] = 0
    with pytest.raises(RuntimeError):
        ana.outcome_free_cohort(man, qc, subj)


def test_inconsistent_stopping_rule() -> None:
    man, qc, subj, info = _synthetic(n_inconsistent=1)  # 1/144 = 0.7% -> passes
    cohort, _ = ana.outcome_free_cohort(man, qc, subj)
    d, out = ana.merge_outcomes(cohort, info)
    assert out["n_inconsistent"] == 1 and len(d) == 143
    man, qc, subj, info = _synthetic(n_inconsistent=2)  # 2/144 = 1.4% -> stops
    cohort, _ = ana.outcome_free_cohort(man, qc, subj)
    with pytest.raises(RuntimeError, match="stopping rule"):
        ana.merge_outcomes(cohort, info)


def _write_with_digest(df: pd.DataFrame, path: Path, digest_path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(path, index=False)
    digest_path.write_text(f"{hashlib.sha256(path.read_bytes()).hexdigest()}  {path.name}\n")


def test_stage_analyze_end_to_end(tmp_path: Path) -> None:
    man, qc, subj, info = _synthetic()
    mdir, pdir, music = tmp_path / "music", tmp_path / "music" / "process", tmp_path / "raw"
    _write_with_digest(man, mdir / "manifest.csv", mdir / "manifest.sha256")
    for name, df in (("windows.csv", subj[["subject_id"]]), ("subjects.csv", subj), ("qc.csv", qc)):
        _write_with_digest(df, pdir / name, (pdir / name).with_suffix(".csv.sha256"))
    music.mkdir()
    info.to_csv(music / "subject-info.csv", sep=";", index=False)
    run = _runner()
    summ = run.stage_analyze(mdir / "manifest.csv", pdir, music, tmp_path / "analysis", tmp_path / "results",
                             n_boot_dc=20, n_boot_hr=20, n_imputations=2, n_boot_mi=10, force_mi=True)
    assert summ["ntprobnp_rule"]["ntprobnp_in_m0"] is False
    assert summ["ntprobnp_rule"]["m0_covariates"] == list(CORE_COVARIATES)
    assert summ["d2_ntprobnp"]["run"] is True
    assert summ["complete_case"]["n_before"] == 144 and summ["complete_case"]["n_complete"] == 143
    assert summ["outcomes"]["cause_cells"].get("dead_unknown_cause") == 3
    assert summ["mi_sensitivity"]["run"] and summ["mi_sensitivity"]["forced"]
    assert set(summ["primary_all_cause_death_M3_vs_M1"]) >= {"delta_c", "delta_c_ci_low", "statistical_success"}
    assert summ["secondary_cardiac_death"]["unknown_cause_robustness"] in ("insensitive", "sensitive_uninterpretable")
    assert (tmp_path / "analysis" / "analysis_table.csv").exists()
    assert not list((tmp_path / "results").glob("*analysis_table*"))  # subject-level stays out of results
    s = json.loads((tmp_path / "results" / "music_primary_assessment.json").read_text())
    assert s["run"]["input_sha256"]["manifest.csv"]
    hr = pd.read_csv(tmp_path / "results" / "music_hr_log_pfc.csv").set_index("term")
    assert ana.LOG_FOCUS in hr.index and np.isfinite(hr.loc[ana.LOG_FOCUS, "hr_boot_low"])
    assert hr.loc["female", "scale_sd"] == 1.0  # binary kept per unit
    with pytest.raises(FileExistsError):
        run.stage_analyze(mdir / "manifest.csv", pdir, music, tmp_path / "analysis", tmp_path / "results")


def test_stage_analyze_rejects_tampered_process_output(tmp_path: Path) -> None:
    man, qc, subj, info = _synthetic()
    mdir, pdir, music = tmp_path / "music", tmp_path / "music" / "process", tmp_path / "raw"
    _write_with_digest(man, mdir / "manifest.csv", mdir / "manifest.sha256")
    for name, df in (("windows.csv", subj[["subject_id"]]), ("subjects.csv", subj), ("qc.csv", qc)):
        _write_with_digest(df, pdir / name, (pdir / name).with_suffix(".csv.sha256"))
    subj.iloc[:5].to_csv(pdir / "subjects.csv", index=False)  # tamper after freezing
    music.mkdir()
    info.to_csv(music / "subject-info.csv", sep=";", index=False)
    with pytest.raises(RuntimeError, match="SHA256"):
        _runner().stage_analyze(mdir / "manifest.csv", pdir, music, tmp_path / "a", tmp_path / "r")



def _write_inputs(tmp_path: Path, subj_override: pd.DataFrame | None = None):
    man, qc, subj, info = _synthetic()
    if subj_override is not None:
        subj = subj_override
    mdir, pdir, music = tmp_path / "music", tmp_path / "music" / "process", tmp_path / "raw"
    _write_with_digest(man, mdir / "manifest.csv", mdir / "manifest.sha256")
    for name, df in (("windows.csv", subj[["subject_id"]]), ("subjects.csv", subj), ("qc.csv", qc)):
        _write_with_digest(df, pdir / name, (pdir / name).with_suffix(".csv.sha256"))
    music.mkdir()
    info.to_csv(music / "subject-info.csv", sep=";", index=False)
    return mdir / "manifest.csv", pdir, music


def test_v3_otia_models_and_outputs(tmp_path: Path) -> None:
    man_p, pdir, music = _write_inputs(tmp_path)
    run = _runner()
    kw = dict(n_boot_dc=20, n_boot_hr=20, n_imputations=2, n_boot_mi=10, force_mi=True)
    # v2 and v3 write side by side without touching each other.
    run.stage_analyze(man_p, pdir, music, tmp_path / "a_v2", tmp_path / "results", protocol="v2", **kw)
    v2_before = (tmp_path / "results" / "music_primary.csv").read_bytes()
    summ = run.stage_analyze(man_p, pdir, music, tmp_path / "a_v3", tmp_path / "results", protocol="v3", **kw)
    assert (tmp_path / "results" / "music_primary.csv").read_bytes() == v2_before
    assert summ["proposed_index"] == "otia_jsd" and summ["n_analysis"] == 143
    prim = pd.read_csv(tmp_path / "results" / "music_v3_primary.csv").set_index("model")
    assert "M2_Sensitivity" not in prim.index
    assert prim.loc["M3_FullCombined", "compared_vs"] == "M1_ClinLinNonlin"
    assert prim.loc["M3_FullCombined", "n_features"] == prim.loc["M1_ClinLinNonlin", "n_features"] + 1
    assert prim.loc["M2_ClinLinProposed", "n_features"] == prim.loc["M0_ClinLinear", "n_features"] + 1
    # Same M1 as v2 (identical folds and features -> identical C).
    v2 = pd.read_csv(tmp_path / "results" / "music_primary.csv").set_index("model")
    assert np.isclose(prim.loc["M1_ClinLinNonlin", "c_index_pooled"], v2.loc["M1_ClinLinNonlin", "c_index_pooled"])
    assert not np.isclose(prim.loc["M3_FullCombined", "c_index_pooled"], v2.loc["M3_FullCombined", "c_index_pooled"])
    hr = pd.read_csv(tmp_path / "results" / "music_v3_hr_log_otia.csv").set_index("term")
    assert "log_otia_jsd" in hr.index and "log_pfc_rms_multi" not in hr.index
    assert summ["secondary_cardiac_death"]["n_unknown_cause_deaths"] == 3  # fixture has 3 -> S1/S2 run
    assert "unknown_cause_robustness" in summ["secondary_cardiac_death"]
    mi = pd.read_csv(tmp_path / "results" / "music_v3_mi_pooled.csv")
    assert "M2_Sensitivity" not in set(mi["model"])
    assert (tmp_path / "a_v3" / "analysis_table.csv").exists()
    with pytest.raises(FileExistsError):
        run.stage_analyze(man_p, pdir, music, tmp_path / "a_v3", tmp_path / "results", protocol="v3", **kw)


def test_v3_requires_otia_column(tmp_path: Path) -> None:
    _, _, subj, _ = _synthetic()
    man_p, pdir, music = _write_inputs(tmp_path, subj_override=subj.drop(columns=[ana.V3_FOCUS]))
    with pytest.raises(KeyError, match="otia_jsd"):
        _runner().stage_analyze(man_p, pdir, music, tmp_path / "a", tmp_path / "r", protocol="v3", n_boot_dc=5)


def _sens_module():
    spec = importlib.util.spec_from_file_location("run_music_alpha_sensitivity",
                                                  ROOT / "scripts" / "run_music_alpha_sensitivity.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def test_alpha_sensitivity_reproduces_and_extends(tmp_path: Path) -> None:
    man_p, pdir, music = _write_inputs(tmp_path)
    run = _runner()
    kw = dict(n_boot_dc=15, n_boot_hr=5, n_imputations=2, n_boot_mi=5)
    res = tmp_path / "results"
    run.stage_analyze(man_p, pdir, music, tmp_path / "a2", res, protocol="v2", **kw)
    run.stage_analyze(man_p, pdir, music, tmp_path / "a3", res, protocol="v3", **kw)
    sens = _sens_module()
    s = sens.run(man_p, pdir, music, res, n_boot=15)
    for key in ("v2_pfc", "v3_otia"):
        a = s["analyses"][key]
        assert a["reproduction_max_abs_diff"] <= 1e-12
        assert a["extended_max_chosen_alpha"] in sens.EXTENDED_ALPHAS
    models = pd.read_csv(res / "music_sens_alpha_models.csv")
    assert set(models["grid"]) == {"original", "extended"}
    for chosen in models.loc[models.grid == "original", "chosen_alphas"]:
        assert all(float(x) in sens.DEFAULT_ALPHAS for x in str(chosen).split(";"))
    with pytest.raises(FileExistsError):
        sens.run(man_p, pdir, music, res, n_boot=15)


def test_alpha_sensitivity_detects_non_reproduction(tmp_path: Path) -> None:
    man_p, pdir, music = _write_inputs(tmp_path)
    run = _runner()
    kw = dict(n_boot_dc=15, n_boot_hr=5, n_imputations=2, n_boot_mi=5)
    res = tmp_path / "results"
    run.stage_analyze(man_p, pdir, music, tmp_path / "a2", res, protocol="v2", **kw)
    run.stage_analyze(man_p, pdir, music, tmp_path / "a3", res, protocol="v3", **kw)
    p = res / "music_primary.csv"
    t = pd.read_csv(p)
    t.loc[t.model == "M3_FullCombined", "delta_c"] += 0.01  # saved result no longer reproducible
    t.to_csv(p, index=False)
    with pytest.raises(RuntimeError, match="reproduce"):
        _sens_module().run(man_p, pdir, music, res, n_boot=15)


def _crosscheck_module():
    spec = importlib.util.spec_from_file_location("music_oof_crosscheck", ROOT / "scripts" / "music_oof_crosscheck.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def test_independent_c_matches_hand_case_and_library() -> None:
    from hrv_dynamics.stats import harrell_c_index
    mod = _crosscheck_module()
    # Hand case: t=[1,2,3], e=[1,1,0], lp=[3,1,2] -> comparable (0,1),(0,2),(1,2); concordant 2 of 3.
    assert np.isclose(mod.harrell_c_independent(np.array([1., 2, 3]), np.array([1, 1, 0]), np.array([3., 1, 2])), 2 / 3)
    rng = np.random.default_rng(1)
    t = rng.integers(1, 40, 200).astype(float)  # many tied times
    e = rng.integers(0, 2, 200)
    lp = np.round(rng.normal(size=200), 1)  # tied scores
    assert np.isclose(mod.harrell_c_independent(t, e, lp), harrell_c_index(t, e, lp))


def test_oof_crosscheck_end_to_end(tmp_path: Path) -> None:
    man_p, pdir, music = _write_inputs(tmp_path)
    run = _runner()
    kw = dict(n_boot_dc=15, n_boot_hr=5, n_imputations=2, n_boot_mi=5)
    res = tmp_path / "results"
    run.stage_analyze(man_p, pdir, music, tmp_path / "a2", res, protocol="v2", **kw)
    run.stage_analyze(man_p, pdir, music, tmp_path / "a3", res, protocol="v3", **kw)
    mod = _crosscheck_module()
    s = mod.run(man_p, pdir, music, res, tmp_path / "oof", n_boot_dc=15, n_boot_check=20)
    assert s["max_abs_diff_c_and_delta"] < 1e-12
    oof = pd.read_csv(tmp_path / "oof" / "oof_v3_otia.csv")
    assert len(oof) == 143 and "lp_M3_FullCombined" in oof.columns and "lp_M2_Sensitivity" not in oof.columns
    assert not list(res.glob("oof_*"))  # subject-level predictions stay out of results/
    with pytest.raises(FileExistsError):
        mod.run(man_p, pdir, music, res, tmp_path / "oof", n_boot_dc=15, n_boot_check=20)


def test_harrell_c_conventions() -> None:
    """Score direction, tied event times, event tied with censoring (hakem R1.15)."""
    from hrv_dynamics.stats import harrell_c_index
    t = np.array([1.0, 2.0, 3.0, 4.0]); e = np.array([1, 1, 1, 0])
    assert harrell_c_index(t, e, np.array([4.0, 3, 2, 1])) == 1.0  # higher risk -> earlier event
    assert harrell_c_index(t, e, np.array([1.0, 2, 3, 4])) == 0.0  # reversed direction
    # Two events at the same time are not a comparable pair; an event tied with a censored time is.
    t2 = np.array([2.0, 2.0, 2.0]); e2 = np.array([1, 1, 0])
    # comparable pairs: (0,2), (1,2) only -> both concordant when censored subject has the lowest score
    assert harrell_c_index(t2, e2, np.array([5.0, 1.0, 0.0])) == 1.0
    assert harrell_c_index(t2, e2, np.array([0.0, 0.0, 1.0])) == 0.0
    assert harrell_c_index(t2, e2, np.array([1.0, 1.0, 1.0])) == 0.5  # tied scores count 0.5


def test_mi_imputer_sees_features_only(monkeypatch) -> None:
    """The MI imputation model receives only predictor columns, never time or event (hakem R1.16)."""
    from hrv_dynamics import survival
    seen = []
    orig = survival._make_preproc

    def spy(imputer="median", imputer_seed=None):
        pipe = orig(imputer, imputer_seed)
        fit = pipe.fit

        def wrapped(X, *a, **k):
            seen.append(np.asarray(X).shape[1])
            return fit(X, *a, **k)
        pipe.fit = wrapped
        return pipe
    monkeypatch.setattr(survival, "_make_preproc", spy)
    rng = np.random.default_rng(0)
    n = 120
    df = pd.DataFrame({"a": rng.normal(size=n), "b": rng.normal(size=n), "time": rng.exponential(100, n) + 1,
                       "event": rng.integers(0, 2, n)})
    df.loc[:10, "a"] = np.nan
    survival.evaluate_mi_sensitivity_cox(df, {"m0": ["a"], "m1": ["a", "b"]}, time_col="time", event_col="event",
                                         compare_pairs=[("m1", "m0")], n_imputations=2, n_boot=15)
    assert seen and set(seen) <= {1, 2}


def _r1_module():
    spec = importlib.util.spec_from_file_location("run_music_r1_sensitivity", ROOT / "scripts" / "run_music_r1_sensitivity.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def test_r1_uno_equals_harrell_without_censoring_and_km_hand_case() -> None:
    from hrv_dynamics.stats import harrell_c_index
    mod = _r1_module()
    rng = np.random.default_rng(3)
    t = rng.permutation(np.arange(1.0, 81.0))  # distinct times
    e = np.ones(80, dtype=int)
    lp = rng.normal(size=80)
    assert np.isclose(mod.uno_c(t, e, lp), harrell_c_index(t, e, lp))
    # KM of censoring: times 1..4, censored at 2 -> G(t-) = 1, 1, 0.5? no: n_risk at 2 is 3 -> G(3-) = 2/3
    t2 = np.array([1.0, 2.0, 3.0, 4.0]); cens = np.array([False, True, False, False])
    assert np.allclose(mod.km_left(t2, cens, t2), [1.0, 1.0, 2 / 3, 2 / 3])
    # reverse KM median: censoring at 2, 3, 4 among 4 subjects with one event at 1
    assert mod.reverse_km_median(np.array([1.0, 2, 3, 4]), np.array([1, 0, 0, 0])) == 3.0


def test_r1_fold_shift_changes_pooled_not_within_fold_c() -> None:
    from hrv_dynamics.stats import harrell_c_index
    rng = np.random.default_rng(5)
    n = 200
    t = rng.exponential(100, n) + 1
    e = rng.integers(0, 2, n).astype(bool)
    lp = rng.normal(size=n) - 0.01 * t
    folds = np.arange(n) % 5
    shifted = lp + np.where(folds == 0, 3.0, 0.0)
    for k in range(5):
        m = folds == k
        assert harrell_c_index(t[m], e[m], lp[m]) == harrell_c_index(t[m], e[m], shifted[m])
    assert harrell_c_index(t, e, lp) != harrell_c_index(t, e, shifted)


def test_r1_grouped_cv_keeps_copies_together(monkeypatch) -> None:
    mod = _r1_module()
    rng = np.random.default_rng(2)
    n = 120
    df = pd.DataFrame({"x1": rng.normal(size=n), "x2": rng.normal(size=n),
                       ana.TIME_COL: rng.exponential(300, n) + 1, ana.PRIMARY_EVENT: rng.integers(0, 2, n)})
    idx = rng.integers(0, n, n)
    boot = df.iloc[idx].reset_index(drop=True)
    seen = []
    real = mod.StratifiedGroupKFold

    class Spy(real):
        def split(self, X, y=None, groups=None):
            for tr, te in super().split(X, y, groups):
                seen.append(not (set(np.asarray(groups)[tr]) & set(np.asarray(groups)[te])))
                yield tr, te
    monkeypatch.setattr(mod, "StratifiedGroupKFold", Spy)
    c = mod.grouped_nested_cv_c(boot, np.asarray(idx), {"m0": ["x1"], "m1": ["x1", "x2"]})
    assert seen and all(seen) and 0 <= c["m1"] <= 1


def _r2_module():
    spec = importlib.util.spec_from_file_location("run_music_r2_refit_bootstrap", ROOT / "scripts" / "run_music_r2_refit_bootstrap.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def test_r2_checked_grouped_cv_matches_r1_and_logs() -> None:
    r1, r2 = _r1_module(), _r2_module()
    rng = np.random.default_rng(5)
    n = 150
    df = pd.DataFrame({"x1": rng.normal(size=n), "x2": rng.normal(size=n),
                       ana.TIME_COL: rng.exponential(300, n) + 1, ana.PRIMARY_EVENT: rng.integers(0, 2, n)})
    idx = rng.integers(0, n, n)
    boot = df.iloc[idx].reset_index(drop=True)
    sets = {"m0": ["x1"], "m1": ["x1", "x2"]}
    c1 = r1.grouped_nested_cv_c(boot, np.asarray(idx), sets)
    c2, log = r2.grouped_nested_cv_checked(boot, np.asarray(idx), sets)
    assert all(abs(c1[k] - c2[k]) <= 1e-12 for k in sets)
    assert log["alphas_m1"].count(";") == 4 and log["min_test_events"] >= 1
    d = r2.replicate_descriptors(idx, df[ana.PRIMARY_EVENT].to_numpy(bool))
    assert d["unique_patients"] == np.unique(idx).size and d["max_copies"] >= 2


def test_r2_split_checks_raise_on_leak() -> None:
    r2 = _r2_module()
    g = np.array([0, 0, 1, 1, 2, 2])
    r2.check_split(np.array([0, 1, 2, 3]), np.array([4, 5]), g, "ok")
    with pytest.raises(r2.SplitCheckError):
        r2.check_split(np.array([0, 2, 3]), np.array([1, 4, 5]), g, "leak")
    with pytest.raises(r2.SplitCheckError):
        r2.check_outer([(np.array([2, 3]), np.array([0, 1])), (np.array([0, 1]), np.array([1, 2, 3]))], 4)


def test_r2_mc_order_bounds_bracket_percentile() -> None:
    r2 = _r2_module()
    v = np.random.default_rng(0).normal(size=1000)
    p = np.percentile(v, 2.5)
    lo, hi = r2.mc_order_bounds(v, 0.025)
    s = np.sort(v)
    assert lo < p < hi and lo >= s[5] and hi <= s[50]
