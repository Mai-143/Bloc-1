# E-commerce Analytics Platform

## Bloc 1 — Concevoir et développer une architecture de stockage de données

---

# Présentation du projet

Ce projet a été réalisé dans le cadre du Bloc 1 du Master Data Engineering & IA.

L’objectif est de concevoir une architecture complète de stockage et de traitement de données e-commerce en utilisant :

* une base de données relationnelle
* une base de données NoSQL
* un pipeline ETL Python
* une architecture de type Data Lake
* un dataset analytique destiné à Power BI

Le projet repose sur le dataset Olist E-commerce.

---

# Architecture du projet

Bloc 1/
│
├── api/
│
├── dashboard/
│
├── data/
│   ├── raw/
│   │   ├── olist_customers_dataset.csv
│   │   ├── olist_orders_dataset.csv
│   │   ├── olist_order_items_dataset.csv
│   │   ├── olist_order_payments_dataset.csv
│   │   ├── olist_products_dataset.csv
│   │   ├── olist_sellers_dataset.csv
│   │   └── olist_geolocation_dataset.csv
│   │
│   ├── processed/
│   │   ├── customers_cleaned.csv
│   │   └── orders_cleaned.csv
│   │
│   └── curated/
│       └── ecommerce_curated.csv
│
├── database/
│   ├── sql/
│   │   ├── create_tables.sql
│   │   └── import_data.sql
│   │
│   └── nosql/
│       ├── import_mongodb.js
│       └── queries.mongodb
│
├── docs/
│
├── etl/
│   ├── extract.py
│   ├── transform.py
│   ├── load.py
│   ├── create_curated.py
│   └── main.py
│
└── README.md
```

---

# Technologies utilisées

## Bases de données

* PostgreSQL
* MongoDB

## Data Engineering

* Python
* Pandas
* SQLAlchemy
* Psycopg2

## Visualisation

* Power BI

---

# Architecture Data Lake

Le projet utilise une architecture de stockage en trois couches.

## Raw Layer

Contient les données brutes issues des fichiers CSV.

```text
data/raw
```

## Processed Layer

Contient les données nettoyées et transformées via le pipeline ETL.

```text
data/processed
```

## Curated Layer

Contient les datasets finaux prêts à être exploités dans Power BI.

```text
data/curated
```

---

# Base de données relationnelle

Les données structurées sont stockées dans PostgreSQL.

Tables utilisées :

* customers
* orders
* order_items
* order_payments
* products
* sellers

Les scripts SQL sont disponibles dans :

```text
database/sql
```

---

# Base de données NoSQL

MongoDB est utilisé pour stocker les données géographiques semi-structurées.

Collection utilisée :

* geolocation

Les scripts MongoDB sont disponibles dans :

```text
database/nosql
```

---

# Pipeline ETL

Le pipeline ETL a été développé en Python.

## extract.py

Extraction des données depuis PostgreSQL.

## transform.py

Nettoyage et transformation des données.

## load.py

Export des données nettoyées dans le dossier `processed`.

## create_curated.py

Fusion des tables et création du dataset analytique final.

## main.py

Orchestration complète du pipeline ETL.

---

# Dataset analytique

Le dataset final :

```text
data/curated/ecommerce_curated.csv
```

est utilisé dans Power BI pour construire les tableaux de bord analytiques.

---

# Dashboard Power BI

Le dashboard permet d’analyser :

* le chiffre d’affaires
* le volume de commandes
* les clients
* les paiements
* les vendeurs
* les tendances de ventes
* les données géographiques

---

# Compétences du Bloc 1 couvertes

## Bases de données relationnelles

Conception et gestion d’une base PostgreSQL.

## Bases de données NoSQL

Utilisation de MongoDB pour les données semi-structurées.

## Data Lake & Data Integration

Mise en place d’une architecture Raw / Processed / Curated avec pipeline ETL.

## API & Web Services

Préparation d’une architecture API dans le dossier `api`.

---

# Auteur

Mai DAO
Thelma LUM
