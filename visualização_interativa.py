import plotly.express as px
import pandas as pd
from dash import Dash, html, dcc, Input, Output

# Lendo o arquivo
df = pd.read_csv(r"C:\Users\Victor\visualização_dados\clientes-v3-preparado.csv")

# Criando lista para dropdown
lista_nivel_educacao = df['nivel_educacao'].unique()
options = [{'label': nivel, 'value': nivel} for nivel in lista_nivel_educacao]

# Função para criar o gráfico
def cria_grafico(selecao_nivel_educacao):
    # Filtra os dados conforme a seleção
    filtro_df = df[df['nivel_educacao'].isin(selecao_nivel_educacao)]

    # Gráfico de barras
    fig1 = px.bar(
        filtro_df,
        x='estado_civil',
        y='salario',
        color='nivel_educacao',
        barmode='group',
        color_discrete_sequence=px.colors.sequential.Purples
    )
    fig1.update_layout(
        title='Salário por Estado Civil e Nível Educacional',
        xaxis_title='Estado Civil',
        yaxis_title='Salário',
        legend_title='Nível Educacional',
        plot_bgcolor='rgba(222,255,253,1)',
        paper_bgcolor='rgba(186,245,241,1)'
    )

    # Gráfico 3D
    fig2 = px.scatter_3d(
        filtro_df,
        x='idade',
        y='salario',
        z='anos_experiencia',
        color='nivel_educacao'
    )
    fig2.update_layout(
        title='Salário vs Idade e Anos de Experiência',
        scene=dict(
           xaxis_title='Idade',
           yaxis_title='Salário',
           zaxis_title='Anos de Experiência',
        )
    )
    return fig1, fig2

# Função para criar o app
def cria_app():
    app = Dash(__name__)

    app.layout = html.Div([
        html.H1('Dashboard Interativa'),
        html.Div('Interatividade entre os dados.'),
        html.Br(),
        html.H2('Gráficos de Salários por Estado Civil'),
        dcc.Checklist(
            id='id_selecao_nivel_educacao',
            options=options,
            value=[lista_nivel_educacao[0]],  # Valor padrão
        ),
        dcc.Graph(id='id_grafico_barra'),
        dcc.Graph(id='id_grafico_3d')
    ])
    return app

# Executa APP
if __name__ == '__main__':
    app = cria_app()

    @app.callback(
        [
            Output('id_grafico_barra', 'figure'),
            Output('id_grafico_3d', 'figure')
        ],
        [Input('id_selecao_nivel_educacao','value')],
    )
    def atualiza_grafico(selecao_nivel_educacao):
        fig1, fig2 = cria_grafico(selecao_nivel_educacao)
        return fig1, fig2

    app.run(debug=True, port=8050)
