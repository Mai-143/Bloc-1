from pathlib import Path

import pandas as pd

from transform import clean_all_tables
from extract import extract_table, ALLOWED_TABLES


PROJECT_ROOT = Path(__file__).resolve().parents[1]
REPORTS_DIR = PROJECT_ROOT / "reports" / "tableaux_resultats"
QUALITY_REPORT_PATH = REPORTS_DIR / "data_quality_report.csv"


def build_table_quality_summary(table_name: str, df: pd.DataFrame) -> dict:
    """Construit un résumé de qualité pour une table."""
    total_cells = df.shape[0] * df.shape[1]
    missing_values = int(df.isna().sum().sum())
    duplicated_rows = int(df.duplicated().sum())

    missing_percent = 0
    if total_cells > 0:
        missing_percent = round((missing_values / total_cells) * 100, 4)

    return {
        "table_name": table_name,
        "rows": df.shape[0],
        "columns": df.shape[1],
        "missing_values": missing_values,
        "missing_percent": missing_percent,
        "duplicated_rows": duplicated_rows
    }


def generate_quality_report() -> pd.DataFrame:
    """
    Génère un rapport de qualité après nettoyage.
    """
    cleaned_tables = clean_all_tables()

    summaries = []

    for table_name, df in cleaned_tables.items():
        summary = build_table_quality_summary(table_name, df)
        summaries.append(summary)

    quality_report = pd.DataFrame(summaries)
    return quality_report


def save_quality_report() -> None:
    """Sauvegarde le rapport de qualité des données."""
    REPORTS_DIR.mkdir(parents=True, exist_ok=True)

    quality_report = generate_quality_report()
    quality_report.to_csv(QUALITY_REPORT_PATH, index=False)

    print("Rapport de qualité des données généré.")
    print(f"Fichier sauvegardé dans : {QUALITY_REPORT_PATH}")
    print()
    print(quality_report)


if __name__ == "__main__":
    save_quality_report()