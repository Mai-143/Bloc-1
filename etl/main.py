from load import save_processed_data
from create_curated import save_curated_dataset
from data_quality import save_quality_report


def run_etl():
    """
    Lance le pipeline ETL complet du projet.

    Étapes :
    1. Extraction depuis PostgreSQL
    2. Nettoyage des tables
    3. Sauvegarde des fichiers processed
    4. Création du dataset curated
    5. Génération du rapport de qualité
    """
    print("=" * 60)
    print("Lancement du pipeline ETL — Olist Data Platform")
    print("=" * 60)

    print("\nÉtape 1 — Nettoyage et sauvegarde des tables processed")
    save_processed_data()

    print("\nÉtape 2 — Création du dataset curated")
    save_curated_dataset()

    print("\nÉtape 3 — Génération du rapport de qualité")
    save_quality_report()

    print("\n" + "=" * 60)
    print("Pipeline ETL terminé avec succès.")
    print("=" * 60)


if __name__ == "__main__":
    run_etl()