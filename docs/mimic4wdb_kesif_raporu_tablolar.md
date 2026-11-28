# mimic4wdb keşif raporu — otomatik tablolar

Bu dosya `scripts/make_mimic4wdb_report_tables.py` tarafından `results/mimic4wdb_explore_*.csv` dosyalarından üretilir; elle düzenlemeyin.

## T1. Uygunluk akışı

| cohort | step | n | n_dead_before_landmark | n_events_1y | n_events_30d | n_in_hospital_deaths |
|---|---|---|---|---|---|---|
| primary | manifest_starts_within_24h | 133 | <11 | 45 | 20 | 13 |
| primary | ge_2_windows | 103 | 0 | 39 | 17 | 13 |
| primary | alive_at_landmark | 103 | 0 | 39 | 17 | 13 |
| primary | exclude_af_flutter_or_device | 79 | 0 | 28 | 11 | <11 |
| primary | complete_case | 79 | 0 | 28 | 11 | <11 |
| sens1_no_rhythm_exclusion | manifest_starts_within_24h | 133 | <11 | 45 | 20 | 13 |
| sens1_no_rhythm_exclusion | ge_2_windows | 103 | 0 | 39 | 17 | 13 |
| sens1_no_rhythm_exclusion | alive_at_landmark | 103 | 0 | 39 | 17 | 13 |
| sens1_no_rhythm_exclusion | complete_case | 103 | 0 | 39 | 17 | 13 |

## T2. EKG–monitör kalp hızı uyumu (birincil kohort)

| cohort | n_windows | n_subjects | bias_bpm | sd_bpm | loa_low | loa_high | n_abs_diff_gt5 |
|---|---|---|---|---|---|---|---|
| primary | 235 | 79 | -0.06 | 1.11 | -2.24 | 2.12 | <11 |

## T3. Betimsel istatistikler (medyan, çeyrekler)

| cohort | metric | n | median | q1 | q3 |
|---|---|---|---|---|---|
| mimic4wdb_primary | age | 79.0000 | 61.0000 | 51.0000 | 70.0000 |
| mimic4wdb_primary | pfc_rms_multi | 79.0000 | 0.0898 | 0.0590 | 0.1545 |
| mimic4wdb_primary | mean_rr | 79.0000 | 710.5259 | 612.6877 | 790.5245 |
| mimic4wdb_primary | sdnn | 79.0000 | 14.3524 | 8.6666 | 25.6613 |
| mimic4wdb_primary | rmssd | 79.0000 | 10.7737 | 5.5571 | 20.3956 |
| mimic4wdb_primary | ccm | 79.0000 | 0.1535 | 0.1027 | 0.2362 |
| mimic4wdb_primary | porta_pi | 79.0000 | 0.5030 | 0.4773 | 0.5277 |
| mimic4wdb_primary | guzik_gi | 79.0000 | 0.5250 | 0.4909 | 0.5814 |
| mimic4wdb_primary | sampen | 79.0000 | 1.2302 | 1.0027 | 1.4504 |
| mimic4wdb_primary | dfa_alpha1 | 79.0000 | 0.9315 | 0.6543 | 1.1877 |
| mimic4wdb_primary | dc | 79.0000 | 2.2210 | 1.0476 | 4.6031 |
| mimic4wdb_primary | sf_lf | 79.0000 | 0.7050 | 0.6151 | 0.8194 |
| mimic4wdb_primary | lhpac_robust_mi | 79.0000 | 0.0002 | -0.0002 | 0.0010 |
| physionet_chf2db_CHF (all-window median view) | mean_rr | 26.0000 | 696.2694 | 622.2416 | 762.6376 |
| physionet_chf2db_CHF (all-window median view) | sdnn | 26.0000 | 25.6918 | 17.2383 | 38.1234 |
| physionet_chf2db_CHF (all-window median view) | rmssd | 26.0000 | 13.7445 | 11.3931 | 18.3782 |
| physionet_fantasia_Elderly (all-window median view) | mean_rr | 19.0000 | 1069.4133 | 1001.9384 | 1155.0933 |
| physionet_fantasia_Elderly (all-window median view) | sdnn | 19.0000 | 41.5129 | 36.0217 | 50.8074 |
| physionet_fantasia_Elderly (all-window median view) | rmssd | 19.0000 | 25.2991 | 17.0091 | 31.1436 |
| physionet_fantasia_Young (all-window median view) | mean_rr | 19.0000 | 1017.8780 | 865.3176 | 1053.0568 |
| physionet_fantasia_Young (all-window median view) | sdnn | 19.0000 | 79.0684 | 62.5984 | 89.8862 |
| physionet_fantasia_Young (all-window median view) | rmssd | 19.0000 | 51.4002 | 34.9825 | 70.1916 |
| physionet_nsr2db_NSR (all-window median view) | mean_rr | 54.0000 | 765.2709 | 723.7608 | 820.1844 |
| physionet_nsr2db_NSR (all-window median view) | sdnn | 54.0000 | 51.9617 | 42.8849 | 59.4426 |
| physionet_nsr2db_NSR (all-window median view) | rmssd | 54.0000 | 19.0950 | 17.1142 | 25.5008 |
| physionet_NSR (Step3 all-window median view) | pfc_rms_multi |  | 0.0710 |  |  |
| physionet_CHF (Step3 all-window median view) | pfc_rms_multi |  | 0.0583 |  |  |
| physionet_Young (Step3 all-window median view) | pfc_rms_multi |  | 0.1327 |  |  |
| physionet_Elderly (Step3 all-window median view) | pfc_rms_multi |  | 0.1167 |  |  |

## T4. `pfc_rms_multi` ile Spearman korelasyonları (bootstrap %95 GA)

| x | y | n | rho | ci_low | ci_high |
|---|---|---|---|---|---|
| pfc_rms_multi | sdnn | 79 | 0.327 | 0.085 | 0.545 |
| pfc_rms_multi | rmssd | 79 | 0.502 | 0.276 | 0.690 |
| pfc_rms_multi | mean_rr | 79 | 0.288 | 0.065 | 0.492 |
| pfc_rms_multi | age | 79 | 0.206 | -0.030 | 0.409 |

## T5. Cox modelleri, 1 yıllık mortalite (birincil)

HR: sürekli değişkenlerde SD başına, `female` için kadın/erkek. `ph_p`: Schoenfeld tanı testi (karşılaştırma testi değildir).

| model | term | n | n_events | events_per_term | hr | hr_wald_low | hr_wald_high | hr_boot_low | hr_boot_high | ph_rho | ph_p | converged | n_boot_failed |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| A | age | 79 | 28 | 9.333 | 1.392 | 0.893 | 2.171 |  |  | -0.046 | 0.763 | True | 0 |
| A | female | 79 | 28 | 9.333 | 1.276 | 0.572 | 2.847 |  |  | 0.273 | 0.148 | True | 0 |
| A | pfc_rms_multi | 79 | 28 | 9.333 | 1.227 | 0.954 | 1.579 | 1.027 | 3.036 | 0.205 | 0.425 | True | 0 |
| A | _global_ph | 79 | 28 | 9.333 |  |  |  |  |  |  | 0.448 | True | 0 |
| B | age | 79 | 28 | 5.600 | 1.424 | 0.900 | 2.255 |  |  | -0.116 | 0.468 | True | 0 |
| B | female | 79 | 28 | 5.600 | 1.308 | 0.581 | 2.946 |  |  | 0.208 | 0.249 | True | 0 |
| B | pfc_rms_multi | 79 | 28 | 5.600 | 1.233 | 0.962 | 1.582 | 1.038 | 4.613 | 0.165 | 0.530 | True | 0 |
| B | sdnn | 79 | 28 | 5.600 | 0.924 | 0.593 | 1.439 |  |  | 0.302 | 0.097 | True | 0 |
| B | mean_rr | 79 | 28 | 5.600 | 0.945 | 0.591 | 1.511 |  |  | 0.122 | 0.461 | True | 0 |
| B | _global_ph | 79 | 28 | 5.600 |  |  |  |  |  |  | 0.178 | True | 0 |
| Comparator | age | 79 | 28 | 9.333 | 1.508 | 0.976 | 2.331 |  |  | -0.054 | 0.726 | True | 0 |
| Comparator | female | 79 | 28 | 9.333 | 1.236 | 0.555 | 2.752 |  |  | 0.192 | 0.287 | True | 0 |
| Comparator | sdnn | 79 | 28 | 9.333 | 0.936 | 0.623 | 1.407 |  |  | 0.368 | 0.032 | True | 0 |
| Comparator | _global_ph | 79 | 28 | 9.333 |  |  |  |  |  |  | 0.085 | True | 0 |

## T6. İç içe çapraz doğrulama, Harrell C ve ΔC (eşleştirilmiş bootstrap %95 GA)

| model | compared_vs | n | n_events | c_index_pooled | c_index_fold_mean | c_index_fold_sd | median_alpha | delta_c | delta_c_ci_low | delta_c_ci_high |
|---|---|---|---|---|---|---|---|---|---|---|
| base |  | 79 | 28 | 0.5305 | 0.5442 | 0.1122 | 10.0000 |  |  |  |
| base+pfc | base | 79 | 28 | 0.5986 | 0.5964 | 0.0644 | 10.0000 | 0.0681 | 0.0006 | 0.1322 |
| conv |  | 79 | 28 | 0.4950 | 0.5331 | 0.0930 | 10.0000 |  |  |  |
| conv+pfc | conv | 79 | 28 | 0.5748 | 0.5929 | 0.0593 | 100.0000 | 0.0797 | 0.0101 | 0.1503 |

## T7. Duyarlılık analizleri — `pfc_rms_multi` terimi

| analysis | model | term | n | n_events | hr | hr_wald_low | hr_wald_high | hr_boot_low | hr_boot_high | ph_p | converged |
|---|---|---|---|---|---|---|---|---|---|---|---|
| sens1_no_rhythm_exclusion_1y | A | pfc_rms_multi | 103 | 39 | 1.205 | 0.951 | 1.525 | 0.981 | 1.900 | 0.961 | True |
| sens1_no_rhythm_exclusion_1y | B | pfc_rms_multi | 103 | 39 | 1.206 | 0.950 | 1.532 | 0.977 | 2.212 | 0.932 | True |
| sens2_30d | A | pfc_rms_multi | 79 | 11 | 1.119 | 0.701 | 1.785 | 0.565 | 2.361 | 0.683 | True |
| sens3_lag_le_6h_1y | A | pfc_rms_multi | 68 | 25 | 1.201 | 0.912 | 1.582 | 0.981 | 2.985 | 0.406 | True |
| sens3_lag_le_6h_1y | B | pfc_rms_multi | 68 | 25 | 1.216 | 0.932 | 1.585 | 0.983 | 6.293 | 0.477 | True |

## Kaynak dosyalar (SHA256)

- `results/mimic4wdb_explore_flow.csv`: `3819d423bc6cff1f…`
- `results/mimic4wdb_explore_hr_agreement.csv`: `22478b43319181e6…`
- `results/mimic4wdb_explore_descriptives.csv`: `48c2e5cfd0752bf1…`
- `results/mimic4wdb_explore_correlations.csv`: `b8bf5ca2918712ec…`
- `results/mimic4wdb_explore_cox.csv`: `7d6cac277de16435…`
- `results/mimic4wdb_explore_delta_c.csv`: `2a913e3a51790865…`
- `results/mimic4wdb_explore_sensitivity.csv`: `f93407eb57a92925…`
