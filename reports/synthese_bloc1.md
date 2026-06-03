# Synthèse du projet Bloc 1 — Olist Data Platform

## Contexte du projet

Ce projet a été réalisé dans le cadre du Bloc 1 de la certification RNCP36739 — Expert en Ingénierie de Données.

L’objectif principal était de concevoir une architecture de stockage et d’accès aux données à partir d’un cas e-commerce réel. Pour cela, nous avons utilisé le dataset Olist, qui contient des données liées aux commandes, clients, produits, vendeurs, paiements et informations de géolocalisation.

L’enjeu du projet n’était pas simplement de manipuler des fichiers CSV, mais de construire une plateforme de données structurée, capable de stocker les données, de les transformer, de les contrôler et de les exposer via une API.

## Problématique

La problématique retenue est la suivante :

Comment concevoir une architecture de stockage et d’accès aux données permettant d’exploiter efficacement les données e-commerce Olist ?

Pour répondre à cette problématique, nous avons mis en place une architecture combinant PostgreSQL, MongoDB, un Data Lake local, un pipeline ETL Python et une API FastAPI.

## Architecture mise en place

Le projet repose sur plusieurs briques complémentaires.

La première brique est une base relationnelle PostgreSQL. Elle permet de stocker les données structurées du domaine e-commerce, comme les clients, les commandes, les produits, les vendeurs, les articles commandés et les paiements.

La deuxième brique est une base MongoDB. Elle est utilisée pour stocker les données de géolocalisation sous forme de documents. Ce choix permet de montrer une approche NoSQL complémentaire à PostgreSQL.

La troisième brique est une organisation de type Data Lake local. Les données sont séparées en trois couches : raw, processed et curated. Cette séparation permet de garder les données brutes intactes, de stocker les données nettoyées, puis de produire un dataset final prêt pour l’analyse.

La quatrième brique est un pipeline ETL Python. Il automatise l’extraction, le nettoyage, la sauvegarde des données nettoyées, la création du dataset analytique final et la génération d’un rapport qualité.

Enfin, une API FastAPI a été développée pour exposer les principaux indicateurs e-commerce sous forme de endpoints documentés.

## Base relationnelle PostgreSQL

Une base PostgreSQL nommée `ecommerce_analytics` a été créée.

Elle contient les tables principales suivantes :

* `customers`
* `orders`
* `products`
* `sellers`
* `order_items`
* `order_payments`
* `geolocation`

Les données brutes Olist ont été importées dans ces tables. Les volumes importés sont importants, avec par exemple 99 441 clients, 99 441 commandes, 112 650 articles commandés et plus d’un million de lignes de géolocalisation.

La base relationnelle a été structurée avec des clés primaires et des clés étrangères. Cela permet de garantir la cohérence entre les tables. Par exemple, une commande est reliée à un client, un article commandé est relié à une commande, un produit et un vendeur, et les paiements sont reliés aux commandes.

Des contraintes ont également été ajoutées pour éviter certaines incohérences, comme des montants négatifs.

## Requêtes analytiques SQL

Des requêtes SQL ont été développées afin d’exploiter les données et de produire des indicateurs métier.

Ces requêtes permettent notamment de calculer :

* le nombre total de commandes ;
* la répartition des commandes par statut ;
* le chiffre d’affaires total ;
* le chiffre d’affaires par type de paiement ;
* le chiffre d’affaires par État client ;
* le nombre de commandes par mois ;
* les catégories de produits les plus rentables ;
* les vendeurs les plus performants.

Les résultats obtenus montrent que la base contient 99 441 commandes, dont 96 478 livrées. Le chiffre d’affaires total calculé à partir des paiements est de 16 008 872,12.

L’analyse géographique montre que l’État de São Paulo est le principal contributeur au chiffre d’affaires, suivi par Rio de Janeiro et Minas Gerais.

Ces résultats montrent que PostgreSQL n’est pas seulement utilisé comme espace de stockage, mais aussi comme outil d’analyse relationnelle.

## Vues, index et trigger

Des vues SQL ont été créées afin de simplifier l’accès aux données analytiques.

La vue `v_orders_enriched` regroupe les informations principales des commandes, clients et paiements. La vue `v_revenue_by_state` permet d’obtenir rapidement le chiffre d’affaires par État. La vue `v_monthly_revenue` permet de suivre l’évolution du chiffre d’affaires par mois.

Des index ont été ajoutés sur les colonnes souvent utilisées dans les jointures et les filtres, comme `customer_id`, `order_id`, `product_id`, `seller_id`, `order_purchase_timestamp` et `customer_state`. Ces index permettent d’améliorer les performances des requêtes.

Un trigger d’audit a aussi été mis en place sur la table `orders`. Il permet d’enregistrer automatiquement les changements de statut des commandes dans une table dédiée. Ce mécanisme montre que la base peut aussi assurer une traçabilité des modifications.

## Base NoSQL MongoDB

MongoDB a été utilisé pour stocker les données de géolocalisation.

Une base MongoDB nommée `ecommerce_analytics` a été créée, avec une collection `geolocation`.

Les données de géolocalisation ont été importées automatiquement avec un script Python. Après nettoyage et suppression des doublons, la collection contient 738 332 documents.

MongoDB est utilisé ici comme complément à PostgreSQL. Les données relationnelles principales sont stockées dans PostgreSQL, tandis que les données géographiques sont représentées sous forme documentaire dans MongoDB.

Une recherche sur la ville de São Paulo retourne environ 79 927 documents, ce qui montre que les données sont bien accessibles et interrogeables dans MongoDB.

## Data Lake local

Le projet utilise une organisation de type Data Lake local avec trois couches :

* `data/raw/`
* `data/processed/`
* `data/curated/`

La couche `raw` contient les fichiers CSV originaux. Ces fichiers sont conservés sans modification afin de garder une trace fiable des sources.

La couche `processed` contient les tables nettoyées une par une. Les transformations réalisées incluent la suppression des doublons, la conversion des dates, la standardisation des villes et États, ainsi que la correction des types numériques.

La couche `curated` contient le fichier final `ecommerce_curated.csv`. Ce dataset regroupe les informations principales des commandes, clients, produits, vendeurs, articles et paiements. Il contient 113 425 lignes et 36 colonnes.

Cette organisation permet de séparer clairement les étapes de traitement des données et de rendre le projet plus lisible et maintenable.

## Pipeline ETL

Le pipeline ETL est orchestré par le fichier `etl/main.py`.

Il exécute automatiquement les étapes suivantes :

1. extraction des données depuis PostgreSQL ;
2. nettoyage des tables ;
3. sauvegarde des fichiers nettoyés dans `data/processed` ;
4. création du dataset analytique final dans `data/curated` ;
5. génération d’un rapport de qualité des données.

Le pipeline peut être lancé avec une seule commande :

`python etl/main.py`

Cette automatisation est importante, car elle permet de reproduire facilement toute la chaîne de traitement.

## Rapport qualité

Un rapport de qualité est généré automatiquement dans `reports/tableaux_resultats/data_quality_report.csv`.

Ce rapport indique, pour chaque table, le nombre de lignes, le nombre de colonnes, le nombre de valeurs manquantes, le pourcentage de valeurs manquantes et le nombre de doublons.

L’audit montre que la majorité des tables ne contient plus de valeurs manquantes ni de doublons après nettoyage. Certaines valeurs manquantes ont été conservées lorsqu’elles avaient un sens métier, par exemple pour les commandes annulées ou non livrées.

Ce rapport permet de justifier les choix de nettoyage et de montrer que la qualité des données a été contrôlée.

## API FastAPI

Une API FastAPI a été développée afin d’exposer les données curated sous forme de service.

L’API contient plusieurs endpoints :

* `GET /`
* `GET /health`
* `GET /api/v1/kpis`
* `GET /api/v1/orders`
* `GET /api/v1/revenue-by-state`
* `GET /api/v1/orders-by-month`
* `GET /api/v1/revenue-by-month`
* `GET /api/v1/top-products`
* `GET /api/v1/top-sellers`

Le endpoint `/health` permet de vérifier que l’API fonctionne. Le endpoint `/api/v1/kpis` retourne les principaux indicateurs globaux, comme le nombre de commandes, le nombre de clients, le nombre de vendeurs, le nombre de produits, le chiffre d’affaires total et le panier moyen.

L’API est documentée automatiquement avec Swagger à l’adresse `http://127.0.0.1:8000/docs`.

## Tests automatisés

Des tests automatisés ont été ajoutés avec pytest.

Ils vérifient notamment :

* le bon fonctionnement du endpoint `/health` ;
* la présence des champs attendus dans `/api/v1/kpis` ;
* la cohérence des valeurs retournées ;
* le fonctionnement de `/api/v1/revenue-by-state` ;
* le respect de la limite dans `/api/v1/orders`.

Les tests passent correctement avec le résultat `5 passed`.

Cette étape montre que les endpoints principaux sont contrôlés automatiquement.

## Compétences Bloc 1 couvertes

Le projet couvre les compétences principales du Bloc 1.

La base relationnelle PostgreSQL permet de valider la conception et l’exploitation d’un modèle relationnel avec tables, clés, contraintes, requêtes, vues, index et trigger.

La base MongoDB permet de démontrer une approche NoSQL complémentaire, adaptée aux données de géolocalisation.

L’organisation Raw / Processed / Curated montre une logique de Data Lake local.

Le pipeline ETL démontre la capacité à automatiser l’extraction, la transformation et la préparation des données.

L’API FastAPI montre que les données peuvent être exposées de manière structurée et exploitable par d’autres applications.

## Limites du projet

Le projet reste basé sur un dataset public et pédagogique. Il ne correspond donc pas totalement à une architecture de production.

Le Data Lake est local et basé sur des fichiers CSV. Dans un contexte réel, il pourrait être remplacé par un stockage cloud. L’API lit le fichier curated, alors qu’une architecture plus avancée pourrait s’appuyer sur une base analytique dédiée.

L’authentification de l’API n’a pas été mise en place. De plus, le pipeline ETL est lancé manuellement et n’est pas encore orchestré avec un outil comme Airflow.

## Perspectives d’amélioration

Plusieurs améliorations sont possibles :

* ajouter Docker pour faciliter le lancement du projet ;
* connecter l’API directement à une base analytique ;
* ajouter un dashboard de visualisation ;
* mettre en place une authentification API ;
* orchestrer le pipeline avec Airflow ;
* stocker les données dans un environnement cloud ;
* ajouter davantage de tests ;
* enrichir les logs du pipeline ETL.

## Conclusion

Ce projet a permis de construire une plateforme de données e-commerce complète et cohérente.

Nous avons mis en place une base relationnelle PostgreSQL, une base NoSQL MongoDB, une organisation de type Data Lake, un pipeline ETL Python, une API FastAPI et des tests automatisés.

Le projet montre une démarche Data Engineering structurée, allant du stockage des données brutes jusqu’à l’exposition d’indicateurs via une API. Il répond ainsi aux attentes principales du Bloc 1 en démontrant la capacité à concevoir, organiser, transformer et rendre accessibles des données dans un environnement technique clair.
