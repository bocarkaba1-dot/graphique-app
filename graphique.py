import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd
import streamlit as st

# Charger dataset
df = sns.load_dataset("flights")

# Colonnes numériques uniquement
colonnes_num = df.select_dtypes(include=['number']).columns.tolist()

st.title("Manipulation de données et création des graphiques")

# Choix du dataset
st.selectbox("Quel dataset veux-tu utiliser ?", ["flights"])
st.dataframe(df)

# Sélecteurs X / Y
Year = st.selectbox("Choisissez la colonne X", colonnes_num)
Passenger = st.selectbox("Choisissez la colonne Y", colonnes_num)

# Type de graphique
type_graphique = st.selectbox(
    "Quel graphique veux-tu utiliser ?",
    ["bar_chart", "scatter_chart", "line_chart"]
)

# --- GRAPHIQUES PRINCIPAUX ---
fig, ax = plt.subplots(figsize=(8, 6))

if type_graphique == "scatter_chart":
    sns.scatterplot(x=Year, y=Passenger, data=df, ax=ax)
    ax.set_title(f"Nuage de points : {Passenger} vs {Year}")

elif type_graphique == "bar_chart":
    sns.barplot(x=Year, y=Passenger, data=df, ax=ax)
    ax.set_title(f"Diagramme en barres : {Passenger} vs {Year}")

elif type_graphique == "line_chart":
    sns.lineplot(x=Year, y=Passenger, data=df, ax=ax)
    ax.set_title(f"Graphique en ligne : {Passenger} vs {Year}")

st.pyplot(fig)
plt.close(fig)

# --- CASE À COCHER POUR AFFICHER LA MATRICE ---
show_corr = st.checkbox("Afficher la matrice de corrélation")

if show_corr:
    st.subheader("Ma matrice de corrélation")

    fig_corr, ax_corr = plt.subplots(figsize=(8, 6))

    sns.heatmap(
        df.select_dtypes(include="number").corr(),
        cmap=sns.color_palette("vlag", as_cmap=True),
        annot=True,
        fmt=".2f",
        ax=ax_corr
    )

    ax_corr.set_title("Matrice de corrélation")

    st.pyplot(fig_corr)
    plt.close(fig_corr)
