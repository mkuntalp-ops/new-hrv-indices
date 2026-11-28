# new-hrv-indices

Code, frozen protocols, post hoc analysis definitions, aggregate outputs, and manuscript build pipeline for evaluating two nocturnal heart rate variability (HRV) indices in chronic heart failure:

- **Poincaré flow curl (`pfc_rms_multi`, PFC):** occupancy-weighted root-mean-square curl difference between forward and time-reversed displacement fields on a standardised Poincaré grid across lags 1 and 2 (`src/hrv_dynamics/pfc.py`).
- **Ordinal transition irreversibility asymmetry (`otia_jsd`, OTIA):** base-2 Jensen–Shannon divergence between forward and time-reversed length-3 weak-ordering transition distributions with explicit tie encoding (`src/hrv_dynamics/otia.py`).

In the confirmatory evaluation on the open PhysioNet MUSIC cohort (v1.0.1; $n = 508$ complete-case patients, 116 all-cause deaths), neither index met the prespecified incremental discrimination criterion when added to a ridge-penalised Cox model containing 11 clinical covariates, 4 linear HRV indices, and 7 nonlinear HRV indices (`M1`):

| Protocol | Index | $n$ | Deaths | $\Delta C$ (`M3 - M1`) | Fixed-OOF 95% CI | Prespecified criterion |
|---|---|---:|---:|---:|---|---|
| v2 (`docs/music_protokol_v2.md`) | PFC (`pfc_rms_multi`) | 508 | 116 | −0.0019 | −0.0042 to 0.0001 | Not met |
| v3 (`docs/music_protokol_v3_otia.md`) | OTIA (`otia_jsd`) | 508 | 116 | 0.0033 | −0.0032 to 0.0088 | Not met |

## Repository layout

- `src/hrv_dynamics/` — Signal preprocessing, R-peak parabolic refinement, comparator HRV indices, PFC, OTIA, synthetic generators, IAAFT surrogates, nested cross-validated ridge Cox models, and MUSIC cohort evaluation functions.
- `scripts/` — Reproducible runners for MUSIC manifest construction, outcome-blind signal processing, protocol v2/v3 analyses, post hoc sensitivity and measurement-validity checks (rounds R1–R3), regeneration comparison, and manuscript table/figure/document generation.
- `docs/` — Frozen protocols (`music_protokol_v2.md`, `music_protokol_v3_otia.md`), frozen post hoc definitions, SHA-256 freeze records (`docs/frozen/*.sha256`), bibliography verification, and the manuscript package (`docs/manuscript/`).
- `results/` — Aggregate analysis tables and JSON summaries (no patient-level rows or out-of-fold predictions).
- `tests/` — Unit and synthetic end-to-end tests (`pytest`).

## Environment setup

Tested with Python 3.12.13 on macOS:

```bash
python3.12 -m venv .venv
.venv/bin/pip install -r requirements-lock.txt
.venv/bin/pip install --no-deps -e .
```

Building the manuscript `.docx` and `.pdf` additionally requires `pandoc` (tested with 3.11) and `tectonic` (tested with 0.17.0) on `PATH`.

## Running tests

```bash
.venv/bin/python -m pytest -q
```

## Rebuilding manuscript tables, figures, and documents from saved aggregate outputs

All manuscript tables and figures can be rebuilt directly from the tracked aggregate files in `results/` (no `data/` directory required):

```bash
.venv/bin/python scripts/make_music_manuscript_tables.py
.venv/bin/python scripts/make_music_r3_figures.py
.venv/bin/python scripts/build_music_manuscript.py --version v0.6
```

Pass `--no-banner` to `scripts/build_music_manuscript.py` to omit the internal draft status banner above the abstract.

## Full numerical regeneration from raw PhysioNet MUSIC files

1. Download **MUSIC (Sudden Cardiac Death in Chronic Heart Failure) v1.0.1** from PhysioNet (`doi:10.13026/z3m7-rf58`, Open Database License) and verify its `SHA256SUMS`.
2. Because analysis scripts refuse to overwrite existing outputs and `results/music_*` are tracked in Git, run `scripts/reproduce_music.sh` in a fresh clone with `--clean-existing`. The flag removes only the Git-tracked `results/music_*` files and refuses, removing nothing, if the working tree has uncommitted or untracked files or `data/derived/music` exists:

```bash
PY=.venv/bin/python MUSIC_DIR=/path/to/music/1.0.1 WORKERS=8 bash scripts/reproduce_music.sh --clean-existing
```

To compare a regenerated `results/` directory against the archived `results/` directory:

```bash
.venv/bin/python scripts/compare_music_regeneration.py /path/to/saved/results /path/to/regenerated/results comparison.csv
```

## Data protection and licensing

- Raw waveforms, patient-level derived tables (`data/`), and out-of-fold predictions are excluded via `.gitignore` and are not distributed in this repository.
- Record-level development outputs (`results/physionet_*` feature, QC and surrogate tables) are local outputs of `scripts/run_physionet_pilot.py` and are not included. They derive only from the open-access PhysioNet databases chf2db, nsr2db and fantasia (Open Data Commons Attribution License v1.0; Goldberger et al., Circulation 2000, doi:10.1161/01.CIR.101.23.e215). No MUSIC or MIMIC-IV patient-level data are included.
- MIMIC-IV-derived aggregate outputs (`results/mimic4wdb_explore_*`, `docs/mimic4wdb_kesif_*`) show counts of 1–10 patients, records, events or windows as `<11`.
- The public repository `mkuntalp-ops/nocturnal-hrv-music` is a snapshot without history of the private development repository; commit identifiers in `docs/manuscript/submission_record_v0.6.md` refer to the development repository, and the snapshot's commit message names the development commit it was taken from.
- No open-source license has been assigned to this repository yet; all rights are reserved unless a license file is explicitly added by the authors.
