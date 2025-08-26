"""
Basic Charts Page - Testing fundamental chart types with Plotly and Bokeh
"""

import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from bokeh.plotting import figure
from bokeh.models import HoverTool
from bokeh.palettes import Category10
import sys
import os

# Add project root to path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from config.settings import get_config

def show():
    """Display the basic charts page"""
    
    st.title("📊 Basic Charts Testing")
    st.markdown("Explore fundamental chart types using both Plotly and Bokeh libraries")
    
    # Configuration
    chart_config = get_config("chart")
    
    # Sidebar controls
    with st.sidebar:
        st.header("Chart Configuration")
        
        # Data generation options
        st.subheader("Data Options")
        data_points = st.slider("Number of data points", 10, 1000, 100)
        noise_level = st.slider("Noise level", 0.0, 2.0, 0.5)
        
        # Chart styling
        st.subheader("Styling Options")
        chart_height = st.slider("Chart height", 300, 800, chart_config["default_height"])
        show_plotly = st.checkbox("Show Plotly charts", True)
        show_bokeh = st.checkbox("Show Bokeh charts", True)
        
        # Color scheme
        color_scheme = st.selectbox(
            "Color scheme",
            ["Default", "Viridis", "Plasma", "Blues", "Reds"]
        )
    
    # Generate sample data
    data = generate_sample_data(data_points, noise_level)
    
    # Display data preview
    with st.expander("📋 Data Preview", expanded=False):
        st.dataframe(data.head(10))
        st.write(f"Dataset shape: {data.shape}")
    
    # Chart sections
    chart_types = [
        ("Line Charts", create_line_charts),
        ("Bar Charts", create_bar_charts),
        ("Scatter Plots", create_scatter_plots),
        ("Pie Charts", create_pie_charts),
        ("Histograms", create_histograms),
        ("Box Plots", create_box_plots)
    ]
    
    for chart_name, chart_function in chart_types:
        st.header(f"📈 {chart_name}")
        
        col1, col2 = st.columns(2)
        
        if show_plotly:
            with col1:
                st.subheader("Plotly")
                plotly_chart = chart_function(data, "plotly", chart_height, color_scheme)
                if plotly_chart:
                    st.plotly_chart(plotly_chart, use_container_width=True)
        
        if show_bokeh:
            with col2 if show_plotly else col1:
                st.subheader("Bokeh")
                bokeh_chart = chart_function(data, "bokeh", chart_height, color_scheme)
                if bokeh_chart:
                    st.bokeh_chart(bokeh_chart, use_container_width=True)
        
        st.markdown("---")

def generate_sample_data(n_points: int, noise_level: float) -> pd.DataFrame:
    """Generate sample data for testing"""
    
    np.random.seed(42)  # For reproducible results
    
    # Time series data
    dates = pd.date_range('2023-01-01', periods=n_points, freq='D')
    
    # Generate various data series
    trend = np.linspace(0, 10, n_points)
    seasonal = 3 * np.sin(2 * np.pi * np.arange(n_points) / 365.25)
    noise = noise_level * np.random.randn(n_points)
    
    data = pd.DataFrame({
        'date': dates,
        'value': trend + seasonal + noise,
        'category': np.random.choice(['A', 'B', 'C', 'D'], n_points),
        'size': np.random.randint(10, 100, n_points),
        'x': np.random.randn(n_points),
        'y': np.random.randn(n_points),
        'group': np.random.choice(['Group 1', 'Group 2', 'Group 3'], n_points)
    })
    
    # Add some derived columns
    data['cumulative'] = data['value'].cumsum()
    data['moving_avg'] = data['value'].rolling(window=7, min_periods=1).mean()
    
    return data

def create_line_charts(data: pd.DataFrame, library: str, height: int, color_scheme: str):
    """Create line charts"""
    
    if library == "plotly":
        fig = go.Figure()
        
        fig.add_trace(go.Scatter(
            x=data['date'],
            y=data['value'],
            mode='lines',
            name='Original',
            line=dict(color='#1f77b4', width=2)
        ))
        
        fig.add_trace(go.Scatter(
            x=data['date'],
            y=data['moving_avg'],
            mode='lines',
            name='Moving Average',
            line=dict(color='#ff7f0e', width=2, dash='dash')
        ))
        
        fig.update_layout(
            title="Time Series with Moving Average",
            xaxis_title="Date",
            yaxis_title="Value",
            height=height,
            hovermode='x unified'
        )
        
        return fig
    
    elif library == "bokeh":
        p = figure(
            title="Time Series with Moving Average",
            x_axis_type='datetime',
            height=height,
            width=600,
            tools="pan,wheel_zoom,box_zoom,reset,save"
        )
        
        p.line(data['date'], data['value'], legend_label="Original", 
               line_width=2, color='#1f77b4')
        p.line(data['date'], data['moving_avg'], legend_label="Moving Average", 
               line_width=2, color='#ff7f0e', line_dash='dashed')
        
        p.legend.location = "top_left"
        p.legend.click_policy = "hide"
        
        return p

def create_bar_charts(data: pd.DataFrame, library: str, height: int, color_scheme: str):
    """Create bar charts"""
    
    # Aggregate data by category
    agg_data = data.groupby('category')['value'].mean().reset_index()
    
    if library == "plotly":
        fig = px.bar(
            agg_data,
            x='category',
            y='value',
            title="Average Value by Category",
            color='value',
            color_continuous_scale=color_scheme.lower() if color_scheme != "Default" else None
        )
        
        fig.update_layout(height=height)
        return fig
    
    elif library == "bokeh":
        p = figure(
            x_range=agg_data['category'].tolist(),
            title="Average Value by Category",
            height=height,
            width=600,
            tools="pan,wheel_zoom,box_zoom,reset,save"
        )
        
        colors = Category10[len(agg_data)] if len(agg_data) <= 10 else Category10[10]
        p.vbar(x=agg_data['category'], top=agg_data['value'], width=0.8, 
               color=colors[:len(agg_data)])
        
        p.xgrid.grid_line_color = None
        p.y_range.start = 0
        
        return p

def create_scatter_plots(data: pd.DataFrame, library: str, height: int, color_scheme: str):
    """Create scatter plots"""
    
    if library == "plotly":
        fig = px.scatter(
            data,
            x='x',
            y='y',
            color='category',
            size='size',
            title="Scatter Plot with Size and Color",
            hover_data=['value']
        )
        
        fig.update_layout(height=height)
        return fig
    
    elif library == "bokeh":
        p = figure(
            title="Scatter Plot with Size and Color",
            height=height,
            width=600,
            tools="pan,wheel_zoom,box_zoom,reset,save"
        )
        
        categories = data['category'].unique()
        colors = Category10[len(categories)] if len(categories) <= 10 else Category10[10]
        
        for i, category in enumerate(categories):
            cat_data = data[data['category'] == category]
            p.scatter(cat_data['x'], cat_data['y'], 
                     size=cat_data['size']/5, color=colors[i], 
                     legend_label=category, alpha=0.7)
        
        p.legend.location = "top_left"
        p.legend.click_policy = "hide"
        
        return p

def create_pie_charts(data: pd.DataFrame, library: str, height: int, color_scheme: str):
    """Create pie charts"""
    
    # Count by category
    pie_data = data['category'].value_counts().reset_index()
    pie_data.columns = ['category', 'count']
    
    if library == "plotly":
        fig = px.pie(
            pie_data,
            values='count',
            names='category',
            title="Distribution by Category"
        )
        
        fig.update_layout(height=height)
        return fig
    
    elif library == "bokeh":
        # Bokeh pie charts are more complex, using a simple bar chart instead
        p = figure(
            x_range=pie_data['category'].tolist(),
            title="Distribution by Category (Bar representation)",
            height=height,
            width=600,
            tools="pan,wheel_zoom,box_zoom,reset,save"
        )
        
        colors = Category10[len(pie_data)] if len(pie_data) <= 10 else Category10[10]
        p.vbar(x=pie_data['category'], top=pie_data['count'], width=0.8, 
               color=colors[:len(pie_data)])
        
        p.xgrid.grid_line_color = None
        p.y_range.start = 0
        
        return p

def create_histograms(data: pd.DataFrame, library: str, height: int, color_scheme: str):
    """Create histograms"""
    
    if library == "plotly":
        fig = px.histogram(
            data,
            x='value',
            nbins=30,
            title="Distribution of Values",
            color_discrete_sequence=[get_config("chart")["color_palette"][0]]
        )
        
        fig.update_layout(height=height)
        return fig
    
    elif library == "bokeh":
        hist, edges = np.histogram(data['value'], bins=30)
        
        p = figure(
            title="Distribution of Values",
            height=height,
            width=600,
            tools="pan,wheel_zoom,box_zoom,reset,save"
        )
        
        p.quad(top=hist, bottom=0, left=edges[:-1], right=edges[1:],
               fill_color='#1f77b4', line_color='white', alpha=0.7)
        
        return p

def create_box_plots(data: pd.DataFrame, library: str, height: int, color_scheme: str):
    """Create box plots"""
    
    if library == "plotly":
        fig = px.box(
            data,
            x='category',
            y='value',
            title="Value Distribution by Category"
        )
        
        fig.update_layout(height=height)
        return fig
    
    elif library == "bokeh":
        # Bokeh box plots require more complex setup, using violin plot alternative
        categories = data['category'].unique()
        
        p = figure(
            x_range=categories,
            title="Value Distribution by Category (Violin representation)",
            height=height,
            width=600,
            tools="pan,wheel_zoom,box_zoom,reset,save"
        )
        
        for i, category in enumerate(categories):
            cat_data = data[data['category'] == category]['value']
            q1 = cat_data.quantile(0.25)
            q2 = cat_data.quantile(0.5)
            q3 = cat_data.quantile(0.75)
            
            # Simple box representation
            p.vbar(x=[category], top=[q3], bottom=[q1], width=0.3, 
                   color='lightblue', alpha=0.7)
            p.line([category, category], [q1, q3], line_width=2, color='black')
            p.circle([category], [q2], size=8, color='red')
        
        return p
