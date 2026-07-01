import streamlit as st
import plotly.express as px
import plotly.graph_objects as go
from lib.data import get_microcredito_data

st.title("💰 Microcrédito")
st.markdown("Acompanhamento das concessões de crédito e análise de aprovações.")

df_credito = get_microcredito_data()

total_solicitacoes = df_credito['Solicitações'].sum()
total_aprovados = df_credito['Aprovados'].sum()
total_pre_contrato = df_credito['Pré-Contratos'].sum()
total_nao_aprovados = df_credito['Não Aprovados'].sum()
montante_aprovado = df_credito['Valor Aprovado (R$)'].sum()

diff_solicitacoes = df_credito.iloc[-1]['Solicitações'] - df_credito.iloc[-2]['Solicitações']
diff_pre_contrato = df_credito.iloc[-1]['Pré-Contratos'] - df_credito.iloc[-2]['Pré-Contratos']
diff_aprovados = df_credito.iloc[-1]['Aprovados'] - df_credito.iloc[-2]['Aprovados']
diff_nao_aprovados = df_credito.iloc[-1]['Não Aprovados'] - df_credito.iloc[-2]['Não Aprovados']
diff_montante = df_credito.iloc[-1]['Valor Aprovado (R$)'] - df_credito.iloc[-2]['Valor Aprovado (R$)']

col1, col2, col3, col4, col5 = st.columns(5)
with col1:
    st.metric("Total de Solicitações", f"{total_solicitacoes:,.0f}".replace(',', '.'),
              f"{diff_solicitacoes:,.0f} comparado ao mês anterior".replace(',', '.'))
with col2:
    st.metric("Pré-Contratos", f"{total_pre_contrato:,.0f}".replace(',', '.'),
              f"{diff_pre_contrato:,.0f} comparado ao mês anterior".replace(',', '.'))
with col3:
    st.metric("Aprovados", f"{total_aprovados:,.0f}".replace(',', '.'),
              f"{diff_aprovados:,.0f} comparado ao mês anterior".replace(',', '.'))
with col4:
    st.metric("Não Aprovados", f"{total_nao_aprovados:,.0f}".replace(',', '.'),
              f"{diff_nao_aprovados:,.0f} comparado ao mês anterior".replace(',', '.'), delta_color="inverse")
with col5:
    st.metric("Crédito Aprovado", f"R$ {montante_aprovado:,.2f}".replace(',', 'X').replace('.', ',').replace('X', '.'),
              f"{diff_montante:,.2f} (em R$) vs mês anterior".replace(',', 'X').replace('.', ',').replace('X', '.'))

st.markdown("<br>", unsafe_allow_html=True)

c1, c2 = st.columns([2, 1])

with c1:
    fig_line = px.bar(df_credito, x='Data', y=['Aprovados', 'Não Aprovados'],
                       title='Histórico de Aprovações e Recusas',
                       color_discrete_sequence=['#047857', '#6D28D9'],
                       barmode='stack',
                       labels={"variable": "Status", "value": "Quantidade", "Data": "Mês"})
    fig_line.update_layout(legend_title_text='Status', hovermode="x unified",
                           height=400,
                           hoverlabel=dict(bgcolor="rgba(255, 255, 255, 0.95)", font_size=14, font_family="Inter"),
                           margin=dict(l=20, r=20, t=50, b=20))
    fig_line.update_xaxes(showgrid=False, fixedrange=True)
    fig_line.update_yaxes(showgrid=True, gridcolor='#e2e8f0', fixedrange=True)
    st.plotly_chart(fig_line, use_container_width=True, config={'displayModeBar': False})

with c2:
    fig_donut = px.pie(names=['Aprovados', 'Não Aprovados'], 
                       values=[total_aprovados, total_nao_aprovados],
                       title='Taxa de Aprovação Geral', hole=0.6,
                       color_discrete_sequence=['#047857', '#6D28D9'])
    fig_donut.update_traces(hovertemplate="<b>%{label}</b><br>Volume: %{value}<br>Proporção: %{percent}<extra></extra>")
    fig_donut.update_layout(margin=dict(l=20, r=20, t=50, b=20),
                            height=400,
                            hoverlabel=dict(bgcolor="rgba(255, 255, 255, 0.95)", font_size=14, font_family="Inter"),
                            legend=dict(orientation="h", yanchor="bottom", y=-0.2, xanchor="center", x=0.5))
    fig_donut.add_annotation(text=f"{(total_aprovados/total_solicitacoes)*100:.1f}%", 
                             x=0.5, y=0.5, font_size=20, showarrow=False)
    st.plotly_chart(fig_donut, use_container_width=True, config={'displayModeBar': False})

st.markdown("<br>", unsafe_allow_html=True)

fig_area = px.area(df_credito, x='Data', y='Valor Aprovado (R$)',
                   title='Volume Financeiro de Créditos Aprovados (R$)',
                   color_discrete_sequence=['#1D4ED8'],
                   markers=True,
                   labels={"Valor Aprovado (R$)": "Crédito Total (R$)", "Data": "Mês"})
fig_area.update_traces(line_shape='spline', marker=dict(size=6, line=dict(width=2, color='white')))

anos_disponiveis = sorted(df_credito['Data'].dt.year.unique())
botoes_anos = [dict(label="📅 Ver Todos os Anos", method="relayout", args=[{"xaxis.range": [None, None]}])]
for ano in anos_disponiveis:
    botoes_anos.append(
        dict(label=f"📅 Apenas {ano}", method="relayout", args=[{"xaxis.range": [f"{ano}-01-01", f"{ano}-12-31"]}])
    )

fig_area.update_layout(hovermode="x unified",
                       height=400,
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
fig_area.update_xaxes(showgrid=False)
fig_area.update_yaxes(showgrid=True, gridcolor='#e2e8f0', fixedrange=True)
st.plotly_chart(fig_area, use_container_width=True, config={'displayModeBar': False})
