import pandas as pd
import re
from pathlib import Path

DATA_DIR = Path("data")

def fiyat_temizle(value):
    if pd.isna(value):
        return None

    value = str(value)
    value = value.replace("Â", "")
    value = value.replace("£", "")
    value = value.replace("₺", "")
    value = re.sub(r"[^0-9.]", "", value)

    return float(value) if value else None

def stok_adedi_temizle(value):
    if pd.isna(value):
        return None

    match = re.search(r"(\d+)", str(value))
    return int(match.group(1)) if match else None

def temizle(dosya):
    df = pd.read_csv(DATA_DIR / dosya)

    for col in df.select_dtypes(include="object").columns:
        df[col] = (
            df[col]
            .astype(str)
            .str.replace(r"\s+", " ", regex=True)
            .str.strip()
        )
        df[col] = df[col].replace({"nan": None, "None": None, "": None})

    df["fiyat_sayisal"] = df["fiyat"].apply(fiyat_temizle)
    df["vergisiz_fiyat_sayisal"] = df["vergisiz_fiyat"].apply(fiyat_temizle)
    df["vergili_fiyat_sayisal"] = df["vergili_fiyat"].apply(fiyat_temizle)
    df["vergi_sayisal"] = df["vergi"].apply(fiyat_temizle)
    df["stok_adedi_sayisal"] = df["stok_adedi"].apply(stok_adedi_temizle)

    df["puan"] = pd.to_numeric(df["puan"], errors="coerce").fillna(0).astype(int)
    df["yorum_sayisi"] = pd.to_numeric(df["yorum_sayisi"], errors="coerce").fillna(0).astype(int)

    onceki = len(df)
    df = df.drop_duplicates(subset=["kitap_adi", "upc", "urun_linki"])
    sonraki = len(df)

    eksik_ozet = df.isnull().sum().reset_index()
    eksik_ozet.columns = ["alan", "eksik_deger_sayisi"]

    out_name = dosya.replace("_raw.csv", "_temiz.csv")
    df.to_csv(DATA_DIR / out_name, index=False, encoding="utf-8-sig")
    df.to_excel(DATA_DIR / out_name.replace(".csv", ".xlsx"), index=False)

    return {
        "dosya": dosya,
        "kayit_once": onceki,
        "kayit_sonra": sonraki,
        "silinen_tekrar": onceki - sonraki,
        "eksik_ozet": eksik_ozet
    }

def main():
    raporlar = []

    for dosya in ["bs4_kitaplar_raw.csv", "scrapling_kitaplar_raw.csv"]:
        raporlar.append(temizle(dosya))

    with open(DATA_DIR / "temizleme_raporu.txt", "w", encoding="utf-8") as f:
        for rapor in raporlar:
            f.write(f"Dosya: {rapor['dosya']}\n")
            f.write(f"Kayıt önce: {rapor['kayit_once']}\n")
            f.write(f"Kayıt sonra: {rapor['kayit_sonra']}\n")
            f.write(f"Silinen tekrar: {rapor['silinen_tekrar']}\n")
            f.write("Eksik değer özeti:\n")
            f.write(rapor["eksik_ozet"].to_string(index=False))
            f.write("\n\n")

    print("Veri temizleme tamamlandı.")
    print("Temiz CSV, Excel ve temizleme raporu data klasörüne kaydedildi.")

if __name__ == "__main__":
    main()
