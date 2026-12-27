import pandas as pd
from scipy.stats import pearsonr

# Adlandırılmış Sabitler (Clean Code - Slayt 4: Sihirli sayılardan kaçınma)
MIN_LIKERT_SKORU = 0.0
MAX_LIKERT_SKORU = 10.0
DUSUK_FOBI_UST_SINIRI = 3.2
ORTA_FOBI_UST_SINIRI = 6.8
ANLAMLILIK_ESIGI_P = 0.05


def skoru_dogrula(skor):
    """Tek Sorumluluk (SRP): Yalnızca girdi tipini ve sınır aralığını denetler."""
    if not isinstance(skor, (int, float)) or isinstance(skor, bool):
        raise TypeError("Skor sayısal bir değer olmalıdır.")
    if skor < MIN_LIKERT_SKORU or skor > MAX_LIKERT_SKORU:
        raise ValueError(
            f"Skor {MIN_LIKERT_SKORU} ile {MAX_LIKERT_SKORU} arasında olmalıdır."
        )


def fobi_seviyesi_siniflandir(skor):
    """Doğrulanmış Likert fobi skorunu ilgili risk kategorisine ayırır."""
    skoru_dogrula(skor)

    if skor <= DUSUK_FOBI_UST_SINIRI:
        return "Dusuk"
    if skor <= ORTA_FOBI_UST_SINIRI:
        return "Orta"
    return "Yuksek"


def korelasyon_analizi_yap(csv_yolu="data/tripanofobi_ml_veri.csv"):
    """Çocukluk travması ve fiziksel tepki arasındaki Pearson korelasyonunu hesaplar."""
    df = pd.read_csv(csv_yolu)
    if df.empty:
        raise ValueError("Analiz edilecek veri seti boş olamaz.")

    r_degeri, p_degeri = pearsonr(
        df["cocukluk_travma_skoru"], df["mfis_fiziksel_tepki_skoru"]
    )
    return {
        "korelasyon_r": round(float(r_degeri), 4),
        "p_degeri": round(float(p_degeri), 6),
        "anlamli_mi": bool(p_degeri < ANLAMLILIK_ESIGI_P),
    }
