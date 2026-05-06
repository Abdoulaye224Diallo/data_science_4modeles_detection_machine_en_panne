# PredictMaint — Maintenance Prédictive Industrielle

## Description

PredictMaint est un projet de Data Science et Machine Learning permettant de prédire les pannes industrielles à partir de données de capteurs machines.

Le projet couvre l’ensemble de la chaîne de valeur d’un système intelligent :

- Préparation des données
- Machine Learning & Deep Learning
- Comparaison des modèles
- Interprétation des résultats
- Dashboard interactif
- API REST de prédiction

---

# Objectif du projet

L’objectif est de développer un système intelligent capable de :

- anticiper les pannes machines
- réduire les coûts de maintenance
- améliorer la disponibilité des équipements
- aider à la prise de décision industrielle

---

# Technologies utilisées

## Data Science
- Python
- Pandas
- NumPy
- Scikit-learn

## Deep Learning
- MLPClassifier

## Dashboard
- Streamlit
- Plotly

## API
- Flask

## Sauvegarde modèles
- Joblib

---

# Structure du projet

projet_data_science/

├── back/

│ ├── api/

│ │ └── app.py

│ │

│ ├── input_data/

│ │ └── predictive_maintenance_v3.csv

│ │

│ ├── save_model/

│ │ ├── rf_model.pkl

│ │ ├── logistic_model.pkl

│ │ ├── gb_model.pkl

│ │ ├── mlp_model.pkl

│ │ └── best_model.pkl

│ │

│ └── train_models/

│ ├── preprocess.py

│ ├── logistic_model.py

│ ├── random_forest_model.py

│ ├── gradient_boosting_model.py

│ ├── mlp_model.py

│ └── launch_all_model.py

│

├── front/

│ └── app_streamlit.py

│

└── README.md

---

# Dataset

Dataset utilisé :
Predictive Maintenance Dataset

Variables principales :

- vibration_rms
- temperature_motor
- pressure_level
- rpm
- current_phase_avg
- operating_mode
- ambient_temp
- hours_since_maintenance

Variable cible :

- failure_within_24h
    - 0 = pas de panne
    - 1 = panne

---

# Préparation des données

Étapes réalisées :

- nettoyage des données
- suppression du data leakage
- gestion des valeurs manquantes
- normalisation des données numériques
- encodage des variables catégorielles
- séparation train / test

---

# Modèles implémentés

## 1. Logistic Regression
Modèle baseline simple et interprétable.

## 2. Random Forest
Meilleur modèle du projet.

## 3. Gradient Boosting
Modèle performant pour les données tabulaires.

## 4. MLP (Deep Learning)
Réseau de neurones multicouche.

---

# Résultats des modèles

| Modèle | Accuracy | Recall | F1-score |
|--------|----------|--------|----------|
| Logistic Regression | 0.93 | 0.68 | 0.74 |
| Random Forest | 0.97 | 0.88 | 0.89 |
| Gradient Boosting | 0.96 | 0.83 | 0.85 |
| MLP | 0.95 | 0.79 | 0.82 |

---

# Meilleur modèle

Le modèle Random Forest a été retenu comme meilleur modèle grâce à :

- son excellent recall
- sa robustesse
- son bon équilibre global

---

# Dashboard Streamlit

Le projet inclut un dashboard interactif permettant :

- choisir un modèle
- simuler une machine
- prédire les risques de panne
- visualiser les indicateurs
- comparer les modèles

API Flask

Une API REST a été développée pour exposer les prédictions des modèles.

Fonctionnalités :

multi-modèles
prédiction temps réel
interprétation métier
recommandations automatiques
Lancer l’API
cd back/api
python app.py
Endpoint API
POST /predict
Exemple JSON
{
  "model": "rf",
  "machine_type": "CNC",
  "vibration_rms": 2.5,
  "temperature_motor": 60,
  "current_phase_avg": 25,
  "pressure_level": 30,
  "rpm": 1500,
  "operating_mode": "normal",
  "hours_since_maintenance": 120,
  "ambient_temp": 20
}
Réponse API
{
  "model_used": "rf",
  "prediction": 1,
  "probability": 0.62,
  "risk_level": "medium",
  "interpretation": "Risque modéré de panne",
  "recommendation": "Surveillance accrue recommandée"
}
Interprétation métier

Le système ne retourne pas uniquement une prédiction brute.

Il fournit également :

un niveau de risque
une interprétation métier
une recommandation opérationnelle
Compétences mobilisées
Data preprocessing
Machine Learning
Deep Learning
API REST
Dashboarding
Data visualization
Industrial AI
Auteur

Projet réalisé dans le cadre du cursus Data Engineering & AI.



## Lancer le dashboard

```bash
streamlit run front/app_streamlit.py
