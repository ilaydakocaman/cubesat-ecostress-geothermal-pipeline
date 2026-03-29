# 🛰️ GETS: Geothermal Early Tracking System (Küpsat Jeotermal Erken Tespit Sistemi)

![Python](https://img.shields.io/badge/Python-3.10%2B-blue?style=for-the-badge&logo=python)
![NASA](https://img.shields.io/badge/Data-NASA_ECOSTRESS-red?style=for-the-badge)
![CubeSat](https://img.shields.io/badge/Mission-CubeSat_PoC-orange?style=for-the-badge)

**GETS (Geothermal Early Tracking System)**, bir Küpsat uydusu üzerinden yeryüzündeki jeotermal potansiyeli ve aktiviteyi otonom olarak tespit etmek için geliştirilmiş bir **Edge-AI Veri İşleme Hattıdır.** Sistem, NASA'nın ECOSTRESS termal verilerini, InSAR yer deformasyonu ve gaz emisyon anomalileriyle birleştirerek "Jeotermal İmzaları" (Geothermal Signatures) saniyeler içinde analiz eder.

---

## 📡 Misyon Vizyonu (Mission Statement)

Geleneksel jeotermal keşif yöntemleri maliyetli, yavaş ve sınırlı alan kapsar. **GETS**, uzaydan otonom izleme yaparak:
1.  **Erken Aktivite Tespiti:** Yüzey sıcaklığı ve gaz sızıntısı sinerjisiyle potansiyel kaynakları sondaj öncesi belirler.
2.  **Risk Analizi:** Deformasyon ve termal verileri çakıştırarak magmatik hareketlilik risklerini raporlar.
3.  **Düşük Maliyetli Keşif:** Küpsat aviyonikleri üzerinde çalışan optimize algoritmalarla geniş alanları (60M+ piksel) tarar.

---

## 🛰️ Radar (InSAR) Entegrasyonu ve Sektörel Karşılaştırma

Dünyada jeotermal keşiflerde radar (InSAR) teknolojisi, yer kabuğundaki milimetrik çökmeleri (subsidence) takip etmek için kullanılır (Örn: İzlanda Reykjanes ve İtalya Larderello sahaları). Ancak geleneksel radar çalışmaları tek başına yetersiz kalabilir.

### Neden GETS Daha Güçlü?

| Özellik | Geleneksel Radar Çalışmaları | **GETS (Bizim Projemiz)** |
| :--- | :--- | :--- |
| **Veri Kaynağı** | Sadece Yer Deformasyonu (InSAR) | **Tri-Modal (Termal + Gaz + Deformasyon)** |
| **Hata Payı** | Tarım veya inşaat kaynaklı çökmeleri jeotermal sanabilir. | **Sinerji Analizi:** Termal artış ve gaz sızıntısı yoksa deformasyonu eler. |
| **Tespit Hızı** | Genellikle aylar süren offline analizler. | **Edge-AI:** Uydu üzerinde gerçek zamanlı (On-board) tespit. |
| **Erken Uyarı** | Deformasyon oluşana kadar bekler. | **Multi-Spectral:** Deformasyon başlamadan termal anomalileri yakalar. |

**GETS**, radar verisini "tek kanıt" olarak değil, termal ve gaz verileriyle doğrulanması gereken bir "katman" olarak kullanır. Bu sayede yanlış alarm oranı (False Positive) minimize edilir ve yatırım maliyetleri korunur.

---

## 🛠️ Teknik Mimari & Pipeline

Sistem **Research -> Strategy -> Execution** döngüsüyle çalışır:

1.  **Data Ingestion:** NASA ECOSTRESS (HDF5/HDFEOS) ve yer istasyonu telemetri verilerinin (InSAR & Gas) yüksek performanslı entegrasyonu.
2.  **Risk Engine (The Brain):** 
    *   `%40 InSAR` + `%35 Gaz` + `%25 Termal` ağırlıklı risk formülü.
    *   **Otonom İmza Tespiti:** "Isıl Anomali", "Gaz-Deformasyon Sinerjisi" gibi spesifik jeotermal karakterizasyonlar.
3.  **Dashboard & Visualization:** Karar destek mekanizması için ısı haritaları, korelasyon matrisleri ve risk dağılım grafikleri üretimi.

---

## 🛰️ Aviyonik & Sensör Gereksinimleri (Hardware)

Küpsat uydusuna entegre edilecek donanım katmanları:

*   **LWIR (Long-Wave Infrared) Sensör:** Yüzey sıcaklığı (LST) ölçümü için (Örn: FLIR Lepton 3.5).
*   **SWIR / Hyperspectral Spektrometre:** Gaz emisyon ($CO_2$, $CH_4$) takibi için.
*   **OBC (On-Board Computer):** Raspberry Pi CM4 veya NVIDIA Jetson Nano (Edge-AI için).
*   **İletişim:** X-Band (Yüksek boyutlu HDF5 verisi aktarımı için).

---

## 📊 Proje Çıktıları (Presentation Assets)

Sistem her çalışmada `outputs/` klasörüne sunum için hazır görseller üretir:
-   `risk_and_anomaly_summary.png`: Anomali türlerinin ve risk seviyelerinin dağılımı.
-   `geospatial_risk_heatmap.png`: Bölgesel potansiyel ısı haritası.
-   `sensor_synergy_correlation.png`: Sensör verilerinin bilimsel tutarlılık analizi.
-   `risk_trend_analysis.png`: Termal anomalilerin toplam risk üzerindeki etkisini gösteren trend grafiği.

---

## 🚀 Nasıl Çalıştırılır?

### Gereksinimler
```bash
pip install xarray pandas h5netcdf numpy matplotlib seaborn h5py
```

### Pipeline'ı Başlatma
Sistemi bir veri setiyle (Örn: NASA ECOSTRESS) çalıştırmak için:
```bash
python main.py ecostress.h5
```

---

## 📄 Dokümantasyon
Daha fazla detay için ilgili dokümanları inceleyebilirsiniz:
-   [Gövde ve Sensör Rehberi](DOCS_HARDWARE.md)
-   [Misyon ve Bilimsel Kanıt](DOCS_MISSION.md)
-   [Sunum Hazırlık Kılavuzu](PRESENTATION_GUIDE.md)

---
*Bu proje, Küpsat teknolojileriyle jeotermal enerji keşfini dijitalleştirmek amacıyla geliştirilmiştir.* 🌍🔥
