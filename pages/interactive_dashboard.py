"""
Interactive Dashboard Page - Real-time filtering and cross-filtering between charts
"""

import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import sys
import os

# Add project root to path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from config.settings import get_config

def show():
    """Display the interactive dashboard page"""
    
    st.title("🎛️ Interactive Dashboard Testing")
    st.markdown("Explore real-time filtering, cross-filtering, and dynamic chart interactions")
    
    # Configuration
    chart_config = get_config("chart")
    
    # Generate dashboard data
    data = generate_dashboard_data()
    
    # Sidebar filters
    with st.sidebar:
        st.header("🔧 Dashboard Filters")
        
        # Date range filter
        st.subheader("📅 Date Range")
        date_range = st.date_input(
            "Select date range",
            value=(data['date'].min(), data['date'].max()),
            min_value=data['date'].min(),
            max_value=data['date'].max()
        )
        
        # Category filter
        st.subheader("📊 Categories")
        categories = st.multiselect(
            "Select categories",
            options=data['category'].unique(),
            default=data['category'].unique()
        )
        
        # Value range filter
        st.subheader("💰 Value Range")
        value_range = st.slider(
            "Select value range",
            min_value=float(data['value'].min()),
            max_value=float(data['value'].max()),
            value=(float(data['value'].min()), float(data['value'].max())),
            step=1.0
        )
        
        # Region filter
        st.subheader("🌍 Region")
        regions = st.multiselect(
            "Select regions",
            options=data['region'].unique(),
            default=data['region'].unique()
        )
        
        # Performance filter
        st.subheader("📈 Performance")
        performance_filter = st.selectbox(
            "Performance level",
            options=['All', 'High', 'Medium', 'Low']
        )
        
        # Real-time updates
        st.subheader("⚡ Real-time")
        auto_refresh = st.checkbox("Auto-refresh data", False)
        if auto_refresh:
            refresh_interval = st.slider("Refresh interval (seconds)", 1, 10, 5)
    
    # Apply filters
    filtered_data = apply_filters(data, date_range, categories, value_range, regions, performance_filter)
    
    # Display filter summary
    st.info(f"📊 Showing {len(filtered_data):,} records out of {len(data):,} total records")
    
    # Main dashboard layout
    create_dashboard_layout(filtered_data, chart_config)
    
    # Real-time updates
    if auto_refresh:
        st.rerun()

def generate_dashboard_data() -> pd.DataFrame:
    """Generate comprehensive dashboard data"""
    
    np.random.seed(42)
    
    # Date range
    dates = pd.date_range('2023-01-01', '2024-12-31', freq='D')
    
    # Categories and regions
    categories = ['Technology', 'Healthcare', 'Finance', 'Retail', 'Manufacturing']
    regions = ['North America', 'Europe', 'Asia Pacific', 'Latin America', 'Middle East & Africa']
    
    # Generate data
    data_rows = []
    
    for date in dates:
        for category in categories:
            for region in regions:
                # Base metrics
                base_value = np.random.normal(1000, 200)
                seasonal_factor = 1 + 0.3 * np.sin(2 * np.pi * date.dayofyear / 365)
                trend_factor = 1 + 0.001 * (date - dates[0]).days
                
                value = base_value * seasonal_factor * trend_factor
                
                row = {
                    'date': date,
                    'category': category,
                    'region': region,
                    'value': max(0, value + np.random.normal(0, 50)),
                    'volume': np.random.randint(50, 500),
                    'conversion_rate': np.random.uniform(0.1, 0.8),
                    'customer_satisfaction': np.random.uniform(3.0, 5.0),
                    'cost': np.random.uniform(100, 1000),
                    'profit_margin': np.random.uniform(0.05, 0.4),
                    'market_share': np.random.uniform(0.1, 0.3),
                    'growth_rate': np.random.normal(0.05, 0.15)
                }
                
                data_rows.append(row)
    
    df = pd.DataFrame(data_rows)
    
    # Add derived metrics
    df['revenue'] = df['value'] * df['volume']
    df['profit'] = df['revenue'] * df['profit_margin']
    df['roi'] = (df['profit'] / df['cost']) * 100
    
    # Performance categorization
    df['performance'] = pd.cut(
        df['roi'], 
        bins=[-np.inf, 10, 30, np.inf], 
        labels=['Low', 'Medium', 'High']
    )
    
    return df

def apply_filters(data: pd.DataFrame, date_range, categories, value_range, regions, performance_filter) -> pd.DataFrame:
    """Apply all filters to the data"""
    
    filtered_data = data.copy()
    
    # Date filter
    if len(date_range) == 2:
        start_date, end_date = date_range
        filtered_data = filtered_data[
            (filtered_data['date'] >= pd.to_datetime(start_date)) &
            (filtered_data['date'] <= pd.to_datetime(end_date))
        ]
    
    # Category filter
    if categories:
        filtered_data = filtered_data[filtered_data['category'].isin(categories)]
    
    # Value range filter
    filtered_data = filtered_data[
        (filtered_data['value'] >= value_range[0]) &
        (filtered_data['value'] <= value_range[1])
    ]
    
    # Region filter
    if regions:
        filtered_data = filtered_data[filtered_data['region'].isin(regions)]
    
    # Performance filter
    if performance_filter != 'All':
        filtered_data = filtered_data[filtered_data['performance'] == performance_filter]
    
    return filtered_data

def create_dashboard_layout(data: pd.DataFrame, chart_config: dict):
    """Create the main dashboard layout"""
    
    # Key metrics row
    create_metrics_row(data)
    
    st.markdown("---")
    
    # Main charts row
    col1, col2 = st.columns(2)
    
    with col1:
        create_time_series_chart(data, chart_config)
        create_category_performance_chart(data, chart_config)
    
    with col2:
        create_regional_distribution_chart(data, chart_config)
        create_correlation_matrix(data, chart_config)
    
    st.markdown("---")
    
    # Detailed analysis row
    create_detailed_analysis_section(data, chart_config)
    
    st.markdown("---")
    
    # Data table
    create_data_table_section(data)

def create_metrics_row(data: pd.DataFrame):
    """Create key metrics display"""
    
    st.subheader("📊 Key Performance Indicators")
    
    col1, col2, col3, col4, col5 = st.columns(5)
    
    with col1:
        total_revenue = data['revenue'].sum()
        st.metric(
            "Total Revenue",
            f"${total_revenue:,.0f}",
            delta=f"{data['growth_rate'].mean()*100:.1f}%"
        )
    
    with col2:
        avg_conversion = data['conversion_rate'].mean()
        st.metric(
            "Avg Conversion Rate",
            f"{avg_conversion:.1%}",
            delta=f"{(avg_conversion - 0.4)*100:.1f}%"
        )
    
    with col3:
        avg_satisfaction = data['customer_satisfaction'].mean()
        st.metric(
            "Customer Satisfaction",
            f"{avg_satisfaction:.1f}/5.0",
            delta=f"{(avg_satisfaction - 4.0):.1f}"
        )
    
    with col4:
        avg_roi = data['roi'].mean()
        st.metric(
            "Average ROI",
            f"{avg_roi:.1f}%",
            delta=f"{(avg_roi - 20):.1f}%"
        )
    
    with col5:
        total_volume = data['volume'].sum()
        st.metric(
            "Total Volume",
            f"{total_volume:,}",
            delta=f"{(total_volume / 1000000 - 1)*100:.1f}%"
        )

def create_time_series_chart(data: pd.DataFrame, chart_config: dict):
    """Create time series chart"""
    
    st.subheader("📈 Revenue Trend Over Time")
    
    # Aggregate by date
    daily_data = data.groupby('date').agg({
        'revenue': 'sum',
        'volume': 'sum',
        'conversion_rate': 'mean'
    }).reset_index()
    
    fig = go.Figure()
    
    # Revenue line
    fig.add_trace(go.Scatter(
        x=daily_data['date'],
        y=daily_data['revenue'],
        mode='lines',
        name='Revenue',
        line=dict(color='#1f77b4', width=2),
        hovertemplate='Date: %{x}<br>Revenue: $%{y:,.0f}<extra></extra>'
    ))
    
    # Add moving average
    daily_data['revenue_ma'] = daily_data['revenue'].rolling(window=7).mean()
    fig.add_trace(go.Scatter(
        x=daily_data['date'],
        y=daily_data['revenue_ma'],
        mode='lines',
        name='7-day MA',
        line=dict(color='#ff7f0e', width=2, dash='dash'),
        hovertemplate='Date: %{x}<br>7-day MA: $%{y:,.0f}<extra></extra>'
    ))
    
    fig.update_layout(
        height=400,
        xaxis_title="Date",
        yaxis_title="Revenue ($)",
        hovermode='x unified'
    )
    
    st.plotly_chart(fig, use_container_width=True)

def create_category_performance_chart(data: pd.DataFrame, chart_config: dict):
    """Create category performance chart"""
    
    st.subheader("🏆 Performance by Category")
    
    # Aggregate by category
    category_data = data.groupby('category').agg({
        'revenue': 'sum',
        'profit': 'sum',
        'roi': 'mean',
        'volume': 'sum'
    }).reset_index()
    
    fig = px.bar(
        category_data,
        x='category',
        y='revenue',
        color='roi',
        title="Revenue and ROI by Category",
        color_continuous_scale='Viridis',
        hover_data=['profit', 'volume']
    )
    
    fig.update_layout(height=400)
    st.plotly_chart(fig, use_container_width=True)

def create_regional_distribution_chart(data: pd.DataFrame, chart_config: dict):
    """Create regional distribution chart"""
    
    st.subheader("🌍 Regional Distribution")
    
    # Aggregate by region
    regional_data = data.groupby('region').agg({
        'revenue': 'sum',
        'volume': 'sum',
        'market_share': 'mean'
    }).reset_index()
    
    fig = px.pie(
        regional_data,
        values='revenue',
        names='region',
        title="Revenue Distribution by Region",
        hover_data=['volume', 'market_share']
    )
    
    fig.update_layout(height=400)
    st.plotly_chart(fig, use_container_width=True)

def create_correlation_matrix(data: pd.DataFrame, chart_config: dict):
    """Create correlation matrix"""
    
    st.subheader("🔗 Metrics Correlation")
    
    # Select numeric columns for correlation
    numeric_cols = ['value', 'volume', 'conversion_rate', 'customer_satisfaction', 
                   'profit_margin', 'market_share', 'roi']
    
    corr_matrix = data[numeric_cols].corr()
    
    fig = px.imshow(
        corr_matrix,
        title="Correlation Matrix",
        color_continuous_scale='RdBu',
        aspect='auto'
    )
    
    fig.update_layout(height=400)
    st.plotly_chart(fig, use_container_width=True)

def create_detailed_analysis_section(data: pd.DataFrame, chart_config: dict):
    """Create detailed analysis section"""
    
    st.subheader("🔍 Detailed Analysis")
    
    tab1, tab2, tab3 = st.tabs(["Trend Analysis", "Comparative Analysis", "Predictive Insights"])
    
    with tab1:
        create_trend_analysis(data, chart_config)
    
    with tab2:
        create_comparative_analysis(data, chart_config)
    
    with tab3:
        create_predictive_insights(data, chart_config)

def create_trend_analysis(data: pd.DataFrame, chart_config: dict):
    """Create trend analysis charts"""
    
    col1, col2 = st.columns(2)
    
    with col1:
        # Monthly trend
        monthly_data = data.groupby([data['date'].dt.to_period('M'), 'category']).agg({
            'revenue': 'sum'
        }).reset_index()
        monthly_data['date'] = monthly_data['date'].astype(str)
        
        fig = px.line(
            monthly_data,
            x='date',
            y='revenue',
            color='category',
            title="Monthly Revenue Trend by Category"
        )
        
        fig.update_layout(height=400)
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        # Growth rate analysis
        growth_data = data.groupby('category')['growth_rate'].agg(['mean', 'std']).reset_index()
        
        fig = go.Figure()
        
        fig.add_trace(go.Bar(
            x=growth_data['category'],
            y=growth_data['mean'],
            error_y=dict(type='data', array=growth_data['std']),
            name='Growth Rate',
            marker_color='lightblue'
        ))
        
        fig.update_layout(
            title="Average Growth Rate by Category",
            xaxis_title="Category",
            yaxis_title="Growth Rate",
            height=400
        )
        
        st.plotly_chart(fig, use_container_width=True)

def create_comparative_analysis(data: pd.DataFrame, chart_config: dict):
    """Create comparative analysis charts"""
    
    col1, col2 = st.columns(2)
    
    with col1:
        # Category comparison
        comparison_data = data.groupby(['category', 'region']).agg({
            'revenue': 'sum',
            'volume': 'sum'
        }).reset_index()
        
        fig = px.sunburst(
            comparison_data,
            path=['category', 'region'],
            values='revenue',
            title="Revenue Hierarchy: Category → Region"
        )
        
        fig.update_layout(height=400)
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        # Performance scatter
        scatter_data = data.groupby(['category', 'region']).agg({
            'roi': 'mean',
            'customer_satisfaction': 'mean',
            'revenue': 'sum'
        }).reset_index()
        
        fig = px.scatter(
            scatter_data,
            x='roi',
            y='customer_satisfaction',
            size='revenue',
            color='category',
            title="ROI vs Customer Satisfaction",
            hover_data=['region']
        )
        
        fig.update_layout(height=400)
        st.plotly_chart(fig, use_container_width=True)

def create_predictive_insights(data: pd.DataFrame, chart_config: dict):
    """Create predictive insights section"""
    
    st.write("🔮 **Predictive Analytics Preview**")
    
    # Simple trend projection
    recent_data = data[data['date'] >= data['date'].max() - pd.Timedelta(days=30)]
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        avg_growth = recent_data['growth_rate'].mean()
        projected_growth = avg_growth * 12  # Annualized
        st.metric(
            "Projected Annual Growth",
            f"{projected_growth:.1%}",
            delta=f"{(projected_growth - 0.1)*100:.1f}%"
        )
    
    with col2:
        trend_direction = "📈" if avg_growth > 0 else "📉"
        st.metric(
            "Trend Direction",
            trend_direction,
            delta=f"{avg_growth:.2%}"
        )
    
    with col3:
        volatility = recent_data['growth_rate'].std()
        risk_level = "High" if volatility > 0.1 else "Medium" if volatility > 0.05 else "Low"
        st.metric(
            "Risk Level",
            risk_level,
            delta=f"{volatility:.2%}"
        )
    
    # Forecast chart placeholder
    st.info("💡 **Note**: This is a simplified preview. In a real application, you would integrate advanced forecasting models (ARIMA, Prophet, ML models) for accurate predictions.")

def create_data_table_section(data: pd.DataFrame):
    """Create interactive data table section"""
    
    st.subheader("📋 Detailed Data View")
    
    # Table configuration
    col1, col2, col3 = st.columns(3)
    
    with col1:
        show_raw_data = st.checkbox("Show raw data", False)
    
    with col2:
        rows_to_show = st.selectbox("Rows to display", [10, 25, 50, 100], index=1)
    
    with col3:
        download_data = st.button("📥 Download Data")
    
    if show_raw_data:
        # Display data with formatting
        display_data = data.head(rows_to_show).copy()
        
        # Format numeric columns
        numeric_cols = display_data.select_dtypes(include=[np.number]).columns
        for col in numeric_cols:
            if col in ['revenue', 'profit', 'cost', 'value']:
                display_data[col] = display_data[col].apply(lambda x: f"${x:,.2f}")
            elif col in ['conversion_rate', 'profit_margin', 'market_share', 'growth_rate']:
                display_data[col] = display_data[col].apply(lambda x: f"{x:.2%}")
            elif col in ['customer_satisfaction']:
                display_data[col] = display_data[col].apply(lambda x: f"{x:.2f}")
        
        st.dataframe(display_data, use_container_width=True)
    
    if download_data:
        csv = data.to_csv(index=False)
        st.download_button(
            label="📥 Download CSV",
            data=csv,
            file_name="dashboard_data.csv",
            mime="text/csv"
        )
