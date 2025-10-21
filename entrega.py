import plotly.express as px
import pandas as pd
from dash import Dash, html, dcc, Input, Output

df = pd.read_csv(r"C:\Users\Victor\Desktop\ecommerce_estatistica.csv")

# Função para limpar a coluna de quantidade vendida
def limpa_vendidos(valor):
    if pd.isna(valor):
        return None
    valor = str(valor).lower().strip()
    valor = valor.replace("+", "")  # remove o "+"
    valor = valor.replace(".", "")  # remove pontos
    valor = valor.replace("mil", "000")  # converte "mil" em "000"
    try:
        return int(valor)
    except:
        return None


df['Qtd_Vendidos'] = df['Qtd_Vendidos'].apply(limpa_vendidos)

colunas_numericas = ['Nota', 'N_Avaliações', 'Desconto', 'Preço']
for col in colunas_numericas:
    df[col] = pd.to_numeric(df[col], errors='coerce')
# 1. Histograma (Notas)
fig1 = px.histogram(df, x='Nota', nbins=20, title="Distribuição das Notas", color_discrete_sequence=['blue'])

# 2. Dispersão (Preço x Nota)
fig2 = px.scatter(df, x='Preço', y='Nota', color='Desconto', title='Dispersão: Preço x Nota', color_continuous_scale='Greens', opacity=0.7)

# 3. Mapa de calor (Correlação)
df_corr = df[['Nota','N_Avaliações','Desconto','Qtd_Vendidos','Preço']].corr().round(2)
fig3 = px.imshow(df_corr, text_auto=True, color_continuous_scale='YlGnBu', title='Mapa de Calor das Correlações')

# 4. Barras (Top 10 Marcas)
top_marcas = df['Marca'].value_counts().head(10)
fig4 = px.bar(x=top_marcas.values, y=top_marcas.index, orientation='h', title='Top 10 Marcas Mais Vendidas', labels={'x': 'Quantidade', 'y': 'Marcas'}, color_discrete_sequence=['skyblue'])

# 5. Pizza (Top 4 Gêneros)
genero_counts = df['Gênero'].value_counts().head(4)
fig5 = px.pie(values=genero_counts.values, names=genero_counts.index, title='Top 4 Gêneros de Produtos', hole=0)

# 6. Densidade (Preço)
fig6 = px.density_contour(df, x='Preço', title='Densidade de Preço')
fig6.update_traces(contours_coloring='fill', colorscale='Reds', showscale=False)

# 7. Regressão (Desconto x Vendas)
fig7 = px.scatter(df, x='Desconto', y='Qtd_Vendidos', trendline='ols', title='Relação: Desconto x Qtd Vendidos', opacity=0.5, color_discrete_sequence=['#34c289'])

app = Dash(__name__)

app.layout = html.Div([
    html.H1('Dashboard Eecommerce', style={'textAlign': 'center'}),
    dcc.Graph(figure=fig1),
    dcc.Graph(figure=fig2),
    dcc.Graph(figure=fig3),
    dcc.Graph(figure=fig4),
    dcc.Graph(figure=fig5),
    dcc.Graph(figure=fig6),
    dcc.Graph(figure=fig7),
])
if __name__ == '__main__':
    app.run(debug=True,port=8050)
