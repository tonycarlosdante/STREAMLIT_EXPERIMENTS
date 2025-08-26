"""
Layout Experiments Page - Testing various layout arrangements and styling
"""

import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
import sys
import os

# Add project root to path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from config.settings import get_config

def show():
    """Display the layout experiments page"""
    
    st.title("🎨 Layout Experiments")
    st.markdown("Explore different layout arrangements, styling options, and responsive design patterns")
    
    # Configuration
    ui_config = get_config("ui")
    
    # Layout selector
    layout_type = st.selectbox(
        "Choose layout experiment",
        [
            "Column Layouts",
            "Container Arrangements",
            "Tab Organizations",
            "Expander Structures",
            "Custom Styling",
            "Responsive Design",
            "Grid Systems",
            "Card Layouts"
        ]
    )
    
    st.markdown("---")
    
    # Display selected layout
    if layout_type == "Column Layouts":
        experiment_column_layouts()
    elif layout_type == "Container Arrangements":
        experiment_container_arrangements()
    elif layout_type == "Tab Organizations":
        experiment_tab_organizations()
    elif layout_type == "Expander Structures":
        experiment_expander_structures()
    elif layout_type == "Custom Styling":
        experiment_custom_styling()
    elif layout_type == "Responsive Design":
        experiment_responsive_design()
    elif layout_type == "Grid Systems":
        experiment_grid_systems()
    elif layout_type == "Card Layouts":
        experiment_card_layouts()

def experiment_column_layouts():
    """Experiment with different column arrangements"""
    
    st.header("📊 Column Layout Experiments")
    
    # Basic 2-column layout
    st.subheader("1. Basic Two-Column Layout")
    col1, col2 = st.columns(2)
    
    with col1:
        st.write("**Left Column**")
        st.info("This is the left column content")
        data = generate_sample_data(50)
        fig = px.line(data, x='date', y='value', title="Left Chart")
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        st.write("**Right Column**")
        st.success("This is the right column content")
        fig = px.bar(data.groupby('category')['value'].mean().reset_index(),
                    x='category', y='value', title="Right Chart")
        st.plotly_chart(fig, use_container_width=True)
    
    st.markdown("---")
    
    # Three-column layout
    st.subheader("2. Three-Column Layout")
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.metric("Metric 1", "1,234", "+12%")
        st.write("📈 **Performance**")
        st.write("Excellent growth this quarter")
    
    with col2:
        st.metric("Metric 2", "5,678", "-3%")
        st.write("💰 **Revenue**")
        st.write("Slight decrease from last month")
    
    with col3:
        st.metric("Metric 3", "9,012", "+25%")
        st.write("👥 **Users**")
        st.write("Strong user acquisition")
    
    st.markdown("---")
    
    # Unequal column widths
    st.subheader("3. Unequal Column Widths")
    col1, col2, col3 = st.columns([2, 1, 1])
    
    with col1:
        st.write("**Main Content (50%)**")
        fig = px.scatter(data, x='date', y='value', color='category', 
                        title="Main Visualization")
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        st.write("**Sidebar 1 (25%)**")
        st.selectbox("Filter 1", ["All", "A", "B", "C"])
        st.slider("Range 1", 0, 100, 50)
    
    with col3:
        st.write("**Sidebar 2 (25%)**")
        st.selectbox("Filter 2", ["Option 1", "Option 2"])
        st.checkbox("Enable feature")
    
    st.markdown("---")
    
    # Four-column layout
    st.subheader("4. Four-Column Dashboard")
    col1, col2, col3, col4 = st.columns(4)
    
    metrics = [
        ("Sales", "$45.2K", "+8.2%", "📈"),
        ("Orders", "1,234", "+12%", "🛒"),
        ("Customers", "567", "+5%", "👥"),
        ("Conversion", "3.4%", "+0.2%", "🎯")
    ]
    
    for i, (label, value, delta, icon) in enumerate(metrics):
        with [col1, col2, col3, col4][i]:
            st.metric(f"{icon} {label}", value, delta)

def experiment_container_arrangements():
    """Experiment with container arrangements"""
    
    st.header("📦 Container Arrangements")
    
    # Basic container
    st.subheader("1. Basic Container")
    with st.container():
        st.write("**Container Content**")
        st.write("This content is inside a container")
        
        col1, col2 = st.columns(2)
        with col1:
            st.button("Button 1")
        with col2:
            st.button("Button 2")
    
    st.markdown("---")
    
    # Nested containers
    st.subheader("2. Nested Containers")
    with st.container():
        st.write("**Outer Container**")
        
        with st.container():
            st.write("**Inner Container 1**")
            st.info("This is nested inside the outer container")
        
        with st.container():
            st.write("**Inner Container 2**")
            st.warning("Another nested container")
    
    st.markdown("---")
    
    # Container with border styling
    st.subheader("3. Styled Containers")
    
    # Custom CSS for containers
    st.markdown("""
    <style>
    .custom-container {
        border: 2px solid #1f77b4;
        border-radius: 10px;
        padding: 20px;
        margin: 10px 0;
        background-color: #f8f9fa;
    }
    
    .highlight-container {
        border: 2px dashed #ff7f0e;
        border-radius: 15px;
        padding: 15px;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
    }
    </style>
    """, unsafe_allow_html=True)
    
    st.markdown("""
    <div class="custom-container">
        <h4>🎨 Custom Styled Container</h4>
        <p>This container has custom CSS styling with borders and background.</p>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("""
    <div class="highlight-container">
        <h4>✨ Gradient Container</h4>
        <p>This container features a gradient background and custom styling.</p>
    </div>
    """, unsafe_allow_html=True)

def experiment_tab_organizations():
    """Experiment with tab organizations"""
    
    st.header("📑 Tab Organizations")
    
    # Basic tabs
    st.subheader("1. Basic Tab Structure")
    tab1, tab2, tab3 = st.tabs(["📊 Analytics", "📈 Reports", "⚙️ Settings"])
    
    with tab1:
        st.write("**Analytics Dashboard**")
        data = generate_sample_data(30)
        fig = px.area(data, x='date', y='value', color='category', 
                     title="Area Chart in Analytics Tab")
        st.plotly_chart(fig, use_container_width=True)
    
    with tab2:
        st.write("**Reports Section**")
        col1, col2 = st.columns(2)
        with col1:
            st.metric("Total Revenue", "$123,456", "+15%")
            st.metric("Active Users", "45,678", "+8%")
        with col2:
            st.metric("Conversion Rate", "3.2%", "+0.5%")
            st.metric("Avg Order Value", "$89", "+12%")
    
    with tab3:
        st.write("**Settings Panel**")
        st.selectbox("Theme", ["Light", "Dark", "Auto"])
        st.slider("Refresh Rate", 1, 60, 5)
        st.checkbox("Enable notifications")
    
    st.markdown("---")
    
    # Nested tabs
    st.subheader("2. Nested Tab Structure")
    main_tab1, main_tab2 = st.tabs(["🔍 Analysis", "📋 Data"])
    
    with main_tab1:
        st.write("**Main Analysis Section**")
        
        # Nested tabs within main tab
        sub_tab1, sub_tab2, sub_tab3 = st.tabs(["Trends", "Comparisons", "Forecasts"])
        
        with sub_tab1:
            st.write("Trend analysis content")
            fig = px.line(data, x='date', y='value', title="Trend Analysis")
            st.plotly_chart(fig, use_container_width=True)
        
        with sub_tab2:
            st.write("Comparison analysis content")
            fig = px.box(data, x='category', y='value', title="Category Comparison")
            st.plotly_chart(fig, use_container_width=True)
        
        with sub_tab3:
            st.write("Forecast analysis content")
            st.info("Forecast models would be displayed here")
    
    with main_tab2:
        st.write("**Data Management Section**")
        st.dataframe(data.head(10), use_container_width=True)

def experiment_expander_structures():
    """Experiment with expander structures"""
    
    st.header("📂 Expander Structures")
    
    # Basic expanders
    st.subheader("1. Basic Expanders")
    
    with st.expander("📊 Data Overview", expanded=True):
        data = generate_sample_data(20)
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("Records", len(data))
        with col2:
            st.metric("Categories", data['category'].nunique())
        with col3:
            st.metric("Avg Value", f"{data['value'].mean():.2f}")
    
    with st.expander("📈 Visualizations"):
        fig = px.histogram(data, x='value', nbins=20, title="Value Distribution")
        st.plotly_chart(fig, use_container_width=True)
    
    with st.expander("⚙️ Configuration"):
        st.selectbox("Chart Type", ["Line", "Bar", "Scatter"])
        st.color_picker("Primary Color", "#1f77b4")
        st.slider("Animation Speed", 100, 2000, 500)
    
    st.markdown("---")
    
    # Nested expanders
    st.subheader("2. Nested Expander Structure")
    
    with st.expander("🏢 Company Data", expanded=True):
        st.write("**Main company information**")
        
        with st.expander("📊 Financial Metrics"):
            col1, col2 = st.columns(2)
            with col1:
                st.metric("Revenue", "$1.2M", "+15%")
                st.metric("Profit", "$240K", "+22%")
            with col2:
                st.metric("Expenses", "$960K", "+8%")
                st.metric("ROI", "25%", "+3%")
        
        with st.expander("👥 Employee Data"):
            st.metric("Total Employees", "150", "+12")
            st.metric("Departments", "8", "+1")
            st.metric("Avg Salary", "$75K", "+5%")
        
        with st.expander("🎯 Performance KPIs"):
            st.metric("Customer Satisfaction", "4.2/5", "+0.3")
            st.metric("Project Success Rate", "92%", "+5%")

def experiment_custom_styling():
    """Experiment with custom styling"""
    
    st.header("🎨 Custom Styling Experiments")
    
    # Custom CSS
    st.markdown("""
    <style>
    .big-font {
        font-size: 24px !important;
        font-weight: bold;
        color: #1f77b4;
    }
    
    .highlight-box {
        background-color: #e8f4fd;
        padding: 20px;
        border-radius: 10px;
        border-left: 5px solid #1f77b4;
        margin: 10px 0;
    }
    
    .metric-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 20px;
        border-radius: 15px;
        color: white;
        text-align: center;
        margin: 10px;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
    }
    
    .success-card {
        background: linear-gradient(135deg, #4CAF50 0%, #45a049 100%);
        padding: 15px;
        border-radius: 10px;
        color: white;
        margin: 10px 0;
    }
    
    .warning-card {
        background: linear-gradient(135deg, #ff9800 0%, #f57c00 100%);
        padding: 15px;
        border-radius: 10px;
        color: white;
        margin: 10px 0;
    }
    </style>
    """, unsafe_allow_html=True)
    
    # Styled text
    st.subheader("1. Custom Text Styling")
    st.markdown('<p class="big-font">This is custom styled text!</p>', unsafe_allow_html=True)
    
    st.markdown("""
    <div class="highlight-box">
        <h4>📌 Highlighted Information Box</h4>
        <p>This is a custom styled information box with background color and border.</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Custom metric cards
    st.subheader("2. Custom Metric Cards")
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("""
        <div class="metric-card">
            <h3>$45.2K</h3>
            <p>Monthly Revenue</p>
            <small>+12% from last month</small>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class="metric-card">
            <h3>1,234</h3>
            <p>Active Users</p>
            <small>+8% growth</small>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown("""
        <div class="metric-card">
            <h3>98.5%</h3>
            <p>Uptime</p>
            <small>Excellent performance</small>
        </div>
        """, unsafe_allow_html=True)
    
    # Status cards
    st.subheader("3. Status Cards")
    
    st.markdown("""
    <div class="success-card">
        <h4>✅ System Status: Operational</h4>
        <p>All systems are running normally. No issues detected.</p>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("""
    <div class="warning-card">
        <h4>⚠️ Maintenance Scheduled</h4>
        <p>Scheduled maintenance window: Tonight 2:00 AM - 4:00 AM EST</p>
    </div>
    """, unsafe_allow_html=True)

def experiment_responsive_design():
    """Experiment with responsive design patterns"""
    
    st.header("📱 Responsive Design Experiments")
    
    st.subheader("1. Adaptive Column Layout")
    st.write("This layout adapts based on screen size and content")
    
    # Responsive columns that stack on smaller screens
    col1, col2, col3, col4 = st.columns([1, 1, 1, 1])
    
    metrics_data = [
        ("📈 Sales", "$45.2K", "+8.2%"),
        ("🛒 Orders", "1,234", "+12%"),
        ("👥 Users", "567", "+5%"),
        ("🎯 Conv Rate", "3.4%", "+0.2%")
    ]
    
    for i, (label, value, delta) in enumerate(metrics_data):
        with [col1, col2, col3, col4][i]:
            st.metric(label, value, delta)
    
    st.markdown("---")
    
    # Responsive chart layout
    st.subheader("2. Responsive Chart Layout")
    
    # Use container width for responsive charts
    data = generate_sample_data(50)
    
    # Single chart that adapts to container
    fig = px.line(data, x='date', y='value', color='category', 
                 title="Responsive Line Chart")
    st.plotly_chart(fig, use_container_width=True)
    
    # Side-by-side charts that stack on mobile
    col1, col2 = st.columns(2)
    
    with col1:
        fig1 = px.bar(data.groupby('category')['value'].mean().reset_index(),
                     x='category', y='value', title="Category Averages")
        st.plotly_chart(fig1, use_container_width=True)
    
    with col2:
        fig2 = px.pie(data.groupby('category')['value'].sum().reset_index(),
                     values='value', names='category', title="Category Distribution")
        st.plotly_chart(fig2, use_container_width=True)

def experiment_grid_systems():
    """Experiment with grid-like layouts"""
    
    st.header("🔲 Grid System Experiments")
    
    st.subheader("1. 2x2 Grid Layout")
    
    # Create a 2x2 grid using columns
    row1_col1, row1_col2 = st.columns(2)
    row2_col1, row2_col2 = st.columns(2)
    
    with row1_col1:
        st.write("**Grid Cell 1,1**")
        st.metric("Metric A", "123", "+5%")
        st.bar_chart(np.random.randn(10))
    
    with row1_col2:
        st.write("**Grid Cell 1,2**")
        st.metric("Metric B", "456", "-2%")
        st.line_chart(np.random.randn(10))
    
    with row2_col1:
        st.write("**Grid Cell 2,1**")
        st.metric("Metric C", "789", "+8%")
        st.area_chart(np.random.randn(10))
    
    with row2_col2:
        st.write("**Grid Cell 2,2**")
        st.metric("Metric D", "012", "+12%")
        st.scatter_chart(pd.DataFrame(np.random.randn(10, 2), columns=['x', 'y']))
    
    st.markdown("---")
    
    # 3x3 Grid
    st.subheader("2. 3x3 Grid Layout")
    
    for row in range(3):
        cols = st.columns(3)
        for col_idx, col in enumerate(cols):
            with col:
                cell_num = row * 3 + col_idx + 1
                st.write(f"**Cell {cell_num}**")
                st.write(f"Row {row + 1}, Col {col_idx + 1}")
                if cell_num % 2 == 0:
                    st.success(f"Even cell: {cell_num}")
                else:
                    st.info(f"Odd cell: {cell_num}")

def experiment_card_layouts():
    """Experiment with card-like layouts"""
    
    st.header("🃏 Card Layout Experiments")
    
    # CSS for card styling
    st.markdown("""
    <style>
    .card {
        background: white;
        padding: 20px;
        border-radius: 10px;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        margin: 10px 0;
        border: 1px solid #e0e0e0;
    }
    
    .card-header {
        font-size: 18px;
        font-weight: bold;
        margin-bottom: 10px;
        color: #333;
    }
    
    .card-content {
        color: #666;
        line-height: 1.5;
    }
    
    .feature-card {
        background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
        padding: 25px;
        border-radius: 15px;
        margin: 15px 0;
        border-left: 5px solid #1f77b4;
    }
    </style>
    """, unsafe_allow_html=True)
    
    st.subheader("1. Information Cards")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("""
        <div class="card">
            <div class="card-header">📊 Analytics</div>
            <div class="card-content">
                Comprehensive data analysis tools and visualizations for business insights.
            </div>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class="card">
            <div class="card-header">📈 Reports</div>
            <div class="card-content">
                Automated reporting system with customizable templates and scheduling.
            </div>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown("""
        <div class="card">
            <div class="card-header">⚙️ Settings</div>
            <div class="card-content">
                Configure your dashboard preferences and system settings.
            </div>
        </div>
        """, unsafe_allow_html=True)
    
    st.subheader("2. Feature Cards")
    
    features = [
        ("🚀 Performance", "Optimized for speed and efficiency"),
        ("🔒 Security", "Enterprise-grade security features"),
        ("📱 Mobile", "Responsive design for all devices"),
        ("🔧 Customizable", "Flexible configuration options")
    ]
    
    for title, description in features:
        st.markdown(f"""
        <div class="feature-card">
            <div class="card-header">{title}</div>
            <div class="card-content">{description}</div>
        </div>
        """, unsafe_allow_html=True)

def generate_sample_data(n_points: int = 100) -> pd.DataFrame:
    """Generate sample data for demonstrations"""
    
    np.random.seed(42)
    
    dates = pd.date_range('2023-01-01', periods=n_points, freq='D')
    categories = ['Category A', 'Category B', 'Category C']
    
    data = []
    for date in dates:
        for category in categories:
            data.append({
                'date': date,
                'category': category,
                'value': np.random.normal(100, 20),
                'volume': np.random.randint(50, 200)
            })
    
    return pd.DataFrame(data)
