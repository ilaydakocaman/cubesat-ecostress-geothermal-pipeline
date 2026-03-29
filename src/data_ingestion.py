import xarray as xr
import pandas as pd


def load_ecostress_data(path):
    print(f"Loading {path}...")
    try:
        # Try to open with the specific group for ECOSTRESS L2G data
        ds = xr.open_dataset(path, group="HDFEOS/GRIDS/ECO_L2G_LSTE_70m/Data Fields", engine="h5netcdf")
    except Exception as e:
        print(f"Warning: Could not open with group, trying default: {e}")
        ds = xr.open_dataset(path, engine="h5netcdf")
        
    df = ds.to_dataframe().reset_index()
    
    # Filter out NaNs for LST for better testing
    if "LST" in df.columns:
        df = df.dropna(subset=["LST"]).reset_index(drop=True)
        
    print("Kolonlar:", df.columns)
    print(f"Non-NaN data size: {len(df)}")
    return df


def clean_ecostress_data(df):
    df = df.rename(columns={
        "LST": "thermal_anomaly_c",
        "latitude": "lat",
        "longitude": "lon"
    })

    cols = [c for c in ["lat", "lon", "thermal_anomaly_c"] if c in df.columns]
    return df[cols]


def load_telemetry_data(path):
    return pd.read_csv(path)


def run_ingestion(eco_file="ecostress.h5"):
    print(f"[INGESTION] Başlıyor ({eco_file})...")

    eco = load_ecostress_data(f"data/raw/{eco_file}")
    eco = clean_ecostress_data(eco)
    eco.to_csv("data/processed/ecostress_raw.csv", index=False)

    tele = load_telemetry_data("data/raw/raw_data_v1.csv")

    # Eğer tele içinde de thermal_anomaly_c varsa, h5'ten geleni tercih edelim (ya da tersi)
    # Şimdilik tele'dekini silelim ki çakışmasın
    if "thermal_anomaly_c" in tele.columns and "thermal_anomaly_c" in eco.columns:
        tele = tele.drop(columns=["thermal_anomaly_c"])

    # Basit birleştirme (şimdilik)
    merged = pd.concat([tele, eco], axis=1)

    merged.to_csv("data/processed/merged_data_v1.csv", index=False)

    print("[INGESTION] Tamamlandı ✅")
    return merged
