# Tripanofobi (İğne Korkusu) İkincil Veri Analiz ve Simülasyon Aracı

Bu proje; bireylerin demografik özellikleri (yaş, cinsiyet) ile çocukluk dönemi öğrenilmiş olumsuz deneyimlerinin, tripanofobi (iğne korkusu) seviyeleri üzerindeki etkisini ikincil veri analizi ve Python tabanlı simülasyon yöntemleriyle incelemek amacıyla yürütülmektedir.

## 📌 Proje Hakkında ve Amacı
* **Genel Çalışma Alanı:** Hastalar, Sağlık Bilişimi ve İğne Korkusu (Tripanofobi).
* **Problem Tanımı:** Bireylerin yaş ve cinsiyet gibi demografik özellikleri ile çocukluk döneminde yaşadıkları olumsuz deneyimlerden (travma, korkutulma) hangisinin tripanofobi seviyesiyle daha güçlü bir ilişkiye sahip olduğunun nesnel ve ölçülebilir verilerle modellenmesi.
* **Araştırma Sorusu:** Bireylerin demografik özellikleri ve çocukluk dönemi öğrenilmiş olumsuz deneyimleri ile tripanofobi (iğne korkusu) seviyeleri arasında istatistiksel olarak anlamlı bir ilişki var mıdır?

## 📂 Proje Klasör Düzeni (Reproducibility Standardı)
* `data/` : Literatürden derlenen açık erişimli ikincil veri seti (`tripanofobi_yayin_verisi.csv`).
* `notebooks/` : Google Colab üzerinde geliştirilen Python analiz ve görselleştirme not defteri (`tripanofobi_analiz.ipynb`).
* `outputs/` : Kod çıktısı olarak üretilen özet istatistik tablosu (`tripanofobi_ozet.csv`) ve dağılım grafiği (`tripanofobi_grafik.png`).
* `docs/` : Haftalık ilerleme raporları ve açık erişim veri lisans bildirimleri (`haftalik_rapor.md`).

## 📊 Veri Seti, Lisans ve Değişkenler
* **Veri Kaynağı ve Lisans:** Ders yönergeleri gereği doğrudan katılımcılardan (Google Forms, anket veya görüşme yoluyla) veri toplanmamıştır. Literatürde geçerliliği kanıtlanmış, açık erişimli (Open Access / CC-BY) **5 adet uluslararası hakemli bilimsel yayının** ikincil verileri ve prevalans oranları temel alınmıştır. Çalışmada hiçbir kişisel veri (KVKK) veya gizli API anahtarı bulunmamaktadır.
* **Ölçülen Değişkenler:** Öğrenilmiş olumsuz deneyimler (çocukluk travması), yaş ve cinsiyet.
* **Ölçüm Birimi:** Yüzdelik prevalans oranları (%) ve 0-10 Likert Ölçeği skorları (MFIS-TR tabanlı).

## ⚙️ Yöntem ve Hipotezler
İkincil veriler Python (`pandas`, `matplotlib`) ortamında analiz edilmiş; grafiksel karşılaştırmalar ve korelasyon testleri yapılandırılarak değerlendirilmiştir.

* **H₀ (Sıfır Hipotezi):** Bireylerin öğrenilmiş olumsuz deneyimleri, cinsiyetleri ve yaşları ile tripanofobi seviyeleri arasında anlamlı bir ilişki yoktur.
* **H₁ (Alternatif Hipotez):** Öğrenilmiş olumsuz deneyimler (çocukluk travmaları), kadın cinsiyeti ve yaş küçüldükçe iğne korkusu (tripanofobi) seviyesi anlamlı derecede artmaktadır.

---

## 📈 Google Colab Veri Analizi ve Grafik Çıktısı
5 hakemli bilimsel yayından derlenen ikincil verilerin Python ortamında işlenmesiyle elde edilen çocukluk travması ve kadın cinsiyet bağı faktör dağılım grafiği aşağıdadır:

![Tripanofobi Faktör Dağılım Grafiği](outputs/tripanofobi_grafik.png)

---

## 🧩 UML Diyagramları

### 1. Use Case (Kullanım Durumu) Diyagramı
![Kullanım Senaryosu Diyagramı](use%20case.png)

**Diyagram Açıklaması:**
Bu diyagram, Tripanofobi İkincil Veri Analiz ve Simülasyon Sisteminin fonksiyonel yeteneklerini modellemektedir. Proje, ders yönergesine tam uyumlu şekilde canlı katılımcılardan bağımsız kurgulandığı için sistemde dış aktör bulunmamakta; tüm süreç "Araştırmacı" aktörü tarafından yönetilmektedir. Sistem; literatür parametrelerinin tanımlanması, ikincil veri setinin modellenmesi (sentetik örneklem üretimi ve outlier temizliği dahil), hipotez testlerinin çalıştırılması (p-değeri hesabı) ve sonuçların PDF/PNG formatında dışa aktarılması işlevlerini kapsamaktadır.

### 2. Activity (Etkinlik) Diyagramı
![Activity Diyagramı](Activity.png)

**Diyagram Açıklaması:**
Bu diyagram, projenin temel iş sürecini, ikincil verilerin işlenme adımlarını, karar mekanizmalarını ve ölçülebilir veri akışını yatay bir düzlemde temsil etmektedir. Ders notlarında yer alan geleneksel saha araştırması akış mimarisine sadık kalınarak, proje kısıtları doğrultusunda tamamen özgün bir simülasyon döngüsüne dönüştürülmüştür. Süreç, 5 adet bilimsel yayının istatistiksel girdi değerlerinin sisteme tanımlanmasıyla başlar. Akış üzerinde konumlandırılan karar noktası (baklava dilimi), yüklenen dağılım oranlarının doğruluğunu matematiksel olarak denetler. Doğrulama başarısız olursa akış parametre girişinin revize edilmesine yönlendirilir; doğrulama sağlandığında ise makale prevalans oranlarına tam uyumlu bir "Sentetik Hasta Veri Seti" modellenir. Sonraki fazlarda veri bütünlüğünü korumak adına uç değerler temizlenir; Çok Boyutlu Enjeksiyon Korkusu Ölçeği (MFIS) tabanlı korelasyon analizleri yürütülerek süreç analiz raporunun üretilmesiyle başarılı bir şekilde sonlandırılır.

### 3. Class (Sınıf) Diyagramı
![Class Diyagramı](class_diagram.png)

**Diyagram Açıklaması:**
Bu diyagram, projenin ikincil veri analiz süreçlerinde kullanılan temel veri varlıklarını, bu varlıkların sakladığı öznitelikleri (Attribute) ve aralarındaki yapısal ilişkileri kavramsal düzeyde modellemektedir. Ders notlarında belirtilen metodolojik uyarılar dikkate alınarak, diyagram statik veri yapısını netleştirmek adına fonksiyonel metotlar barındırmayacak şekilde tasarlanmıştır. Model; ikincil veri kaynaklarının künyesini ve dağılımlarını tutan `BilimselYayinReferans`, bilgisayar ortamında simüle edilen örneklemi temsil eden `SimuleHastaProfili` ve nihai istatistiksel çıktıları (korelasyon katsayısı, p-değeri vb.) muhafaza eden `MFIS_AnalizSonucu` sınıflarından oluşmaktadır.

---

## 🛠️ Kurulum, Çalıştırma ve Test Talimatları

Bu projeyi yerel bilgisayarınızda çalıştırmak ve otomatik testleri yürütmek için aşağıdaki adımları izleyebilirsiniz:

### 1. Gereksinimler ve Kütüphaneler
Proje **Python 3.11+** sürümü ile geliştirilmiştir. Kullanılan temel açık kaynak kütüphaneler (`requirements.txt`):
* `pandas` & `numpy` (İkincil veri işleme ve sentetik veri seti üretimi)
* `scikit-learn` & `scipy` (Karar Ağacı sınıflandırması ve Pearson korelasyon testleri)
* `matplotlib` (Veri görselleştirme ve karar ağacı çizimi)
* `pytest` (Birim, sınır değer ve entegrasyon test otomasyonu)

### 2. Kurulum Adımları
Depoyu bilgisayarınıza klonlayın ve gerekli kütüphaneleri yükleyin:
```bash
git clone https://github.com/rumeysasngl/tripanofobi.git
cd tripanofobi
pip install -r requirements.txt
```

### 3. Testlerin Çalıştırılması (PyTest)
Yazılım doğrulama ve kalite testlerini çalıştırmak için terminalde şu komutu yürütün:
```bash
python -m pytest -v
```
*(Ayrıca depoya yapılan her güncellemede testler **GitHub Actions** üzerinden otomatik olarak çalıştırılmaktadır).*

