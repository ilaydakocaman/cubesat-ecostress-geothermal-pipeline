import matplotlib.pyplot as plt
import seaborn as sns


def generate_risk_distribution(df):
    plt.figure(figsize=(12, 6))

    # Risk Dağılımı
    plt.subplot(1, 2, 1)
    sns.countplot(
        x="risk_level",
        data=df,
        order=["DUSUK", "ORTA", "YUKSEK", "KRITIK"]
    )
    plt.title("Genel Risk Seviyeleri")

    # Anomali Türü (Yeni Küpsat Modülü)
    plt.subplot(1, 2, 2)
    counts = df["anomaly_type"].value_counts()
    plt.pie(counts, labels=counts.index, autopct='%1.1f%%')
    plt.title("Küpsat Anomali İmzaları")

    plt.savefig("outputs/risk_and_anomaly_summary.png")
    plt.close()


def create_heatmap(df):
    size = int(len(df) ** 0.5)
    matrix = df["risk_score"].values[:size*size].reshape(size, size)

    plt.figure(figsize=(8, 8))
    sns.heatmap(matrix)

    plt.savefig("outputs/geospatial_risk_heatmap.png")
    plt.close()


def alert_system(df):
    critical = df[df["risk_level"].isin(["KRITIK", "YUKSEK"])]

    if len(critical) > 0:
        print(f"⚠️ {len(critical)} riskli bölge var!")
    else:
        print("Risk yok ✅")


def generate_feature_synergy(df):
    plt.figure(figsize=(8, 6))
    correlation = df[['insar_norm', 'gas_norm', 'thermal_norm']].corr()
    sns.heatmap(correlation, annot=True, cmap='coolwarm', fmt=".2f")
    plt.title("Sensör Veri Sinerjisi (Korelasyon)")
    plt.savefig("outputs/sensor_synergy_correlation.png")
    plt.close()

def generate_risk_trend_scatter(df):
    plt.figure(figsize=(10, 6))
    sns.scatterplot(
        x="thermal_anomaly_c", 
        y="risk_score", 
        hue="anomaly_type", 
        size="gas_norm",
        data=df,
        palette="viridis"
    )
    plt.title("Termal Veri vs Toplam Risk (Anomali Grupları)")
    plt.grid(True, linestyle='--', alpha=0.6)
    plt.savefig("outputs/risk_trend_analysis.png")
    plt.close()

def run_dashboard(df):
    print("[DASHBOARD] Sunum görselleri hazırlanıyor...")
    generate_risk_distribution(df)
    create_heatmap(df)
    generate_feature_synergy(df)
    generate_risk_trend_scatter(df)
    alert_system(df)
    print("[DASHBOARD] Tüm görseller 'outputs/' klasörüne kaydedildi ✅")