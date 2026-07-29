# ==========================================================
# IMPORTATION DES BIBLIOTHÈQUES
# ==========================================================

# Création de l'interface web
import streamlit as st

# Manipulation des données
import pandas as pd

# Chargement des modèles sauvegardés
import joblib

# Gestion des chemins des fichiers
import os
import base64
import numpy as np
# ==========================================================
# CONFIGURATION DE LA PAGE
# ==========================================================

st.set_page_config(

    # Titre affiché dans l'onglet du navigateur
    page_title="Prédiction du Churn",

    # Icône
    page_icon="📱",

    # Utilisation de toute la largeur
    layout="wide"

)
# =====================================================
# CHARGEMENT DE L'IMAGE DE FOND
# =====================================================

def get_base64(file_path):
    with open(file_path, "rb") as image_file:
        return base64.b64encode(image_file.read()).decode()


background = get_base64("assets/background.png")

st.markdown(
    f"""
    <style>

    .stApp{{
        background-image:url("data:image/png;base64,{background}");
        background-size:cover;
        background-position:center;
        background-repeat:no-repeat;
        background-attachment:fixed;
    }}

    </style>
    """,
    unsafe_allow_html=True
)

# ==========================================================
# CHARGEMENT DU FICHIER CSS
# ==========================================================

# Ouverture du fichier CSS

with open("style.css") as css:

    st.markdown(

        f"<style>{css.read()}</style>",

        unsafe_allow_html=True

    )

    # ==========================================================
# TITRE DE L'APPLICATION
# ==========================================================

# ======================================================
# LOGO
# ======================================================

st.image(
    "assets/logo.png",
    width=180
)

# ======================================================
# TITRE
# ======================================================

st.markdown(
    """
    <h1 class="main-title">
        Prédiction du Churn Client
    </h1>
    """,
    unsafe_allow_html=True
)

st.markdown(
    """
    <h3 class="sub-title">
        Projet Machine Learning - Tunisie Telecom
    </h3>
    """,
    unsafe_allow_html=True
)

# ==========================================================
# CHARGEMENT DES MODÈLES
# ==========================================================

# Dossier courant

BASE_DIR = os.path.dirname(

    os.path.abspath(__file__)

)

# Dossier contenant les modèles

MODELS_DIR = os.path.join(

    BASE_DIR,

    "..",

    "models"

)

# Chargement Logistic Regression

logistic_model = joblib.load(

    os.path.join(

        MODELS_DIR,

        "logistic_regression.pkl"

    )

)

# Chargement Decision Tree

decision_tree_model = joblib.load(

    os.path.join(

        MODELS_DIR,

        "decision_tree.pkl"

    )

)

# Chargement Random Forest

random_forest_model = joblib.load(

    os.path.join(

        MODELS_DIR,

        "random_forest.pkl"

    )

)

# Chargement XGBoost

xgb_model = joblib.load(

    os.path.join(

        MODELS_DIR,

        "final_xgboost_model.pkl"

    )

)

# Chargement du StandardScaler

scaler = joblib.load(

    os.path.join(

        MODELS_DIR,

        "scaler.pkl"

    )

)

# ==========================================================
# VÉRIFICATION DU CHARGEMENT
# ==========================================================

st.success(

    "Les modèles ont été chargés avec succès."

)


# ==========================================================
# FORMULAIRE DE SAISIE DES INFORMATIONS DU CLIENT
# ==========================================================

st.markdown("---")

with st.container():

    st.markdown("## 👤 Informations du client")

    # ======================================================
    # DEUX COLONNES
    # ======================================================

    col1, col2 = st.columns(2)

    # ==========================
    # Première colonne
    # ==========================

    with col1:

        age = st.number_input(
            "Âge",
            min_value=18,
            max_value=100,
            value=30
        )

        anciennete = st.number_input(
            "Ancienneté (mois)",
            min_value=0,
            max_value=240,
            value=12
        )

        consommation_data = st.number_input(
            "Consommation Data (Go)",
            min_value=0.0,
            value=20.0
        )

        consommation_appels = st.number_input(
            "Consommation Appels",
            min_value=0,
            value=100
        )

        nb_reclamations = st.number_input(
            "Nombre de réclamations",
            min_value=0,
            max_value=20,
            value=2
        )

    # ==========================
    # Deuxième colonne
    # ==========================

    with col2:

        qualite_reseau = st.slider(
            "Qualité Réseau",
            1,
            5,
            3
        )

        stabilite_internet = st.slider(
            "Stabilité Internet",
            1,
            5,
            3
        )

        satisfaction_prix = st.slider(
            "Satisfaction Prix",
            1,
            5,
            3
        )

        satisfaction_globale = st.slider(
            "Satisfaction Globale",
            1,
            5,
            3
        )

        probleme_facturation = st.selectbox(
            "Problème de Facturation",
            [
                "Non",
                "Oui"
            ]
        )

    # ======================================================
    # INFORMATIONS GÉNÉRALES
    # ======================================================

    st.markdown("---")

    col3, col4, col5 = st.columns(3)

    with col3:

        sexe = st.selectbox(
            "Sexe",
            [
                "Femme",
                "Homme"
            ]
        )

    with col4:

        region = st.selectbox(
            "Région",
            [
                "Centre",
                "Nord",
                "Sud",
                "Tunis"
            ]
        )

    with col5:

        type_offre = st.selectbox(
            "Type d'offre",
            [
                "Postpayé",
                "Prépayé"
            ]
        )

    # ======================================================
    # BOUTONS
    # ======================================================

    st.markdown("---")

    col_btn1, col_btn2 = st.columns(2)

    with col_btn1:

        predict_button = st.button(
            "🔍 Prédire le Churn",
            use_container_width=True
        )

    with col_btn2:

        reset_button = st.button(
            "🔄 Réinitialiser",
            use_container_width=True
        )

    if reset_button:
        st.rerun()

# ==========================================================
# ENCODAGE DES DONNÉES UTILISATEUR
# ==========================================================

# Ce bloc est exécuté uniquement lorsque
# l'utilisateur clique sur le bouton

if predict_button:

    # ------------------------------------------------------
    # Encodage du sexe
    # Femme = 0
    # Homme = 1
    # ------------------------------------------------------

    sexe_m = 1 if sexe == "Homme" else 0


    # ------------------------------------------------------
    # Encodage du problème de facturation
    # Non = 0
    # Oui = 1
    # ------------------------------------------------------

    probleme_facturation = 1 if probleme_facturation == "Oui" else 0


    # ------------------------------------------------------
    # Encodage de la région
    #
    # Lors de l'entraînement, on a utilisé
    # pd.get_dummies(drop_first=True)
    #
    # Les colonnes créées sont :
    # Region_Nord
    # Region_Sud
    # Region_Tunis
    #
    # La région "Centre" est la catégorie de référence.
    # ------------------------------------------------------

    region_nord = 0
    region_sud = 0
    region_tunis = 0

    if region == "Nord":

        region_nord = 1

    elif region == "Sud":

        region_sud = 1

    elif region == "Tunis":

        region_tunis = 1


    # ------------------------------------------------------
    # Encodage du type d'offre
    #
    # Postpayé = 0
    # Prépayé = 1
    # ------------------------------------------------------

    type_offre_prepaye = 1 if type_offre == "Prépayé" else 0


    # ------------------------------------------------------
    # Création du DataFrame
    # Les colonnes doivent être exactement
    # dans le même ordre que pendant l'entraînement.
    # ------------------------------------------------------

    client = pd.DataFrame({

        "Age": [age],

        "Anciennete_Mois": [anciennete],

        "Consommation_Data": [consommation_data],

        "Consommation_Appels": [consommation_appels],

        "Nb_Reclamations": [nb_reclamations],

        "Qualite_Reseau": [qualite_reseau],

        "Stabilite_Internet": [stabilite_internet],

        "Satisfaction_Prix": [satisfaction_prix],

        "Satisfaction_Globale": [satisfaction_globale],

        "Probleme_Facturation": [probleme_facturation],

        "Sexe_M": [sexe_m],

        "Region_Nord": [region_nord],

        "Region_Sud": [region_sud],

        "Region_Tunis": [region_tunis],

        "Type_Offre_Prépayé": [type_offre_prepaye]

    })


    # ------------------------------------------------------
    # Affichage des données saisies
    # (utile pour vérifier avant la prédiction)
    # ------------------------------------------------------

    st.markdown("---")

    st.subheader("Informations saisies")

    st.dataframe(client)

    # ==========================================================
# STANDARDISATION DES DONNÉES
# ==========================================================

    # Les modèles Logistic Regression et XGBoost ont été
    # entraînés sur des données standardisées.
    # On applique donc le même scaler.

    client_scaled = scaler.transform(client)


# ==========================================================
# PRÉDICTIONS DES MODÈLES
# ==========================================================

    # -----------------------------
    # Logistic Regression
    # -----------------------------

    prediction_logistic = logistic_model.predict(
        client_scaled
    )[0]

    probabilite_logistic = logistic_model.predict_proba(
        client_scaled
    )[0][1]


    # -----------------------------
    # Decision Tree
    # -----------------------------

    prediction_tree = decision_tree_model.predict(
        client
    )[0]

    probabilite_tree = decision_tree_model.predict_proba(
        client
    )[0][1]


    # -----------------------------
    # Random Forest
    # -----------------------------

    prediction_rf = random_forest_model.predict(
        client
    )[0]

    probabilite_rf = random_forest_model.predict_proba(
        client
    )[0][1]


    # -----------------------------
    # XGBoost
    # -----------------------------

    prediction_xgb = xgb_model.predict(
        client_scaled
    )[0]

    probabilite_xgb = xgb_model.predict_proba(
        client_scaled
    )[0][1]
   

   # ==========================================================
# AFFICHAGE DES RÉSULTATS DES MODÈLES
# ==========================================================

    st.markdown("---")

    st.header("Résultats des modèles")

    # Fonction pour convertir 0/1 en texte
    def afficher_prediction(pred):

        if pred == 1:
            return "Churn"

        return "Pas de Churn"


    # Création du tableau récapitulatif
    resultats = pd.DataFrame({

        "Modèle": [

            "Logistic Regression",

            "Decision Tree",

            "Random Forest",

            "XGBoost"

        ],

        "Prédiction": [

            afficher_prediction(prediction_logistic),

            afficher_prediction(prediction_tree),

            afficher_prediction(prediction_rf),

            afficher_prediction(prediction_xgb)

        ],

        "Probabilité (%)": [

            round(probabilite_logistic * 100,2),

            round(probabilite_tree * 100,2),

            round(probabilite_rf * 100,2),

            round(probabilite_xgb * 100,2)

        ]

    })
    st.markdown("---")

    st.subheader("📊 Comparaison des modèles")
    st.dataframe(
        resultats,
        use_container_width=True
    )

    # ==========================================================
# SÉLECTION DU MEILLEUR MODÈLE
# ==========================================================

    meilleur_modele = "XGBoost"
    st.success(
    f"🏆 Meilleur modèle : {meilleur_modele}"
)

    meilleure_prediction = prediction_xgb

    meilleure_probabilite = probabilite_xgb

    # ==========================================================
# RÉSULTAT FINAL
# ==========================================================

    st.markdown("---")

    st.header("Résultat final")

    if meilleure_prediction == 1:

        st.error(

            "Le client risque de quitter Tunisie Telecom."

        )

    else:

        st.success(

            "Le client est fidèle."

        )

    st.metric(

        label="Probabilité de churn",

        value=f"{meilleure_probabilite*100:.2f}%"

    )

    st.progress(

        float(meilleure_probabilite)
    )


    # ==========================================================
# INFORMATIONS COMPLÉMENTAIRES
# ==========================================================

    st.markdown("---")

    st.subheader("Meilleur modèle utilisé")

    st.info(

        """
        Modèle sélectionné : XGBoost

        Accuracy : 99.73 %

        Ce modèle est celui qui a obtenu les meilleures performances
        lors de la phase d'évaluation.
        """
    )


    st.subheader("Résumé du client")

    st.write(client)
    st.markdown("---")
    # ==========================================================
# TABLEAU DE BORD BUSINESS INTELLIGENCE (POWER BI)
# ==========================================================
st.markdown("---")
st.subheader("📊 Tableau de bord Business Intelligence")
if st.button("📊 Ouvrir le Dashboard Power BI"):
    dashboard_path = os.path.join(
        os.path.dirname(BASE_DIR),
        "dashboard",
        "Dashboard_Churn_TunisieTelecom_Final.pbix"
    )
    if os.path.exists(dashboard_path):
        os.startfile(dashboard_path)
    else:
        st.error(
            f"Le fichier Dashboard est introuvable à l'emplacement : {dashboard_path}"
        )
# ==========================================================
# ==========================================================
st.markdown(
"""
<div style='text-align:center'>

<b>Projet de prédiction du churn client</b>

<br>

Tunisie Telecom

<br><br>

Réalisé avec Python • Streamlit • Machine Learning

</div>
""",
unsafe_allow_html=True
)