"""
Advanced Charts Page - Complex visualizations and animations
"""

import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import plotly.figure_factory as ff
from bokeh.plotting import figure
from bokeh.models import HoverTool, ColorBar, LinearColorMapper
from bokeh.palettes import Viridis256, Spectral6
from bokeh.transform import transform
import sys
import os

# Add project root to path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from config.settings import get_config

def show():
    """Display the advanced charts page"""
    
    st.title("📈 Advanced Charts Testing")
    st.markdown("Explore complex visualizations, animations, and advanced chart types")
    
    # Configuration
    chart_config = get_config("chart")
    
    # Sidebar controls
    with st.sidebar:
        st.header("Advanced Configuration")
        
        # Data complexity options
        st.subheader("Data Complexity")
        data_dimensions = st.slider("Number of dimensions", 2, 5, 3)
        time_periods = st.slider("Time periods", 10, 100, 50)
        categories = st.slider("Number of categories", 3, 10, 5)
        
        # Animation options
        st.subheader("Animation Settings")
        enable_animations = st.checkbox("Enable animations", True)
        animation_speed = st.slider("Animation speed (ms)", 100, 2000, 500)
        
        # Chart styling
        st.subheader("Advanced Styling")
        chart_height = st.slider("Chart height", 400, 1000, 600)
        show_3d = st.checkbox("Show 3D charts", True)
        show_subplots = st.checkbox("Show subplot combinations", True)
    
    # Generate complex sample data
    data = generate_complex_data(time_periods, categories, data_dimensions)
    
    # Display data preview
    with st.expander("📋 Complex Data Preview", expanded=False):
        st.dataframe(data.head(10))
        st.write(f"Dataset shape: {data.shape}")
        st.write("Data types:", data.dtypes.to_dict())
    
    # Advanced chart sections
    chart_sections = [
        ("3D Visualizations", create_3d_charts),
        ("Heatmaps & Correlation", create_heatmaps),
        ("Animated Charts", create_animated_charts),
        ("Subplot Combinations", create_subplots),
        ("Statistical Charts", create_statistical_charts),
        ("Geographic Visualizations", create_geo_charts)
    ]
    
    for section_name, chart_function in chart_sections:
        if section_name == "3D Visualizations" and not show_3d:
            continue
        if section_name == "Subplot Combinations" and not show_subplots:
            continue
            
        st.header(f"🎯 {section_name}")
        
        try:
            chart_function(data, chart_height, enable_animations, animation_speed)
        except Exception as e:
            st.error(f"Error creating {section_name}: {str(e)}")
        
        st.markdown("---")

def generate_complex_data(time_periods: int, n_categories: int, dimensions: int) -> pd.DataFrame:
    """Generate complex multi-dimensional data"""
    
    np.random.seed(42)
    
    # Time series
    dates = pd.date_range('2023-01-01', periods=time_periods, freq='D')
    
    # Categories
    categories = [f'Category_{i+1}' for i in range(n_categories)]
    
    # Generate data for each combination
    data_rows = []
    
    for date in dates:
        for category in categories:
            row = {
                'date': date,
                'category': category,
                'value': np.random.normal(50, 15),
                'volume': np.random.randint(100, 1000),
                'price': np.random.uniform(10, 100),
                'growth_rate': np.random.normal(0.05, 0.2),
            }
            
            # Add extra dimensions
            for i in range(dimensions):
                row[f'dim_{i+1}'] = np.random.normal(0, 1)
            
            data_rows.append(row)
    
    df = pd.DataFrame(data_rows)
    
    # Add derived columns
    df['cumulative_value'] = df.groupby('category')['value'].cumsum()
    df['rolling_mean'] = df.groupby('category')['value'].rolling(window=7, min_periods=1).mean().reset_index(0, drop=True)
    df['volatility'] = df.groupby('category')['value'].rolling(window=7, min_periods=1).std().reset_index(0, drop=True)
    
    # Add geographic data
    df['latitude'] = np.random.uniform(-90, 90, len(df))
    df['longitude'] = np.random.uniform(-180, 180, len(df))
    df['country'] = np.random.choice(['USA', 'Canada', 'Mexico', 'Brazil', 'UK'], len(df))
    
    return df

def create_3d_charts(data: pd.DataFrame, height: int, animations: bool, speed: int):
    """Create 3D visualizations"""
    
    st.subheader("🌐 3D Scatter Plot")
    
    # Sample data for 3D
    sample_data = data.sample(min(500, len(data)))  # Limit for performance
    
    fig_3d = go.Figure(data=[go.Scatter3d(
        x=sample_data['dim_1'],
        y=sample_data['dim_2'],
        z=sample_data['value'],
        mode='markers',
        marker=dict(
            size=sample_data['volume']/50,
            color=sample_data['price'],
            colorscale='Viridis',
            showscale=True,
            colorbar=dict(title="Price")
        ),
        text=sample_data['category'],
        hovertemplate='<b>%{text}</b><br>' +
                      'X: %{x:.2f}<br>' +
                      'Y: %{y:.2f}<br>' +
                      'Value: %{z:.2f}<br>' +
                      '<extra></extra>'
    )])
    
    fig_3d.update_layout(
        title="3D Scatter Plot with Size and Color Mapping",
        scene=dict(
            xaxis_title='Dimension 1',
            yaxis_title='Dimension 2',
            zaxis_title='Value'
        ),
        height=height
    )
    
    st.plotly_chart(fig_3d, use_container_width=True)
    
    # 3D Surface plot
    st.subheader("🏔️ 3D Surface Plot")
    
    # Create surface data
    x = np.linspace(-5, 5, 50)
    y = np.linspace(-5, 5, 50)
    X, Y = np.meshgrid(x, y)
    Z = np.sin(np.sqrt(X**2 + Y**2))
    
    fig_surface = go.Figure(data=[go.Surface(z=Z, x=X, y=Y, colorscale='Viridis')])
    
    fig_surface.update_layout(
        title="3D Surface Plot",
        scene=dict(
            xaxis_title='X',
            yaxis_title='Y',
            zaxis_title='Z'
        ),
        height=height
    )
    
    st.plotly_chart(fig_surface, use_container_width=True)

def create_heatmaps(data: pd.DataFrame, height: int, animations: bool, speed: int):
    """Create heatmaps and correlation matrices"""
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("🔥 Correlation Heatmap")
        
        # Select numeric columns
        numeric_cols = data.select_dtypes(include=[np.number]).columns
        corr_matrix = data[numeric_cols].corr()
        
        fig_corr = px.imshow(
            corr_matrix,
            title="Correlation Matrix",
            color_continuous_scale='RdBu',
            aspect='auto'
        )
        
        fig_corr.update_layout(height=height//1.5)
        st.plotly_chart(fig_corr, use_container_width=True)
    
    with col2:
        st.subheader("📊 Category-Time Heatmap")
        
        # Pivot data for heatmap
        pivot_data = data.pivot_table(
            values='value',
            index='category',
            columns=data['date'].dt.month,
            aggfunc='mean'
        )
        
        fig_heat = px.imshow(
            pivot_data,
            title="Average Value by Category and Month",
            color_continuous_scale='Viridis',
            aspect='auto'
        )
        
        fig_heat.update_layout(height=height//1.5)
        st.plotly_chart(fig_heat, use_container_width=True)

def create_animated_charts(data: pd.DataFrame, height: int, animations: bool, speed: int):
    """Create animated visualizations"""
    
    if not animations:
        st.info("Animations are disabled. Enable them in the sidebar to see animated charts.")
        return
    
    st.subheader("🎬 Animated Scatter Plot")
    
    # Create animated scatter plot
    fig_anim = px.scatter(
        data,
        x='dim_1',
        y='dim_2',
        size='volume',
        color='category',
        animation_frame=data['date'].dt.strftime('%Y-%m-%d'),
        animation_group='category',
        title="Animated Scatter Plot Over Time",
        hover_data=['value', 'price']
    )
    
    fig_anim.update_layout(
        height=height,
        transition={'duration': speed}
    )
    
    st.plotly_chart(fig_anim, use_container_width=True)
    
    st.subheader("📈 Animated Line Chart")
    
    # Create animated line chart
    fig_line_anim = px.line(
        data,
        x='date',
        y='cumulative_value',
        color='category',
        title="Cumulative Value Over Time",
        animation_frame=data['date'].dt.strftime('%Y-%m-%d')
    )
    
    fig_line_anim.update_layout(
        height=height//1.5,
        transition={'duration': speed}
    )
    
    st.plotly_chart(fig_line_anim, use_container_width=True)

def create_subplots(data: pd.DataFrame, height: int, animations: bool, speed: int):
    """Create subplot combinations"""
    
    st.subheader("📊 Multiple Chart Combinations")
    
    # Create subplots
    fig = make_subplots(
        rows=2, cols=2,
        subplot_titles=('Time Series', 'Distribution', 'Scatter', 'Box Plot'),
        specs=[[{"secondary_y": True}, {"type": "histogram"}],
               [{"type": "scatter"}, {"type": "box"}]]
    )
    
    # Time series with secondary y-axis
    for category in data['category'].unique()[:3]:  # Limit to 3 categories
        cat_data = data[data['category'] == category]
        fig.add_trace(
            go.Scatter(x=cat_data['date'], y=cat_data['value'], 
                      name=f'{category} Value', mode='lines'),
            row=1, col=1
        )
        fig.add_trace(
            go.Scatter(x=cat_data['date'], y=cat_data['volume'], 
                      name=f'{category} Volume', mode='lines', yaxis='y2'),
            row=1, col=1, secondary_y=True
        )
    
    # Histogram
    fig.add_trace(
        go.Histogram(x=data['value'], name='Value Distribution', nbinsx=30),
        row=1, col=2
    )
    
    # Scatter plot
    fig.add_trace(
        go.Scatter(x=data['dim_1'], y=data['dim_2'], 
                  mode='markers', name='Scatter',
                  marker=dict(color=data['value'], colorscale='Viridis')),
        row=2, col=1
    )
    
    # Box plot
    for category in data['category'].unique()[:5]:
        cat_data = data[data['category'] == category]
        fig.add_trace(
            go.Box(y=cat_data['value'], name=category),
            row=2, col=2
        )
    
    fig.update_layout(
        height=height,
        title_text="Combined Visualization Dashboard",
        showlegend=False
    )
    
    st.plotly_chart(fig, use_container_width=True)

def create_statistical_charts(data: pd.DataFrame, height: int, animations: bool, speed: int):
    """Create statistical visualizations"""
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("📊 Violin Plot")
        
        fig_violin = go.Figure()
        
        for category in data['category'].unique():
            cat_data = data[data['category'] == category]
            fig_violin.add_trace(go.Violin(
                y=cat_data['value'],
                name=category,
                box_visible=True,
                meanline_visible=True
            ))
        
        fig_violin.update_layout(
            title="Value Distribution by Category (Violin Plot)",
            height=height//1.5
        )
        
        st.plotly_chart(fig_violin, use_container_width=True)
    
    with col2:
        st.subheader("📈 Candlestick Chart")
        
        # Create OHLC data
        ohlc_data = data.groupby('date').agg({
            'price': ['first', 'max', 'min', 'last'],
            'volume': 'sum'
        }).reset_index()
        
        ohlc_data.columns = ['date', 'open', 'high', 'low', 'close', 'volume']
        
        fig_candle = go.Figure(data=[go.Candlestick(
            x=ohlc_data['date'],
            open=ohlc_data['open'],
            high=ohlc_data['high'],
            low=ohlc_data['low'],
            close=ohlc_data['close']
        )])
        
        fig_candle.update_layout(
            title="Price Candlestick Chart",
            height=height//1.5,
            xaxis_rangeslider_visible=False
        )
        
        st.plotly_chart(fig_candle, use_container_width=True)

def create_geo_charts(data: pd.DataFrame, height: int, animations: bool, speed: int):
    """Create geographic visualizations"""
    
    st.subheader("🌍 Geographic Visualizations")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("🗺️ Scatter Map")
        
        # Aggregate by country
        geo_data = data.groupby('country').agg({
            'value': 'mean',
            'volume': 'sum',
            'latitude': 'mean',
            'longitude': 'mean'
        }).reset_index()
        
        fig_map = px.scatter_mapbox(
            geo_data,
            lat='latitude',
            lon='longitude',
            size='volume',
            color='value',
            hover_name='country',
            title="Geographic Distribution",
            mapbox_style='open-street-map',
            zoom=1
        )
        
        fig_map.update_layout(height=height//1.5)
        st.plotly_chart(fig_map, use_container_width=True)
    
    with col2:
        st.subheader("🌐 Choropleth Map")
        
        # Country-level aggregation
        country_data = data.groupby('country').agg({
            'value': 'mean',
            'volume': 'sum'
        }).reset_index()
        
        fig_choropleth = px.choropleth(
            country_data,
            locations='country',
            locationmode='country names',
            color='value',
            hover_data=['volume'],
            title="Average Value by Country",
            color_continuous_scale='Viridis'
        )
        
        fig_choropleth.update_layout(height=height//1.5)
        st.plotly_chart(fig_choropleth, use_container_width=True)
    
    # Additional statistical info
    st.subheader("📊 Geographic Statistics")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.metric("Countries", len(data['country'].unique()))
    
    with col2:
        st.metric("Avg Value", f"{data['value'].mean():.2f}")
    
    with col3:
        st.metric("Total Volume", f"{data['volume'].sum():,}")
