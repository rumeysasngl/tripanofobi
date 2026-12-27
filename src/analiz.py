import pandas as pd
from scipy.stats import pearsonr


def fobi_seviyesi_siniflandir(skor):
    """
    0-10 arasındaki Likert fobi skorunu sınıflandırır.
    Sınır Değer Analizi ve Eşdeğer Bölümlendirme için tasarlanmıştır.
    """
    if not isinstance(skor, (int, float)) or isinstance(skor, bool):
        raise TypeError("Skor sayısal bir değer olmalıdır.")
    if skor < 0 or skor > 10:
        raise ValueError("Skor 0 ile 10 arasında olmalıdır.")

    if skor <= 3.2:
        return "Dusuk"
    elif skor <= 6.8:
        return "Orta"
    else:
        return "Yuksek"


def korelasyon_analizi_yap(csv_yolu="data/tripanofobi_ml_veri.csv"):
    """
    Çocukluk travma skoru ile fiziksel tepki skoru arasındaki
    Pearson korelasyon katsayısını (r) ve p-değerini hesaplar.
    """
    df = pd.read_csv(csv_yolu)
    if df.empty:
        raise ValueError("Veri seti boş olamaz.")

    r_degeri, p_degeri = pearsonr(
        df["cocukluk_travma_skoru"], df["mfis_fiziksel_tepki_skoru"]
    )
    return {
        "korelasyon_r": round(float(r_degeri), 4),
        "p_degeri": round(float(p_degeri), 6),
        "anlamli_mi": bool(p_degeri < 0.05),
    }
