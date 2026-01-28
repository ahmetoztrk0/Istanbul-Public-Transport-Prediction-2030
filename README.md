# İstanbul Toplu Taşıma: Kredi Kartı Kullanım Analizi ve 2030 Projeksiyonu

Bu proje, İstanbul toplu taşıma ekosistemindeki ödeme yöntemlerinin dijital dönüşümünü analiz etmektedir. **İBB Açık Veri Portalı**'ndan alınan resmi veri setlerini kullanarak, kredi kartı kullanım oranının 2030 yılına kadar olan eğilimini doğrusal olmayan bir regresyon modeli ile öngörmeyi amaçlamaktadır.

## Proje Özeti
* **Veri Kaynağı:** İBB Toplu Ulaşım Geçiş Verileri (2023-2025)(https://data.ibb.gov.tr/dataset/toplu-ulasimda-istanbul-kart-harici-gecis-verisi).
* **Hedef:** Toplu taşıma ekosisteminde kredi kartı kullanımının doygunluk noktasını (saturation point) belirlemek.
* **Yöntem:** Doğrusal regresyon modelinin gerçekçi olmayan sonuçlar vermesi (%100 sınırını aşması) nedeniyle, pazar olgunluğunu hesaba katan **Lojistik Büyüme Modeli (S-Eğrisi)** uygulanmıştır.

## Kullanılan Teknolojiler ve Yetkinlikler
* **İstatistik:** Zaman serisi toplulaştırma, Doğrusal olmayan eğri uydurma (Curve fitting), Trend analizi.
* **Teknoloji:** Python (Pandas, NumPy, SciPy, Matplotlib, Seaborn), Spyder IDE.

## Metodoloji ve Bulgular
1.  **Veri Temizleme:** 2023-2025 yıllarını kapsayan ham işlem verileri birleştirildi, eksik veriler yönetildi ve zaman bazlı özellikler standartlaştırıldı.
2.  **Modelleme:** Teknolojik adaptasyon süreçlerine en uygun model olan lojistik büyüme modeli kullanıldı:
    $$P(t) = \frac{L}{1 + e^{-k(t-t_0)}}$$
3.  **Analiz:** Veriler, kredi kartı kullanım oranının %60 seviyesinde bir "plato" oluşturduğunu göstermektedir. Bu durum, adaptasyon hızının İstanbul ekosisteminde olgunluk aşamasına ulaştığına işaret eder.
4.  **2030 Projeksiyonu:** Model, 2030 yılı için yaklaşık **%60.66**'lık bir doygunluk noktası öngörmektedir. Bu sonuç, öğrenci veya indirimli kart kullanıcıları gibi kemik bir kitlenir geleneksel İstanbulkart tercihini koruyacağını kanıtlamaktadır.

## Dosya Yapısı
* `data/`: İşlenmiş ve saf veri setlerini içerir.
* `scripts/`: Veri temizleme ve modelleme için hazırlanan Python blokları.
* `images/`: Trend analizleri ve tahmin grafiklerinin görselleştirmeleri.

---

### Yazar Hakkında
* Bu proje, veri analizi ve veri mühendisliği alanındaki yetkinliklerimi sergilemek amacıyla hazırlanmıştır. 
* Yıldız Teknik Üniversitesi İstatistik Bölümü 3. sınıf öğrencisiyim. 
* İstatistiksel yöntemleri gerçek dünya verilerine uygulama ve Python, R, SQL, C ve SPSS gibi araçlarla çözüm üretme konusunda deneyim sahibiyim.
