import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Charger les données
df = pd.read_csv("BeansDataSet.csv")
df.columns = df.columns.str.strip()

# Sidebar
st.sidebar.title("Beans & Pods")
menu = st.sidebar.selectbox("Navigation", ["Accueil", "Analyse", "Graphiques"])

# ---------------- ACCUEIL ----------------
if menu == "Accueil":
    st.markdown("""
    <div style='text-align:center'>
    <h1> Analyse des ventes Beans & Pods </h1>
    <p style='color:blue'> Application simple avec Streamlit </p>
    </div>
    """, unsafe_allow_html=True)

    st.caption("Projet Data Science")

    st.write(df.head())

# ---------------- ANALYSE ----------------
elif menu == "Analyse":

    st.subheader("Filtrer les données")

    # filtre canal
    canal = st.selectbox("Choisir un canal :", df["Channel"].unique())
    df_canal = df[df["Channel"] == canal]
    st.write(df_canal)

    # filtre région
    region = st.selectbox("Choisir une région :", df["Region"].unique())
    df_region = df[df["Region"] == region]
    st.write(df_region)

    # total ventes
    st.subheader("Total des ventes")
    total = df.sum(numeric_only=True)
    st.write(total)

# ---------------- GRAPHIQUES ----------------
else:
    st.subheader("Graphiques")

    # Graphique total
    fig, ax = plt.subplots()
    df.sum(numeric_only=True).plot(kind="bar", ax=ax)
    plt.title("Ventes totales")
    st.pyplot(fig)

    # Graphique par canal
    fig, ax = plt.subplots()
    df.groupby("Channel").sum(numeric_only=True).plot(kind="bar", ax=ax)
    plt.title("Ventes par canal")
    st.pyplot(fig)

    # Graphique par région
    fig, ax = plt.subplots()
    df.groupby("Region").sum(numeric_only=True).plot(kind="bar", ax=ax)
    plt.title("Ventes par région")
    st.pyplot(fig)

    # Heatmap
    st.subheader("Corrélation")
    corr = df.corr(numeric_only=True)

    fig, ax = plt.subplots()
    sns.heatmap(corr, annot=True, cmap="coolwarm", ax=ax)
    st.pyplot(fig)