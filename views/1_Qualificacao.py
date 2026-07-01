import streamlit as st
import plotly.express as px
import plotly.graph_objects as go
from lib.data import get_qualificacao_data

st.title("🎓 Qualificação Profissional")
st.markdown("Visão executiva dos programas de qualificação profissional do Distrito Federal.")

df_serie, df_programa, df_escolaridade = get_qualificacao_data()

# Calculate top level metrics
total_inscricoes = df_serie['Inscrições'].sum()
total_matriculados = df_serie['Matriculados'].sum()
total_certificados = df_serie['Certificados'].sum()
total_evasoes = df_serie['Evasões'].sum()

# Metrics Row
diff_inscricoes = df_serie.iloc[-1]['Inscrições'] - df_serie.iloc[-2]['Inscrições']
diff_matriculados = df_serie.iloc[-1]['Matriculados'] - df_serie.iloc[-2]['Matriculados']
diff_certificados = df_serie.iloc[-1]['Certificados'] - df_serie.iloc[-2]['Certificados']
diff_evasoes = df_serie.iloc[-1]['Evasões'] - df_serie.iloc[-2]['Evasões']

col1, col2, col3, col4 = st.columns(4)
with col1:
    st.metric("Total de Inscrições", f"{total_inscricoes:,.0f}".replace(',', '.'),
              f"{diff_inscricoes:,.0f} comparado ao mês anterior".replace(',', '.'))
with col2:
    st.metric("Total de Matriculados", f"{total_matriculados:,.0f}".replace(',', '.'),
              f"{diff_matriculados:,.0f} comparado ao mês anterior".replace(',', '.'))
with col3:
    st.metric("Total de Certificados", f"{total_certificados:,.0f}".replace(',', '.'),
              f"{diff_certificados:,.0f} comparado ao mês anterior".replace(',', '.'))
with col4:
    st.metric("Total de Evasões", f"{total_evasoes:,.0f}".replace(',', '.'),
              f"{diff_evasoes:,.0f} comparado ao mês anterior".replace(',', '.'), delta_color="inverse")

st.markdown("<br>", unsafe_allow_html=True)

# Charts Row 1
c1, c2 = st.columns(2)

with c1:
    fig_line = px.line(df_serie, x='Data', y=['Inscrições', 'Matriculados', 'Certificados', 'Evasões'],
                       title='Evolução Histórica',
                       color_discrete_sequence=['#1D4ED8', '#047857', '#0891B2', '#6D28D9'],
                       markers=True,
                       labels={"variable": "Métrica", "value": "Quantidade", "Data": "Mês"})
    fig_line.update_traces(line_shape='spline', marker=dict(size=6, line=dict(width=2, color='white')))
    
    anos_disponiveis = sorted(df_serie['Data'].dt.year.unique())
    botoes_anos = [dict(label="📅 Ver Todos os Anos", method="relayout", args=[{"xaxis.range": [None, None]}])]
    for ano in anos_disponiveis:
        botoes_anos.append(
            dict(label=f"📅 Apenas {ano}", method="relayout", args=[{"xaxis.range": [f"{ano}-01-01", f"{ano}-12-31"]}])
        )

    fig_line.update_layout(legend_title_text='Métricas', hovermode="x unified",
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
    fig_line.update_xaxes(showgrid=False)
    fig_line.update_yaxes(showgrid=True, gridcolor='#e2e8f0', fixedrange=True)
    st.plotly_chart(fig_line, use_container_width=True, config={'displayModeBar': False})

with c2:
    fig_bar = px.bar(df_programa, x='Programa', y='Quantidade',
                     title='Distribuição por Programa',
                     color_discrete_sequence=['#6D28D9'],
                     labels={"Quantidade": "Total"})
    fig_bar.update_layout(margin=dict(l=20, r=20, t=50, b=20),
                          height=400,
                          hoverlabel=dict(bgcolor="rgba(255, 255, 255, 0.95)", font_size=14, font_family="Inter"),
                          coloraxis_showscale=False)
    fig_bar.update_xaxes(showgrid=False, fixedrange=True)
    fig_bar.update_yaxes(showgrid=True, gridcolor='#e2e8f0', fixedrange=True)
    st.plotly_chart(fig_bar, use_container_width=True, config={'displayModeBar': False})

# Charts Row 2
st.markdown("<br>", unsafe_allow_html=True)
c3, c4 = st.columns([1, 2])

with c3:
    fig_pie = px.pie(df_escolaridade, names='Escolaridade', values='Quantidade',
                     title='Escolaridade dos Inscritos', hole=0.4,
                     color_discrete_sequence=['#1D4ED8', '#047857', '#6D28D9', '#0891B2', '#0F766E', '#4C1D95'])
    fig_pie.update_traces(hovertemplate="<b>%{label}</b><br>Quantidade: %{value}<br>Participação: %{percent}<extra></extra>")
    fig_pie.update_layout(margin=dict(l=20, r=20, t=50, b=20),
                          height=400,
                          hoverlabel=dict(bgcolor="white", font_size=14, font_family="Inter", bordercolor="#e2e8f0"),
                          legend=dict(orientation="h", yanchor="bottom", y=-0.3, xanchor="center", x=0.5))
    st.plotly_chart(fig_pie, use_container_width=True, config={'displayModeBar': False})

with c4:
    # A funnel chart showing the conversion rate
    stages = ['Inscrições', 'Matriculados', 'Certificados']
    values = [total_inscricoes, total_matriculados, total_certificados]
    fig_funnel = go.Figure(go.Funnel(
        y=stages, x=values,
        texttemplate="%{value:,.0f} (%{percentInitial:.1%})",
        hovertemplate="<b>%{y}</b><br>Quantidade: %{x:,.0f}<br>Retenção Geral: %{percentInitial:.1%}<extra></extra>",
        marker={"color": ["#1D4ED8", "#047857", "#0891B2"]}
    ))
    fig_funnel.update_layout(title="Funil de Qualificação",
                             height=400,
                             hoverlabel=dict(bgcolor="white", font_size=14, font_family="Inter", bordercolor="#e2e8f0"),
                             margin=dict(l=20, r=20, t=50, b=20))
    st.plotly_chart(fig_funnel, use_container_width=True, config={'displayModeBar': False})
