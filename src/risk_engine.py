import numpy as np


def normalize(col):
    return (col - col.min()) / (col.max() - col.min() + 1e-6)


def run_risk_analysis(df):
    print("[RISK] Erken Aktivite Analizi Yapılıyor...")

    df["insar_norm"] = normalize(df["insar_velocity_mm"])
    df["gas_norm"] = normalize(df["gas_anomaly_index"])
    df["thermal_norm"] = normalize(df["thermal_anomaly_c"])

    # Ağırlıklı Risk Skoru
    df["risk_score"] = (
        df["insar_norm"] * 0.40 +
        df["gas_norm"] * 0.35 +
        df["thermal_norm"] * 0.25
    ) * 100

    # İmza Tespiti (Early Detection Signatures)
    conditions = [
        (df["thermal_norm"] > 0.8) & (df["insar_norm"] < 0.3),  # Sadece ısı (Yeni kaynak?)
        (df["insar_norm"] > 0.7) & (df["gas_norm"] > 0.7),     # Deformasyon + Gaz (Aktif sızıntı)
        (df["risk_score"] > 80),                               # Kritik genel risk
    ]
    choices = ["TERMAL_ANOMALI", "GAZ_DEFORMASYON_SİNERJİSİ", "KRİTİK_JEOTERMAL_AKTİVİTE"]
    df["anomaly_type"] = np.select(conditions, choices, default="NORMAL_SEYİR")

    # Risk Seviyeleri
    lev_cond = [df["risk_score"] < 25, df["risk_score"] < 50, df["risk_score"] < 75, df["risk_score"] >= 75]
    lev_choices = ["DUSUK", "ORTA", "YUKSEK", "KRITIK"]
    df["risk_level"] = np.select(lev_cond, lev_choices, default="BILINMIYOR")

    df.to_csv("data/processed/final_risk_assessment.csv", index=False)
    print(f"[RISK] Analiz Tamamlandı. Tespit edilen anomali sayısı: {len(df[df['anomaly_type'] != 'NORMAL_SEYİR'])}")

    return df
