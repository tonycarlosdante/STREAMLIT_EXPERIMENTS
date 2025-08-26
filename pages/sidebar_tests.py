"""
Sidebar Tests Page - Testing various sidebar configurations and layouts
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
    """Display the sidebar tests page"""
    
    st.title("🎛️ Sidebar Configuration Testing")
    st.markdown("Explore different sidebar layouts, widgets, and configurations")
    
    # Configuration
    ui_config = get_config("ui")
    
    # Main content area
    create_main_content()
    
    # Sidebar configurations
    create_sidebar_configurations()

def create_main_content():
    """Create the main content area"""
    
    st.header("📊 Main Content Area")
    
    # Sample visualization
    data = generate_sample_data()
    
    tab1, tab2, tab3 = st.tabs(["Charts", "Data", "Settings"])
    
    with tab1:
        col1, col2 = st.columns(2)
        
        with col1:
            fig = px.line(data, x='date', y='value', color='category', 
                         title="Sample Time Series")
            st.plotly_chart(fig, use_container_width=True)
        
        with col2:
            fig = px.bar(data.groupby('category')['value'].mean().reset_index(),
                        x='category', y='value', title="Average by Category")
            st.plotly_chart(fig, use_container_width=True)
    
    with tab2:
        st.subheader("📋 Sample Data")
        st.dataframe(data.head(20), use_container_width=True)
        
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("Total Records", len(data))
        with col2:
            st.metric("Categories", data['category'].nunique())
        with col3:
            st.metric("Date Range", f"{(data['date'].max() - data['date'].min()).days} days")
    
    with tab3:
        st.subheader("⚙️ Chart Settings")
        st.info("Chart settings are controlled via the sidebar. Try different configurations!")

def create_sidebar_configurations():
    """Create various sidebar configurations"""
    
    with st.sidebar:
        st.header("🎛️ Sidebar Test Configurations")
        
        # Configuration selector
        sidebar_config = st.selectbox(
            "Choose sidebar configuration",
            [
                "Basic Controls",
                "Advanced Filters",
                "Multi-level Navigation",
                "Form Inputs",
                "File Upload & Download",
                "Interactive Widgets",
                "Collapsible Sections",
                "Progress & Status"
            ]
        )
        
        st.markdown("---")
        
        # Display selected configuration
        if sidebar_config == "Basic Controls":
            create_basic_controls()
        elif sidebar_config == "Advanced Filters":
            create_advanced_filters()
        elif sidebar_config == "Multi-level Navigation":
            create_multilevel_navigation()
        elif sidebar_config == "Form Inputs":
            create_form_inputs()
        elif sidebar_config == "File Upload & Download":
            create_file_operations()
        elif sidebar_config == "Interactive Widgets":
            create_interactive_widgets()
        elif sidebar_config == "Collapsible Sections":
            create_collapsible_sections()
        elif sidebar_config == "Progress & Status":
            create_progress_status()

def create_basic_controls():
    """Create basic control widgets"""
    
    st.subheader("🎚️ Basic Controls")
    
    # Sliders
    st.write("**Sliders**")
    value_slider = st.slider("Value Range", 0, 100, 50)
    range_slider = st.slider("Range Selection", 0.0, 1.0, (0.2, 0.8))
    
    # Select boxes
    st.write("**Selection**")
    option = st.selectbox("Choose option", ["Option A", "Option B", "Option C"])
    multi_select = st.multiselect("Multiple selection", 
                                 ["Item 1", "Item 2", "Item 3", "Item 4"])
    
    # Checkboxes and radio
    st.write("**Boolean Controls**")
    checkbox = st.checkbox("Enable feature")
    radio = st.radio("Choose one", ["Choice 1", "Choice 2", "Choice 3"])
    
    # Display current values
    st.write("**Current Values:**")
    st.json({
        "value_slider": value_slider,
        "range_slider": range_slider,
        "option": option,
        "multi_select": multi_select,
        "checkbox": checkbox,
        "radio": radio
    })

def create_advanced_filters():
    """Create advanced filtering widgets"""
    
    st.subheader("🔍 Advanced Filters")
    
    # Date filters
    st.write("**Date & Time**")
    date_range = st.date_input("Date range", value=[])
    time_input = st.time_input("Time selection")
    
    # Numeric filters
    st.write("**Numeric Filters**")
    number_input = st.number_input("Numeric value", min_value=0, max_value=1000, value=100)
    
    # Text filters
    st.write("**Text Filters**")
    text_input = st.text_input("Search text")
    text_area = st.text_area("Description", height=100)
    
    # Advanced selections
    st.write("**Advanced Selections**")
    color_picker = st.color_picker("Choose color", "#FF0000")
    
    # Filter summary
    st.write("**Filter Summary:**")
    active_filters = []
    if date_range:
        active_filters.append(f"Date: {len(date_range)} selected")
    if text_input:
        active_filters.append(f"Text: '{text_input}'")
    if number_input != 100:
        active_filters.append(f"Number: {number_input}")
    
    if active_filters:
        for filter_item in active_filters:
            st.write(f"• {filter_item}")
    else:
        st.write("No active filters")

def create_multilevel_navigation():
    """Create multi-level navigation structure"""
    
    st.subheader("🗂️ Multi-level Navigation")
    
    # Main categories
    main_category = st.selectbox(
        "Main Category",
        ["Analytics", "Reports", "Settings", "Help"]
    )
    
    # Sub-categories based on main selection
    if main_category == "Analytics":
        sub_category = st.selectbox(
            "Analytics Type",
            ["Real-time", "Historical", "Predictive", "Comparative"]
        )
        
        if sub_category == "Real-time":
            st.selectbox("Time Window", ["Last Hour", "Last Day", "Last Week"])
        elif sub_category == "Historical":
            st.selectbox("Period", ["Last Month", "Last Quarter", "Last Year"])
        elif sub_category == "Predictive":
            st.selectbox("Model Type", ["Linear", "ARIMA", "Neural Network"])
        elif sub_category == "Comparative":
            st.multiselect("Compare", ["Period A", "Period B", "Period C"])
    
    elif main_category == "Reports":
        report_type = st.selectbox(
            "Report Type",
            ["Summary", "Detailed", "Executive", "Technical"]
        )
        
        st.selectbox("Format", ["PDF", "Excel", "PowerPoint", "HTML"])
        st.selectbox("Frequency", ["Daily", "Weekly", "Monthly", "Quarterly"])
    
    elif main_category == "Settings":
        settings_section = st.selectbox(
            "Settings Section",
            ["Display", "Data", "Notifications", "Security"]
        )
        
        if settings_section == "Display":
            st.selectbox("Theme", ["Light", "Dark", "Auto"])
            st.slider("Font Size", 8, 24, 12)
        elif settings_section == "Data":
            st.selectbox("Refresh Rate", ["1 min", "5 min", "15 min", "1 hour"])
            st.number_input("Cache Size (MB)", 100, 1000, 500)
    
    elif main_category == "Help":
        help_section = st.selectbox(
            "Help Section",
            ["Documentation", "Tutorials", "FAQ", "Contact"]
        )
        
        if help_section == "Documentation":
            st.selectbox("Topic", ["Getting Started", "Advanced Features", "API Reference"])

def create_form_inputs():
    """Create form input widgets"""
    
    st.subheader("📝 Form Inputs")
    
    with st.form("sample_form"):
        st.write("**User Information**")
        name = st.text_input("Full Name")
        email = st.text_input("Email Address")
        age = st.number_input("Age", min_value=18, max_value=100, value=25)
        
        st.write("**Preferences**")
        interests = st.multiselect(
            "Interests",
            ["Technology", "Science", "Arts", "Sports", "Travel"]
        )
        
        newsletter = st.checkbox("Subscribe to newsletter")
        
        st.write("**Feedback**")
        rating = st.slider("Rate your experience", 1, 5, 3)
        comments = st.text_area("Additional comments")
        
        submitted = st.form_submit_button("Submit Form")
        
        if submitted:
            st.success("Form submitted successfully!")
            st.json({
                "name": name,
                "email": email,
                "age": age,
                "interests": interests,
                "newsletter": newsletter,
                "rating": rating,
                "comments": comments
            })

def create_file_operations():
    """Create file upload and download widgets"""
    
    st.subheader("📁 File Operations")
    
    # File upload
    st.write("**File Upload**")
    uploaded_file = st.file_uploader(
        "Choose a file",
        type=['csv', 'xlsx', 'json', 'txt'],
        help="Upload CSV, Excel, JSON, or text files"
    )
    
    if uploaded_file is not None:
        st.success(f"Uploaded: {uploaded_file.name}")
        st.write(f"File size: {uploaded_file.size} bytes")
        st.write(f"File type: {uploaded_file.type}")
    
    # Multiple file upload
    st.write("**Multiple Files**")
    uploaded_files = st.file_uploader(
        "Choose multiple files",
        accept_multiple_files=True,
        type=['png', 'jpg', 'jpeg', 'gif']
    )
    
    if uploaded_files:
        st.write(f"Uploaded {len(uploaded_files)} files:")
        for file in uploaded_files:
            st.write(f"• {file.name}")
    
    # Download buttons
    st.write("**Download Options**")
    
    # Sample data for download
    sample_data = generate_sample_data()
    csv_data = sample_data.to_csv(index=False)
    
    st.download_button(
        label="📥 Download CSV",
        data=csv_data,
        file_name="sample_data.csv",
        mime="text/csv"
    )
    
    # JSON download
    json_data = sample_data.to_json(orient='records', indent=2)
    st.download_button(
        label="📥 Download JSON",
        data=json_data,
        file_name="sample_data.json",
        mime="application/json"
    )

def create_interactive_widgets():
    """Create interactive and dynamic widgets"""
    
    st.subheader("🎮 Interactive Widgets")
    
    # Dynamic widget generation
    st.write("**Dynamic Controls**")
    num_sliders = st.number_input("Number of sliders", 1, 5, 2)
    
    slider_values = []
    for i in range(num_sliders):
        value = st.slider(f"Slider {i+1}", 0, 100, 50, key=f"dynamic_slider_{i}")
        slider_values.append(value)
    
    if slider_values:
        st.write(f"Slider values: {slider_values}")
        st.write(f"Sum: {sum(slider_values)}")
        st.write(f"Average: {np.mean(slider_values):.2f}")
    
    # Interactive buttons
    st.write("**Interactive Buttons**")
    
    col1, col2 = st.columns(2)
    with col1:
        if st.button("🎲 Random Number"):
            st.write(f"Random: {np.random.randint(1, 100)}")
    
    with col2:
        if st.button("🕒 Current Time"):
            import datetime
            st.write(f"Time: {datetime.datetime.now().strftime('%H:%M:%S')}")
    
    # Session state example
    st.write("**Session State Counter**")
    if 'counter' not in st.session_state:
        st.session_state.counter = 0
    
    col1, col2, col3 = st.columns(3)
    with col1:
        if st.button("➕ Increment"):
            st.session_state.counter += 1
    
    with col2:
        if st.button("➖ Decrement"):
            st.session_state.counter -= 1
    
    with col3:
        if st.button("🔄 Reset"):
            st.session_state.counter = 0
    
    st.write(f"Counter value: {st.session_state.counter}")

def create_collapsible_sections():
    """Create collapsible sections using expanders"""
    
    st.subheader("📂 Collapsible Sections")
    
    with st.expander("📊 Data Configuration", expanded=True):
        st.write("Configure your data settings here")
        data_source = st.selectbox("Data Source", ["Database", "API", "File", "Manual"])
        refresh_rate = st.slider("Refresh Rate (minutes)", 1, 60, 5)
        cache_enabled = st.checkbox("Enable caching", True)
    
    with st.expander("🎨 Visualization Settings"):
        st.write("Customize your visualizations")
        chart_type = st.selectbox("Default Chart Type", ["Line", "Bar", "Scatter", "Pie"])
        color_scheme = st.selectbox("Color Scheme", ["Default", "Viridis", "Plasma", "Cool"])
        animation_enabled = st.checkbox("Enable animations", False)
    
    with st.expander("🔧 Advanced Options"):
        st.write("Advanced configuration options")
        debug_mode = st.checkbox("Debug mode", False)
        log_level = st.selectbox("Log Level", ["INFO", "DEBUG", "WARNING", "ERROR"])
        max_records = st.number_input("Max Records", 1000, 100000, 10000)
    
    with st.expander("📈 Performance Metrics"):
        st.write("Current performance metrics")
        
        # Fake metrics for demonstration
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("Response Time", "245ms", "-12ms")
        with col2:
            st.metric("Memory Usage", "67%", "+3%")
        with col3:
            st.metric("CPU Usage", "23%", "-5%")

def create_progress_status():
    """Create progress bars and status indicators"""
    
    st.subheader("📊 Progress & Status")
    
    # Progress bars
    st.write("**Progress Indicators**")
    
    progress_value = st.slider("Progress", 0, 100, 65)
    st.progress(progress_value / 100)
    
    # Status indicators
    st.write("**Status Indicators**")
    
    status = st.selectbox("System Status", ["Healthy", "Warning", "Error", "Maintenance"])
    
    if status == "Healthy":
        st.success("✅ System is running normally")
    elif status == "Warning":
        st.warning("⚠️ System has minor issues")
    elif status == "Error":
        st.error("❌ System has critical errors")
    elif status == "Maintenance":
        st.info("🔧 System is under maintenance")
    
    # Loading simulation
    st.write("**Loading Simulation**")
    
    if st.button("🔄 Simulate Loading"):
        progress_bar = st.progress(0)
        status_text = st.empty()
        
        for i in range(100):
            progress_bar.progress(i + 1)
            status_text.text(f'Loading... {i+1}%')
            # In a real app, you'd have actual processing here
            import time
            time.sleep(0.01)
        
        status_text.text('Loading complete!')
        st.balloons()
    
    # Metrics with status
    st.write("**System Metrics**")
    
    col1, col2 = st.columns(2)
    with col1:
        st.metric("Active Users", "1,234", "+56")
        st.metric("Server Load", "67%", "+12%")
    
    with col2:
        st.metric("Response Time", "245ms", "-23ms")
        st.metric("Error Rate", "0.1%", "-0.05%")

def generate_sample_data():
    """Generate sample data for demonstrations"""
    
    np.random.seed(42)
    
    dates = pd.date_range('2023-01-01', periods=100, freq='D')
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
