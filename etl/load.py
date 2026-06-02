from pathlib import Path

import pandas as pd

from transform import clean_all_tables


PROJECT_ROOT = Path(__file__).resolve().parents[1]
PROCESSED_DIR = PROJECT_ROOT / "data" / "processed"


def save_processed_data() -> dict:
    """
    Nettoie toutes les tables principales et les sauvegarde dans data/processed.
    """
    PROCESSED_DIR.mkdir(parents=True, exist_ok=True)

    cleaned_tables = clean_all_tables()

    for table_name, df in cleaned_tables.items():
        output_path = PROCESSED_DIR / f"{table_name}_cleaned.csv"
        df.to_csv(output_path, index=False)
        print(f"Fichier sauvegardé : {output_path} — {df.shape[0]} lignes")

    return cleaned_tables


if __name__ == "__main__":
    save_processed_data()
