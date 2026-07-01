import streamlit as st
import plotly.express as px
import plotly.graph_objects as go
from lib.data import get_beneficios_data

st.title("🛡️ Benefícios do Trabalhador")
st.markdown("Acompanhamento das solicitações, deferimentos e entregas de benefícios ao cidadão.")

df_beneficios = get_beneficios_data()

total_solicitacoes = df_beneficios['Solicitações'].sum()
total_deferidas = df_beneficios['Deferidas'].sum()
total_homologadas = df_beneficios['Homologadas'].sum()
total_entregues = df_beneficios['Entregues'].sum()

diff_solicitacoes = df_beneficios.iloc[-1]['Solicitações'] - df_beneficios.iloc[-2]['Solicitações']
diff_deferidas = df_beneficios.iloc[-1]['Deferidas'] - df_beneficios.iloc[-2]['Deferidas']
diff_homologadas = df_beneficios.iloc[-1]['Homologadas'] - df_beneficios.iloc[-2]['Homologadas']
diff_entregues = df_beneficios.iloc[-1]['Entregues'] - df_beneficios.iloc[-2]['Entregues']

col1, col2, col3, col4 = st.columns(4)
with col1:
    st.metric("Solicitações", f"{total_solicitacoes:,.0f}".replace(',', '.'),
              f"{diff_solicitacoes:,.0f} comparado ao mês anterior".replace(',', '.'))
with col2:
    st.metric("Deferidas", f"{total_deferidas:,.0f}".replace(',', '.'),
              f"{diff_deferidas:,.0f} comparado ao mês anterior".replace(',', '.'))
with col3:
    st.metric("Homologadas", f"{total_homologadas:,.0f}".replace(',', '.'),
              f"{diff_homologadas:,.0f} comparado ao mês anterior".replace(',', '.'))
with col4:
    st.metric("Entregues", f"{total_entregues:,.0f}".replace(',', '.'),
              f"{diff_entregues:,.0f} comparado ao mês anterior".replace(',', '.'))

st.markdown("<br>", unsafe_allow_html=True)

c1, c2 = st.columns([2, 1])

with c1:
    fig_line = px.line(df_beneficios, x='Data', y=['Solicitações', 'Deferidas', 'Homologadas', 'Entregues'],
                       title='Histórico de Acompanhamento de Benefícios',
                       color_discrete_sequence=['#1D4ED8', '#0891B2', '#6D28D9', '#047857'],
                       markers=True,
                       labels={"variable": "Status", "value": "Quantidade", "Data": "Mês"})
    fig_line.update_traces(line_shape='spline', marker=dict(size=6, line=dict(width=2, color='white')))
    
    anos_disponiveis = sorted(df_beneficios['Data'].dt.year.unique())
    botoes_anos = [dict(label="📅 Ver Todos os Anos", method="relayout", args=[{"xaxis.range": [None, None]}])]
    for ano in anos_disponiveis:
        botoes_anos.append(
            dict(label=f"📅 Apenas {ano}", method="relayout", args=[{"xaxis.range": [f"{ano}-01-01", f"{ano}-12-31"]}])
        )

    fig_line.update_layout(legend_title_text='Fases', hovermode="x unified",
                           height=450,
                           hoverlabel=dict(bgcolor="rgba(255, 255, 255, 0.95)", font_size=14, font_family="Inter"),
                           margin=dict(l=20, r=20, t=50, b=20),
                           updatemenus=[
                               dict(
                                   buttons=botoes_anos,
                                   direction="down",
                                   showactive=True,
                                   x=0.99,
                                   xanchor="right",
                                   y=1.15,
                                   yanchor="top",
                                   bgcolor="#F4F6F8",
                                   bordercolor="#1D4ED8",
                                   borderwidth=1,
                                   font=dict(color="#1D4ED8", size=13)
                               )
                           ])
    fig_line.update_xaxes(showgrid=False)
    fig_line.update_yaxes(showgrid=True, gridcolor='#e2e8f0', fixedrange=True)
    st.plotly_chart(fig_line, use_container_width=True, config={'displayModeBar': False})

with c2:
    stages = ['Solicitações', 'Deferidas', 'Homologadas', 'Entregues']
    values = [total_solicitacoes, total_deferidas, total_homologadas, total_entregues]
    fig_funnel = go.Figure(go.Funnel(
        y=stages, x=values,
        texttemplate="%{value:,.0f} (%{percentPrevious:.1%})",
        hovertemplate="<b>%{y}</b><br>Quantidade: %{x:,.0f}<br>Conversão (vs etapa anterior): %{percentPrevious:.1%}<extra></extra>",
        marker={"color": ["#1D4ED8", "#0891B2", "#6D28D9", "#047857"]}
    ))
    fig_funnel.update_layout(title="Funil de Benefícios",
                             height=450,
                             hoverlabel=dict(bgcolor="rgba(255, 255, 255, 0.95)", font_size=14, font_family="Inter"),
                             margin=dict(l=20, r=20, t=50, b=20))
    st.plotly_chart(fig_funnel, use_container_width=True, config={'displayModeBar': False})
