import streamlit as st
import plotly.express as px
from lib.data import get_emprego_data

st.title("💼 Processo Emprego")
st.markdown("Monitoramento de vagas de emprego, demandas do mercado e distribuição geográfica.")

df_vagas_mensais, df_ra, df_cbo = get_emprego_data()

total_vagas = df_vagas_mensais['Vagas Cadastradas'].sum()
media_mensal = df_vagas_mensais['Vagas Cadastradas'].mean()
melhor_mes = df_vagas_mensais.loc[df_vagas_mensais['Vagas Cadastradas'].idxmax()]
pior_mes = df_vagas_mensais.loc[df_vagas_mensais['Vagas Cadastradas'].idxmin()]

# Variação do último mês para o delta
vagas_ultimo = df_vagas_mensais.iloc[-1]['Vagas Cadastradas']
vagas_penultimo = df_vagas_mensais.iloc[-2]['Vagas Cadastradas']
diff_mensal = vagas_ultimo - vagas_penultimo

col1, col2, col3, col4 = st.columns(4)
with col1:
    st.metric("Total de Vagas Cadastradas", f"{total_vagas:,.0f}".replace(',', '.'), 
              f"{diff_mensal:,.0f} comparado ao mês anterior".replace(',', '.'))
with col2:
    st.metric("Média Mensal de Vagas", f"{media_mensal:,.0f}".replace(',', '.'), 
              f"{diff_mensal:,.0f} comparado ao mês anterior".replace(',', '.'))
with col3:
    st.metric("Melhor Mês", melhor_mes['Data'].strftime('%b/%Y'), 
              f"{melhor_mes['Vagas Cadastradas']:,.0f} vagas registradas".replace(',', '.'), delta_color="off")
with col4:
    st.metric("Mês com Menor Oferta", pior_mes['Data'].strftime('%b/%Y'), 
              f"{pior_mes['Vagas Cadastradas']:,.0f} vagas registradas".replace(',', '.'), delta_color="off")

st.markdown("<br>", unsafe_allow_html=True)

# Main chart - Vagas mensais
fig_line = px.area(df_vagas_mensais, x='Data', y='Vagas Cadastradas',
                   title='Evolução de Vagas Cadastradas (Mensal)',
                   color_discrete_sequence=['#047857'],
                   markers=True,
                   labels={"Vagas Cadastradas": "Total de Vagas", "Data": "Mês"})
fig_line.update_traces(line_shape='spline', marker=dict(size=6, line=dict(width=2, color='white')))

# Criando botões nativos do Plotly (dentro do gráfico) para filtrar por ano
anos_disponiveis = sorted(df_vagas_mensais['Data'].dt.year.unique())
botoes_anos = [dict(label="📅 Ver Todos os Anos", method="relayout", args=[{"xaxis.range": [None, None]}])]
for ano in anos_disponiveis:
    botoes_anos.append(
        dict(label=f"📅 Apenas {ano}", method="relayout", args=[{"xaxis.range": [f"{ano}-01-01", f"{ano}-12-31"]}])
    )

fig_line.update_layout(hovermode="x unified",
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
fig_line.update_xaxes(showgrid=False) # Removido fixedrange para permitir o relayout (zoom) funcionar
fig_line.update_yaxes(showgrid=True, gridcolor='#e2e8f0', fixedrange=True)
st.plotly_chart(fig_line, use_container_width=True, config={'displayModeBar': False})

st.markdown("<br>", unsafe_allow_html=True)

# Bottom charts - Top 10 RA and CBO
c1, c2 = st.columns(2)

with c1:
    fig_ra = px.bar(df_ra.sort_values('Vagas', ascending=True), 
                    x='Vagas', y='Região Administrativa', orientation='h',
                    title='Top 10 Vagas por Região Administrativa',
                    color_discrete_sequence=['#047857'],
                    labels={"Vagas": "Total"})
    fig_ra.update_layout(margin=dict(l=20, r=20, t=50, b=20),
                         height=500,
                         hoverlabel=dict(bgcolor="rgba(255, 255, 255, 0.95)", font_size=14, font_family="Inter"),
                         coloraxis_showscale=False)
    fig_ra.update_xaxes(showgrid=True, gridcolor='#e2e8f0', fixedrange=True)
    fig_ra.update_yaxes(showgrid=False, fixedrange=True)
    st.plotly_chart(fig_ra, use_container_width=True, config={'displayModeBar': False})

with c2:
    fig_cbo = px.bar(df_cbo.sort_values('Vagas', ascending=True), 
                     x='Vagas', y='CBO', orientation='h',
                     title='Top 10 Vagas por CBO (Ocupação)',
                     color_discrete_sequence=['#1D4ED8'],
                     labels={"Vagas": "Total"})
    fig_cbo.update_layout(margin=dict(l=20, r=20, t=50, b=20),
                          height=500,
                          hoverlabel=dict(bgcolor="rgba(255, 255, 255, 0.95)", font_size=14, font_family="Inter"),
                          coloraxis_showscale=False)
    fig_cbo.update_xaxes(showgrid=True, gridcolor='#e2e8f0', fixedrange=True)
    fig_cbo.update_yaxes(showgrid=False, fixedrange=True)
    st.plotly_chart(fig_cbo, use_container_width=True, config={'displayModeBar': False})
