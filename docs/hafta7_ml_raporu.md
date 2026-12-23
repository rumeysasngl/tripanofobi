# Araştırma Yöntem ve Teknikleri - 7. Hafta Makine Öğrenmesi Raporu

**Proje Adı:** Tripanofobi (İğne Korkusu) İkincil Veri Analiz ve Simülasyon Aracı  
**Geliştirici:** Rumeysa Şengül  
**Model ve Algoritma:** Denetimli Öğrenme – Karar Ağacı Sınıflandırıcısı (`DecisionTreeClassifier`, `max_depth=3`)

---

### 📊 Uygulama ve Değerlendirme Özeti
1. **Veri Seti ve Kontrol (`assert`):** Literatürdeki 5 hakemli yayının istatistiksel dağılımlarına sadık kalınarak 150 satır ve 4 özellik (`yas`, `cinsiyet_kodu`, `cocukluk_travma_skoru`, `mfis_fiziksel_tepki_skoru`) içeren sentetik veri seti (`data/tripanofobi_ml_veri.csv`) oluşturulmuştur. `info()`, `isna()` ve `assert` doğrulamalarıyla veri setinde sıfır eksik değer olduğu ve 3 fobi sınıfının (`Dusuk`, `Orta`, `Yuksek`) 50'şer gözlemle dengeli dağıldığı teyit edilmiştir.
2. **Eğitim / Test Ayrımı ve Model:** Veri kümesi `stratify=y` parametresiyle **%80 eğitim (120 gözlem)** ve **%20 test (30 gözlem)** olarak ayrılmıştır. Aşırı öğrenmeyi (overfitting) önlemek adına derinliği sınırlandırılmış (`max_depth=3`) karar ağacı modeli eğitilmiştir.
3. **Performans ve Görselleştirme:** Eğitimde hiç görülmeyen test verisi üzerinde yapılan tahminlerde yüksek doğruluk oranı (`accuracy_score`) elde edilmiş; hatalı sınıflandırma olup olmadığını denetlemek için Karışıklık Matrisi (`karisiklik_matrisi.png`) ve karar eşiklerini görmek için Karar Ağacı şeması (`karar_agaci_gorseli.png`) çizdirilerek `outputs/` klasörüne kaydedilmiştir.
4. **Sınırlılık:** Model, ikincil literatür oranlarından türetilmiş sentetik verilerle eğitildiği için klinik tanı aracı niteliği taşımaz; akademik modelleme ve hipotez doğrulama amacı taşır.
