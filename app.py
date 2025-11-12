import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

st.title("Horas Trabalhadas: Jan x Fev")

data_path = Path("data/horas.csv")
if not data_path.exists():
    st.warning("Coloque um arquivo em data/horas.csv com as colunas: funcionario, mes, horas_trabalhadas, horas_previstas, saldo.")
else:
    df = pd.read_csv(data_path)
    mes = st.selectbox("Mês", sorted(df["mes"].unique()))
    df_mes = df[df["mes"] == mes]
    fig = px.bar(df_mes, x="funcionario", y=["horas_trabalhadas","horas_previstas","saldo"], barmode="group", title=f"Comparativo - {mes}")
    st.plotly_chart(fig, use_container_width=True)
    st.dataframe(df_mes)
