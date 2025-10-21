import plotly.express as px
import pandas as pd

df = pd.read_csv(r"C:\Users\Victor\visualização_dados\clientes-v3-preparado.csv")

#Grafico de dispersão

fig = px.scatter(df, x="idade", y="salario", color="nivel_educacao", hover_data=["estado_civil"])
fig.update_layout(
    title='Idade vs Salario por Nivel Educacional',
    xaxis_title='Idade',
    yaxis_title='Salario'
)
fig.show()