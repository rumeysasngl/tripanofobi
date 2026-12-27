import pytest
from src.analiz import fobi_seviyesi_siniflandir, korelasyon_analizi_yap

# 1. KARA KUTU TESTİ: Eşdeğer Bölümlendirme ve Sınır Değer Analizi (Slayt 21-23)
@pytest.mark.parametrize(
    "skor, beklenen",
    [
        (0, "Dusuk"),  # Alt sınır
        (1.5, "Dusuk"),  # Geçerli bölme 1 temsilcisi
        (3.2, "Dusuk"),  # Düşük üst sınırı
        (3.3, "Orta"),  # Orta alt sınırı
        (5.0, "Orta"),  # Geçerli bölme 2 temsilcisi
        (6.8, "Orta"),  # Orta üst sınırı
        (6.9, "Yuksek"),  # Yüksek alt sınırı
        (8.5, "Yuksek"),  # Geçerli bölme 3 temsilcisi
        (10, "Yuksek"),  # Üst sınır
    ],
)
def test_gecerli_sinir_ve_bolme_degerleri(skor, beklenen):
    assert fobi_seviyesi_siniflandir(skor) == beklenen

# 2. NEGATİF TESTLER VE HATA TAHMİNLEME (Slayt 23 & 25)
@pytest.mark.parametrize("gecersiz_skor", [-0.1, -5, 10.1, 15])
def test_sinir_disi_degerler_hata_vermeli(gecersiz_skor):
    with pytest.raises(ValueError):
        fobi_seviyesi_siniflandir(gecersiz_skor)

@pytest.mark.parametrize("hatali_tip", ["yuksek", None, True, [5]])
def test_hatali_veri_tipi_hata_vermeli(hatali_tip):
    with pytest.raises(TypeError):
        fobi_seviyesi_siniflandir(hatali_tip)

# 3. ENTEGRASYON VE KORELASYON HİPOTEZ TESTİ (Issue #7 Doğrulaması)
def test_korelasyon_analizi_sonuclari():
    sonuc = korelasyon_analizi_yap("data/tripanofobi_ml_veri.csv")
    assert "korelasyon_r" in sonuc
    assert "p_degeri" in sonuc
    assert sonuc["korelasyon_r"] > 0.7  # Güçlü pozitif ilişki beklentisi
    assert sonuc["anlamli_mi"] is True  # p < 0.05 olmalı (H0 reddedilir)
