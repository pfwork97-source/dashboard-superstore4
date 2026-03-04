import streamlit as st

st.title("Dashboard Superstore 4")
st.write("Olá Pedro, o teu dashboard está a correr no GitHub Codespaces!")
st.header("Vendas por Categoria")
st.write("Aqui estão as vendas por categoria:")
# Exemplo de dados de vendas por categoria
sales_data = {
    "Categoria A": 1000,
    "Categoria B": 1500,
    "Categoria C": 2000,
}
for category, sales in sales_data.items():
    st.write(f"{category}: {sales}€")
st.header("Vendas por Região")
st.write("Aqui estão as vendas por região:")
# Exemplo de dados de vendas por região
region_sales_data = {
    "Região Norte": 3000,
    "Região Sul": 2500,
    "Região Leste": 2000,
    "Região Oeste": 1500,
}
for region, sales in region_sales_data.items():
    st.write(f"{region}: {sales}€") 