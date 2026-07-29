# 📊 Prédiction du Churn Client – Tunisie Telecom

## 📖 Présentation du projet

Ce projet a été réalisé dans le cadre d'un projet de **Data Science & Business Intelligence**.

L'objectif est de développer un système intelligent permettant de **prédire le risque de churn (départ des clients)** grâce au Machine Learning et d'aider les décideurs à analyser les données à l'aide d'un tableau de bord interactif Power BI.

Le projet suit la méthodologie **CRISP-DM**, depuis la compréhension du problème jusqu'au déploiement de la solution.

---

# 🎯 Objectifs

Les principaux objectifs sont :

- Générer un jeu de données réaliste de clients Tunisie Telecom.
- Préparer et nettoyer les données.
- Réaliser une analyse exploratoire (EDA).
- Construire plusieurs modèles de Machine Learning.
- Comparer les performances des modèles.
- Sélectionner le meilleur modèle.
- Déployer le modèle dans une application web Streamlit.
- Concevoir un tableau de bord décisionnel Power BI.

---

# 🛠️ Technologies utilisées

## Langages

- Python

## Bibliothèques Python

- Pandas
- NumPy
- Scikit-Learn
- XGBoost
- Joblib
- Streamlit
- Plotly
- Matplotlib
- Faker
- OpenPyXL

## Outils

- VS Code
- Jupyter Notebook
- Power BI Desktop

---

# 📂 Structure du projet

```text
PROJET_CHURN/
│
├── dashboard/
│   ├── Dashboard_Churn_TunisieTelecom_Final.pbix
│   └── archives/
│
├── data/
│   ├── clients_tunisie_telecom.csv
│   └── clients_clean.csv
│
├── deployment/
│   ├── app.py
│   ├── style.css
│   ├── requirements.txt
│   └── assets/
│       ├── logo.png
│       └── background.jpg
│
├── models/
│   ├── logistic_regression.pkl
│   ├── decision_tree.pkl
│   ├── random_forest.pkl
│   ├── final_xgboost_model.pkl
│   └── scaler.pkl
│
├── notebooks/
│
├── reports/
│   ├── Dashboard.pdf
│   ├── Rapport_PFE.docx
│   ├── Rapport_PFE.pdf
│   ├── Journal_Projet.docx
│   └── README_images/
│
├── README.md
└── requirements.txt
```

---

# 📁 Description des dossiers

## dashboard

Contient le tableau de bord décisionnel développé avec Power BI.

## data

Contient les jeux de données utilisés durant le projet.

- clients_tunisie_telecom.csv
- clients_clean.csv

## deployment

Contient l'application web développée avec Streamlit.

## models

Contient les modèles Machine Learning sauvegardés.

## notebooks

Contient tous les notebooks du projet :

- Génération des données
- Préparation des données
- Analyse exploratoire
- Modélisation
- Évaluation
- Déploiement

## reports

Contient :

- le rapport du projet
- le journal de travail
- le dashboard exporté
- les captures d'écran

---

# ⚙️ Installation

## Cloner le projet

```bash
git clone https://github.com/votre-compte/Projet_Churn.git
```

## Installer les dépendances

```bash
pip install -r requirements.txt
```

---

# ▶️ Lancer l'application

Se placer dans le dossier deployment :

```bash
cd deployment
```

Puis lancer Streamlit :

```bash
streamlit run app.py
```

L'application sera disponible à l'adresse :

```
http://localhost:8501
```

---

# 🤖 Modèles Machine Learning

Les modèles entraînés sont :

- Logistic Regression
- Decision Tree
- Random Forest
- XGBoost

Après comparaison des performances, **XGBoost** a été retenu comme modèle final grâce à ses excellents résultats.

---

# 📊 Tableau de bord Power BI

Le tableau de bord est composé de deux pages.

## 1️⃣ Vue d'ensemble

Cette page présente :

- Nombre total de clients
- Clients churn
- Clients fidèles
- Taux de churn
- Âge moyen
- Ancienneté moyenne
- Réclamations moyennes

Elle contient également des segments permettant de filtrer les données par :

- Région
- Sexe
- Type d'offre
- Churn

Un bouton de réinitialisation permet de revenir rapidement à la vue globale.

---

## 2️⃣ Analyse détaillée

Cette page présente :

- Satisfaction moyenne
- Qualité du réseau
- Stabilité Internet
- Consommation moyenne
- Répartition des clients selon la satisfaction
- Analyse des réclamations

Tous les graphiques sont interactifs.

---

# 📈 Résultats obtenus

Le modèle **XGBoost** est le modèle retenu.

Performances obtenues :

| Indicateur | Valeur |
|------------|---------|
| Accuracy | 99,47 % |
| Precision | 100 % |
| Recall | 96,19 % |
| F1-Score | 98,06 % |

Le modèle permet de prédire efficacement le risque de churn des clients.

---

# 📸 Captures d'écran

## Application Streamlit

![Application](reports/README_images/streamlit_accueil.png)

---

## Résultat de la prédiction

![Prediction](reports/README_images/prediction.png)

---

## Dashboard Power BI – Vue d'ensemble

![Dashboard](reports/README_images/dashboard_vue_ensemble.png)

---

## Dashboard Power BI – Analyse détaillée

![Dashboard](reports/README_images/dashboard_analyse.png)

---

# 🔄 Méthodologie CRISP-DM

Le projet suit les six phases de la méthodologie CRISP-DM :

1. Business Understanding
2. Data Understanding
3. Data Preparation
4. Modeling
5. Evaluation
6. Deployment

---

# 👩‍💻 Auteur

**Ghofran Maaoui**

Étudiante en 4ᵉ année – Data Science & Intelligence Artificielle

ESPRIT Monastir

Projet réalisé dans le cadre d'un stage de fin d'année.

---

# 📄 Licence

Ce projet a été réalisé dans un cadre académique et pédagogique.

Tous les droits sont réservés à l'auteure.