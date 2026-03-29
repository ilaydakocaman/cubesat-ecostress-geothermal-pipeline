import os
import sys

os.chdir(r"C:\Users\work\OneDrive\Pictures\Desktop\cubesat-ecostress-geothermal-pipeline")

print("Current directory:", os.getcwd())
from src.data_ingestion import run_ingestion
from src.data_processing import run_processing
from src.risk_engine import run_risk_analysis
from src.dashboard import run_dashboard


def main():
    eco_file = sys.argv[1] if len(sys.argv) > 1 else "ecostress.h5"
    print(f"🚀 PIPELINE BAŞLADI - Test: {eco_file}")

    df = run_ingestion(eco_file)
    df = run_processing(df)
    df = run_risk_analysis(df)
    run_dashboard(df)

    print("✅ HER ŞEY TAMAMLANDI")


if __name__ == "__main__":
    main()