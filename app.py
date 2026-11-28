import streamlit as st
import pandas as pd
import plotly.express as px
from datetime import datetime
from utils import generate_sample_data, load_uploaded_file

st.set_page_config(page_title="Dashboard Financeiro", page_icon="💰", layout="wide")

# Ajuste de tamanho da fonte dos KPIs para nunca cortar valores em telas menores
st.markdown(
    """
    <style>
    [data-testid="stMetricValue"] {
        font-size: 1.7rem;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# Inicializa os dados na sessão
if "df_finance" not in st.session_state:
    st.session_state.df_finance = generate_sample_data()

# --- BARRA LATERAL (Filtros e Upload) ---
st.sidebar.header("⚙️ Configurações e Dados")

data_source = st.sidebar.radio(
    "Fonte de dados:",
    ["Base de Demonstração", "Importar Planilha (CSV/Excel)"]
)

if data_source == "Importar Planilha (CSV/Excel)":
    uploaded = st.sidebar.file_uploader("Envie seu arquivo:", type=["csv", "xlsx"])
    st.sidebar.caption("Colunas esperadas: `Data`, `Descrição`, `Categoria`, `Tipo` (Receita/Despesa), `Valor`")
    if uploaded:
        try:
            st.session_state.df_finance = load_uploaded_file(uploaded)
            st.sidebar.success("Planilha carregada!")
        except Exception as e:
            st.sidebar.error(f"Erro ao ler arquivo: {e}")
else:
    if st.sidebar.button("🔄 Resetar Dados de Exemplo"):
        st.session_state.df_finance = generate_sample_data()

st.sidebar.divider()

# Cadastro rápido de transação
with st.sidebar.expander("➕ Adicionar Novo Lançamento"):
    with st.form("new_entry_form", clear_on_submit=True):
        entry_date = st.date_input("Data", value=datetime.today())
        entry_desc = st.text_input("Descrição", placeholder="Ex: Supermercado")
        entry_cat = st.selectbox("Categoria", ["Alimentação", "Moradia", "Transporte", "Lazer", "Educação", "Saúde", "Salário", "Renda Extra", "Outros"])
        entry_type = st.selectbox("Tipo", ["Despesa", "Receita"])
        entry_val = st.number_input("Valor (R$)", min_value=0.01, step=10.0)
        submitted = st.form_submit_button("Salvar Lançamento")

        if submitted and entry_desc.strip():
            new_row = pd.DataFrame([{
                "Data": pd.to_datetime(entry_date),
                "Descrição": entry_desc.strip(),
                "Categoria": entry_cat,
                "Tipo": entry_type,
                "Valor": float(entry_val)
            }])
            st.session_state.df_finance = pd.concat([new_row, st.session_state.df_finance], ignore_index=True)
            st.success("Adicionado!")

df = st.session_state.df_finance.copy()
df["Mês/Ano"] = df["Data"].dt.to_period("M").astype(str)

# Filtros dinâmicos
st.sidebar.subheader("🔍 Filtros")
months = sorted(df["Mês/Ano"].unique(), reverse=True)
selected_months = st.sidebar.multiselect("Período (Mês/Ano):", options=months, default=months)

categories = sorted(df["Categoria"].unique())
selected_categories = st.sidebar.multiselect("Categorias:", options=categories, default=categories)

filtered_df = df[
    (df["Mês/Ano"].isin(selected_months)) &
    (df["Categoria"].isin(selected_categories))
]

# --- CORPO PRINCIPAL ---
st.title("💰 Dashboard de Análise Financeira")
st.markdown("Acompanhe seu fluxo de caixa, distribuição de gastos por categoria e evolução mensal em tempo real.")
st.divider()

if filtered_df.empty:
    st.warning("Nenhum registro encontrado para os filtros selecionados.")
    st.stop()

# Cálculo dos KPIs
total_receitas = filtered_df[filtered_df["Tipo"] == "Receita"]["Valor"].sum()
total_despesas = filtered_df[filtered_df["Tipo"] == "Despesa"]["Valor"].sum()
saldo = total_receitas - total_despesas
taxa_poupanca = ((saldo / total_receitas) * 100) if total_receitas > 0 else 0.0

k1, k2 = st.columns(2)
k1.metric("Receitas Totais", f"R$ {total_receitas:,.2f}")
k2.metric("Despesas Totais", f"R$ {total_despesas:,.2f}")

k3, k4 = st.columns(2)
k3.metric("Saldo Líquido", f"R$ {saldo:,.2f}", delta=f"{taxa_poupanca:.1f}% poupado")
k4.metric("Total de Transações", len(filtered_df))

st.divider()

# --- GRÁFICOS INTERATIVOS ---
col_chart1, col_chart2 = st.columns([1.4, 1], gap="large")

with col_chart1:
    st.subheader("📈 Evolução Mensal: Receitas vs. Despesas")
    monthly_summary = (
        filtered_df.groupby(["Mês/Ano", "Tipo"])["Valor"]
        .sum()
        .reset_index()
        .sort_values("Mês/Ano")
    )
    fig_bar = px.bar(
        monthly_summary,
        x="Mês/Ano",
        y="Valor",
        color="Tipo",
        barmode="group",
        color_discrete_map={"Receita": "#2ecc71", "Despesa": "#e74c3c"},
        labels={"Valor": "Valor (R$)", "Mês/Ano": "Período"}
    )
    st.plotly_chart(fig_bar, use_container_width=True)

with col_chart2:
    st.subheader("🍩 Despesas por Categoria")
    expenses_df = filtered_df[filtered_df["Tipo"] == "Despesa"]
    if not expenses_df.empty:
        cat_summary = expenses_df.groupby("Categoria")["Valor"].sum().reset_index()
        fig_pie = px.pie(
            cat_summary,
            values="Valor",
            names="Categoria",
            hole=0.45
        )
        st.plotly_chart(fig_pie, use_container_width=True)
    else:
        st.info("Sem despesas no período filtrado.")

st.divider()

# --- TABELA E EXPORTAÇÃO ---
st.subheader("📋 Histórico de Lançamentos")
display_df = filtered_df.drop(columns=["Mês/Ano"]).copy()
display_df["Data"] = display_df["Data"].dt.strftime("%d/%m/%Y")

st.dataframe(display_df, use_container_width=True, hide_index=True)

csv_export = display_df.to_csv(index=False).encode("utf-8")
st.download_button(
    label="📥 Exportar Dados Filtrados (.csv)",
    data=csv_export,
    file_name="extrato_financeiro_filtrado.csv",
    mime="text/csv"
)
