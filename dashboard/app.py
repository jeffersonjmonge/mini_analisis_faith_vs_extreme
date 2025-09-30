"""
Dashboard Interactivo - Análisis Competitivo
ExtremeTechCR vs Faith Technology

Este dashboard fue creado para visualizar y analizar datos de dos empresas
tecnológicas costarricenses. Incluye análisis de productos, ventas, clientes
y insights estratégicos.

Autor: Jefferson Jimenez
Fecha: 2024
"""

import dash
from dash import dcc, html, Input, Output, dash_table
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import pandas as pd
import numpy as np
import json
import dash_bootstrap_components as dbc
import os

# Configuración de rutas - esto permite que el dashboard funcione desde cualquier directorio
current_dir = os.path.dirname(os.path.abspath(__file__))
project_root = os.path.dirname(current_dir)
data_dir = os.path.join(project_root, 'data')

# Carga de datos
try:
    products_df = pd.read_csv(os.path.join(data_dir, 'products_data.csv'))
    sales_df = pd.read_csv(os.path.join(data_dir, 'sales_data.csv'))
    customers_df = pd.read_csv(os.path.join(data_dir, 'customers_data.csv'))
    
    # Convertir fechas para el análisis temporal
    sales_df['date'] = pd.to_datetime(sales_df['date'])
    
    # Cargar perfiles de empresas
    with open(os.path.join(data_dir, 'company_profiles.json'), 'r', encoding='utf-8') as f:
        company_profiles = json.load(f)
        
    print("Datos cargados correctamente")
except Exception as e:
    print(f"Error al cargar datos: {e}")
    # Crear DataFrames vacíos si hay error
    products_df = pd.DataFrame()
    sales_df = pd.DataFrame()
    customers_df = pd.DataFrame()
    company_profiles = {}

# Inicialización de la aplicación
app = dash.Dash(__name__, external_stylesheets=[dbc.themes.BOOTSTRAP])
app.title = "Análisis Competitivo - ExtremeTechCR vs Faith Technology"

# Configuración del layout con tamaños fijos
app.layout = dbc.Container([
    # Header
    dbc.Row([
        dbc.Col([
            html.H1("Análisis Competitivo Empresarial", 
                   className="text-center text-primary mb-4"),
            html.Hr()
        ])
    ]),
    
    # Métricas principales
    dbc.Row([
        dbc.Col([
            dbc.Card([
                dbc.CardBody([
                    html.H4("ExtremeTechCR", className="card-title text-center"),
                    html.H5(f"${company_profiles.get('ExtremeTechCR', {}).get('revenue_2023', 0):,}", 
                           className="text-success text-center"),
                    html.P("Ingresos 2023", className="text-muted text-center")
                ])
            ], color="light")
        ], width=6),
        dbc.Col([
            dbc.Card([
                dbc.CardBody([
                    html.H4("Faith Technology", className="card-title text-center"),
                    html.H5(f"${company_profiles.get('Faith Technology', {}).get('revenue_2023', 0):,}", 
                           className="text-success text-center"),
                    html.P("Ingresos 2023", className="text-muted text-center")
                ])
            ], color="light")
        ], width=6)
    ], className="mb-4"),
    
    # Tabs principales
    dbc.Tabs([
        # Tab 1: Análisis de Productos
        dbc.Tab([
            dbc.Row([
                dbc.Col([
                    html.H3("Análisis de Productos y Precios", className="mb-3"),
                    dcc.Graph(
                        id='price-comparison-chart',
                        style={'height': '400px'}  # Tamaño fijo
                    )
                ], width=8),
                dbc.Col([
                    html.H5("Filtros", className="mb-3"),
                    dcc.Dropdown(
                        id='category-filter',
                        options=[{'label': cat, 'value': cat} for cat in products_df['category'].unique()],
                        value=None,
                        placeholder="Seleccionar categoría"
                    ),
                    html.Br(),
                    dcc.Dropdown(
                        id='demand-filter',
                        options=[{'label': dem, 'value': dem} for dem in products_df['demand_level'].unique()],
                        value=None,
                        placeholder="Nivel de demanda"
                    )
                ], width=4)
            ]),
            dbc.Row([
                dbc.Col([
                    dcc.Graph(
                        id='margin-analysis-chart',
                        style={'height': '400px'}  # Tamaño fijo
                    )
                ], width=6),
                dbc.Col([
                    dcc.Graph(
                        id='category-distribution-chart',
                        style={'height': '400px'}  # Tamaño fijo
                    )
                ], width=6)
            ])
        ], label="Productos", tab_id="products"),
        
        # Tab 2: Análisis de Ventas
        dbc.Tab([
            dbc.Row([
                dbc.Col([
                    html.H3("Análisis de Ventas y Rendimiento", className="mb-3"),
                    dcc.Graph(
                        id='revenue-trend-chart',
                        style={'height': '400px'}  # Tamaño fijo
                    )
                ], width=12)
            ]),
            dbc.Row([
                dbc.Col([
                    dcc.Graph(
                        id='units-sold-chart',
                        style={'height': '350px'}  # Tamaño fijo
                    )
                ], width=6),
                dbc.Col([
                    dcc.Graph(
                        id='new-customers-chart',
                        style={'height': '350px'}  # Tamaño fijo
                    )
                ], width=6)
            ]),
            dbc.Row([
                dbc.Col([
                    dcc.Graph(
                        id='retention-analysis-chart',
                        style={'height': '400px'}  # Tamaño fijo
                    )
                ], width=12)
            ])
        ], label="Ventas", tab_id="sales"),
        
        # Tab 3: Análisis de Clientes
        dbc.Tab([
            dbc.Row([
                dbc.Col([
                    html.H3("Análisis de Base de Clientes", className="mb-3"),
                    dcc.Graph(
                        id='customer-satisfaction-chart',
                        style={'height': '400px'}  # Tamaño fijo
                    )
                ], width=8),
                dbc.Col([
                    html.H5("Filtros", className="mb-3"),
                    dcc.Dropdown(
                        id='customer-type-filter',
                        options=[{'label': ct, 'value': ct} for ct in customers_df['customer_type'].unique()],
                        value=None,
                        placeholder="Tipo de cliente"
                    ),
                    html.Br(),
                    dcc.Dropdown(
                        id='industry-filter',
                        options=[{'label': ind, 'value': ind} for ind in customers_df['industry'].unique()],
                        value=None,
                        placeholder="Industria"
                    )
                ], width=4)
            ]),
            dbc.Row([
                dbc.Col([
                    dcc.Graph(
                        id='churn-risk-chart',
                        style={'height': '400px'}  # Tamaño fijo
                    )
                ], width=6),
                dbc.Col([
                    dcc.Graph(
                        id='customer-loyalty-chart',
                        style={'height': '400px'}  # Tamaño fijo
                    )
                ], width=6)
            ])
        ], label="Clientes", tab_id="customers"),
        
        # Tab 4: Insights y Recomendaciones
        dbc.Tab([
            dbc.Row([
                dbc.Col([
                    html.H3("Insights Estratégicos", className="mb-4"),
                    dbc.Alert([
                        html.H4("Fortalezas de ExtremeTechCR", className="alert-heading"),
                        html.P("• Experiencia consolidada en hardware empresarial"),
                        html.P("• Relaciones B2B sólidas y certificaciones"),
                        html.P("• Margen estable en productos premium"),
                        html.P("• Base de clientes enterprise establecida")
                    ], color="info"),
                    dbc.Alert([
                        html.H4("Fortalezas de Faith Technology", className="alert-heading"),
                        html.P("• Alta satisfacción del cliente (4.5/5.0)"),
                        html.P("• Crecimiento dinámico y agilidad"),
                        html.P("• Márgenes superiores en servicios"),
                        html.P("• Enfoque en innovación tecnológica")
                    ], color="success")
                ], width=6),
                dbc.Col([
                    html.H3("Oportunidades de Crecimiento", className="mb-4"),
                    dbc.Card([
                        dbc.CardBody([
                            html.H5("Recomendaciones Estratégicas", className="card-title"),
                            html.Ul([
                                html.Li("ExtremeTechCR: Diversificar hacia servicios cloud"),
                                html.Li("Faith Technology: Expandir base enterprise"),
                                html.Li("Ambas: Implementar programas de fidelización"),
                                html.Li("Desarrollar productos híbridos"),
                                html.Li("Optimizar estrategias de pricing dinámico")
                            ])
                        ])
                    ]),
                    html.Br(),
                    dcc.Graph(
                        id='market-opportunity-chart',
                        style={'height': '400px'}  # Tamaño fijo
                    )
                ], width=6)
            ])
        ], label="Insights", tab_id="insights")
    ])
], fluid=True, style={'max-width': '100%', 'overflow-x': 'hidden'})

# Callbacks para interactividad
@app.callback(
    [Output('price-comparison-chart', 'figure'),
     Output('margin-analysis-chart', 'figure'),
     Output('category-distribution-chart', 'figure')],
    [Input('category-filter', 'value'),
     Input('demand-filter', 'value')]
)
def update_product_charts(category, demand):
    # Filtrar datos
    filtered_df = products_df.copy()
    if category:
        filtered_df = filtered_df[filtered_df['category'] == category]
    if demand:
        filtered_df = filtered_df[filtered_df['demand_level'] == demand]
    
    # Gráfico de comparación de precios
    price_fig = px.box(filtered_df, x='company', y='price_usd', 
                      title='Distribución de Precios por Empresa',
                      color='company')
    price_fig.update_layout(showlegend=False, height=400)
    
    # Gráfico de análisis de márgenes
    margin_fig = px.bar(filtered_df.groupby('company')['margin'].mean().reset_index(),
                       x='company', y='margin',
                       title='Márgenes Promedio por Empresa',
                       color='company')
    margin_fig.update_layout(showlegend=False, height=400)
    
    # Gráfico de distribución por categoría
    category_fig = px.pie(filtered_df, names='category', 
                         title='Distribución de Productos por Categoría')
    category_fig.update_layout(height=400)
    
    return price_fig, margin_fig, category_fig

@app.callback(
    [Output('revenue-trend-chart', 'figure'),
     Output('units-sold-chart', 'figure'),
     Output('new-customers-chart', 'figure'),
     Output('retention-analysis-chart', 'figure')],
    [Input('category-filter', 'value')]
)
def update_sales_charts(category):
    # Gráfico de tendencia de ingresos
    monthly_revenue = sales_df.groupby(['date', 'company'])['monthly_revenue'].sum().reset_index()
    revenue_fig = px.line(monthly_revenue, x='date', y='monthly_revenue', 
                         color='company', title='Evolución de Ingresos Mensuales')
    revenue_fig.update_layout(height=400)
    
    # Gráfico de unidades vendidas
    monthly_units = sales_df.groupby(['date', 'company'])['units_sold'].sum().reset_index()
    units_fig = px.line(monthly_units, x='date', y='units_sold', 
                       color='company', title='Unidades Vendidas por Mes')
    units_fig.update_layout(height=350)
    
    # Gráfico de nuevos clientes
    monthly_customers = sales_df.groupby(['date', 'company'])['new_customers'].sum().reset_index()
    customers_fig = px.line(monthly_customers, x='date', y='new_customers', 
                           color='company', title='Nuevos Clientes por Mes')
    customers_fig.update_layout(height=350)
    
    # Gráfico de retención
    retention_data = sales_df.groupby('company')['customer_retention'].mean().reset_index()
    retention_fig = px.bar(retention_data, x='company', y='customer_retention',
                          title='Retención Promedio de Clientes',
                          color='company')
    retention_fig.update_layout(showlegend=False, height=400)
    
    return revenue_fig, units_fig, customers_fig, retention_fig

@app.callback(
    [Output('customer-satisfaction-chart', 'figure'),
     Output('churn-risk-chart', 'figure'),
     Output('customer-loyalty-chart', 'figure')],
    [Input('customer-type-filter', 'value'),
     Input('industry-filter', 'value')]
)
def update_customer_charts(customer_type, industry):
    # Filtrar datos
    filtered_customers = customers_df.copy()
    if customer_type:
        filtered_customers = filtered_customers[filtered_customers['customer_type'] == customer_type]
    if industry:
        filtered_customers = filtered_customers[filtered_customers['industry'] == industry]
    
    # Gráfico de satisfacción
    satisfaction_fig = px.box(filtered_customers, x='company', y='satisfaction_score',
                             title='Distribución de Satisfacción del Cliente',
                             color='company')
    satisfaction_fig.update_layout(showlegend=False, height=400)
    
    # Gráfico de riesgo de churn
    churn_data = filtered_customers.groupby(['company', 'churn_risk']).size().reset_index(name='count')
    churn_fig = px.bar(churn_data, x='company', y='count', color='churn_risk',
                      title='Distribución de Riesgo de Churn',
                      barmode='stack')
    churn_fig.update_layout(height=400)
    
    # Gráfico de lealtad del cliente
    loyalty_fig = px.histogram(filtered_customers, x='years_as_customer', 
                              color='company', title='Distribución por Antigüedad del Cliente',
                              barmode='overlay')
    loyalty_fig.update_layout(height=400)
    
    return satisfaction_fig, churn_fig, loyalty_fig

@app.callback(
    Output('market-opportunity-chart', 'figure'),
    [Input('category-filter', 'value')]
)
def update_market_opportunity_chart(category):
    # Análisis de oportunidades de mercado
    market_data = {
        'Métrica': ['Crecimiento', 'Satisfacción', 'Retención', 'Márgenes', 'Innovación'],
        'ExtremeTechCR': [0.15, 4.2, 0.88, 0.28, 0.3],
        'Faith Technology': [0.25, 4.5, 0.92, 0.42, 0.7]
    }
    
    market_df = pd.DataFrame(market_data)
    market_df_melted = market_df.melt(id_vars=['Métrica'], 
                                     var_name='Empresa', 
                                     value_name='Puntuación')
    
    opportunity_fig = px.bar(market_df_melted, x='Métrica', y='Puntuación', 
                           color='Empresa', title='Análisis de Oportunidades de Mercado',
                           barmode='group')
    opportunity_fig.update_layout(height=400)
    
    return opportunity_fig

if __name__ == '__main__':
    print("Iniciando dashboard...")
    print("Abre tu navegador en: http://localhost:8050")
    app.run(debug=True, host='127.0.0.1', port=8050)
