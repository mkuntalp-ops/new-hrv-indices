# MIMIC-IV Waveform × MIMIC-IV Klinik: Keşif (Uygulanabilirlik) Analiz Planı

> **Küçük sayım bastırma (2026-11-28):** Depo public yapılmadan önce, MIMIC-IV'ten türetilen 1–10 arası hasta, kayıt, olay ve pencere sayıları bu dosyanın uygulama kayıtlarında `<11` olarak gösterildi (`hrv_dynamics.mimic4wdb_analysis.suppress_small_counts`). Hiçbir kestirim değişmedi.

**Sürüm:** v1.0 — ONAYLANDI ve donduruldu (2026-11-24)
**Tarih:** 2026-11-24
**Durum:** Araştırmacı §11'deki K1–K6 kararlarını önerildiği gibi onayladı (2026-11-24). Bu tarihten sonraki her değişiklik, gerekçesiyle birlikte §12'deki sürüm notlarına yazılacak. Sinyal işleme (§10 adım 3) ve analiz (adım 4) ayrı ayrı onay gerektirir.

---

## 1. Amaç ve iddia düzeyi

Bu çalışma **keşif amaçlıdır** ve doğrulayıcı (confirmatory) bir analiz değildir. Önceden kayıtlı protokol v1'in (SHHS, `docs/metodolojik_duzeltmeler_raporu.md` §10–13) yerini almaz ve onu değiştirmez.

Yanıtlanacak sorular:

| No | Soru | Tür |
|---|---|---|
| S1 | Yoğun bakım yatakbaşı monitöründen alınan 250 Hz EKG'den 15 dakikalık temiz pencereler ve projenin metrikleri güvenilir biçimde elde edilebiliyor mu? | Teknik uygulanabilirlik |
| S2 | `pfc_rms_multi` yoğun bakım hastalarında nasıl dağılıyor ve geleneksel HRV ölçüleriyle (SDNN, RMSSD, ortalama RR) ne kadar örtüşüyor? | Betimsel |
| S3 | `pfc_rms_multi` ile 1 yıllık mortalite arasındaki yaş ve cinsiyete göre düzeltilmiş ilişkinin yönü ve büyüklüğü nedir? Belirsizlik ne kadar geniş? | Keşif amaçlı kestirim |

**Bu çalışma ne söyleyemez:** Olay sayısı az olduğu için (§3) S3'ün sonucu bir metriğin prognostik değerini ne kanıtlayabilir ne de çürütebilir. Raporlarda "anlamlı", "kanıtlandı" ya da "üstün" gibi ifadeler kullanılmayacak; yalnızca nokta kestirimleri ve güven aralıkları verilecek.

**SHHS'in dokunulmazlığı:** Bu analizin sonuçları protokol v1'deki metrik, pencere, gecikme ve model seçimlerini değiştirmek için kullanılmayacak. Böyle bir değişiklik ileride gündeme gelirse MIMIC sonuçlarından etkilendiği açıkça bildirilecek ve SHHS analizi o haliyle "önceden kayıtlı" olarak sunulmayacak.

## 2. Veri ve sürümler

| Kaynak | Sürüm | Konum | Bütünlük |
|---|---|---|---|
| MIMIC-IV Waveform Database (`mimic4wdb`) | 0.1.0 (açık erişim) | `/Volumes/KIOXIA/Datasets/mimic4wdb/0.1.0` | 14.613/14.613 dosya SHA256SUMS ile eşleşti (2026-11-24, `scripts/verify_physionet_sha256.py`) |
| MIMIC-IV klinik (hosp, icu) | 3.1 (kimlik doğrulamalı erişim) | `/Volumes/KIOXIA/Datasets/mimic 4` | Mevcut 29 dosyanın hepsi SHA256SUMS ile eşleşti. `labevents`, `provider` ve `datetimeevents` eksik; bu planda kullanılmıyorlar. |

Kullanılacak tablolar: `hosp/patients` (anchor_age, gender, dod), `hosp/admissions` (hospital_expire_flag, deathtime), `icu/icustays` (intime, outtime), `hosp/diagnoses_icd` (dışlama kodları).

**Sonuç verisinin kapsamı:** Yerel CHANGELOG'a göre (v3.0) MIMIC-IV, hastane dışı ölümleri hastane ya da acil servisten taburculuktan sonraki 1 yıla kadar `dod` alanında tutuyor. Yoğun bakıma girişten sonraki 1 yıllık izlem taburculuktan sonraki 1 yılın içinde kaldığından, bu sonlanım için izlem eksiksiz kabul edilmiştir. Tek bilinmeyen, eyalet ölüm kayıtlarıyla yapılan eşleştirmenin ne kadar eksiksiz olduğudur.

## 3. Plan öncesi görülen bilgiler (değerlendirme maruziyeti)

Plan yazılmadan önce yalnızca aşağıdaki bilgilere bakıldı. Hiçbir EKG sinyalinden metrik hesaplanmadı ve sonuçlanım metriğe göre hiç incelenmedi.

- **Kayıt başlıkları:** 200 kayıt, 198 hasta. EKG derivasyonu II, 198 kayıtta 249,89 Hz örnekleme hızıyla mevcut. Kayıt süresinin medyanı 27,9 saat (çeyrekler arası 10,6–60,1 saat).
- **Bağlantı:** 200 kaydın tümünün başlığında hadm_id var. Bunlardan 172'sinin (170 hasta) hadm_id'si MIMIC-IV 3.1 `admissions` tablosunda bulunuyor ve bu 172 kaydın hepsi aynı yatıştaki bir yoğun bakım dönemiyle örtüşüyor.
- **Zamanlama:** Kayıt başlangıcı, yoğun bakıma girişten medyan 1,4 saat sonra (çeyrekler arası 0,1–17,3 saat). 135 kayıt girişten sonraki ilk 24 saat içinde başlıyor; hasta başına bir kayıt alındığında bu sayı 133.
- **Olay sayıları** (hasta başına en erken kayıt; landmark, AF ve sinyal kalitesi dışlamalarından önce):

| Küme | n | Hastane içi ölüm | 30 gün içinde ölüm | 1 yıl içinde ölüm |
|---|---|---|---|---|
| Bağlanan tüm hastalar | 170 | 21 | 27 | 57 |
| Kayıt girişten ≤24 saat sonra başlıyor | 133 | 14 | 21 | 46 |

  Ölüm süreleri yoğun bakım giriş tarihinden itibaren hesaplanmıştır; kaynak `scripts/mimic4wdb_feasibility_counts.py`.

- **Teknik okuma testi:** Tek bir kayıttan 10 dakikalık EKG II, `wfdb` 5.0.0 ile okundu. Varsayılan ayarla (`smooth_frames=True`) sinyalin çerçeve hızına, yani **62,47 Hz'e indirgendiği** görüldü. 249,89 Hz'lik özgün sinyal yalnızca `smooth_frames=False` ile alınabiliyor (§6.1).

**Neden olay sayılarına bakıldı:** Bu sayılar analizin uygulanabilir olup olmadığını ve modelin kaç değişken taşıyabileceğini belirlemek için gerekliydi. Hiçbir metrikle birlikte incelenmedi.

## 4. Popülasyon ve uygunluk

Bağımsız birim hastadır ve her hasta analize tek bir kayıtla girer. Uygunluk adımları aşağıdaki sırayla uygulanacak ve her adımda kalan n ile olay sayısı raporlanacak:

1. Kaydın hadm_id'si MIMIC-IV 3.1 `admissions` tablosunda bulunuyor.
2. Kayıt aynı yatıştaki bir yoğun bakım dönemiyle örtüşüyor. Birden fazla dönem varsa kayıtla örtüşen en erken dönem alınır; hastanın birden fazla kaydı varsa en erken kayıt seçilir.
3. **Landmark:** Kayıt, yoğun bakıma girişten sonraki 24 saat içinde başlıyor ve hasta girişten 24 saat sonra hâlâ hayatta. Landmark anı `intime + 24 saat` olarak tanımlanır. Bu kural, ölçüm sırasında hastanın hayatta kalmasının sonucu yapay olarak iyi göstermesini (immortal time bias) önler.
4. **Ritim ve cihaz dışlamaları** (o yatışın `diagnoses_icd` kayıtlarına göre):
   - Atriyal fibrilasyon / flutter: ICD-9 `42731`, `42732`; ICD-10 `I48` ile başlayan tüm kodlar.
   - Kalp pili veya implante defibrilatör: ICD-9 `V4501`, `V4502`; ICD-10 `Z950`, `Z95810`.
   - Kod tanımları yerel `d_icd_diagnoses` tablosundan 2026-11-24'te doğrulandı.
   - *Sınırlama:* Taburculukta girilen bu kodlar, yatış sırasında yeni başlayan AF'yi de kapsar. Dışlama bu yüzden aşırı kapsayıcıdır ve sonuçlanımla ilişkili olabilir. Duyarlılık analizi olarak AF dışlanmadan da sonuç verilecek (§7.4).
5. **Sinyal kalitesi:** Landmark öncesindeki ilk 24 saatte, en az 2 temiz 15 dakikalık EKG II penceresi bulunuyor (§6). Bu adım sonuçlanımdan habersiz uygulanır (§8).

## 5. Sonlanımlar

- **Birincil keşif sonlanımı:** Landmark anından itibaren 365 gün içinde herhangi bir nedenle ölüm.
  - **Olay zamanı:** Gün çözünürlüğünde `dod − landmark tarihi`. Hastane içi ölümde `deathtime` varsa saat bilgisiyle hesaplanır. Sıfır ya da negatif çıkan süreler 0,5 güne ayarlanır.
  - **Sansürleme:** Ölmeyen hastalar 365. günde sansürlenir. MIMIC-IV hastane dışı ölümü taburculuktan sonraki 1 yıla kadar kaydettiği için yalnızca yönetimsel sansürleme vardır.
- **İkincil sonlanım:** 30 gün içinde ölüm. Olay sayısı az olduğu için yalnızca betimsel raporlanır.
- **Yalnızca betimsel:** Hastane içi ölüm (`hospital_expire_flag`). Bu sonlanım için model kurulmaz.

## 6. Sinyal işleme

Parametreler PhysioNet geliştirme aşamasından ve protokol v1'den aynen alınır; **bu veride hiçbir parametre ayarlanmaz.**

### 6.1 Okuma (zorunlu kod değişikliği)

- Mevcut `process_wfdb_cohort` (`src/hrv_dynamics/cohorts.py`) kayıtları `wfdb.rdsamp` ile varsayılan ayarlarda okuyor. mimic4wdb çok frekanslı bir veri seti: çerçeve hızı 62,47 Hz, EKG çerçeve başına 4 örnek. Bu ayarla EKG **62,47 Hz'e ortalanıyor** ve R tepe zamanlaması bozuluyor. Sinyal `wfdb.rdrecord(..., smooth_frames=False)` ile okunmalı ve EKG II'nin gerçek hızı (`fs × samps_per_frame` ≈ 249,89 Hz) kullanılmalı.
- **Derivasyon:** Yalnızca EKG II kullanılır. Bir pencere sırasında II yoksa ya da veri boşluğu (NaN) varsa o pencere reddedilir; başka bir derivasyona geçilmez.
- **Testler:**
  - Bilinen RR dizisinden üretilmiş çok frekanslı sentetik bir WFDB kaydıyla, okuma ve R tepe zamanlamasının 249,89 Hz'te doğru çalıştığı birim testiyle doğrulanacak.
  - Tam sayı olmayan örnekleme hızı da test kapsamında olacak.

### 6.2 Pencere ve kalite

- **Kayıt aralığı:** Yoğun bakıma giriş anından landmark anına kadar (en fazla 24 saat), kaydın bu aralıkla örtüşen kısmı.
- **Pencere ve kalite eşikleri:** 900 saniye, artefakt oranı ≤%5, en az 550 atım (mevcut varsayılanlar). R tepeleri parabolik alt-örnek düzeltmesiyle bulunur.
- **Pencere seçimi:** Uyku evresi bilgisi olmadığından sürüklenmeye göre durağan pencere seçimi kullanılır (`rank_by="drift"`, `top_k=3`). En az 2 pencere gerekir; yedek yöntem yoktur.
- **Hasta düzeyi özet:** Seçilen pencerelerdeki metriklerin medyanı (mevcut uygulama).

### 6.3 Metrikler

- **Odak metrik:** `pfc_rms_multi`.
- **Karşılaştırma ölçüleri:** `mean_rr`, `sdnn`, `rmssd`.
- **Yalnızca betimsel:** M1 doğrusal olmayan seti ve `sf_lf`. `lhpac_robust_mi` önceden belirlenen sentetik ölçütlerin 4'ünü geçemediği için (rapor §8) yalnızca betimsel raporlanır ve hiçbir modele girmez.

### 6.4 Teknik doğrulama

Her pencerede, EKG'den türetilen ortalama kalp hızı, monitörün kaydettiği kalp hızıyla (kaydın sayısal verileri, `*n.csv.gz`) karşılaştırılacak. Sonuç Bland–Altman ortalama farkı ve uyum sınırlarıyla raporlanır. Bu karşılaştırma R tepe tespiti için bir mantık kontrolüdür ve dışlama ölçütü olarak kullanılmaz.

## 7. Analiz

Olay sayısı yaklaşık 30–45 olarak bekleniyor (yalnızca tahmin; §3'teki 46 olay landmark, AF ve kalite dışlamalarından önce sayıldı). Bu nedenle protokol v1'in M0–M3 model hiyerarşisi (12'den fazla değişken) burada **kurulmaz**; olay başına değişken sayısı bunu kaldırmaz.

### 7.1 S1 — Teknik verim

- Uygunluk akış tablosu.
- Pencere verimi (hasta başına temiz pencere sayısı, artefakt oranı).
- §6.4'teki kalp hızı uyumu.

### 7.2 S2 — Betimsel

- Metrik dağılımları; PhysioNet geliştirme kohortuyla yan yana verilir.
- `pfc_rms_multi` ile `sdnn`, `rmssd`, `mean_rr` ve yaş arasındaki Spearman korelasyonları, hasta düzeyinde bootstrap ile %95 GA.

### 7.3 S3 — İlişki kestirimi

Cox modelleri, Breslow bağ çözümü, cezasız; değişkenler standartlaştırılır, ilişki SD başına HR olarak raporlanır.

| Model | Değişkenler |
|---|---|
| A | yaş, cinsiyet, `pfc_rms_multi` |
| B | yaş, cinsiyet, `pfc_rms_multi`, `sdnn`, `mean_rr` |
| Karşılaştırma | yaş, cinsiyet, `sdnn` |

- `pfc_rms_multi` için SD başına HR raporlanır: Wald %95 GA ile birlikte 2000 tekrarlı hasta düzeyinde bootstrap persentil %95 GA. Orantılı tehlike varsayımı Schoenfeld artıklarıyla kontrol edilir ve rapora yazılır.
- **Ayırt etme gücü (ikincil):** `evaluate_nested_cv_cox`, 5 kat ve iç CVPL ile çalıştırılır. Karşılaştırmalar: {yaş, cinsiyet} → {+`pfc_rms_multi`}, ve {yaş, cinsiyet, `sdnn`, `mean_rr`} → {+`pfc_rms_multi`}. ΔC eşleştirilmiş bootstrap %95 GA ile verilir.
- Hiçbir karşılaştırma doğrulayıcı test değildir, çoklu karşılaştırma düzeltmesi yapılmaz ve p değerleri raporlanmaz.

### 7.4 Duyarlılık analizleri (önceden belirlenmiş)

1. AF ve cihaz dışlaması olmadan.
2. Sonlanım olarak 30 günlük mortalite (yalnızca model A).
3. Yalnızca yoğun bakıma girişten sonraki ilk 6 saatte başlayan kayıtlarla. Ayrıca sonuç vermek için n ≥ 60 ve en az 15 olay gerekir; bu koşul sağlanmazsa yalnızca n bildirilir.

## 8. Veri sızıntısı, maruziyet ve veri koruma

- **Sonuçlanımdan habersiz işleme:**
  - Sinyal işleme ve kalite tablosu sonuç verisi birleştirilmeden önce tamamlanır.
  - Tablo `data/derived/mimic4wdb/` altına yazılır ve SHA256 özeti kaydedilir.
  - Sonuç verisi yalnızca bundan sonra birleştirilir.
  - Kalite tablosu birleştirmeden sonra değiştirilmez.
- **Ayar yasağı:** Pencere uzunluğu, gecikmeler, eşikler, metrik seti ve model seti bu veride değiştirilmez. Bir hata bulunup düzeltilirse düzeltme §12'ye yazılır ve sonuçlar "plan sonrası düzeltme" olarak işaretlenir.
- **Kimlik doğrulamalı veri ve çevrimiçi servisler:** PhysioNet'in 2025-09-24 tarihli duyurusuna göre kimlik doğrulamalı veri kullanım anlaşması (DUA), MIMIC verisinin API'ler ve çevrimiçi platformlar dahil üçüncü taraflarla paylaşılmasını yasaklıyor. Bulut hizmetleri için sıfır veri saklama, eğitimde kullanmama ve insan incelemesi yapılmaması şartı arıyor. Bu nedenle:
  - Claude'un (çevrimiçi bir servis) bağlamına yalnızca **toplu** çıktılar girer: sayılar, özet istatistikler, model katsayıları.
  - Satır düzeyinde MIMIC-IV klinik verisi (tek bir satır bile) ekrana basılmaz ve Claude'a okutulmaz. Betikler bu kurala göre yazılır.
  - Hesabın bu şartları karşılayıp karşılamadığını Claude doğrulayamaz; doğrulamak araştırmacının sorumluluğundadır.
  - *Bildirim:* 2026-11-23'te dosya incelemesi sırasında `chartevents` dosyasının başlığıyla birlikte ilk veri satırı (bir kilo ölçümü) yanlışlıkla Claude'un çıktısına girdi.
  - `mimic4wdb` açık erişimlidir; ancak MIMIC-IV klinik verisiyle birleştirilmiş her tablo kimlik doğrulamalı veri sayılır.
- **Dosya konumu:** Hasta düzeyindeki tablolar `data/derived/mimic4wdb/` altında kalır ve paylaşılmaz. `results/` altına yalnızca toplu tablolar yazılır.

## 9. Çıktılar

| Dosya | İçerik |
|---|---|
| `data/derived/mimic4wdb/manifest.csv` | Kayıt yolu, hadm_id, stay_id, pencere aralığı (sonuçlanım içermez) |
| `data/derived/mimic4wdb/windows.csv`, `subjects.csv`, `qc.csv` + `.sha256` | Sonuçlanımdan habersiz işleme çıktıları |
| `results/mimic4wdb_explore_flow.csv` | Uygunluk akışı (n, olay) |
| `results/mimic4wdb_explore_hr_agreement.csv` | Kalp hızı uyumu |
| `results/mimic4wdb_explore_descriptives.csv`, `_correlations.csv` | S2 |
| `results/mimic4wdb_explore_cox.csv`, `_delta_c.csv`, `_sensitivity.csv` | S3 ve duyarlılık |
| `docs/mimic4wdb_kesif_raporu.md` | Türkçe rapor; tüm sayılar yukarıdaki CSV'lerden üretilir |

## 10. Uygulama adımları (onaydan sonra)

1. **Okuma:** `cohorts.py` içine çok frekanslı WFDB okuma desteği (`smooth_frames=False`, kanal bazında örnekleme hızı) ve sentetik birim testleri. Mevcut MIMIC-III ve PhysioNet akışlarının davranışı değişmez; mevcut testler yeniden çalıştırılır.
2. **Manifest:** `scripts/build_mimic4wdb_manifest.py` — §4'teki 1–4. adımlar ve ICU penceresi; çıktısında sonuçlanım yer almaz.
3. **İşleme:** `scripts/run_mimic4wdb_explore.py --stage process` — sinyal işleme ve SHA256 kaydı.
4. **Analiz:** `scripts/run_mimic4wdb_explore.py --stage analyze` — sonuçlanım birleştirme ve §7.
5. **Rapor:** Kısıtlarıyla birlikte rapor yazımı.

Her adımdan sonra çalıştırılan komutlar ve sonuçları rapora kaydedilir. 3. ve 4. adımlar ayrı ayrı onay gerektirir.

## 11. Araştırmacının onaylaması gereken kararlar

| No | Karar | Önerilen |
|---|---|---|
| K1 | Birincil sonlanım | 1 yıllık tüm nedenli mortalite, landmark = yoğun bakıma giriş + 24 saat |
| K2 | Ölçüm aralığı | Yoğun bakımın ilk 24 saati, en az 2 durağan pencere |
| K3 | Dışlamalar | Yatışta ICD ile AF/flutter, kalp pili veya implante defibrilatör; duyarlılık analizinde dışlama yok |
| K4 | Kovaryatlar | Yalnızca yaş ve cinsiyet (olay sayısı nedeniyle); ağırlık skorları (SOFA vb.) `labevents` olmadığı için yok |
| K5 | Derivasyon | Yalnızca EKG II |
| K6 | Veri koruma kuralı | §8 (Claude'a yalnızca toplu çıktı) |

## 12. Sürüm notları

- **v0.1 (2026-11-24):** İlk taslak.
- **v1.0 (2026-11-24):** K1–K6 önerildiği gibi onaylandı; plan donduruldu. Bu aşamada henüz hiçbir sinyal işlenmedi.
- **v1.0 uygulama notları (2026-11-24, §10 adım 1–2). Ölçütler değişmedi; yalnızca uygulandıkları aşama netleştirildi:**
  - **Hayatta olma koşulu:** §4 adım 3'teki "landmark anında hayatta" koşulu ölüm tarihini gerektiriyor. Bu yüzden kör sinyal işlemeden sonra, analiz aşamasında uygulanacak. Kayıt listesi (manifest) hiçbir sonuç sütunu içermiyor; betik bunu kendisi kontrol ediyor.
  - **AF ve cihaz dışlamaları:** §4 adım 4'teki dışlamalar kayıt listesinde silinmiyor, işaretleniyor (`excl_af`, `excl_device`). Böylece §7.4'teki "dışlamasız" duyarlılık analizi aynı işlenmiş sinyalleri kullanabilecek; birincil analizde işaretli hastalar dışlanacak.
  - **Yaş:** `anchor_age + (yoğun bakıma giriş yılı − anchor_year)` olarak, yoğun bakıma giriş anındaki yaş şeklinde hesaplanıyor.
  - **Okuma kodu (adım 1):** `read_wfdb_channel_native` ve `load_wfdb_ecg_rr_runs` (`preprocessing.py`) ile `process_wfdb_cohort(wfdb_reader="multifreq")` eklendi. Sinyal yerel örnekleme hızında okunuyor ve boşluklardan bölünüyor, böylece hiçbir pencere bir boşluğu kapsamıyor. Varsayılan `rdsamp` yolunun davranışı değişmedi; sentetik bir kayıtta pencere başlangıçları ve sıra numaraları eski mantıkla birebir karşılaştırıldı. Testler `tests/test_mimic4wdb_reader.py` dosyasında; tüm paket 32/32 geçti.
  - **Kayıt listesi (adım 2):** `scripts/build_mimic4wdb_manifest.py` → `data/derived/mimic4wdb/manifest.csv` (+ `.sha256` ve `manifest_flow.csv`). Akış: 200 kayıt / 198 hasta → 172 / 170 → 170 / 170 → 133 / 133.
  - **Uygunluk uyarısı:** 133 hastanın 42'sinde (%32) AF/flutter, 11'den azında kalp pili veya implante defibrilatör kodu var. İşaretsiz hasta sayısı 90; bu sayı landmark ve kalite elemelerinden önce. Birincil analizin olay sayısı §7'deki 30–45 tahmininin altında kalabilir. Bu durum plana göre ele alınacak: sonuçlar güven aralıklarıyla raporlanacak ve kapsam genişletilmeyecek.
- **Adım 3 — kör sinyal işleme (2026-11-24, araştırmacı onayıyla).** Sonuç verisi okunmadı.
  - **Komut:** `python scripts/run_mimic4wdb_explore.py --stage process --workers 8`
  - **Çıktılar:** `data/derived/mimic4wdb/{windows,subjects,qc,hr_agreement_windows}.csv`, her biri için `.sha256` özeti, `process_run.json` (parametreler, sürümler, özetler) ve `process_log.txt`. Süre 4,6 dakika.
  - **Örnekleme hızı:** 133 kaydın tamamı 249,89 Hz'te okundu.
  - **Seçilen pencere sayısı:** En az 2 pencere koşulunu **103/133** kayıt sağladı (kayıt başına pencere dağılımı, küçük sayımlardan geri hesaplanabildiği için gösterilmiyor).
  - **Kalite elemesi ve AF:** Elenen 30 kaydın 19'u AF işaretli. AF işaretlilerin 19/42'si (%45) elenirken işaretsizlerin 11/90'ı (%12) elendi. Bu fark, düzensiz ritmin %5 artefakt eşiğine takılmasıyla tutarlı; bu yorum doğrulanmadı. Bunun sonucunda §7.4'teki "dışlamasız" duyarlılık analizi de AF hastalarının bir kısmını kalite elemesi yoluyla kaybediyor; raporda belirtilecek.
  - **Birincil analize aday hastalar:** 79 (en az 2 pencere, AF ve cihaz işareti yok). Landmark anında hayatta olma koşulu henüz uygulanmadı.
  - **EKG–monitör kalp hızı uyumu (§6.4), 306 pencere:** Ortalama fark +0,11 atım/dk, uyum sınırları −4,07 ile +4,30 atım/dk. Farkın 5 atım/dk'yı aştığı pencere sayısı 11'in altında.
  - **Metrik değerleri:** Pencere metriklerinde NaN yok. En yüksek artefakt oranı 0,049 (eşik 0,05).
  - **Uyarılar:** `wfdb.processing` düz (sabit) sinyal parçalarında sıfıra bölme `RuntimeWarning` uyarısı verdi. Bu uyarılar R tepe tespitinin normalizasyon adımından geliyor. Bastırılmadı ve günlükte duruyor.
  - **Kod değişikliği:** `process_wfdb_cohort` fonksiyonuna `rng_index_offset` parametresi (hastalar tek tek işlendiğinde de tek seferlik çalıştırmadaki tohumlar korunsun diye) ve pencere `end_sec` sütunu eklendi. Testler 32/32 geçti.
- **Adım 4 — analiz (2026-11-24, araştırmacı onayıyla).**
  - **Komut:** `python scripts/run_mimic4wdb_explore.py --stage analyze --mimic-dir "/Volumes/KIOXIA/Datasets/mimic 4"`
  - **Sonuçlar:** `docs/mimic4wdb_kesif_raporu.md` (tablolar: `docs/mimic4wdb_kesif_raporu_tablolar.md`).
  - **Uygulamada netleştirilen noktalar.** Plan bu konularda açık değildi; ölçütler değişmedi:
    1. `female` standartlaştırılmadı ve 0/1 olarak girdi (HR: kadın/erkek). Sürekli değişkenler kohortun SD'siyle standartlaştırıldı; bootstrap'ta da aynı ölçek kullanıldı.
    2. Duyarlılık 1 ve 3'te A, B ve karşılaştırma modellerinin üçü de çalıştırıldı. Duyarlılık 2'de, §7.4'e uygun olarak yalnızca model A çalıştırıldı.
    3. `evaluate_nested_cv_cox` çıktısındaki `delta_c_p` sütunu sonuç dosyasından çıkarıldı (§7.3: p değeri raporlanmaz). Schoenfeld p değerleri yalnızca tanı amaçlı olduğu için tabloda kaldı.
    4. Hayatta olma kuralı: Hastane içi `deathtime` varsa `deathtime > landmark`; yoksa `dod` tarihi ≥ landmark tarihi. Hiçbir ölüm süresi 0,5 güne ayarlanmadı.
    5. PhysioNet karşılaştırması mevcut özet dosyalardan yapıldı. `pfc_rms_multi` için `Step3_All12_Median` görünümünün medyanları kullanıldı; SDNN, RMSSD ve ortalama RR `physionet_subject_features.csv`'den alındı.
  - **Plan sonrası tanı kontrolleri:** Raporun §4 bölümünde (çarpıklık, uç değerler, bağımsız katsayı kontrolü). Analiz değiştirilmedi.
  - **Yeni kod:**
    - `survival.py`: `cox_breslow_terms`, `fit_cox_wald`, `schoenfeld_ph_test`.
    - `src/hrv_dynamics/mimic4wdb_analysis.py`.
    - `scripts/make_mimic4wdb_report_tables.py`.
    - Testler `tests/test_cox_wald.py` ve `tests/test_mimic4wdb_analysis.py`; tüm paket 40/40 geçti.
