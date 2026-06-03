Voici le `README.md` en **un seul bloc**, prêt à copier-coller directement dans ton fichier `README.md` :

````markdown
# Olist Data Platform — Bloc 1

## Présentation du projet

Ce projet a été réalisé dans le cadre du **Bloc 1** de la certification RNCP36739 — Expert en Ingénierie de Données.

L’objectif est de concevoir une plateforme de données e-commerce à partir du dataset Olist.  
Le projet met en place une architecture complète permettant de stocker, structurer, transformer, contrôler et exposer les données.

La solution repose sur plusieurs briques techniques :

- une base relationnelle **PostgreSQL** ;
- une base NoSQL **MongoDB** ;
- une organisation de type **Data Lake local** avec les couches `raw`, `processed` et `curated` ;
- un pipeline **ETL Python** ;
- une API analytique développée avec **FastAPI** ;
- des tests automatisés avec **pytest**.

L’objectif n’est pas seulement de manipuler des fichiers CSV, mais de construire une architecture de données claire, maintenable et exploitable dans un contexte e-commerce.

---

## Problématique

Comment concevoir une architecture de stockage et d’accès aux données permettant d’exploiter efficacement les données e-commerce Olist ?

Le projet répond à cette problématique en mettant en place une chaîne complète :

```text
Données brutes Olist
        ↓
PostgreSQL
        ↓
Pipeline ETL Python
        ↓
Data Lake local : raw / processed / curated
        ↓
MongoDB pour les données géographiques
        ↓
API FastAPI pour exposer les indicateurs
````

---

## Objectifs du projet

Les objectifs principaux sont :

* structurer les données e-commerce dans une base relationnelle PostgreSQL ;
* importer et contrôler les fichiers CSV bruts ;
* mettre en place une base MongoDB pour les données de géolocalisation ;
* organiser les données en couches `raw`, `processed` et `curated` ;
* automatiser le nettoyage et la création du dataset analytique final ;
* exposer les indicateurs e-commerce via une API REST ;
* ajouter des requêtes SQL analytiques, des vues, des index et un trigger d’audit ;
* tester automatiquement les principaux endpoints de l’API ;
* produire une architecture claire et démontrable pour le Bloc 1.

---

## Structure du projet

```text
Bloc_1_Olist_Data_Platform/
│
├── api/
│   ├── __init__.py
│   └── main.py
│
├── data/
│   ├── raw/
│   ├── processed/
│   └── curated/
│
├── database/
│   ├── sql/
│   │   ├── create_tables.sql
│   │   ├── import_data.sql
│   │   ├── 03_analytical_queries.sql
│   │   ├── 04_views.sql
│   │   ├── 05_indexes.sql
│   │   └── 06_triggers_transactions.sql
│   │
│   └── nosql/
│       ├── import_geolocation.py
│       └── queries.mongodb
│
├── docs/
│   └── preuves_bloc1.md
│
├── etl/
│   ├── extract.py
│   ├── transform.py
│   ├── load.py
│   ├── create_curated.py
│   ├── data_quality.py
│   └── main.py
│
├── reports/
│   └── tableaux_resultats/
│       └── data_quality_report.csv
│
├── tests/
│   ├── __init__.py
│   └── test_api.py
│
├── .env.example
├── .gitignore
├── README.md
└── requirements.txt
```

---

## Description des dossiers

### `data/`

Ce dossier contient les données du projet.

```text
data/raw/
```

Contient les fichiers CSV originaux du dataset Olist. Cette couche permet de conserver les données sources sans modification.

```text
data/processed/
```

Contient les tables nettoyées, sauvegardées sous forme de fichiers CSV. Cette couche correspond aux données préparées après nettoyage.

```text
data/curated/
```

Contient le dataset analytique final :

```text
data/curated/ecommerce_curated.csv
```

Ce fichier est utilisé par l’API FastAPI pour exposer les indicateurs e-commerce.

---

### `database/sql/`

Ce dossier contient les scripts SQL liés à PostgreSQL.

| Fichier                        | Rôle                                         |
| ------------------------------ | -------------------------------------------- |
| `create_tables.sql`            | Création des tables relationnelles           |
| `import_data.sql`              | Import des CSV dans PostgreSQL               |
| `03_analytical_queries.sql`    | Requêtes SQL d’analyse                       |
| `04_views.sql`                 | Création de vues analytiques                 |
| `05_indexes.sql`               | Création d’index pour optimiser les requêtes |
| `06_triggers_transactions.sql` | Trigger d’audit et exemple de transaction    |

Ces scripts permettent de montrer que PostgreSQL n’est pas seulement utilisé pour stocker les données, mais aussi pour les organiser, les relier, les contrôler et produire des analyses métier.

---

### `database/nosql/`

Ce dossier contient la partie MongoDB.

| Fichier                 | Rôle                                               |
| ----------------------- | -------------------------------------------------- |
| `import_geolocation.py` | Import des données de géolocalisation dans MongoDB |
| `queries.mongodb`       | Requêtes NoSQL d’analyse                           |

MongoDB est utilisé pour stocker les données de géolocalisation sous forme documentaire.
Ce choix permet de compléter PostgreSQL avec une approche NoSQL adaptée aux données géographiques.

---

### `etl/`

Ce dossier contient le pipeline ETL du projet.

| Fichier             | Rôle                                                   |
| ------------------- | ------------------------------------------------------ |
| `extract.py`        | Extraction des tables depuis PostgreSQL                |
| `transform.py`      | Nettoyage des tables                                   |
| `load.py`           | Sauvegarde des fichiers nettoyés dans `data/processed` |
| `create_curated.py` | Création du dataset analytique final                   |
| `data_quality.py`   | Génération du rapport qualité                          |
| `main.py`           | Orchestration complète du pipeline ETL                 |

Le pipeline complet peut être relancé avec une seule commande :

```bash
python etl/main.py
```

Cette commande permet de reproduire toute la chaîne de traitement, depuis l’extraction des tables PostgreSQL jusqu’à la création du dataset final et du rapport qualité.

---

### `api/`

Ce dossier contient l’API FastAPI.

L’API expose les indicateurs e-commerce issus du fichier :

```text
data/curated/ecommerce_curated.csv
```

Endpoints disponibles :

```text
GET /
GET /health
GET /api/v1/kpis
GET /api/v1/orders
GET /api/v1/revenue-by-state
GET /api/v1/orders-by-month
GET /api/v1/revenue-by-month
GET /api/v1/top-products
GET /api/v1/top-sellers
```

---

### `tests/`

Ce dossier contient les tests automatisés de l’API.

Les tests vérifient notamment :

* le bon fonctionnement de `/health` ;
* la présence des indicateurs dans `/api/v1/kpis` ;
* la cohérence des valeurs positives ;
* le fonctionnement de `/api/v1/revenue-by-state` ;
* le respect de la limite dans `/api/v1/orders`.

Résultat obtenu :

```text
5 passed
```

---

## Architecture globale du projet

Le projet suit une architecture en plusieurs étapes :

```text
Fichiers CSV bruts Olist
        ↓
PostgreSQL
        ↓
ETL Python
        ↓
Data Lake local
        ↓
Dataset curated
        ↓
API FastAPI
        ↓
Utilisateurs / applications / dashboards
```

MongoDB est utilisé en parallèle pour stocker et interroger les données de géolocalisation.

Cette architecture permet de séparer clairement le stockage relationnel, la transformation des données, le stockage analytique et l’exposition des indicateurs.

---

## Schémas du projet

Les schémas suivants permettent d’expliquer visuellement l’architecture du projet :

```text
schema_relationnel_postgresql_olist_clair.png
schema_data_lake_raw_processed_curated_olist_lisible_v2.png
schema_architecture_globale_olist_data_platform_icones.png
```

Ils représentent :

* le schéma relationnel PostgreSQL ;
* le Data Lake Raw / Processed / Curated ;
* l’architecture globale du projet avec PostgreSQL, MongoDB, ETL, Data Lake et API.

---

## Base relationnelle PostgreSQL

La base PostgreSQL utilisée dans le projet s’appelle :

```text
ecommerce_analytics
```

Elle contient les tables suivantes :

* `customers`
* `orders`
* `products`
* `sellers`
* `order_items`
* `order_payments`
* `geolocation`

Les volumes importés sont :

| Table            | Nombre de lignes |
| ---------------- | ---------------: |
| `customers`      |           99 441 |
| `orders`         |           99 441 |
| `products`       |           32 951 |
| `sellers`        |            3 095 |
| `order_items`    |          112 650 |
| `order_payments` |          103 886 |
| `geolocation`    |        1 000 163 |

La base contient :

* des clés primaires ;
* des clés étrangères ;
* des contraintes ;
* des requêtes analytiques ;
* des vues SQL ;
* des index ;
* un trigger d’audit.

Cette partie démontre la capacité à concevoir une base relationnelle structurée, cohérente et exploitable.

---

## Requêtes analytiques SQL

Des requêtes SQL ont été créées pour produire des indicateurs métier.

Exemples d’indicateurs calculés :

* nombre total de commandes ;
* répartition des commandes par statut ;
* chiffre d’affaires total ;
* chiffre d’affaires par type de paiement ;
* chiffre d’affaires par État client ;
* commandes par mois ;
* top catégories de produits ;
* top vendeurs ;
* délai moyen de livraison.

Résultats principaux obtenus :

```text
Nombre total de commandes : 99 441
Commandes livrées : 96 478
Chiffre d’affaires total : 16 008 872,12
```

Les États générant le plus de chiffre d’affaires sont :

```text
SP : 5 998 226,96
RJ : 2 144 379,69
MG : 1 872 257,26
```

Ces résultats montrent que la base PostgreSQL permet de produire directement des analyses e-commerce utiles.

---

## Vues SQL

Trois vues analytiques ont été créées :

```text
v_orders_enriched
v_revenue_by_state
v_monthly_revenue
```

Elles permettent de simplifier l’accès aux données analytiques.

Par exemple, `v_revenue_by_state` permet d’obtenir rapidement le chiffre d’affaires et le nombre de commandes par État client.

L’intérêt des vues est d’éviter de réécrire plusieurs jointures complexes à chaque analyse.
Elles peuvent aussi être utilisées plus facilement par une API, un dashboard ou un analyste.

---

## Index SQL

Des index ont été ajoutés sur les colonnes les plus utilisées dans les jointures, les filtres et les analyses.

Exemples :

```text
idx_orders_customer_id
idx_orders_purchase_timestamp
idx_order_items_product_id
idx_order_items_seller_id
idx_order_payments_order_id
idx_customers_state
idx_sellers_state
idx_geolocation_zip
```

Ces index permettent d’améliorer les performances des requêtes, notamment sur les jointures et les analyses temporelles ou géographiques.

---

## Trigger et audit

Un trigger a été créé sur la table `orders`.

Son rôle est d’enregistrer automatiquement les changements de statut des commandes dans une table d’audit :

```text
audit_orders_status
```

Exemple de ligne d’audit obtenue :

```text
order_id   : b5359909123fa03c50bdb0cfed07f098
old_status : created
new_status : processing
```

Ce mécanisme montre que la base peut aussi assurer une traçabilité des modifications.
Dans un contexte e-commerce réel, cela permettrait de suivre automatiquement certains changements importants dans le cycle de vie des commandes.

---

## Base NoSQL MongoDB

Une base MongoDB a été créée :

```text
ecommerce_analytics
```

Elle contient une collection :

```text
geolocation
```

Cette collection stocke les données de géolocalisation sous forme de documents.

Après import, la collection contient :

```text
738 332 documents
```

MongoDB est utilisé ici comme complément à PostgreSQL.
PostgreSQL est adapté aux données relationnelles comme les clients, commandes, produits et paiements. MongoDB permet de représenter et d’interroger facilement des données géographiques sous forme documentaire.

Exemple de recherche MongoDB :

```javascript
db.geolocation.find(
  { geolocation_city: "sao paulo" }
)
```

Cette recherche retourne environ :

```text
79 927 documents
```

Cette partie démontre une architecture hybride combinant base relationnelle et base NoSQL.

---

## Pipeline ETL

Le pipeline ETL complet est orchestré par :

```text
etl/main.py
```

Il réalise les étapes suivantes :

1. extraction des tables depuis PostgreSQL ;
2. nettoyage des données ;
3. sauvegarde des fichiers dans `data/processed` ;
4. création du dataset analytique final dans `data/curated` ;
5. génération du rapport qualité.

Commande :

```bash
python etl/main.py
```

Résultat principal :

```text
data/curated/ecommerce_curated.csv
```

Dimensions du dataset final :

```text
113 425 lignes
36 colonnes
```

Ce pipeline permet de reproduire automatiquement toute la chaîne de traitement des données.

---

## Rapport qualité

Un rapport de qualité est généré automatiquement :

```text
reports/tableaux_resultats/data_quality_report.csv
```

Il contient pour chaque table :

* le nombre de lignes ;
* le nombre de colonnes ;
* le nombre de valeurs manquantes ;
* le pourcentage de valeurs manquantes ;
* le nombre de doublons.

Résultats principaux :

| Table            |  Lignes | Valeurs manquantes | Doublons |
| ---------------- | ------: | -----------------: | -------: |
| `customers`      |  99 441 |                  0 |        0 |
| `orders`         |  99 441 |              4 908 |        0 |
| `products`       |  32 951 |              1 838 |        0 |
| `sellers`        |   3 095 |                  0 |        0 |
| `order_items`    | 112 650 |                  0 |        0 |
| `order_payments` | 103 886 |                  0 |        0 |
| `geolocation`    | 738 327 |                  0 |        0 |

Les valeurs manquantes restantes dans `orders` et `products` ont été conservées lorsqu’elles avaient un sens métier, par exemple pour des commandes annulées ou non livrées.

---

## API FastAPI

L’API permet d’exposer les données curated sous forme de service.

Lancer l’API :

```bash
uvicorn api.main:app --reload
```

Documentation Swagger :

```text
http://127.0.0.1:8000/docs
```

### Endpoint `/health`

Permet de vérifier que l’API fonctionne.

Exemple de réponse :

```json
{
  "status": "ok",
  "message": "L'API fonctionne correctement."
}
```

### Endpoint `/api/v1/kpis`

Retourne les indicateurs globaux.

Exemple de réponse :

```json
{
  "total_orders": 99441,
  "total_customers": 99441,
  "total_sellers": 3095,
  "total_products": 32951,
  "total_revenue": 16008772.12,
  "average_order_value": 160.99
}
```

### Endpoint `/api/v1/revenue-by-state`

Retourne le chiffre d’affaires par État client.

Exemple de réponse :

```json
[
  {
    "customer_state": "SP",
    "total_revenue": 5998226.96,
    "total_orders": 41746
  },
  {
    "customer_state": "RJ",
    "total_revenue": 2144379.69,
    "total_orders": 12852
  }
]
```

---

## Tests automatisés

Les tests sont définis dans :

```text
tests/test_api.py
```

Lancer les tests :

```bash
pytest
```

Résultat obtenu :

```text
5 passed
```

Ces tests vérifient que l’API fonctionne correctement et que les principaux endpoints retournent les données attendues.

---

## Installation du projet

### 1. Se placer dans le projet

```bash
cd D:\EFREI\M2\Projets_fin_annee\Bloc_1_Olist_Data_Platform
```

### 2. Créer un environnement virtuel

```bash
py -3.11 -m venv .venv
```

### 3. Activer l’environnement virtuel

Sous Windows :

```bash
.venv\Scripts\activate
```

### 4. Installer les dépendances

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

---

## Configuration

Créer un fichier `.env` à la racine du projet.

Exemple :

```env
POSTGRES_HOST=localhost
POSTGRES_PORT=5432
POSTGRES_DB=ecommerce_analytics
POSTGRES_USER=postgres
POSTGRES_PASSWORD=your_password

MONGO_URI=mongodb://localhost:27017
MONGO_DB=ecommerce_analytics
MONGO_COLLECTION=geolocation
```

Le fichier `.env` ne doit pas être envoyé sur GitHub.

Un fichier `.env.example` est fourni pour documenter les variables nécessaires.

---

## Utilisation du projet

### 1. Créer les tables PostgreSQL

Exécuter dans pgAdmin :

```text
database/sql/create_tables.sql
```

### 2. Importer les données dans PostgreSQL

Depuis la racine du projet :

```bash
"C:\Program Files\PostgreSQL\16\bin\psql.exe" -U postgres -d ecommerce_analytics -f database/sql/import_data.sql
```

### 3. Lancer le pipeline ETL

```bash
python etl/main.py
```

### 4. Importer les données géographiques dans MongoDB

```bash
python database/nosql/import_geolocation.py
```

### 5. Lancer l’API

```bash
uvicorn api.main:app --reload
```

### 6. Lancer les tests

```bash
pytest
```

---

## Compétences Bloc 1 couvertes

### Base relationnelle PostgreSQL

Le projet met en place une base relationnelle structurée avec tables, clés primaires, clés étrangères, contraintes, vues, index et trigger.

### Base NoSQL MongoDB

Le projet met en place une base MongoDB contenant les données de géolocalisation sous forme de documents.

### Data Lake

Le projet organise les données en couches `raw`, `processed` et `curated`.

### Pipeline ETL

Le projet automatise l’extraction, le nettoyage, la transformation et la préparation du dataset analytique final.

### API d’accès aux données

Le projet expose les indicateurs e-commerce via une API FastAPI documentée avec Swagger.

### Tests

Le projet contient des tests automatisés permettant de vérifier le bon fonctionnement de l’API.

---

## Limites du projet

Le projet repose sur un dataset public et pédagogique.
Même si les données sont riches, elles ne représentent pas une architecture de production complète.

Limites principales :

* le Data Lake est local et basé sur des fichiers CSV ;
* il n’y a pas encore de stockage cloud ;
* l’API lit le fichier curated plutôt qu’une base analytique dédiée ;
* l’authentification API n’est pas encore mise en place ;
* le pipeline n’est pas encore orchestré avec un outil comme Airflow.

---

## Perspectives d’amélioration

Plusieurs améliorations peuvent être envisagées :

* ajouter Docker pour simplifier le lancement du projet ;
* connecter l’API directement à PostgreSQL ou à une base analytique ;
* ajouter un dashboard de visualisation ;
* mettre en place une authentification sur l’API ;
* utiliser Airflow pour orchestrer le pipeline ;
* stocker les données dans un vrai environnement cloud ;
* ajouter davantage de tests ;
* ajouter des logs plus détaillés dans le pipeline ETL ;
* créer des exports analytiques supplémentaires.

---

## Auteurs

Projet réalisé en binôme dans le cadre du Bloc 1.

Membres du binôme :

```text
Thelma LUM
Mai Dao
```

---
