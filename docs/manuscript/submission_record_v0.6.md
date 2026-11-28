# Submission record — draft v0.6

Updated 2026-11-28 (G24: repository link in the manuscript and TRIPOD checklist; G23: MIMIC small-count suppression and public snapshot `mkuntalp-ops/nocturnal-hrv-music`; README updated; G22: G21 commit pinned by full hash; evidence types separated; table/figure-to-input map and PDF image check added; G21: Figure 2 caption states that all rows other than the pooled row in A are post hoc; 2026-11-27, G20: correction of the §4.1 ridge-penalty sentence and the §1 development-data sentence after verification against saved results; earlier the same day M1–M3 text clarifications and record fix m3; no analysis, code or numerical result changed). This
file states the code version, environment, commands and SHA-256 digests behind the submission-candidate files. It is not a
statement that the submission is complete (open items: `docs/manuscript/gonderim_kontrolu_v0.6.md`, section 4).

## Code version

- Development repository: `mkuntalp-ops/new-hrv-indices` (private; commits `a7825e8` to `acb7bf0` pushed to `origin/main` on 2026-11-28, so `a9b7ba3` is on the remote). All commit identifiers in this record refer to this repository.
- Public repository: `https://github.com/mkuntalp-ops/nocturnal-hrv-music` (2026-11-28), a single-commit snapshot without history of the development commit that adds this line (its commit message names that commit). `HANDOFF.md` (internal notes) is left out. The manuscript files in that snapshot are those of `a9b7ba3`, before the G24 link change.
- Local `main` parent commits: `a7825e86e70a50b5491e5c1c12af19745c5a9003` (`a7825e8`, v0.6 package, R3 analyses and reproducibility tooling) and `81afe7900b9db8229a07af515a054d490e715f2a` (`81afe79`, data-availability narrowing, 2026-11-27).
- `3c05a611aba5ae3a1322436f528802ab366c731e` (`3c05a61`, on top of `81afe79`): commits the M1–M3 manuscript text/reference clarifications (`docs/manuscript/music_manuscript_draft_v0.6.md`, `docs/music_kaynakca_dogrulama.md`), the rebuilt v0.6 manuscript files and the updated tracking records (`submission_record_v0.6.md`, `gonderim_kontrolu_v0.6.md`, `HANDOFF.md`) (G19; no code, protocol, table-generation script or result file differs from `81afe79`).
- `9fd1e3f` (G20, on top of `3c05a61`, 2026-11-27): the §1 and §4.1 corrections below, the rebuilt manuscript files and these records.
- `a9b7ba358d922d41ae8309bb2da2418d93f3bd89` (`a9b7ba3`, G21, on top of `9fd1e3f`, 2026-11-28): Figure 2 caption sentence below, rebuilt manuscript files and these records.
- `71336db0afc1b45dfdb3bb1fae7f6a44ba8043b6` (`71336db`, G24, on top of `3148f5a`, 2026-11-28): the public repository link replaces the placeholder in the manuscript (Methods 2.8 and Data and code availability) and the TRIPOD+AI checklist (18c, 18f); rebuilt manuscript files. **The submitted manuscript files are those of this commit;** their digests are in the table below. This line was added by the record commit that follows it; the public repository received the G24 files in its second commit, whose message names `71336db`.
- G22 (2026-11-28, on top of `a9b7ba3`): changes only this record, `gonderim_kontrolu_v0.6.md` and `HANDOFF.md` (the evidence section below); no manuscript, table, figure, code or result file differs from `a9b7ba3`.

## Environment

- Python 3.12.13 in the project virtual environment (`.venv`); exact packages in `requirements-lock.txt`
  (SHA-256 `d8d0ffe42219aa4b81ef3e306c9ff7b9ebf8bf404a29118289154167d1be6700`). Key versions: numpy 2.5.5, pandas 3.1.1,
  scipy 1.18.1, scikit-learn 1.9.1, matplotlib 3.11.2, wfdb 5.0.0.
- Document tools (not in the lockfile): pandoc 3.11; Tectonic 0.17.0 with the STIXGeneral font for the PDF.
- Platform: macOS (Darwin 27.2.0).
- Data: MUSIC 1.0.1 from PhysioNet (doi:10.13026/z3m7-rf58), files verified against the distributed SHA256SUMS.

## Commands

Numerical regeneration from the raw files (isolated checkout; scripts refuse to overwrite existing outputs, so
`--clean-existing` clears tracked `results/music_*` files inside that checkout first; it refuses, removing nothing,
if the working tree has uncommitted or untracked files or `data/derived/music` exists):

```bash
PY=.venv/bin/python MUSIC_DIR=/path/to/music/1.0.1 WORKERS=8 bash scripts/reproduce_music.sh --clean-existing
```

Tables, figures and manuscript files from the saved aggregate outputs (no `data/` directory required):

```bash
.venv/bin/python scripts/make_music_manuscript_tables.py
.venv/bin/python scripts/make_music_r3_figures.py
.venv/bin/python scripts/build_music_manuscript.py --version v0.6
```

Pass `--no-banner` to `scripts/build_music_manuscript.py` to omit the internal draft status banner above the abstract.

Tests: `.venv/bin/python -m pytest -q` → 95 passed (2026-11-27; again 2026-11-28 on the G21 working tree before commit `a9b7ba3`).

A clean-clone regeneration of every MUSIC result was run for draft v0.5 (commit `d888513` plus the reviewer-round-3
scripts; `results/music_r3_c6_regeneration_comparison.csv`): no numerical differences.

**Regeneration with the v0.6 scripts (2026-11-27).** The modified `scripts/reproduce_music.sh` was run end to end from the
raw MUSIC 1.0.1 files, with the documented command (`--clean-existing`, `WORKERS=8`, project `.venv`, `PYTHONPATH` = the
clone's `src/`). Code: a throwaway local clone in a temporary directory holding an exact copy of the working tree (341
files, the same list as `git ls-files -co --exclude-standard`), committed only inside that clone (snapshot
`d64dd18f`, no remote) so that the guard accepted it; the project repository was not committed. Run 04:41–05:23 UTC
(42 min), all steps 1–15 completed, exit code 0. Comparison with the saved `results/`
(`results/music_v06_regeneration_comparison.csv`, SHA-256
`a76c234382f5953084f0022e46b2904191e9d92db7c2cc8284727671c8721529`, 55 files):

- 37 identical; 10 CSV files differ only by the logging column `chosen_alphas` (added to the code after the v2/v3 runs;
  every shared cell equal); 7 JSON summaries differ only in run metadata (time stamps, wall time, script and module
  digests, and output digests that change because of the extra column), with no numerical difference in any key;
  1 file not regenerated by design (the C6 comparison file).
- The comparison script was then corrected (2026-11-27): it stopped at the first differing JSON key, so the 7 JSON
  summaries were labelled "different" on `script_sha256` without the later keys being compared, and it labelled a
  regenerated file with a missing column as "schema superset". The JSON keys had been checked one by one by hand
  (no numeric difference). Rerun with the corrected script on the same regenerated outputs
  (`results/music_v06_regeneration_comparison_fixed.csv`, SHA-256 `22897391e08ffca9b1bb929883f76b9c7e4e14d85dac03cb78130bdd1a76c3de`;
  script SHA-256 `07ccca911ca87b7711e8c6c6b02f59c09090f3bdf39dde4634d28fe8777bda9b`): 37 identical, 10 schema superset (`chosen_alphas`), 7 "run metadata and digests
  only" (every numeric and text value equal), 2 not regenerated by design (the C6 and the first v0.6 comparison
  files). The first comparison file is kept unchanged.
- Intermediate data (`data/derived/music`, compared by SHA-256, not shown): 19 files identical, including the manifest,
  processing outputs, analysis tables and out-of-fold predictions; the two `mi_per_imputation.csv` files differ only by
  the `chosen_alphas` column; `process_run.json` differs only in time stamps, wall time and script digest. The archived
  invalid first run (`analysis_invalid_20261125_exit_blank/`) is not regenerated by design.
- Manuscript tables (`docs/manuscript/music_manuscript_tables.md`), `results/music_baseline_table1.csv` and both
  manuscript figures: byte-identical. The Turkish report tables differ only in their list of output digests.

The v0.6 changes did not alter any statistical model, protocol or saved numerical estimate. Note: adding `--music-dir` CLI arguments and unifying `frozen_part()` updated the script
bytes of `music_oof_crosscheck.py`, `run_music_alpha_sensitivity.py`, `run_music_r1_sensitivity.py`,
`run_music_r2_refit_bootstrap.py` and `run_music_r3_withinfold_bootstrap.py` relative to the `script_sha256` recorded inside
earlier `results/music_*_summary.json` files; their numerical logic is unchanged.

Code-review fixes (2026-11-27, after the regeneration above; no model, protocol or estimate changed):
`frozen_part()` now has a single implementation in `src/hrv_dynamics/music_protocol.py`, imported by
`run_music_alpha_sensitivity.py` and `run_music_r2_refit_bootstrap.py` (R1 and R3 reuse these); the six frozen digests
still match. `make_music_manuscript_tables.py`: the Table 1 consistency check treats missing cells alike on both sides;
the 'No observed death' note fails on any exit code other than blank, 1 or 2; S12 and S18 decide integer formatting by
quantity name (counts) and show missing values as empty cells. `build_music_manuscript.py`: code spans are left
untouched and a bare `~` is escaped before Unicode subscripts are converted (output for the v0.6 text unchanged).
`run_mimic4wdb_explore.py`: warns when the untracked `physionet_*` reference inputs are absent. The only change in the
manuscript package is one cell of Supplementary Table S18: "share of windows with value distribution preserved exactly"
is now shown as `1.000` instead of `1` (same value). Tables, combined markdown, DOCX and PDF were rebuilt with the
commands above; the combined markdown and DOCX text differ from the previous build only in that cell (PDF text not
compared: no PDF text extractor installed). Previous digests: tables `3c43e5e9…`, combined `4c095813…`, DOCX
`263abf45…`, PDF `f3dc6c73…`, `make_music_manuscript_tables.py` `e39a6abe…`, `build_music_manuscript.py` `ff24dd29…`.

## Evidence for the submitted version (`a9b7ba3`, and G24 = `71336db`), by type

G24 changed only two sentences of the manuscript and two rows of the TRIPOD+AI checklist; tables, figures, code and results are those of `a9b7ba3`. After the G24 rebuild the PDF/PNG parity check of item 3 was repeated on the new PDF: both embedded images again identical to the PNGs (RGB and alpha).

The checks below are of different kinds and are not interchangeable. In particular, **no end-to-end regeneration from
the raw MUSIC files was run on `a9b7ba3`.**

1. **End-to-end numerical regeneration (2026-11-27; not repeated at G21).** `scripts/reproduce_music.sh` from the raw
   MUSIC 1.0.1 files on snapshot `d64dd18f` of the working tree at that time (details in "Regeneration with the v0.6
   scripts" above; comparison `results/music_v06_regeneration_comparison.csv`). The code-review fixes (G17–G18) changed
   `scripts/make_music_manuscript_tables.py`, `scripts/build_music_manuscript.py` and the location of `frozen_part()`
   after this run; no model, protocol or estimate code changed. G19–G21 changed only manuscript text and records.
2. **Correction of the comparison output (2026-11-27).** The corrected comparison script was rerun on the *same*
   regenerated outputs of item 1 (`results/music_v06_regeneration_comparison_fixed.csv`, SHA-256 in the table above).
   This is a recomputation of the comparison, not a second regeneration.
3. **Package checks on the `a9b7ba3` files (2026-11-28; from saved aggregate outputs only, no `data/` input).**
   - `scripts/make_music_manuscript_tables.py`, run with output redirected to a temporary file and without the
     patient-level analysis table (so Table 1 came from `results/music_baseline_table1.csv`), produced a file
     byte-identical to `docs/manuscript/music_manuscript_tables.md`.
   - `scripts/make_music_r3_figures.py`, run with output redirected to a temporary directory, produced both PNG files
     byte-identical to `docs/manuscript/figures/` (same SHA-256 as in the table above).
   - PDF/PNG parity: the two image XObjects in `music_manuscript_draft_v0.6.pdf` (RGB 2160 × 960 and 2220 × 1080, each
     with a greyscale soft mask) were decoded (Flate; PNG and TIFF predictors) and compared with the RGBA pixels of
     `fig1_synthetic_controls.png` and `fig2_delta_c_sources.png`: RGB and alpha identical (maximum difference 0).
     The PDF has no other image, and `fig2_delta_c_summary.png` (v0.5) is not referenced by the v0.6 text.
   - Every value plotted in Figures 1–2 was printed from the plotting functions and compared with the tables listed
     below (4 decimals): all equal.

### Central tables and figures and the aggregate files they are built from

All inputs are tracked in Git at `a9b7ba3` (SHA-256 at that commit).

| Item | Built by | Input files (`results/`) |
|---|---|---|
| Table 1 | `make_music_manuscript_tables.py` | `music_baseline_table1.csv` (`66159aa9…`); note on 'No observed death': `music_outcome_audit.csv` |
| Table 2 | same | `music_flow.csv` (`c7cc0d45…`) |
| Table 3 | same | `music_primary.csv` (`d13ca8a4…`), `music_v3_primary.csv` (`0a0482a4…`) |
| Table 4 | same | as Table 3, plus `music_mi_pooled.csv` (`ea922d30…`), `music_v3_mi_pooled.csv` (`16ff152c…`), `music_cardiac_main.csv` (`6bca8aa7…`), `music_v3_cardiac_main.csv` (`c06c8d7a…`), `music_d1_death_or_tx.csv` (`bdfd9460…`), `music_v3_d1_death_or_tx.csv` (`206b120e…`) |
| Table 5 | same | `music_hr_log_pfc.csv` (`f60fb6db…`), `music_v3_hr_log_otia.csv` (`1fb9236c…`) |
| Table 6 | same | as Table 3, plus `music_r2_c3b_summary.csv` (`a8d5af8d…`), `music_r3_c5_summary.csv` (`4bb65792…`), `music_r3_c5_original.csv` (`0d355fff…`) |
| Figure 1 | `make_music_r3_figures.py` | `music_index_synthetic_controls.csv` (`c478d094…`; = Supplementary Table S5, continuous rows), `music_r2_surrogate_floor.csv` (`58525795…`; = S13, patient rows) |
| Figure 2 | same | the Table 6 inputs, plus `music_r1_c4_uno.csv` (`cd1668f1…`; = S11) and `music_r1_c2_summary.csv` (`5640c772…`; = S9) |

Supplementary Tables S1–S18 are built by the same table script; its `pd.read_csv` calls name each input file.

## Frozen protocols and post hoc definitions

Each digest covers the text frozen at the recorded time. The appended log section that follows it (heading after a
`---` rule) is excluded (`frozen_part()`, verified in `tests/test_music_analysis.py`). All six were re-verified on
2026-11-26.

| File | SHA-256 (frozen part) | Frozen at (UTC) |
|---|---|---|
| `docs/music_protokol_v2.md` (PFC) | `54526015b41d23b342a8f308d6351fcfa52470e7b56e9beae4f2ab1a59c777a3` | 2026-11-24T17:54:56Z |
| `docs/music_protokol_v3_otia.md` (OTIA) | `a8f54b93b5c538c4bfe01c5545f6ecea38faf496705a57103676db5986554b5e` | 2026-11-25T13:17:30Z |
| `docs/music_duyarlilik_ceza_izgarasi.md` (penalty grid) | `388d0202d72ca98818a1e24b473459531e8e3cba29d339c376eab3b0bf01972a` | 2026-11-25T15:46:25Z |
| `docs/music_r1_ek_analizler_tanim.md` (C1–C4) | `f657dcd9dc4b2108a8fd96782705710f3c4adbc512aea0a3b461c783a9aa155c` | 2026-11-25T19:11:54Z |
| `docs/music_r2_yeniden_egitimli_bootstrap_tanim.md` (C3b) | `818abcf950c4ddca06bbce5466a3c630d49699d1af82c9a1492e7fd6b516e97c` | 2026-11-26T04:55:12Z |
| `docs/music_r3_ek_analizler_tanim.md` (C5, C6) | `8e5018fd24f7356c66885b6700c26a7e57b72245dd81d1b7e6d9e19f270446ff` | 2026-11-26T07:52:32Z |

## Submitted files (SHA-256)

| File | SHA-256 |
|---|---|
| `docs/manuscript/music_manuscript_draft_v0.6.md` | `bf4a95cc84a6b4b894261726542e8e78c17b03084aaeb68413b9dac595b26395` |
| `docs/manuscript/music_manuscript_combined_v0.6.md` | `e36aa508df437600afed24a33efd9c63e8f10e93accfe6824b7e9e5155bd4be4` |
| `docs/manuscript/music_manuscript_draft_v0.6.docx` | `a368208d94e30ca295d07decd0c58112bb3a1dd49d1d7f4933608b32eecb1742` |
| `docs/manuscript/music_manuscript_draft_v0.6.pdf` | `2a8183335796a7d40b423870424b8a0f1bc620b2e083cad6896990c7d95ee43e` |
| `docs/manuscript/music_manuscript_tables.md` | `ec6bbbb5be7c926333e4631f671d64e04959d5573b2d9e76244cbc1a58afb953` |
| `docs/manuscript/tripod_ai_checklist_music.md` | `3125bbdf259d113fdfb92b91932842f35f516ad9afabd176c9aacd37831db1d0` |
| `docs/manuscript/figures/fig1_synthetic_controls.png` | `032d7415c466c12080603c1272879916d89edb99c33cf6c3e8dc94070b0c4c93` |
| `docs/manuscript/figures/fig2_delta_c_sources.png` | `bc59470a7dc58a5a87ecc1c6427d47818efcb913a6a2d7c56f10727eb1551b49` |
| `results/music_baseline_table1.csv` | `66159aa9f6215871bd3eb49c3191359df60f7f748c525b3f71a2ddc8f3b00660` |
| `scripts/make_music_manuscript_tables.py` | `5f9590d8aea77f743831558574dcea0b42bc853b751df34d90a4ab21e6212c29` |
| `scripts/make_music_r3_figures.py` | `8ddb2425d1fc8a415908b998f3e40e56f341391404498264bfc3674f4e12f962` |
| `scripts/build_music_manuscript.py` | `51dec4659f716984f11b11f1d4225c74c152a0264e3eae0a95d79c2c6477c751` |
| `scripts/reproduce_music.sh` | `dd38db59c1ddb61fdef6d0ac20722ce58b375428953e8d811974d9c2b866adcc` |
| `results/music_v06_regeneration_comparison.csv` | `a76c234382f5953084f0022e46b2904191e9d92db7c2cc8284727671c8721529` |
| `results/music_v06_regeneration_comparison_fixed.csv` | `22897391e08ffca9b1bb929883f76b9c7e4e14d85dac03cb78130bdd1a76c3de` |
| `scripts/compare_music_regeneration.py` | `07ccca911ca87b7711e8c6c6b02f59c09090f3bdf39dde4634d28fe8777bda9b` |
| `README.md` | `bc1fa5d8a2c821389ee1939210701f6d414eb7b15cf23a097eda71823b170f0c` |

Rebuilding twice gives identical tables, figures and combined markdown, while DOCX and PDF bytes include build timestamps;
the DOCX and PDF digests above are those of the 2026-11-28 rebuild after the G24 link change below (still `--date "27 November 2026"`, so the date printed in the manuscript is unchanged).

Data-availability edit (2026-11-27, committed as `81afe79` after `a7825e8`): the sentence on posted data was narrowed to MUSIC, and it now states that the repository history holds record-level HRV feature tables from the development work, derived from the open-access PhysioNet databases chf2db, nsr2db and fantasia (licence read from their PhysioNet pages on 2026-11-27: Open Data Commons Attribution License v1.0, open access, no DUA). A scan of every data file in every commit found identifier columns only in these five `results/physionet_*` files; no MUSIC or MIMIC-IV patient-level file. History was therefore not rewritten. Digests at `81afe79`: draft md `ccc4f23a…`, combined `09c9940a…`, DOCX `51d6eee8…`, PDF `86238070…`, README `0193099d…`.

Methodological and code-alignment text clarifications (2026-11-27, after `81afe79`; M1–M3, m3): replaced `[internal report; not peer reviewed]` in §1/§2.1 with the explicit open-PhysioNet development datasets (`nsr2db`, `chf2db`, `fantasia`; 118 QC-passing records) and exploratory quiescent-window disclosure; added exact code parameters and verified primary citations in §2.5 for window boundary trimming/duration (`≥ 810 s`, `≤ 2` boundary beats), Welch PSD detrending/segmentation, CCM, SampEn (`m = 2, r = 0.2 × SD`), DFA α1 (`4–16` beats), DC (`< 25%` anchor step vs Bauer 2006 `5%`), LF Wiener spectral flatness, and PFC `10⁻¹²` denominator regularisation / boundary one-sided finite differences (`numpy.gradient`); stated in §2.6 why `M0` was fitted rather than applying fixed in-sample MUSIC Risk Score weights; connected `α = 100` ridge shrinkage (Table 3, S1) to the unpenalised Cox models (Table 5) in §4.1 and noted the overlapping Table 1 distributions in §4.3. All six added references verified at DOI/PubMed level in `docs/music_kaynakca_dogrulama.md`. No code, table or figure file changed.

G20 corrections (2026-11-27, after `3c05a61`), from a check of the M1–M3 text against code and saved results: (1) §4.1 had stated that α = 100 was selected in all outer folds of M0–M3; `results/music_sens_alpha_models.csv` shows α = 100 in every fold of M1 and M3 but `100;100;100;10;10` for M0 and M0 + index. The sentence now states this, and it no longer claims that the M0-adjusted unpenalised Cox models (Table 5) show that shrinkage did not mask an association in M3. (2) §1 had stated that PFC differed between HF and healthy recordings only in quiescent windows and that OTIA differed across 24-h windows and between age groups; it now gives the FDR q values from `results/physionet_refinement_univariate.csv` (`pfc_rms_multi`: q = 0.067 across 24 h, q < 0.001 in the three lowest-heart-rate windows; `otia_jsd`: HF vs healthy q = 0.017 across 24 h, older vs young q = 0.022 in the three lowest-heart-rate windows). Only these two paragraphs changed in the draft and combined markdown. Digests at `3c05a61`: draft md `ddb31859…`, combined `bdf80a55…`, DOCX `ac423bfb…`, PDF `7585d7ad…`.

G21 (2026-11-28, after `9fd1e3f`), following an external audit of Figures 1–2: the closing checks were run first. The PDF contains the sources version of Figure 2 (`fig2_delta_c_sources.png`; the v0.5 `fig2_delta_c_summary.png` is not referenced); the caption names only the pooled row in A as the prespecified analysis; every plotted value equals Table 6 (M1 + index vs M1 rows) and Supplementary Tables S8–S11, S15–S16, and Figure 1 values equal S5 (continuous rows) and S13 (patient level); regenerating both PNGs from the saved results gave byte-identical files. One sentence was added to the end of the Figure 2 caption: "All rows other than the pooled row in A are post hoc." No figure, table, code or result file changed. Digests at `9fd1e3f`: draft md `cb8fb1d4…`, combined `78b6c272…`, DOCX `1b469c7a…`, PDF `4c0b12d8…`.

G23 (2026-11-28, development repository): before the public release, MIMIC-IV-derived counts of 1–10 patients, records, events or windows in `results/mimic4wdb_explore_*.csv` and `docs/mimic4wdb_kesif_*.md` were shown as `<11` (commit `012d347`; `hrv_dynamics.mimic4wdb_analysis.suppress_small_counts`, applied by the exploratory runner; no estimate changed; the MUSIC manuscript does not report MIMIC counts). The original values remain only in the private development history; this is why the public repository was created as a snapshot without history. README now describes the snapshot and the suppression (digest updated above; previous README digest `0193099d…`). No manuscript, table, figure, code for MUSIC or result file for MUSIC changed.

G24 (2026-11-28, after `3148f5a`): the manuscript placeholder "[repository link to be added]" (Methods 2.8) and the bracketed Data and code availability text were replaced by the public repository link `https://github.com/mkuntalp-ops/nocturnal-hrv-music`. The sentence stating that the repository history contains record-level PhysioNet HRV feature tables was removed, because the public repository is a snapshot without that history; the sentence now states that the repository contains no record-level data. TRIPOD+AI rows 18c and 18f now give the link (18f: no licence file yet, open for the authors). Combined markdown, DOCX and PDF rebuilt (`--date "27 November 2026"` kept). Digests before G24: draft md `5a920961…`, combined `9ba35a2c…`, DOCX `bf97e214…`, PDF `17ce0361…`, TRIPOD checklist `3a79f5a6…`.
