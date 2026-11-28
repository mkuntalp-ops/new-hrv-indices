# MIMIC-IV Waveform × MIMIC-IV Klinik: Keşif Analizi Raporu

> **Küçük sayım bastırma (2026-11-28):** Depo public yapılmadan önce, MIMIC-IV'ten türetilen 1–10 arası hasta, kayıt, olay ve pencere sayıları bu dosyada ve `results/mimic4wdb_explore_*.csv` dosyalarında `<11` olarak gösterildi (`hrv_dynamics.mimic4wdb_analysis.suppress_small_counts`). Hiçbir kestirim değişmedi.

**Tarih:** 2026-11-24
**Plan:** `docs/mimic4wdb_kesif_plani.md` v1.0 (2026-11-24'te onaylandı ve donduruldu)
**Tür:** Keşif amaçlı (uygulanabilirlik) analiz. Doğrulayıcı bir test değildir ve SHHS için önceden kayıtlı protokol v1'i değiştirmez.
**Tablolar:** Tüm tablolar [`docs/mimic4wdb_kesif_raporu_tablolar.md`](mimic4wdb_kesif_raporu_tablolar.md) dosyasında (T1–T7). Bu dosya `results/mimic4wdb_explore_*.csv` dosyalarından otomatik üretiliyor; aşağıdaki sayılar o tablolardan alındı.

---

## 1. Özet

- **Teknik uygulanabilirlik (S1):** Yoğun bakım yatakbaşı EKG'si 249,89 Hz'te güvenilir biçimde işlenebildi.
  - EKG'den hesaplanan kalp hızı ile monitörün kaydettiği kalp hızı neredeyse aynı: birincil kohortta 235 pencerede ortalama fark −0,06 atım/dk, uyum sınırları −2,24 ile +2,12 atım/dk (T2).
  - Bununla birlikte, ilk 24 saatte başlayan kayıtların %23'ü (30/133) en az 2 temiz pencere koşulunu sağlayamadı. Elenenlerin çoğu AF kodlu hastalardı (T1; plan §12).
- **Betimsel (S2):** Birincil kohortta `pfc_rms_multi` medyanı 0,090 (çeyrekler arası 0,059–0,155).
  - Metrik en çok RMSSD ile ilişkili (Spearman ρ = 0,50; %95 GA 0,28–0,69). SDNN (0,33) ve ortalama RR (0,29) ile ilişkisi daha zayıf (T4).
  - Dağılım belirgin biçimde sağa çarpık; bu bilgi plan sonrası yapılan bir tanı kontrolünden geliyor (§4).
- **İlişki (S3):** 79 hasta ve 1 yıl içinde 28 ölüm (T1). Yaş ve cinsiyete göre düzeltilmiş modelde `pfc_rms_multi` için SD başına HR **1,23**:
  - Wald %95 GA **0,95–1,58**: 1'i içeriyor.
  - Bootstrap %95 GA **1,03–3,04**: 1'i içermiyor ve belirgin biçimde asimetrik.
  - İki güven aralığının farklı sonuç vermesi kestirimin kararsız olduğunu gösteriyor. **Bu veri bir ilişkiyi ne kanıtlıyor ne de dışlıyor.**
  - Kestirimin yönü, yani PFC yükseldikçe mortalitenin artması, PhysioNet geliştirme kohortunda gözlenen örüntünün tersine (CHF ve yaşlılarda PFC daha düşüktü).

## 2. Ne çalıştırıldı

| Adım | Komut | Çıktı |
|---|---|---|
| Kayıt listesi (manifest; sonuç bilgisi içermez) | `python -I scripts/build_mimic4wdb_manifest.py --wfdb-root … --mimic-dir … --out data/derived/mimic4wdb/manifest.csv` | `manifest.csv` + `.sha256`, `manifest_flow.csv` |
| Sinyal işleme (sonuç bilgisine bakılmadan) | `python scripts/run_mimic4wdb_explore.py --stage process --workers 8` | `windows/subjects/qc/hr_agreement_windows.csv` + `.sha256`, `process_run.json` |
| Analiz | `python scripts/run_mimic4wdb_explore.py --stage analyze --mimic-dir "/Volumes/KIOXIA/Datasets/mimic 4"` | `results/mimic4wdb_explore_*.csv`, `data/derived/mimic4wdb/analysis_table.csv`, `analysis_run.json`, `analysis_log.txt` |
| Rapor tabloları | `python scripts/make_mimic4wdb_report_tables.py` | `docs/mimic4wdb_kesif_raporu_tablolar.md` |

- Analiz aşaması başlamadan önce dondurulmuş beş girdi dosyasının SHA256 özetlerini doğruladı.
- Bootstrap tekrar sayıları: HR güven aralıkları için 2000, ΔC için 1000.
- Ölüm süresi 0,5 güne ayarlanan hasta yok.
- Landmark anından önce ölen hasta sayısı 11'in altındaydı (küçük sayım bastırıldı); bu hastalar sinyal kalitesi elemesinde zaten çıkmıştı (T1).

## 3. Bulgular

### 3.1 Uygunluk akışı (T1)

133 → 103 (en az 2 pencere) → 103 (landmark anında hayatta) → **79** (AF/flutter ve cihaz kodlu hastalar dışlandıktan sonra) → 79 (eksik verisi olmayanlar).

| Kohort | n | 1 yıl içinde ölüm | 30 gün içinde ölüm | Hastane içi ölüm |
|---|---|---|---|---|
| Birincil | 79 | 28 | 11 | <11 |
| AF ve cihaz dışlaması olmadan | 103 | 39 | 17 | 13 |

### 3.2 Ölçüm kalitesi (T2, T3)

- **Kalp hızı uyumu:** Birincil kohortta 235 pencerede ortalama fark −0,06 atım/dk. Farkın 5 atım/dk'yı aştığı pencere sayısı 11'in altında.
- **Yoğun bakım ve PhysioNet karşılaştırması:**

| Kohort | SDNN medyanı (ms) | `pfc_rms_multi` medyanı |
|---|---|---|
| Yoğun bakım (birincil) | 14,4 | 0,090 |
| PhysioNet CHF | 25,7 | 0,058 |
| PhysioNet NSR | 52,0 | 0,071 |
| PhysioNet Fantasia, yaşlı | 41,5 | 0,117 |
| PhysioNet Fantasia, genç | 79,1 | 0,133 |

  Bu karşılaştırma yalnızca betimseldir. Kayıt koşulları farklı (24 saatlik Holter, istirahat ve yoğun bakım). PhysioNet değerleri tüm pencerelerin medyanından, yoğun bakım değerleri durağan pencerelerden hesaplandı.

### 3.3 İlişki kestirimi (T5)

| Model | `pfc_rms_multi` için SD başına HR | Wald %95 GA | Bootstrap %95 GA | Olay / değişken |
|---|---|---|---|---|
| A (yaş, cinsiyet, PFC) | 1,23 | 0,95–1,58 | 1,03–3,04 | 9,3 |
| B (A + SDNN + ortalama RR) | 1,23 | 0,96–1,58 | 1,04–4,61 | 5,6 |

- 1 SD = 0,102 birim `pfc_rms_multi` (`results/mimic4wdb_explore_cox.csv`, `scale_sd` sütunu).
- Karşılaştırma modelinde SDNN için SD başına HR 0,94 (0,62–1,41).
- Hiçbir bootstrap uyumunda yakınsama sorunu çıkmadı.
- **Orantılı tehlike varsayımı (tanı amaçlı):** Model A ve B'de genel test p değerleri 0,45 ve 0,18. Karşılaştırma modelinde SDNN terimi için p = 0,032; bu, SDNN etkisinin zamanla değişebileceğine işaret ediyor. Bu p değerleri tanı amaçlıdır, karşılaştırma testi değildir.

### 3.4 Ayırt etme gücü (T6)

İç içe 5 katlı çapraz doğrulama, eşleştirilmiş bootstrap ile:

| Karşılaştırma | ΔC | %95 GA |
|---|---|---|
| Yaş + cinsiyet → + PFC | +0,068 | 0,001–0,132 |
| Yaş + cinsiyet + SDNN + ortalama RR → + PFC | +0,080 | 0,010–0,150 |

Bu ΔC değerleri **iyimser okunmamalı**:
- **Zayıf temel modeller:** Temel modellerin C değerleri 0,53 ve 0,50; yani bu küçük örnekte çapraz doğrulamada neredeyse hiç ayırt edemiyorlar. ΔC'nin büyük kısmı bu zayıf temelden geliyor.
- **Eksik belirsizlik:** Eşleştirilmiş bootstrap modelin yeniden uyumlanmasından gelen belirsizliği içermiyor (`evaluate_nested_cv_cox` belgesi). Gerçek belirsizlik raporlanandan daha geniş.
- **Az olay:** Toplam yalnızca 28 olay var.

### 3.5 Duyarlılık analizleri (T7)

Tüm duyarlılık analizlerinde HR yaklaşık 1,1–1,2 ve Wald güven aralığı 1'i içeriyor:

| Analiz | n / olay | HR | Wald %95 GA |
|---|---|---|---|
| 1. AF ve cihaz dışlaması olmadan, model A | 103 / 39 | 1,21 | 0,95–1,53 |
| 2. 30 günlük mortalite, model A | 79 / 11 | 1,12 | 0,70–1,79 |
| 3. Kayıt yoğun bakımın ilk 6 saatinde başlıyor, model A | 68 / 25 | 1,20 | 0,91–1,58 |

3. analiz için önceden belirlenmiş koşul (n ≥ 60 ve en az 15 olay) sağlandığı için çalıştırıldı.

## 4. Plan sonrası tanı kontrolleri

Bu kontroller planda yoktu. Bootstrap ile Wald güven aralıklarının uyuşmaması üzerine yapıldı; yalnızca toplu sonuçlar incelendi.

- **Çarpıklık:** `pfc_rms_multi` dağılımının çarpıklığı 2,82, en büyük değer 0,631. RMSSD'nin çarpıklığı 3,03, SDNN'nin 1,41.
  - Q3 + 3 × IQR sınırının üstünde 11'den az hasta var; bunlardaki ölüm sayısı da 11'in altında (küçük sayımlar bastırıldı).
  - Çarpık bir değişkenin ham ölçekte SD başına HR'ı birkaç uç değere duyarlıdır. Bootstrap aralığının üst sınırının çok yüksek çıkması (3,04 ve 4,61) bununla tutarlı.
- **Bağımsız hesaplama:** Model A'nın katsayıları, Newton–Raphson'dan bağımsız bir yolla (L-BFGS, `fit_cox_ridge`, α = 0) yeniden hesaplandı ve aynı HR değerleri elde edildi: 1,392 / 1,276 / 1,227. Bu bir hesaplama kontrolüdür, bağımsız bir hakem değerlendirmesi değildir.
- **Analiz değişmedi:** Örneğin log dönüşümü ya da uç değer kırpma gibi hiçbir değişiklik uygulanmadı. Böyle bir analiz yapılacaksa, plan sonrası ve bu veriden etkilenmiş olarak açıkça etiketlenmesi gerekir.

## 5. Yorum ve sınırlamalar

- **Kanıt düzeyi:** Bu sonuç doğrulayıcı değildir.
  - Örneklem küçük (79 hasta, 28 olay) ve tek bir merkezden geliyor.
  - Hastalık ağırlığına göre düzeltme yapılamadı, çünkü SOFA gibi skorlar için gereken `labevents` tablosu yok.
  - Wald ve bootstrap güven aralıkları uyuşmuyor.
- **Ters yön ve olası açıklama:** Bu yalnızca bir hipotezdir, test edilmedi. `pfc_rms_multi` en güçlü RMSSD ile ilişkili. Yoğun bakımda yüksek kısa dönem değişkenlik vagal tonusu değil, düzensiz ritmi, ektopik atımları ya da kalp hızı parçalanmasını yansıtabilir. Bu da PFC'nin bu ortamda farklı bir şey ölçtüğü anlamına gelebilir.
- **AF ve kalite elemesi:** AF kodu taburculuk tanılarından alındığı için yatış sırasında yeni başlayan AF'yi de kapsıyor. Ayrıca kalite elemesi düzensiz ritmi zaten sistematik olarak dışarıda bırakıyor (plan §12). Bu nedenle "dışlamasız" duyarlılık analizi de tam bir AF dahil analiz değildir.
- **Sonuç verisi:**
  - MIMIC-IV hastane dışı ölümleri, taburculuktan sonraki 1 yıla kadar eyalet ölüm kayıtlarıyla yakalıyor; bu eşleştirmenin ne kadar eksiksiz olduğunu doğrulayamadım.
  - Ölüm tarihi gün çözünürlüğünde; hastane içi ölümlerde saat bilgisi var.
- **Değerlendirme maruziyeti:** Bu analizin sonuçları artık görüldü.
  - SHHS protokol v1'de bu sonuçlara dayanarak hiçbir değişiklik yapılmadı.
  - İleride `pfc_rms_multi` için dönüşüm ya da yorum değişikliği önerilirse, bu öneri MIMIC sonuçlarından etkilenmiş sayılmalı ve açıkça bildirilmelidir.
- **Veri koruma:** Claude'un bağlamına yalnızca toplu tablolar ve sayılar girdi. Hasta düzeyindeki tablolar (`data/derived/mimic4wdb/analysis_table.csv` vb.) kimlik doğrulamalı veri sayılır ve paylaşılmamalıdır.

## 6. Doğrulama

- **Testler:** `pytest -q` → 40/40 geçti. Analizle ilgili yeni testler:
  - `tests/test_cox_wald.py`: Bilgi matrisinin sayısal türevle karşılaştırılması, Wald standart hatalarının kalibrasyonu, ayrışmanın tespiti, orantısız tehlikenin yakalanması.
  - `tests/test_mimic4wdb_analysis.py`: El ile hesaplanmış sonuç durumları, akış tutarlılığı, sentetik sinyalin geri kazanılması, erken kayıt alt kümesinde n ve olay eşiği.
- **Uçtan uca deneme:** Analiz aşamasının tamamı sentetik dosyalarla geçici bir dizinde çalıştırıldı. Var olan çıktıların üzerine yazmayı reddettiği görüldü.
- **Çalıştırılmayanlar:** Bağımsız bir istatistiksel inceleme ve gerçek veride sinyal düzeyinde görsel kontrol (örneğin EKG çizimlerine bakmak) yapılmadı.
