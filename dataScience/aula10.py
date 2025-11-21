import streamlit as st
import pandas as pd

st.title("Dashboard de Vendas")

df = pd.read_csv("vendas.csv")

df["total"] = df["qtd"] * df["preco"]

st.write(df)

# agrupando por mês
df["data"] = pd.to_datetime(df["data"])
graf = df.groupby(df["data"].dt.month)["total"].sum()

st.bar_chart(graf)
