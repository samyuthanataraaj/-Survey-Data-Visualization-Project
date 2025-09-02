import pandas as pd
import plotly.express as px
from dash import Dash, dcc, html

# Load dataset
df = pd.read_csv(r"D:\tamilanskills\project8\traffic_management_dataset.csv")

# Create Dash app
app = Dash(__name__)

app.layout = html.Div([
    html.H1("Traffic Data Dashboard", style={"textAlign": "center"}),

    dcc.Graph(
        id="traffic_volume",
        figure=px.line(
            df,
            x="timestamp",
            y="traffic_volume",
            color="location_id",
            title="Traffic Volume Over Time"
        )
    ),

    dcc.Graph(
        id="weather_vs_speed",
        figure=px.box(
            df,
            x="weather_condition",
            y="avg_vehicle_speed",
            title="Speed Distribution under Different Weather Conditions"
        )
    ),

    dcc.Graph(
        id="vehicle_types",
        figure=px.bar(
            df,
            x="location_id",
            y=["vehicle_count_cars", "vehicle_count_trucks", "vehicle_count_bikes"],
            title="Vehicle Type Counts per Location",
            barmode="group"
        )
    ),

    dcc.Graph(
        id="temperature_vs_traffic",
        figure=px.scatter(
            df,
            x="temperature",
            y="traffic_volume",
            color="weather_condition",
            size="humidity",
            hover_data=["location_id"],
            title="Temperature vs Traffic Volume"
        )
    )
])

if __name__ == "__main__":
    app.run(debug=True)
