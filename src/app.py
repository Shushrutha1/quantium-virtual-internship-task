from dash import Dash, html

app = Dash(__name__)

app.layout = html.Div([
    html.H1("Quantium Virtual Internship"),
    html.P("Setup successful 🚀")
])

if __name__ == "__main__":
    app.run(debug=True)