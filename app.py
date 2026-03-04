import streamlit as st

st.title("Dashboard Superstore 4")
st.write("Olá Pedro, o teu dashboard está a correr no GitHub Codespaces!")
import streamlit as st

st.title("🛒 Dashboard Superstore 4")

st.header("📊 KPIs Principais")
col1, col2 = st.columns(2)
col1.metric("💰 Total Vendas", "€ 2.4M")
col2.metric("👥 Nº Clientes", "8.5k")

st.header("🔍 Filtro Interativo")
regiao = st.selectbox("Região:", ["Norte", "Sul", "Este", "Oeste"])

st.header("📈 Gráfico Simples")
if regiao == "Norte":
    st.success("Vendas Norte: €600k")
elif regiao == "Sul":
    st.warning("Vendas Sul: €450k")
else:
    st.info("Vendas Este/Oeste: €350k")
