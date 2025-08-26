"""
Reusable chart components for the Streamlit Analytics Laboratory
"""

import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
from bokeh.plotting import figure
from bokeh.models import HoverTool, ColorBar, LinearColorMapper
from bokeh.palettes import Category10, Viridis256
from typing import Dict, List, Optional, Any, Tuple, Union
import sys
import os

# Add project root to path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from config.settings import get_config
from components.utils import generate_color_palette, format_number

def create_line_chart(
    data: pd.DataFrame,
    x_column: str,
    y_column: str,
    color_column: Optional[str] = None,
    title: str = "Line Chart",
    library: str = "plotly",
    **kwargs
):
    """Create a line chart using specified library"""
    
    chart_config = get_config("chart")
    
    if library == "plotly":
        if color_column:
            fig = px.line(
                data, 
                x=x_column, 
                y=y_column, 
                color=color_column,
                title=title,
                **kwargs
            )
        else:
            fig = px.line(
                data, 
                x=x_column, 
                y=y_column,
                title=title,
                **kwargs
            )
        
        fig.update_layout(
            height=chart_config["default_height"],
            template=chart_config["plotly_theme"]
        )
        
        return fig
    
    elif library == "bokeh":
        p = figure(
            title=title,
            x_axis_label=x_column,
            y_axis_label=y_column,
            height=chart_config["default_height"],
            width=600,
            tools="pan,wheel_zoom,box_zoom,reset,save"
        )
        
        if color_column:
            categories = data[color_column].unique()
            colors = generate_color_palette(len(categories))
            
            for i, category in enumerate(categories):
                cat_data = data[data[color_column] == category]
                p.line(
                    cat_data[x_column], 
                    cat_data[y_column],
                    legend_label=str(category),
                    line_width=2,
                    color=colors[i]
                )
        else:
            p.line(data[x_column], data[y_column], line_width=2)
        
        p.legend.location = "top_left"
        p.legend.click_policy = "hide"
        
        return p

def create_bar_chart(
    data: pd.DataFrame,
    x_column: str,
    y_column: str,
    color_column: Optional[str] = None,
    title: str = "Bar Chart",
    library: str = "plotly",
    orientation: str = "vertical",
    **kwargs
):
    """Create a bar chart using specified library"""
    
    chart_config = get_config("chart")
    
    if library == "plotly":
        if orientation == "horizontal":
            fig = px.bar(
                data,
                x=y_column,
                y=x_column,
                color=color_column,
                title=title,
                orientation='h',
                **kwargs
            )
        else:
            fig = px.bar(
                data,
                x=x_column,
                y=y_column,
                color=color_column,
                title=title,
                **kwargs
            )
        
        fig.update_layout(
            height=chart_config["default_height"],
            template=chart_config["plotly_theme"]
        )
        
        return fig
    
    elif library == "bokeh":
        if isinstance(data[x_column].iloc[0], str):
            x_range = data[x_column].unique().tolist()
        else:
            x_range = None
        
        p = figure(
            x_range=x_range,
            title=title,
            x_axis_label=x_column,
            y_axis_label=y_column,
            height=chart_config["default_height"],
            width=600,
            tools="pan,wheel_zoom,box_zoom,reset,save"
        )
        
        if color_column:
            categories = data[color_column].unique()
            colors = generate_color_palette(len(categories))
            
            # Group data for stacked bars
            for i, category in enumerate(categories):
                cat_data = data[data[color_column] == category]
                p.vbar(
                    x=cat_data[x_column],
                    top=cat_data[y_column],
                    width=0.8,
                    color=colors[i],
                    legend_label=str(category),
                    alpha=0.8
                )
        else:
            colors = generate_color_palette(len(data))
            p.vbar(
                x=data[x_column],
                top=data[y_column],
                width=0.8,
                color=colors[0]
            )
        
        p.xgrid.grid_line_color = None
        p.legend.location = "top_left"
        p.legend.click_policy = "hide"
        
        return p

def create_scatter_plot(
    data: pd.DataFrame,
    x_column: str,
    y_column: str,
    color_column: Optional[str] = None,
    size_column: Optional[str] = None,
    title: str = "Scatter Plot",
    library: str = "plotly",
    **kwargs
):
    """Create a scatter plot using specified library"""
    
    chart_config = get_config("chart")
    
    if library == "plotly":
        fig = px.scatter(
            data,
            x=x_column,
            y=y_column,
            color=color_column,
            size=size_column,
            title=title,
            **kwargs
        )
        
        fig.update_layout(
            height=chart_config["default_height"],
            template=chart_config["plotly_theme"]
        )
        
        return fig
    
    elif library == "bokeh":
        p = figure(
            title=title,
            x_axis_label=x_column,
            y_axis_label=y_column,
            height=chart_config["default_height"],
            width=600,
            tools="pan,wheel_zoom,box_zoom,reset,save"
        )
        
        if color_column:
            categories = data[color_column].unique()
            colors = generate_color_palette(len(categories))
            
            for i, category in enumerate(categories):
                cat_data = data[data[color_column] == category]
                size = cat_data[size_column] / 5 if size_column else 8
                p.scatter(
                    cat_data[x_column],
                    cat_data[y_column],
                    size=size,
                    color=colors[i],
                    legend_label=str(category),
                    alpha=0.7
                )
        else:
            size = data[size_column] / 5 if size_column else 8
            p.scatter(data[x_column], data[y_column], size=size, alpha=0.7)
        
        p.legend.location = "top_left"
        p.legend.click_policy = "hide"
        
        return p

def create_histogram(
    data: pd.DataFrame,
    column: str,
    bins: int = 30,
    title: str = "Histogram",
    library: str = "plotly",
    **kwargs
):
    """Create a histogram using specified library"""
    
    chart_config = get_config("chart")
    
    if library == "plotly":
        fig = px.histogram(
            data,
            x=column,
            nbins=bins,
            title=title,
            **kwargs
        )
        
        fig.update_layout(
            height=chart_config["default_height"],
            template=chart_config["plotly_theme"]
        )
        
        return fig
    
    elif library == "bokeh":
        hist, edges = np.histogram(data[column].dropna(), bins=bins)
        
        p = figure(
            title=title,
            x_axis_label=column,
            y_axis_label="Frequency",
            height=chart_config["default_height"],
            width=600,
            tools="pan,wheel_zoom,box_zoom,reset,save"
        )
        
        p.quad(
            top=hist,
            bottom=0,
            left=edges[:-1],
            right=edges[1:],
            fill_color=chart_config["color_palette"][0],
            line_color="white",
            alpha=0.7
        )
        
        return p

def create_box_plot(
    data: pd.DataFrame,
    x_column: str,
    y_column: str,
    title: str = "Box Plot",
    library: str = "plotly",
    **kwargs
):
    """Create a box plot using specified library"""
    
    chart_config = get_config("chart")
    
    if library == "plotly":
        fig = px.box(
            data,
            x=x_column,
            y=y_column,
            title=title,
            **kwargs
        )
        
        fig.update_layout(
            height=chart_config["default_height"],
            template=chart_config["plotly_theme"]
        )
        
        return fig
    
    elif library == "bokeh":
        # Simplified box plot for Bokeh
        categories = data[x_column].unique()
        
        p = figure(
            x_range=categories,
            title=title,
            x_axis_label=x_column,
            y_axis_label=y_column,
            height=chart_config["default_height"],
            width=600,
            tools="pan,wheel_zoom,box_zoom,reset,save"
        )
        
        for category in categories:
            cat_data = data[data[x_column] == category][y_column]
            q1 = cat_data.quantile(0.25)
            q2 = cat_data.quantile(0.5)
            q3 = cat_data.quantile(0.75)
            
            # Box
            p.vbar(x=[category], top=[q3], bottom=[q1], width=0.3, 
                   color='lightblue', alpha=0.7)
            # Median line
            p.line([category, category], [q1, q3], line_width=2, color='black')
            # Median point
            p.circle([category], [q2], size=8, color='red')
        
        return p

def create_heatmap(
    data: pd.DataFrame,
    x_column: str,
    y_column: str,
    value_column: str,
    title: str = "Heatmap",
    library: str = "plotly",
    **kwargs
):
    """Create a heatmap using specified library"""
    
    chart_config = get_config("chart")
    
    # Pivot data for heatmap
    pivot_data = data.pivot_table(
        values=value_column,
        index=y_column,
        columns=x_column,
        aggfunc='mean'
    )
    
    if library == "plotly":
        fig = px.imshow(
            pivot_data,
            title=title,
            aspect='auto',
            **kwargs
        )
        
        fig.update_layout(
            height=chart_config["default_height"],
            template=chart_config["plotly_theme"]
        )
        
        return fig
    
    elif library == "bokeh":
        # Convert pivot data to format suitable for Bokeh
        df = pivot_data.stack().reset_index()
        df.columns = [y_column, x_column, value_column]
        
        colors = Viridis256
        mapper = LinearColorMapper(palette=colors, low=df[value_column].min(), high=df[value_column].max())
        
        p = figure(
            title=title,
            x_range=list(pivot_data.columns),
            y_range=list(pivot_data.index),
            x_axis_location="above",
            height=chart_config["default_height"],
            width=600,
            tools="hover,save",
            toolbar_location='below'
        )
        
        p.rect(x=x_column, y=y_column, width=1, height=1,
               source=df, fill_color={'field': value_column, 'transform': mapper},
               line_color=None)
        
        color_bar = ColorBar(color_mapper=mapper, width=8, location=(0,0))
        p.add_layout(color_bar, 'right')
        
        return p

def create_pie_chart(
    data: pd.DataFrame,
    values_column: str,
    names_column: str,
    title: str = "Pie Chart",
    library: str = "plotly",
    **kwargs
):
    """Create a pie chart using specified library"""
    
    chart_config = get_config("chart")
    
    if library == "plotly":
        fig = px.pie(
            data,
            values=values_column,
            names=names_column,
            title=title,
            **kwargs
        )
        
        fig.update_layout(
            height=chart_config["default_height"],
            template=chart_config["plotly_theme"]
        )
        
        return fig
    
    elif library == "bokeh":
        # Bokeh doesn't have native pie charts, use bar chart as alternative
        p = figure(
            x_range=data[names_column].tolist(),
            title=f"{title} (Bar representation)",
            x_axis_label=names_column,
            y_axis_label=values_column,
            height=chart_config["default_height"],
            width=600,
            tools="pan,wheel_zoom,box_zoom,reset,save"
        )
        
        colors = generate_color_palette(len(data))
        p.vbar(x=data[names_column], top=data[values_column], width=0.8, 
               color=colors[:len(data)])
        
        p.xgrid.grid_line_color = None
        p.y_range.start = 0
        
        return p

def create_correlation_heatmap(
    data: pd.DataFrame,
    title: str = "Correlation Matrix",
    library: str = "plotly",
    **kwargs
):
    """Create a correlation heatmap"""
    
    chart_config = get_config("chart")
    
    # Select only numeric columns
    numeric_data = data.select_dtypes(include=[np.number])
    corr_matrix = numeric_data.corr()
    
    if library == "plotly":
        fig = px.imshow(
            corr_matrix,
            title=title,
            color_continuous_scale='RdBu',
            aspect='auto',
            **kwargs
        )
        
        fig.update_layout(
            height=chart_config["default_height"],
            template=chart_config["plotly_theme"]
        )
        
        return fig
    
    elif library == "bokeh":
        # Convert correlation matrix to format suitable for Bokeh
        df = corr_matrix.stack().reset_index()
        df.columns = ['x', 'y', 'correlation']
        
        colors = ['#d73027', '#f46d43', '#fdae61', '#fee08b', '#e6f598', '#abdda4', '#66c2a5', '#3288bd', '#5e4fa2']
        mapper = LinearColorMapper(palette=colors, low=-1, high=1)
        
        p = figure(
            title=title,
            x_range=list(corr_matrix.columns),
            y_range=list(corr_matrix.index),
            x_axis_location="above",
            height=chart_config["default_height"],
            width=600,
            tools="hover,save",
            toolbar_location='below'
        )
        
        p.rect(x='x', y='y', width=1, height=1,
               source=df, fill_color={'field': 'correlation', 'transform': mapper},
               line_color=None)
        
        color_bar = ColorBar(color_mapper=mapper, width=8, location=(0,0))
        p.add_layout(color_bar, 'right')
        
        return p

def create_time_series_chart(
    data: pd.DataFrame,
    date_column: str,
    value_column: str,
    group_column: Optional[str] = None,
    title: str = "Time Series",
    library: str = "plotly",
    show_trend: bool = False,
    **kwargs
):
    """Create a time series chart with optional trend line"""
    
    chart_config = get_config("chart")
    
    if library == "plotly":
        if group_column:
            fig = px.line(
                data,
                x=date_column,
                y=value_column,
                color=group_column,
                title=title,
                **kwargs
            )
        else:
            fig = px.line(
                data,
                x=date_column,
                y=value_column,
                title=title,
                **kwargs
            )
        
        if show_trend:
            # Add trend line
            from sklearn.linear_model import LinearRegression
            
            # Convert dates to numeric for regression
            data_copy = data.copy()
            data_copy['date_numeric'] = pd.to_datetime(data_copy[date_column]).astype(int) / 10**9
            
            X = data_copy['date_numeric'].values.reshape(-1, 1)
            y = data_copy[value_column].values
            
            reg = LinearRegression().fit(X, y)
            trend_y = reg.predict(X)
            
            fig.add_trace(go.Scatter(
                x=data[date_column],
                y=trend_y,
                mode='lines',
                name='Trend',
                line=dict(dash='dash', color='red')
            ))
        
        fig.update_layout(
            height=chart_config["default_height"],
            template=chart_config["plotly_theme"],
            hovermode='x unified'
        )
        
        return fig
    
    elif library == "bokeh":
        p = figure(
            title=title,
            x_axis_type='datetime',
            x_axis_label=date_column,
            y_axis_label=value_column,
            height=chart_config["default_height"],
            width=600,
            tools="pan,wheel_zoom,box_zoom,reset,save"
        )
        
        if group_column:
            groups = data[group_column].unique()
            colors = generate_color_palette(len(groups))
            
            for i, group in enumerate(groups):
                group_data = data[data[group_column] == group]
                p.line(
                    pd.to_datetime(group_data[date_column]),
                    group_data[value_column],
                    legend_label=str(group),
                    line_width=2,
                    color=colors[i]
                )
        else:
            p.line(
                pd.to_datetime(data[date_column]),
                data[value_column],
                line_width=2
            )
        
        p.legend.location = "top_left"
        p.legend.click_policy = "hide"
        
        return p

def create_multi_chart_dashboard(
    data: pd.DataFrame,
    chart_configs: List[Dict[str, Any]],
    title: str = "Dashboard",
    cols: int = 2
) -> go.Figure:
    """Create a multi-chart dashboard using subplots"""
    
    rows = (len(chart_configs) + cols - 1) // cols
    
    fig = make_subplots(
        rows=rows,
        cols=cols,
        subplot_titles=[config.get('title', f'Chart {i+1}') for i, config in enumerate(chart_configs)],
        specs=[[{"secondary_y": False} for _ in range(cols)] for _ in range(rows)]
    )
    
    for i, config in enumerate(chart_configs):
        row = (i // cols) + 1
        col = (i % cols) + 1
        
        chart_type = config.get('type', 'line')
        x_col = config.get('x_column')
        y_col = config.get('y_column')
        
        if chart_type == 'line':
            trace = go.Scatter(
                x=data[x_col],
                y=data[y_col],
                mode='lines',
                name=config.get('name', f'Series {i+1}')
            )
        elif chart_type == 'bar':
            trace = go.Bar(
                x=data[x_col],
                y=data[y_col],
                name=config.get('name', f'Series {i+1}')
            )
        elif chart_type == 'scatter':
            trace = go.Scatter(
                x=data[x_col],
                y=data[y_col],
                mode='markers',
                name=config.get('name', f'Series {i+1}')
            )
        else:
            continue
        
        fig.add_trace(trace, row=row, col=col)
    
    fig.update_layout(
        title=title,
        height=400 * rows,
        showlegend=False
    )
    
    return fig

def create_chart_with_controls(
    data: pd.DataFrame,
    chart_type: str = "line",
    key: str = "chart_controls"
):
    """Create a chart with interactive controls"""
    
    st.subheader("📊 Interactive Chart Builder")
    
    # Chart configuration controls
    col1, col2, col3 = st.columns(3)
    
    with col1:
        x_column = st.selectbox(
            "X-axis",
            options=data.columns.tolist(),
            key=f"{key}_x"
        )
    
    with col2:
        numeric_columns = data.select_dtypes(include=[np.number]).columns.tolist()
        y_column = st.selectbox(
            "Y-axis",
            options=numeric_columns,
            key=f"{key}_y"
        )
    
    with col3:
        categorical_columns = data.select_dtypes(include=['object', 'category']).columns.tolist()
        color_column = st.selectbox(
            "Color by",
            options=["None"] + categorical_columns,
            key=f"{key}_color"
        )
    
    # Additional controls
    col1, col2, col3 = st.columns(3)
    
    with col1:
        library = st.selectbox(
            "Library",
            options=["plotly", "bokeh"],
            key=f"{key}_library"
        )
    
    with col2:
        title = st.text_input(
            "Chart Title",
            value=f"{chart_type.title()} Chart",
            key=f"{key}_title"
        )
    
    with col3:
        if chart_type in ["scatter"]:
            size_column = st.selectbox(
                "Size by",
                options=["None"] + numeric_columns,
                key=f"{key}_size"
            )
        else:
            size_column = None
    
    # Create chart based on type
    color_col = color_column if color_column != "None" else None
    size_col = size_column if size_column and size_column != "None" else None
    
    if chart_type == "line":
        fig = create_line_chart(data, x_column, y_column, color_col, title, library)
    elif chart_type == "bar":
        fig = create_bar_chart(data, x_column, y_column, color_col, title, library)
    elif chart_type == "scatter":
        fig = create_scatter_plot(data, x_column, y_column, color_col, size_col, title, library)
    elif chart_type == "histogram":
        fig = create_histogram(data, y_column, title=title, library=library)
    elif chart_type == "box":
        fig = create_box_plot(data, color_col or x_column, y_column, title, library)
    else:
        st.error(f"Chart type '{chart_type}' not supported")
        return
    
    # Display chart
    if library == "plotly":
        st.plotly_chart(fig, use_container_width=True)
    elif library == "bokeh":
        st.bokeh_chart(fig, use_container_width=True)
    
    # Export options
    if library == "plotly":
        col1, col2 = st.columns(2)
        with col1:
            if st.button("📥 Download as PNG", key=f"{key}_png"):
                try:
                    img_bytes = fig.to_image(format="png", width=1200, height=800)
                    st.download_button(
                        label="Download PNG",
                        data=img_bytes,
                        file_name=f"{title.lower().replace(' ', '_')}.png",
                        mime="image/png"
                    )
                except Exception as e:
                    st.error(f"Error exporting chart: {str(e)}")
        
        with col2:
            if st.button("📄 Download as HTML", key=f"{key}_html"):
                html_str = fig.to_html()
                st.download_button(
                    label="Download HTML",
                    data=html_str,
                    file_name=f"{title.lower().replace(' ', '_')}.html",
                    mime="text/html"
                )
