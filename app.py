import streamlit as st

st.set_page_config(
    page_title="Painel Gerencial · SEDET-DF",
    page_icon="🏢",
    layout="wide",
    initial_sidebar_state="expanded",
)

# Import custom theme CSS
from lib.theme import apply_theme
apply_theme()

# Navigation setup
pg = st.navigation({
    "Visão Geral": [
        st.Page("views/1_Qualificacao.py", title="Qualificação", icon="🎓"),
        st.Page("views/2_Processo_Emprego.py", title="Processo Emprego", icon="💼"),
        st.Page("views/3_Microcredito.py", title="Microcrédito", icon="💰"),
        st.Page("views/4_Beneficios.py", title="Benefícios do Trabalhador", icon="🛡️"),
    ]
})

# Sidebar branding
st.sidebar.markdown(
    """
    <div style='text-align: center; padding-bottom: 2rem;'>
        <h2>SEDET-DF</h2>
        <p style='color: #888;'>Secretaria de Desenvolvimento Econômico, Trabalho e Renda</p>
    </div>
    """,
    unsafe_allow_html=True
)

pg.run()
