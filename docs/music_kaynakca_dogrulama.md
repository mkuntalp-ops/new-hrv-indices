# MUSIC raporu — kaynakça doğrulaması

**Tarih:** 25 Kasım 2026
**Yöntem:**
- DOI'ler Crossref API'si üzerinden çözüldü; başlık, ilk yazar, yıl ve dergi karşılaştırıldı.
- PhysioNet veri seti DOI'si DataCite'ta çözüldü (HTTP 200).
- PubMed kayıtları PubMed aracıyla okundu (özetler dahil).
- scite abonelik gerektirdiği için kullanılamadı. Bu yüzden geri çekilme (retraction) ve yağmacı dergi kontrolü **yapılmadı**.

**Kapsam:** Bu kontrol kaynakların var olduğunu ve künyelerinin doğru olduğunu gösterir. Rapordaki her iddianın tam metinle desteklendiği ayrıca kontrol edilmedi. İstisna, aşağıda "Desteklediği ifade" sütununda özetinden okunan bilgiler.

## 1. Veri seti ve MUSIC çalışması

| Kaynak | DOI | Doğrulama | Desteklediği ifade |
|---|---|---|---|
| MUSIC veri seti v1.0.1, PhysioNet | [10.13026/z3m7-rf58](https://doi.org/10.13026/z3m7-rf58) | DataCite'ta çözüldü | Veri kaynağı; ODbL lisansı; kayıt dönemi Nisan 2003 – Aralık 2004, takip Kasım 2008'e kadar (proje sayfası, 25 Kasım 2026) |
| Goldberger AL ve ark. PhysioBank, PhysioToolkit, and PhysioNet. *Circulation* 2000 | [10.1161/01.CIR.101.23.e215](https://doi.org/10.1161/01.CIR.101.23.e215) | Crossref | PhysioNet'in standart kaynağı |
| Vázquez R ve ark. The MUSIC Risk score. *Eur Heart J* 2009;30(9):1088–96 | [10.1093/eurheartj/ehp032](https://doi.org/10.1093/eurheartj/ehp032) | Crossref | MUSIC kohortunun klinik tanımı |
| Martín-Yebra A ve ark. The MUSIC Database: Sudden Cardiac Death in Heart Failure Patients. *Computing in Cardiology* 2024 | [10.22489/CinC.2024.355](https://doi.org/10.22489/CinC.2024.355) | Crossref | Veri tabanının tanıtımı |
| Cygankiewicz I ve ark. Heart rate turbulence predicts all-cause mortality and sudden death in congestive heart failure patients. *Heart Rhythm* 2008;5(8):1095–102 (PMID 18675217) | [10.1016/j.hrthm.2008.04.017](https://doi.org/10.1016/j.hrthm.2008.04.017) | PubMed (özet okundu) | MUSIC'te sinüs ritmindeki 651 hasta; medyan takip 44 ay; 129 ölüm (HRT analiz edilebilen 607 hastada). Kalp hızı türbülansının bağımsız prognostik değeri |
| Ramírez J ve ark. Sudden cardiac death and pump failure death prediction in chronic heart failure by combining ECG and clinical markers. *PLoS One* 2017;12(10):e0186152 (PMID 29020031) | [10.1371/journal.pone.0186152](https://doi.org/10.1371/journal.pone.0186152) | PubMed (özet okundu) | MUSIC'te EKG belirteçlerinin klinik modele ek değeri (597 hasta) |

## 2. MUSIC'te daha önceki HRV çalışmaları (makalede karşılaştırılmalı)

| Kaynak | DOI | Doğrulama | Özet bilgisi |
|---|---|---|---|
| Voss A ve ark. Segmented Symbolic Dynamics for Risk Stratification in Patients with Ischemic Heart Failure. *Cardiovasc Eng Technol* 2010;1:290–8 | [10.1007/s13239-010-0025-3](https://doi.org/10.1007/s13239-010-0025-3) | Crossref (PubMed'de yok) | Okunmadı |
| Voss A ve ark. Short-term vs. long-term heart rate variability in ischemic cardiomyopathy risk stratification. *Front Physiol* 2013;4:364 (PMID 24379785) | [10.3389/fphys.2013.00364](https://doi.org/10.3389/fphys.2013.00364) | PubMed (özet okundu) | İskemik KY'li 256 hasta (35 yüksek risk). Doğrusal olmayan HRV indeksleri tek değişkenli analizde riski ayırt etti; klinik ve doğrusal olmayan indekslerden oluşan setlerle AUC %80–84 (ayırma analizi, sağkalım modeli değil). Bu çalışma birincil kaynakta 363 değil 364 numaralı makale |

## 3. Yöntem kaynakları

| Kaynak | DOI | Doğrulama |
|---|---|---|
| Harrell FE ve ark. Evaluating the Yield of Medical Tests. *JAMA* 1982 | [10.1001/jama.1982.03320430047030](https://doi.org/10.1001/jama.1982.03320430047030) | Crossref |
| Verweij PJM, van Houwelingen HC. Cross-validation in survival analysis. *Stat Med* 1993 | [10.1002/sim.4780122407](https://doi.org/10.1002/sim.4780122407) | Crossref |

## 4. OTIA'nın önceki çalışmaları ve tersinmezlik indeksleri

| Kaynak | DOI | Doğrulama |
|---|---|---|
| Martínez JH ve ark. Detection of time reversibility in time series by ordinal patterns analysis (TiROP). *Chaos* 2018 | [10.1063/1.5055855](https://doi.org/10.1063/1.5055855) | Crossref |
| Zanin M ve ark. Assessing Time Series Reversibility through Permutation Patterns. *Entropy* 2018 | [10.3390/e20090665](https://doi.org/10.3390/e20090665) | Crossref |
| Zanin M, Papo D. Algorithmic Approaches for Assessing Irreversibility in Time Series: Review and Comparison. *Entropy* 2021 | [10.3390/e23111474](https://doi.org/10.3390/e23111474) | Crossref |
| Bian C ve ark. Modified permutation-entropy analysis of heartbeat dynamics. *Phys Rev E* 2012 | [10.1103/physreve.85.021906](https://doi.org/10.1103/physreve.85.021906) | Crossref |
| Yao W ve ark. Equal heartbeat intervals and their effects on the nonlinearity of permutation-based time irreversibility. *Phys Lett A* 2019 | [10.1016/j.physleta.2019.03.002](https://doi.org/10.1016/j.physleta.2019.03.002) | Crossref |
| Porta A ve ark. Assessment of cardiovascular regulation through irreversibility analysis of heart period variability. *Phil Trans R Soc A* 2009 | [10.1098/rsta.2008.0265](https://doi.org/10.1098/rsta.2008.0265) | Crossref |
| Guzik P ve ark. Heart rate asymmetry by Poincaré plots of RR intervals. *Biomed Tech* 2006 | [10.1515/bmt.2006.054](https://doi.org/10.1515/bmt.2006.054) | Crossref |
| Parlitz U ve ark. Classifying cardiac biosignals using ordinal pattern statistics and symbolic dynamics. *Comput Biol Med* | [10.1016/j.compbiomed.2011.03.017](https://doi.org/10.1016/j.compbiomed.2011.03.017) | Crossref: yıl **2012** (proje belgelerinde 2011 yazıyor; büyük olasılıkla çevrimiçi yayın yılı). Kaynakçada 2012 kullanılmalı |
| McCullough M ve ark. Time lagged ordinal partition networks. *Chaos* 2015 | [10.1063/1.4919075](https://doi.org/10.1063/1.4919075) | Crossref |
| Pessa AAB, Ribeiro HV. ordpy. *Chaos* 2021 | [10.1063/5.0049901](https://doi.org/10.1063/5.0049901) | Crossref |

## 4b. M1 karşılaştırıcı metrikleri ve ek yöntem kaynakları (27 Kasım 2026'da doğrulandı)

| Kaynak | DOI | Doğrulama | Desteklediği ifade |
|---|---|---|---|
| Bauer A ve ark. Deceleration capacity of heart rate as a predictor of mortality after myocardial infarction: cohort study. *Lancet* 2006;367(9523):1674–81 | [10.1016/S0140-6736(06)68735-7](https://doi.org/10.1016/S0140-6736(06)68735-7) | PubMed / Crossref | Yavaşlama kapasitesi (DC) tanımı (%5 çapa filtresi; koddaki %25 uyarlaması metinde belirtildi) |
| Dubnov S. Generalization of spectral flatness measure for non-Gaussian linear processes. *IEEE Signal Process Lett* 2004;11(8):698–701 | [10.1109/LSP.2004.831663](https://doi.org/10.1109/LSP.2004.831663) | IEEE / Crossref | Wiener spektral düzlük (geometrik / aritmetik PSD ortalaması) |
| Karmakar CK ve ark. Complex Correlation Measure: a novel descriptor for Poincaré plot. *BioMed Eng OnLine* 2009;8:17 | [10.1186/1475-925X-8-17](https://doi.org/10.1186/1475-925X-8-17) | PubMed / Crossref | Karmaşık korelasyon ölçütü (CCM) |
| Peng CK ve ark. Quantification of scaling exponents and crossover phenomena in nonstationary heartbeat time series. *Chaos* 1995;5(1):82–7 | [10.1063/1.166141](https://doi.org/10.1063/1.166141) | PubMed / AIP | DFA kısa dönem ölçekleme üssü ($\alpha_1$) |
| Richman JS, Moorman JR. Physiological time-series analysis using approximate entropy and sample entropy. *Am J Physiol Heart Circ Physiol* 2000;278(6):H2039–49 | [10.1152/ajpheart.2000.278.6.H2039](https://doi.org/10.1152/ajpheart.2000.278.6.H2039) | PubMed | Örneklem entropisi (SampEn) |
| Shao S ve ark. Obstructive sleep apnea recognition based on multi-bands spectral entropy analysis of short-time heart rate variability. *Entropy* 2019;21(8):812 | [10.3390/e21080812](https://doi.org/10.3390/e21080812) | PubMed / MDPI | Alt-bant spektral şekil/entropi taban öncülü (`sf_lf`) |

## 5. Doğrulanmayanlar

- `docs/metodolojik_duzeltmeler_raporu.md` §9'daki iki kaynak (Martynenko ve ark. 2022, Wessel ve ark. 2000) yalnızca SBF'nin dışlanma gerekçesiyle ilgili. MUSIC raporunda atıf olarak kullanılmıyor. Doğrulanmadılar.
- `docs/references.bib` dosyasındaki (toplam 51 kayıt) yukarıda listelenmeyen kayıtlar bu kontrolün kapsamı dışında kaldı. Bu kayıtlar sistematik yenilik taramasından geliyor.
- Geri çekilme ve yağmacı dergi kontrolü yapılmadı (scite yok).
