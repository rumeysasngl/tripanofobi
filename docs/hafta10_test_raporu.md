# Araştırma Yöntem ve Teknikleri - 10. Hafta Yazılım Test Raporu

**Proje Adı:** Tripanofobi (İğne Korkusu) İkincil Veri Analiz ve Simülasyon Aracı  
**Test Aracı ve Otomasyon:** `PyTest` + `GitHub Actions (CI/CD)`

---

### 🧪 Uygulanan Test Teknikleri ve Kapsam
1. **Kara Kutu Testi (Eşdeğer Bölümlendirme & Sınır Değer Analizi):** 0-10 Likert ölçeği için geçerli alt/üst sınırlar (`0`, `3.2`, `3.3`, `6.8`, `6.9`, `10`) ve sınır dışı hatalı girdiler (`-0.1`, `10.1`) sınanmıştır.
2. **Beyaz Kutu Testi (Dal Kapsamı):** `src/analiz.py` içerisindeki `if / elif / else` karar dallarının tamamı (%100 branch coverage) yürütülmüştür.
3. **Deneyim Tabanlı Test (Hata Tahminleme):** Metin (`"yuksek"`), boş değer (`None`) ve boolean (`True`) gibi tip hatalarının `TypeError` ürettiği doğrulanmıştır.
4. **Entegrasyon ve Hipotez Testi:** `data/tripanofobi_ml_veri.csv` dosyası üzerinden Pearson korelasyon katsayısı ($r > 0.7$) ve anlamlılık düzeyi ($p < 0.05$) otomatik test edilmiştir.
5. **Sürekli Test (CI/CD):** `.github/workflows/test.yml` iş akışı ile depoya yapılan her güncellemede 18 test senaryosu otomatik çalıştırılmış ve tamamı başarıyla (`PASSED`) tamamlanmıştır.
