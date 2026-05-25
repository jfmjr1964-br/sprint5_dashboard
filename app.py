import pandas as pd
import streamlit as st
import plotly.express as px

# Título obrigatório do Dashboard
st.header("Dashboard de Análise de Veículos")

# Lendo a base de dados oficial
car_data = pd.read_csv(
    "https://practicum-content.s3.us-west-1.amazonaws.com/datasets/vehicles_us.csv")

# Exibindo a quantidade total de veículos da base
st.write(
    f"A base de dados contém um total de **{car_data.shape[0]}** veículos cadastrados.")

st.write("---")

# COMPONENTE INTERATIVO OBRIGATÓRIO: Caixas de seleção para o usuário escolher o gráfico
st.subheader("Selecione as visualizações que deseja analisar:")

exibir_histograma = st.checkbox("Ver Histograma (Distribuição do Odômetro)")
exibir_dispersao = st.checkbox("Ver Gráfico de Dispersão (Preço vs. Odômetro)")

# Condicional para exibir o Histograma se a caixa for marcada
if exibir_histograma:
    st.write("### Distribuição Quilometragem (Odômetro)")
    fig_hist = px.histogram(car_data, x="odometer", labels={
                            "odometer": "Odômetro (Milhas)"})
    st.plotly_chart(fig_hist, use_container_width=True)

# Condicional para exibir o Gráfico de Dispersão se a caixa for marcada
if exibir_dispersao:
    st.write("### Relação entre Preço e Quilometragem")
    fig_scatter = px.scatter(
        car_data,
        x="odometer",
        y="price",
        labels={"odometer": "Odômetro (Milhas)", "price": "Preço ($)"}
    )
    st.plotly_chart(fig_scatter, use_container_width=True)
