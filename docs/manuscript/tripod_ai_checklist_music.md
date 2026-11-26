# TRIPOD+AI checklist — MUSIC PFC/OTIA manuscript (draft v0.2)

**Source:** Collins GS et al. TRIPOD+AI statement. BMJ 2024;385:e078378. doi:10.1136/bmj-2023-078378 (PMC11019967, Table 2, read 25 Nov 2026). The item wording below is a short paraphrase; use the official checklist for submission.
**Study type:** Development (penalised Cox models with nested cross-validation) to evaluate the incremental discrimination of two predictors within one cohort. Items marked D apply; E-only items (12f, 12g, 20c, 24) are not applicable.

| Item | Topic (paraphrase) | Where / status |
|---|---|---|
| 1 | Title: study type, population, outcome | Title (v0.2) |
| 2 | Abstract (TRIPOD+AI for Abstracts) | Abstract; abstract checklist not yet checked item by item — **open** |
| 3a | Healthcare context, rationale, existing models | Introduction ¶1–3 |
| 3b | Target population, intended purpose, users | Introduction ¶4; Discussion 4.5 (not a deployable model) |
| 3c | Known health inequalities | **Open** — not discussed; sex reported only |
| 4 | Objectives (development/validation) | Introduction last ¶ |
| 5a | Data sources, rationale, representativeness | Methods 2.1; Limitations (selected cohort) |
| 5b | Dates of accrual and follow-up | Methods 2.1, 2.4 |
| 6a | Setting, number and location of centres | Methods 2.1 (8 Spanish university hospitals) |
| 6b | Eligibility | Methods 2.3; Table 2 |
| 6c | Treatments and their handling | Methods 2.6 (beta-blocker, amiodarone as covariates); device exclusion 2.3 |
| 7 | Data pre-processing and quality checks | Methods 2.5; Supplementary S3–S5 (tie audit, controls, reproducibility) |
| 8a | Outcome definition, time horizon, assessment | Methods 2.4 |
| 8b | Outcome assessors (subjective) | Cause of death from MUSIC adjudication — **open: check original MUSIC methods** |
| 8c | Blinding of outcome assessment | Methods 2.2 (analysis blinding); original adjudication blinding — **open** |
| 9a | Choice of initial predictors | Methods 2.6, 2.7 (prespecified hierarchy) |
| 9b | Predictor definitions, measurement, blinding | Methods 2.5–2.6 |
| 9c | Predictor assessors | Not applicable (automated) |
| 10 | Sample size justification | Limitations: no formal calculation; 116 events / 23 predictors |
| 11 | Missing data | Methods 2.7; Table 2; multiple imputation |
| 12a | Use of data, partitioning | Methods 2.7 (nested CV) |
| 12b | Predictor handling (form, scaling) | Methods 2.7 (linear terms, standardised; log for creatinine/NT-proBNP) |
| 12c | Model type, building steps, tuning, internal validation | Methods 2.7 |
| 12d | Heterogeneity across clusters (centres) | **Not examined** — centre not used; state explicitly |
| 12e | Performance measures and model comparison | Methods 2.7 (Harrell C, ΔC; Uno C sensitivity); calibration not assessed (scope: discrimination) |
| 13 | Class imbalance | Not applicable |
| 14 | Fairness | **Open** — state that no fairness analysis was done |
| 15 | Model output | Linear predictor used for ranking only |
| 16 | Development vs evaluation differences | Not applicable (single cohort); development dataset of the indices differs — Introduction |
| 17 | Ethics | **Open** — placeholder |
| 18a–b | Funding, conflicts | **Open** — placeholder |
| 18c | Protocol access | Methods 2.2 (frozen protocols; to be made available) |
| 18d | Registration | Methods 2.2: not registered |
| 18e | Data availability | PhysioNet DOI |
| 18f | Code availability | **Open** — repository not yet created |
| 19 | Patient and public involvement | **Open** — state none |
| 20a | Participant flow, outcomes, follow-up | Table 2; Results 3.1 (observed and reverse KM follow-up) |
| 20b | Characteristics, events, missing data | Table 1; Table 2 |
| 21 | Participants and events per analysis | Tables 3–4, S-tables |
| 22 | Full model specification | Not provided: aim is incremental discrimination, not a deployable model — state explicitly |
| 23a | Performance with CIs, subgroups | Table 4 (CI); subgroups not examined — state |
| 23b | Cluster heterogeneity results | Not examined |
| 25 | Interpretation incl. fairness and previous studies | Discussion |
| 26 | Limitations | Discussion 4.4 |
| 27a–b | Usability / input data handling | Not applicable (no model for implementation) |
| 27c | Next steps | Discussion 4.5 |
