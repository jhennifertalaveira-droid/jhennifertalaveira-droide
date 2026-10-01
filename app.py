import streamlit as st
import pandas as pd
import os

ARQUIVO = "gastos.csv"

CATEGORIAS = [
    "Mercado",
    "Transporte",
    "Casa",
    "Contas",
    "Alimentacao",
    "Estudos",
    "Emergência / Reserva",
    "Outros"
]

# =========================
# CONFIGURAÇÃO DA PÁGINA
# =========================

st.set_page_config(
    page_title="Jhey - Sua Ajudante Financeira",
    page_icon="🌸",
    layout="centered"
)

# =========================
# ESTILO DA PÁGINA
# =========================

st.markdown("""
<style>
.stApp {
    background-color: #9B63C6;
    color: white;
}

h1, h2, h3, h4, h5, h6,
p, label, span {
    color: white !important;
}

.stButton > button {
    background: linear-gradient(135deg, #7A359D, #5B1F7A);
    color: white !important;
    border-radius: 12px;
    border: 1px solid #E8CDFF;
    font-weight: bold;
    width: 100%;
}

.stButton > button:hover {
    background: linear-gradient(135deg, #8E3FAF, #6B268F);
    color: white !important;
    border-color: white;
}

[data-testid="stMetric"] {
    background: linear-gradient(135deg, #7A359D, #5B1F7A);
    border-radius: 18px;
    padding: 18px;
    border: 1px solid #E8CDFF;
    box-shadow: 0 4px 15px rgba(0, 0, 0, 0.15);
}

[data-testid="stMetricValue"] {
    color: white !important;
    font-size: 30px !important;
    font-weight: bold !important;
}

[data-testid="stMetricLabel"] {
    color: #F0D5FF !important;
    font-size: 16px !important;
}

.stTextInput input,
.stNumberInput input {
    background-color: #7A359D !important;
    color: white !important;
    border-radius: 10px !important;
    border: 1px solid #E8CDFF !important;
}

div[data-baseweb="select"] > div {
    background-color: #7A359D !important;
    color: white !important;
    border-radius: 10px !important;
    border: 1px solid #E8CDFF !important;
}

div[data-baseweb="select"] span {
    color: white !important;
}

hr {
    border-color: #E8CDFF !important;
}
</style>
""", unsafe_allow_html=True)

# =========================
# CABEÇALHO
# =========================

st.markdown("""
<div style="
    background: linear-gradient(135deg, #7A359D, #5B1F7A);
    border-radius: 22px;
    padding: 25px;
    margin-bottom: 25px;
    border: 2px solid #E8CDFF;
    box-shadow: 0 8px 20px rgba(0,0,0,0.25);
    text-align: center;
">
    <div style="font-size: 34px; font-weight: bold; color: white;">
        🌸 Jhey 🌺
    </div>
    <div style="font-size: 18px; font-weight: bold; color: white; margin-top: 8px;">
        Sua Ajudante Financeira
    </div>
    <div style="font-size: 15px; color: #F5E6FF; margin-top: 18px; line-height: 1.6;">
        🌷 Olá! Eu sou a Jhey 🌿<br>
        Vou ajudar você a cultivar uma vida financeira saudável,<br>
        acompanhar seus gastos e fazer seu dinheiro florescer!
    </div>
</div>
""", unsafe_allow_html=True)

st.divider()

# =========================
# CARREGAR DADOS E ESTADOS
# =========================

if "gastos" not in st.session_state:
    st.session_state.gastos = []
    if os.path.exists(ARQUIVO):
        try:
            df = pd.read_csv(ARQUIVO)
            if not df.empty:
                df["Valor"] = pd.to_numeric(df["Valor"], errors="coerce").fillna(0.0)
                st.session_state.gastos = df.to_dict("records")
        except (PermissionError, pd.errors.EmptyDataError, pd.errors.ParserError):
            st.session_state.gastos = []

if "renda_mensal" not in st.session_state:
    st.session_state.renda_mensal = 0.0

# =========================
# PLANEJAMENTO MENSAL
# =========================

st.subheader("💰 Meu planejamento mensal")

renda_mensal = st.number_input(
    "💵 Qual é sua renda mensal?",
    min_value=0.0,
    step=0.01,
    format="%.2f",
    value=float(st.session_state.renda_mensal),
    key="input_renda"
)
st.session_state.renda_mensal = renda_mensal

st.divider()

# =========================
# ADICIONAR GASTO
# =========================

st.subheader("🌸 Adicionar um gasto")

descricao = st.text_input(
    "Descrição do gasto",
    placeholder="Ex.: Mercado, Uber, Reserva..."
)

valor = st.number_input(
    "Valor (R$)",
    min_value=0.0,
    step=0.01,
    format="%.2f"
)

categoria = st.selectbox(
    "Categoria",
    CATEGORIAS
)

if st.button("🌷 Adicionar gasto"):
    if descricao.strip() and valor > 0:
        st.session_state.gastos.append(
            {
                "Descricao": descricao.strip(),
                "Valor": float(valor),
                "Categoria": categoria
            }
        )
        pd.DataFrame(st.session_state.gastos).to_csv(ARQUIVO, index=False)
        st.success("🌸 Gasto adicionado com sucesso!")
        st.rerun()
    else:
        st.warning("Preencha a descrição e informe um valor maior que zero.")

st.divider()

# =========================
# CÁLCULO FINANCEIRO
# =========================

total_gastos = sum(float(gasto["Valor"]) for gasto in st.session_state.gastos if "Valor" in gasto)
valor_disponivel = float(renda_mensal) - total_gastos

# =========================
# RESUMO FINANCEIRO
# =========================

st.subheader("🌷 Meu resumo financeiro")

coluna1, coluna2 = st.columns(2)

with coluna1:
    st.metric("💰 Renda mensal", f"R$ {renda_mensal:.2f}")

with coluna2:
    st.metric("🌺 Gasto total", f"R$ {total_gastos:.2f}")

coluna3, coluna4 = st.columns(2)

with coluna3:
    st.metric("💸 Posso gastar", f"R$ {valor_disponivel:.2f}")

with coluna4:
    if valor_disponivel >= 0:
        st.metric("Status", "Dentro do Limite 👍")
    else:
        st.metric("Status", "Acima do Limite ⚠️")

# =========================
# AVISO
# =========================

if renda_mensal > 0:
    if valor_disponivel > 0:
        st.success(f"🌸 Você ainda pode gastar R$ {valor_disponivel:.2f}.")
    elif valor_disponivel == 0:
        st.info("🌷 Você chegou exatamente ao limite planejado para este mês.")
    else:
        st.error(f"⚠️ Atenção! Você já ultrapassou seu limite em R$ {abs(valor_disponivel):.2f}.")

st.divider()

# =========================
# MEUS GASTOS
# =========================

st.subheader("📋 Meus gastos")

if st.session_state.gastos:
    st.dataframe(st.session_state.gastos, use_container_width=True)

    # =========================
    # EXCLUIR GASTO
    # =========================

    st.subheader("🗑️ Excluir gasto")

    gasto_escolhido = st.selectbox(
        "Escolha um gasto para excluir",
        range(len(st.session_state.gastos)),
        format_func=lambda i: f"{st.session_state.gastos[i]['Descricao']} - R$ {float(st.session_state.gastos[i]['Valor']):.2f}"
    )

    if st.button("🥀 Excluir gasto"):
        st.session_state.gastos.pop(gasto_escolhido)
        pd.DataFrame(st.session_state.gastos).to_csv(ARQUIVO, index=False)
        st.success("🌸 Gasto excluído com sucesso!")
        st.rerun()

else:
    st.info("ℹ️ Nenhum gasto cadastrado ainda.")

st.divider()

# =========================
# GRÁFICO
# =========================

st.subheader("📊 Gastos por categoria")

if st.session_state.gastos:
    df = pd.DataFrame(st.session_state.gastos)
    df["Valor"] = pd.to_numeric(df["Valor"], errors="coerce").fillna(0)
    gastos_categoria = df.groupby("Categoria")["Valor"].sum()
    st.bar_chart(gastos_categoria)
else:
    st.info("ℹ️ Adicione alguns gastos para visualizar o gráfico.")

st.divider()

# =========================
# RODAPÉ
# =========================

st.markdown("""
<div style="
    text-align: center;
    padding: 20px;
    color: white;
    font-weight: bold;
    font-size: 16px;
">
    🌸 Jhey está cuidando do seu jardim financeiro com você! 🌺
    <br>
    Pequenos cuidados geram grandes frutos.
</div>
""", unsafe_allow_html=True)