import dash
from dash import html, dcc
import plotly.express as px
import pandas as pd

# Example data
df = pd.DataFrame({
    "Category": ["A", "B", "C", "D"],
    "Values": [24, 17, 46, 9]
})

bar_fig = px.bar(df, x="Category", y="Values", title="Sample Bar Chart")

app = dash.Dash(__name__)

app.layout = html.Div([
    html.H1("Exemplary Dashboard"),
    html.Div([
        html.P("Welcome to your exemplary dashboard. This is a simple interactive dashboard built with Dash and Plotly."),
    ], style={"margin-bottom": "20px"}),
    
    dcc.Graph(
        id="example-bar-chart",
        figure=bar_fig
    ),
    
    html.Div([
        html.Label("Select category:"),
        dcc.Dropdown(
            id="category-dropdown",
            options=[{"label": cat, "value": cat} for cat in df["Category"]],
            value="A"
        ),
        html.Div(id="selected-category-output", style={"margin-top": "10px"})
    ], style={"width": "30%", "display": "inline-block", "verticalAlign": "top"})
])

from dash.dependencies import Input, Output

@app.callback(
    Output("selected-category-output", "children"),
    [Input("category-dropdown", "value")]
)
def update_output(selected_category):
    val = df[df["Category"] == selected_category]["Values"].iloc[0]
    return f"You selected category '{selected_category}' with value {val}."

if __name__ == "__main__":
    app.run_server(debug=True)