import plotly.express as px
import pandas as pd
from dash import Dash, html, dcc


def cria_grafico(df):
    """Cria todos os gráficos e retorna como uma tupla."""

    # Histograma
    fig1 = px.histogram(df, x="salario", nbins=30, title="Distribuição de Salários")

    # Gráfico de Pizza
    fig2 = px.pie(
        df,
        names='area_atuacao',
        color='area_atuacao',
        hole=0.2,
        color_discrete_sequence=px.colors.sequential.Teal_r
    )

    # Gráfico de Bolhas
    fig3 = px.scatter(
        df,
        x='idade',
        y='salario',
        size='anos_experiencia',
        color='area_atuacao',
        hover_name='estado',
        size_max=60
    )
    fig3.update_layout(title='Salário por Idade e Anos de Experiência')

    # Gráfico de Linhas
    fig4 = px.line(
        df,
        x='idade',
        y='salario',
        color='area_atuacao',
        facet_col='nivel_educacao'
    )
    fig4.update_layout(
        title='Salário por Idade e Área de Atuação para cada Nível Educacional',
        xaxis_title='Idade',
        yaxis_title='Salário'
    )

    # Gráfico 3D (mantido igual ao do professor)
    fig5 = px.scatter_3d(df, x='idade', y='salario', z='anos_experiencia', color='nivel_educacao')

    # Gráfico de Barras (mantido igual ao do professor)
    fig6 = px.bar(
        df,
        x='estado_civil',
        y='salario',
        color='area_atuacao',
        barmode='group',
        color_discrete_sequence=px.colors.qualitative.Bold,
        opacity=1
    )
    fig6.update_layout(
        title='Estado Civil',
        xaxis_title='Estado Civil',
        yaxis_title='Salário',
        plot_bgcolor='rgba(222,255,253,1)',
        paper_bgcolor='rgba(186,245,241,1)'
    )

    # Retorna todas as figuras como uma tupla
    return fig1, fig2, fig3, fig4, fig5, fig6


def cria_app(figs):
    """Cria e retorna o aplicativo Dash configurado com as figuras."""
    app = Dash(__name__)
    app.layout = html.Div([
        dcc.Graph(figure=figs[0]),  # fig1
        dcc.Graph(figure=figs[1]),  # fig2
        dcc.Graph(figure=figs[2]),  # fig3
        dcc.Graph(figure=figs[3]),  # fig4
        dcc.Graph(figure=figs[4]),  # fig5
        dcc.Graph(figure=figs[5])   # fig6
    ])
    return app


if __name__ == "__main__":
    # Carrega os dados
    df = pd.read_csv(r"C:\Users\Victor\visualização_dados\clientes-v3-preparado.csv")

    # Cria as figuras usando a função
    figs = cria_grafico(df)

    # Cria o app usando as figuras
    app = cria_app(figs)

    # Executa o servidor
    app.run(debug=True, port=8050)
