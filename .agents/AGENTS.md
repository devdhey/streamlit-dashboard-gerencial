# Regras de Design e Comportamento - Painel Gerencial SEDET

1. Paleta de cores fria: Azul (#1D4ED8), Verde (#047857), Ciano (#0891B2), Roxo (#6D28D9).
2. É ESTRITAMENTE PROIBIDO usar cores próximas ao vermelho, laranja ou cinza claro em gráficos.
3. Não utilize "fixedrange" de maneira que crie barras de rolagem no dashboard; a experiência deve ser limpa.
4. Tooltips do Plotly devem sempre ser renderizadas em Português (mapeando labels no px ou via hovertemplate/texttemplate).
5. Tooltips do Plotly devem possuir fundo levemente transparente (rgba(255, 255, 255, 0.95)) para a borda adotar a cor dinâmica da linha, e devem ter sombra (drop-shadow configurado no theme.py).
6. Gráficos de linha/área devem ter `line_shape='spline'` e `markers=True` com borda branca.
