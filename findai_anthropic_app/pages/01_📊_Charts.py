"""
Charts page demonstrating FindAI themed visualizations
"""

import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
import sys
import os

# Add theme directory to path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from theme.css import get_anthropic_css
from theme.plotly_theme import setup_plotly_theme, get_chart_colors
from theme.tokens import COLORS

def main():
    """Charts page main function"""
    
    # Initialize themes
    setup_plotly_theme()
    
    # Apply custom CSS
    st.markdown(get_anthropic_css(), unsafe_allow_html=True)
    
    # Page header
    st.markdown("""
    <div class="anthropic-card">
        <h1>📊 Data Visualizations</h1>
        <p>Explore our custom-themed charts and graphs built with your FindAI branding 
        and Anthropic-inspired design principles.</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Generate sample data
    @st.cache_data
    def generate_sample_data():
        """Generate sample data for demonstrations"""
        
        # Time series data
        dates = pd.date_range('2024-01-01', periods=100, freq='D')
        ts_data = pd.DataFrame({
            'date': dates,
            'revenue': np.cumsum(np.random.randn(100) * 10) + 1000,
            'users': np.cumsum(np.random.randn(100) * 5) + 500,
            'conversion': np.random.uniform(0.02, 0.08, 100)
        })
        
        # Category data
        categories = ['Product A', 'Product B', 'Product C', 'Product D', 'Product E']
        cat_data = pd.DataFrame({
            'category': categories,
            'sales': np.random.randint(100, 1000, 5),
            'profit': np.random.randint(20, 200, 5)
        })
        
        # Scatter data
        scatter_data = pd.DataFrame({
            'x': np.random.randn(100),
            'y': np.random.randn(100),
            'size': np.random.randint(10, 100, 100),
            'category': np.random.choice(['A', 'B', 'C'], 100)
        })
        
        return ts_data, cat_data, scatter_data
    
    ts_data, cat_data, scatter_data = generate_sample_data()
    
    # Chart sections
    st.markdown("## Time Series Analysis")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown('<div class="chart-container">', unsafe_allow_html=True)
        
        # Line chart
        fig_line = px.line(
            ts_data, 
            x='date', 
            y='revenue',
            title='Revenue Over Time',
            labels={'revenue': 'Revenue ($)', 'date': 'Date'}
        )
        fig_line.update_layout(height=400)
        st.plotly_chart(fig_line, use_container_width=True)
        
        st.markdown('</div>', unsafe_allow_html=True)
    
    with col2:
        st.markdown('<div class="chart-container">', unsafe_allow_html=True)
        
        # Multi-line chart
        fig_multi = go.Figure()
        fig_multi.add_trace(go.Scatter(
            x=ts_data['date'],
            y=ts_data['users'],
            mode='lines',
            name='Active Users',
            line=dict(color=COLORS['light_blue'], width=2)
        ))
        fig_multi.add_trace(go.Scatter(
            x=ts_data['date'],
            y=ts_data['conversion'] * 10000,  # Scale for visibility
            mode='lines',
            name='Conversion Rate (×10k)',
            line=dict(color=COLORS['olive_green'], width=2),
            yaxis='y2'
        ))
        
        fig_multi.update_layout(
            title='Users & Conversion Rate',
            xaxis_title='Date',
            yaxis_title='Active Users',
            yaxis2=dict(
                title='Conversion Rate',
                overlaying='y',
                side='right'
            ),
            height=400
        )
        
        st.plotly_chart(fig_multi, use_container_width=True)
        
        st.markdown('</div>', unsafe_allow_html=True)
    
    # Bar charts section
    st.markdown("## Category Analysis")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown('<div class="chart-container">', unsafe_allow_html=True)
        
        # Bar chart
        fig_bar = px.bar(
            cat_data,
            x='category',
            y='sales',
            title='Sales by Product Category',
            labels={'sales': 'Sales ($)', 'category': 'Product Category'}
        )
        fig_bar.update_layout(height=400)
        st.plotly_chart(fig_bar, use_container_width=True)
        
        st.markdown('</div>', unsafe_allow_html=True)
    
    with col2:
        st.markdown('<div class="chart-container">', unsafe_allow_html=True)
        
        # Horizontal bar chart
        fig_hbar = px.bar(
            cat_data.sort_values('profit'),
            x='profit',
            y='category',
            orientation='h',
            title='Profit by Product Category',
            labels={'profit': 'Profit ($)', 'category': 'Product Category'}
        )
        fig_hbar.update_layout(height=400)
        st.plotly_chart(fig_hbar, use_container_width=True)
        
        st.markdown('</div>', unsafe_allow_html=True)
    
    # Advanced charts section
    st.markdown("## Advanced Visualizations")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown('<div class="chart-container">', unsafe_allow_html=True)
        
        # Scatter plot
        fig_scatter = px.scatter(
            scatter_data,
            x='x',
            y='y',
            size='size',
            color='category',
            title='Multi-dimensional Scatter Plot',
            labels={'x': 'X Dimension', 'y': 'Y Dimension'}
        )
        fig_scatter.update_layout(height=400)
        st.plotly_chart(fig_scatter, use_container_width=True)
        
        st.markdown('</div>', unsafe_allow_html=True)
    
    with col2:
        st.markdown('<div class="chart-container">', unsafe_allow_html=True)
        
        # Pie chart
        fig_pie = px.pie(
            cat_data,
            values='sales',
            names='category',
            title='Sales Distribution'
        )
        fig_pie.update_layout(height=400)
        st.plotly_chart(fig_pie, use_container_width=True)
        
        st.markdown('</div>', unsafe_allow_html=True)
    
    # Interactive features
    st.markdown("## Interactive Features")
    
    st.markdown("""
    <div class="info-box">
        <h4>🎯 Chart Interactions</h4>
        <p>All charts support interactive features including:</p>
        <ul>
            <li><strong>Zoom & Pan:</strong> Click and drag to zoom, double-click to reset</li>
            <li><strong>Hover Details:</strong> Hover over data points for detailed information</li>
            <li><strong>Legend Toggle:</strong> Click legend items to show/hide data series</li>
            <li><strong>Selection:</strong> Use box or lasso select tools for data filtering</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)
    
    # Color palette showcase
    st.markdown("## Color Palette")
    
    colors_df = pd.DataFrame({
        'Color': ['Light Blue', 'Olive Green', 'Dark Yellow', 'Pink', 'Red', 'Grey', 'Dark Blue'],
        'Hex': [COLORS['light_blue'], COLORS['olive_green'], COLORS['dark_yellow'], 
                COLORS['pink'], COLORS['red'], COLORS['grey'], COLORS['dark_blue']],
        'Usage': ['Primary', 'Success', 'Warning', 'Accent', 'Error', 'Neutral', 'Text']
    })
    
    # Create color swatches
    col1, col2, col3, col4 = st.columns(4)
    
    for i, (_, row) in enumerate(colors_df.iterrows()):
        col = [col1, col2, col3, col4][i % 4]
        with col:
            st.markdown(f"""
            <div style="
                background-color: {row['Hex']};
                height: 60px;
                border-radius: 8px;
                margin-bottom: 8px;
                border: 1px solid #E8EAED;
            "></div>
            <p style="text-align: center; margin: 0; font-size: 14px;">
                <strong>{row['Color']}</strong><br>
                {row['Hex']}<br>
                <em>{row['Usage']}</em>
            </p>
            """, unsafe_allow_html=True)

if __name__ == "__main__":
    main()
