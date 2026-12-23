"""نقشه تعاملی با مختصات و خطوط ساحلی؛ بدون نیاز به اینترنت."""
import pandas as pd
import plotly.express as px
from src.helpers import project_root


def interactive_map(data, title, place_column='place'):
    coast = pd.read_csv(project_root() / 'data/maps/coastlines.csv')
    figure = px.scatter(
        data, x='longitude', y='latitude', color='magnitude',
        hover_name=place_column, title=title,
        color_continuous_scale='Plasma',
        labels={'longitude': 'Longitude (degrees)', 'latitude': 'Latitude (degrees)',
                'magnitude': 'Magnitude'},
    )
    figure.update_traces(marker={'size': 5, 'opacity': .65})
    figure.add_scatter(
        x=coast['longitude'], y=coast['latitude'], mode='lines',
        line={'color': '#475569', 'width': .7}, connectgaps=False,
        hoverinfo='skip', showlegend=False, name='Coastline',
    )
    figure.update_xaxes(range=[-180, 180], constrain='domain')
    figure.update_yaxes(range=[-90, 90], constrain='domain', scaleanchor='x', scaleratio=1)
    figure.update_layout(plot_bgcolor='#eef7fa', height=570)
    return figure
