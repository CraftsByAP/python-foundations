import pandas as pd
from dash import Dash, dcc, html, Input, Output
import plotly.express as px
import numpy as np

net_data = pd.read_csv('netflix_titles.csv')
print(net_data.info())

#Processing the data before using Dash
net_data['release_year'] = net_data['release_year'].fillna(0).astype(int)
net_data['date_added'] = pd.to_datetime(net_data['date_added'], errors='coerce')
net_data['country'] = net_data['country'].fillna('Unknown')
net_data['duration'] = net_data['duration'].fillna('Unknown')


app = Dash(__name__)
app.title = "Netflix Interactive Dashboard"

#dropdown filter and other html visuals (Hex color code : Dark Grey.)
app.layout = html.Div(style={'backgroundColor': '#221f1f', 'fontFamily': 'Times New Roman'}, children=[

#heading
html.Div([
    html.H1("Netflix Interactive Dashboard", style={
        'color': 'white',
        'fontSize': '50px',
        'textAlign': 'center',
        'fontWeight': 'bold',
        'margin': '0',
        'paddingTop': '50px',
        'letterSpacing': '1.5px',

            })
        ], style={
            'backgroundColor': '#e50914',  # Red associated with the actual Netflix logo and brand.
            'width': '100%',
            'textAlign': 'center'
        }),
    html.Label('Release Year:', style={'fontWeight': 'bold'}),
    dcc.Dropdown(
        options=[{'label': year, 'value': year} for year in sorted(net_data['release_year'].unique())],
        value=2020,
        id='year-dropdown',
        style={'marginBottom': '30px'}
    ),

    html.Label('Select Type:', style={'fontWeight': 'bold'}),
    dcc.Dropdown(
        options=[{'label': t, 'value': t} for t in net_data['type'].unique()],
        value='Movie',
        id='type-dropdown'
    ),


    # Graphs
    html.Div([
        dcc.Graph(id='genre-bar'),
        dcc.Graph(id='timeline-line'),
        dcc.Graph(id='type-pie'),
        dcc.Graph(id='duration-scatter'),
        dcc.Graph(id='country-map'),
    ], style={'width': '80%', 'float': 'center', 'padding': '30px'})
])

#Callback
@app.callback(
    [Output('genre-bar', 'figure'),
     Output('timeline-line', 'figure'),
     Output('type-pie', 'figure'),
     Output('duration-scatter', 'figure'),
     Output('country-map', 'figure')],
    [Input('year-dropdown', 'value'),
     Input('type-dropdown', 'value')]
)
def update_graphs(selected_year, selected_type):
    #Dropdown Filter
    filtered_df = net_data[(net_data['release_year'] == selected_year) & (net_data['type'] == selected_type)]
    #Bar Chart for Genre
    genres = filtered_df['listed_in'].dropna().str.split(', ').explode()
    top_genres = genres.value_counts().head(10)
    genre_fig = px.bar(
        x=top_genres.index, y=top_genres.values,
        labels={'x': 'Genre', 'y': 'Count'},
        title='Top 10 Genres',
        color_discrete_sequence=['#e50914']  # Netflix Red
    )
    genre_fig.update_layout(
        plot_bgcolor='#221f1f',
        paper_bgcolor='#221f1f',
        font_color='white',
        title_font_color='white',
        xaxis=dict(color='white'),
        yaxis=dict(color='white')
    )
    #Line Graph
    monthly_counts = net_data['date_added'].dt.to_period('M').value_counts().sort_index()
    monthly_df = monthly_counts.reset_index()
    monthly_df.columns = ['month', 'count']
    monthly_df['month'] = monthly_df['month'].astype(str)

    #line graph
    line_fig = px.line(
        monthly_df,
        x='month',
        y='count',
        title='Netflix Content Added Over Time',
        markers=True,
        color_discrete_sequence=['#e50914']  # Netflix Red
    )


    line_fig.update_layout(
        plot_bgcolor='#221f1f',
        paper_bgcolor='#221f1f',
        font_color='white',
        title_font_color='white',
        xaxis=dict(color='white'),
        yaxis=dict(color='white')
    )


    #Pie chart - Movie vs TV Show
    type_counts = net_data['type'].value_counts()
    type_fig = px.pie(
        values=type_counts.values,
        names=type_counts.index,
        title='Movies vs TV Shows',
        color_discrete_sequence=px.colors.sequential.RdBu  # Red–blue gradient
    )
    type_fig.update_layout(
        paper_bgcolor='#221f1f',
        font_color='white',
        title_font_color='white'
    )

    #Scatter Plot
    filtered_duration_df = filtered_df[filtered_df['duration'] != 'Unknown']

    if selected_type == 'Movie':
        filtered_duration_df = filtered_duration_df[filtered_duration_df['duration'].str.contains('min')]
        filtered_duration_df['duration_minutes'] = filtered_duration_df['duration'].str.extract(r'(\d+)').astype(float)
        scatter_fig = px.scatter(
            filtered_duration_df, x='release_year', y='duration_minutes',
            title='Movie Duration Trends',
            color_discrete_sequence=['#ff6f61']  # Coral pink
        )
    else:
        filtered_duration_df = filtered_duration_df[filtered_duration_df['duration'].str.contains('Season')]
        filtered_duration_df['duration_seasons'] = filtered_duration_df['duration'].str.extract(r'(\d+)').astype(float)
        scatter_fig = px.scatter(
            filtered_duration_df, x='release_year', y='duration_seasons',
            title='TV Show Seasons Trends',
            color_discrete_sequence=['#3a86ff']  # Bright blue
        )

    scatter_fig.update_layout(
        plot_bgcolor='#221f1f',
        paper_bgcolor='#221f1f',
        font_color='white',
        title_font_color='white',
        xaxis=dict(color='white'),
        yaxis=dict(color='white')
    )

    #Choropleth Map
    country_data = net_data['country'].dropna().str.split(', ').explode()
    country_counts = country_data.value_counts().reset_index()
    country_counts.columns = ['country', 'count']

    country_counts['count_capped'] = np.where(country_counts['count'] > 100, 100, country_counts['count'])

    country_map = px.choropleth(
        country_counts,
        locations='country',
        locationmode='country names',
        color='count_capped',
        title='Content Production by Country',
        color_continuous_scale='reds',
        range_color=(0, 100)
    )
    country_map.update_layout(
        paper_bgcolor='#221f1f',
        font_color='white',
        title_font_color='white'
    )

    return genre_fig, line_fig, type_fig, scatter_fig, country_map


if __name__ == '__main__':
    app.run(debug=True)
