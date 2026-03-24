import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from scipy.stats import shapiro

# Charger les données
df = pd.read_csv("BeansDataSet.csv")
df.columns = df.columns.str.strip()

# Sidebar
st.sidebar.title("Beans & Pods")
menu = st.sidebar.selectbox("Navigation", ["Accueil", "Statistiques", "Graphiques", "Analyse", "GitHub"])

# ---------------- ACCUEIL ----------------
if menu == "Accueil":
    st.title("Analyse Beans & Pods ☕")
    st.write("Application d'analyse statistique des ventes")

    st.subheader("Aperçu des données")
    st.write(df.head())

# ---------------- STATISTIQUES ----------------
elif menu == "Statistiques":

    st.subheader("Statistiques descriptives")

    st.write("Moyenne")
    st.write(df.mean(numeric_only=True))

    st.write("Médiane")
    st.write(df.median(numeric_only=True))

    st.write("Variance")
    st.write(df.var(numeric_only=True))

    st.write("Écart-type")
    st.write(df.std(numeric_only=True))

    etendue = df.max(numeric_only=True) - df.min(numeric_only=True)
    st.write("Étendue")
    st.write(etendue)

    st.subheader("Corrélation")
    corr = df.corr(numeric_only=True)
    st.write(corr)

    st.subheader("Test de normalité (Espresso)")
    stat, val = shapiro(df["Espresso"])
    st.write(f"Statistique = {stat}")

    if val > 0.05:
        st.write("Les données suivent une distribution normale")
    else:
        st.write("Les données ne suivent pas une distribution normale")

# ---------------- GRAPHIQUES ----------------
elif menu == "Graphiques":

    st.subheader("Histogramme")
    fig, ax = plt.subplots()
    df["Espresso"].hist(bins=20, ax=ax)
    st.pyplot(fig)

    st.subheader("Boîte à moustaches")
    fig, ax = plt.subplots()
    ax.boxplot(df["Espresso"], vert=False)
    st.pyplot(fig)

    st.subheader("Ventes totales")
    fig, ax = plt.subplots()
    df.sum(numeric_only=True).plot(kind="bar", ax=ax)
    st.pyplot(fig)

    st.subheader("Ventes par canal")
    fig, ax = plt.subplots()
    df.groupby("Channel").sum(numeric_only=True).plot(kind="bar", ax=ax)
    st.pyplot(fig)

    st.subheader("Ventes par région")
    fig, ax = plt.subplots()
    df.groupby("Region").sum(numeric_only=True).plot(kind="bar", ax=ax)
    st.pyplot(fig)

    st.subheader("Heatmap corrélation")
    fig, ax = plt.subplots()
    sns.heatmap(df.corr(numeric_only=True), annot=True, cmap="coolwarm", ax=ax)
    st.pyplot(fig)

# ---------------- ANALYSE ----------------
elif menu == "Analyse":

    st.subheader("Analyse des résultats")

    # Produit le plus vendu
    produit = df.sum(numeric_only=True).idxmax()
    st.write("Le produit le plus vendu est :", produit)

    # Canal le plus performant
    canal = df.groupby("Channel").sum(numeric_only=True).sum(axis=1).idxmax()
    st.write("Le canal le plus performant est :", canal)

    # Région la plus performante
    region = df.groupby("Region").sum(numeric_only=True).sum(axis=1).idxmax()
    st.write("La région la plus performante est :", region)

    # Recommandations
    st.subheader("Recommandations")

    st.write("- Investir davantage dans le canal le plus performant")
    st.write("- Promouvoir le produit le plus vendu")
    st.write("- Concentrer les efforts marketing sur la meilleure région")

# ---------------- GITHUB ----------------
else:
    st.subheader("Lien GitHub du projet")

    lien = st.text_input("Entrer le lien GitHub :")

    if lien:
        st.write("Lien du projet :")
        st.write(lien)

    st.write("Exemple : https://github.com/Yancoding05/beans-project")