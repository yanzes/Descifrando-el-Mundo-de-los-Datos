"""
Dashboard de ventas con Dash + Plotly (capítulo 9).

Uso (desde la raíz del proyecto):
    python dashboard/app.py

Luego abre http://127.0.0.1:8050 en el navegador.
"""

from pathlib import Path

import pandas as pd
import plotly.express as px
from dash import Dash, Input, Output, dcc, html

RAIZ = Path(__file__).resolve().parent.parent
DATOS = RAIZ / "datos" / "ventas.csv"

df = pd.read_csv(DATOS)
df["fecha"] = pd.to_datetime(df["fecha"])
df["mes"] = df["fecha"].dt.to_period("M").astype(str)

ciudades = sorted(df["ciudad"].unique())
canales = sorted(df["canal"].unique())


def filtrar(ciudad: str, canal: str) -> pd.DataFrame:
    datos = df.copy()
    if ciudad != "Todas":
        datos = datos[datos["ciudad"] == ciudad]
    if canal != "Todos":
        datos = datos[datos["canal"] == canal]
    return datos


def kpi(titulo: str, valor: str) -> html.Div:
    return html.Div(
        [
            html.P(titulo, style={"margin": "0", "color": "#52606d", "fontSize": "0.85rem"}),
            html.H2(valor, style={"margin": "0.2rem 0 0", "color": "#102a43"}),
        ],
        style={
            "background": "#f5f7fa",
            "border": "1px solid #d9e2ec",
            "borderRadius": "8px",
            "padding": "0.9rem 1.1rem",
            "flex": "1",
            "minWidth": "160px",
        },
    )


app = Dash(__name__)
app.title = "Dashboard de Ventas"

app.layout = html.Div(
    style={
        "fontFamily": "Segoe UI, Roboto, Arial, sans-serif",
        "maxWidth": "1100px",
        "margin": "0 auto",
        "padding": "1.5rem",
    },
    children=[
        html.H1("Dashboard de Ventas 2024", style={"color": "#102a43"}),
        html.P(
            "Explora las ventas por ciudad, canal, producto y mes. Usa los filtros para actualizar la vista.",
            style={"color": "#52606d"},
        ),
        html.Div(
            [
                html.Div(
                    [
                        html.Label("Ciudad", style={"fontWeight": "600"}),
                        dcc.Dropdown(
                            id="filtro-ciudad",
                            options=[{"label": "Todas", "value": "Todas"}]
                            + [{"label": c, "value": c} for c in ciudades],
                            value="Todas",
                            clearable=False,
                        ),
                    ],
                    style={"flex": "1", "minWidth": "200px"},
                ),
                html.Div(
                    [
                        html.Label("Canal", style={"fontWeight": "600"}),
                        dcc.Dropdown(
                            id="filtro-canal",
                            options=[{"label": "Todos", "value": "Todos"}]
                            + [{"label": c, "value": c} for c in canales],
                            value="Todos",
                            clearable=False,
                        ),
                    ],
                    style={"flex": "1", "minWidth": "200px"},
                ),
            ],
            style={"display": "flex", "gap": "1rem", "margin": "1rem 0 1.5rem", "flexWrap": "wrap"},
        ),
        html.Div(id="tarjetas-kpi", style={"display": "flex", "gap": "1rem", "flexWrap": "wrap"}),
        html.Div(
            [
                dcc.Graph(id="grafico-mensual", style={"flex": "1", "minWidth": "380px"}),
                dcc.Graph(id="grafico-productos", style={"flex": "1", "minWidth": "380px"}),
            ],
            style={"display": "flex", "gap": "1rem", "flexWrap": "wrap", "marginTop": "1rem"},
        ),
        dcc.Graph(id="grafico-ciudades"),
    ],
)


@app.callback(
    [
        Output("tarjetas-kpi", "children"),
        Output("grafico-mensual", "figure"),
        Output("grafico-productos", "figure"),
        Output("grafico-ciudades", "figure"),
    ],
    [Input("filtro-ciudad", "value"), Input("filtro-canal", "value")],
)
def actualizar(ciudad: str, canal: str):
    datos = filtrar(ciudad, canal)

    total = datos["ventas"].sum()
    operaciones = len(datos)
    ticket = datos["ventas"].mean() if operaciones else 0
    unidades = datos["cantidad"].sum()

    tarjetas = [
        kpi("Ventas totales", f"${total:,.0f}"),
        kpi("Operaciones", f"{operaciones:,}"),
        kpi("Ticket promedio", f"${ticket:,.0f}"),
        kpi("Unidades vendidas", f"{unidades:,}"),
    ]

    mensual = datos.groupby(["mes", "canal"], as_index=False)["ventas"].sum()
    fig_mensual = px.line(
        mensual, x="mes", y="ventas", color="canal", markers=True,
        title="Ventas por mes y canal", labels={"ventas": "Ventas", "mes": "Mes"},
    )

    productos = (
        datos.groupby("producto", as_index=False)["ventas"].sum()
        .sort_values("ventas", ascending=True)
    )
    fig_productos = px.bar(
        productos, x="ventas", y="producto", orientation="h",
        title="Ventas por producto", labels={"ventas": "Ventas", "producto": ""},
    )

    por_ciudad = (
        datos.groupby("ciudad", as_index=False)["ventas"].sum()
        .sort_values("ventas", ascending=False)
    )
    fig_ciudades = px.bar(
        por_ciudad, x="ciudad", y="ventas", color="ciudad",
        title="Ventas por ciudad", labels={"ventas": "Ventas", "ciudad": "Ciudad"},
    )
    fig_ciudades.update_layout(showlegend=False)

    return tarjetas, fig_mensual, fig_productos, fig_ciudades


if __name__ == "__main__":
    app.run(debug=True)
