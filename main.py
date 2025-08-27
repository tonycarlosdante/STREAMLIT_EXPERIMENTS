"""
Streamlit Analytics Laboratory - Main Application
A comprehensive platform for data visualization testing with AI-powered insights
"""

import streamlit as st
from streamlit_option_menu import option_menu
import sys
import os

# Add project root to path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from config.settings import get_config
from components.theme import setup_themes

# Import pages
from pages import (
    basic_charts,
    advanced_charts,
    interactive_dashboard,
    sidebar_tests,
    layout_experiments,
    ai_insights
)

def main():
    """Main application function"""
    
    # Configure page
    app_config = get_config("app")
    st.set_page_config(
        page_title=app_config["title"],
        page_icon=app_config["page_icon"],
        layout=app_config["layout"],
        initial_sidebar_state=app_config["initial_sidebar_state"]
    )
    
    # Initialize custom themes for charts
    setup_themes()
    
    # Custom CSS with Segoe UI typography and custom color palette
    st.markdown("""
    <style>
    /* Custom Color Palette */
    :root {
        --light-blue: #0091FF;
        --dark-blue: #1D2041;
        --olive-green: #BFCF48;
        --dark-yellow: #EAA319;
        --red: #CF152C;
        --pink: #ED7FC3;
        --grey: #728CA3;
        --light-grey: #C7D1DA;
        --white: #FFFFFF;
        --black: #000000;
    }
    
    /* Global Typography */
    body, .stApp, p, div, h1, h2, h3, h4, h5, h6, button, input, select, textarea {
        font-family: 'Segoe UI', sans-serif !important;
    }
    
    .main-header {
        font-size: 3rem;
        font-weight: bold;
        text-align: center;
        margin-bottom: 2rem;
        background: linear-gradient(90deg, var(--light-blue), var(--dark-blue));
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
    }
    
    .sub-header {
        font-size: 1.2rem;
        text-align: center;
        margin-bottom: 3rem;
        color: var(--grey);
    }
    
    .feature-card {
        background: var(--light-grey);
        padding: 1.5rem;
        border-radius: 10px;
        border-left: 4px solid var(--light-blue);
        margin: 1rem 0;
    }
    
    .metric-container {
        background: linear-gradient(135deg, var(--light-blue) 0%, var(--dark-blue) 100%);
        padding: 1rem;
        border-radius: 10px;
        color: var(--white);
        text-align: center;
    }
    
    /* Streamlit Component Styling */
    .stButton>button {
        background-color: var(--light-blue);
        color: var(--white);
        border: none;
    }
    
    .stButton>button:hover {
        background-color: var(--dark-blue);
    }
    
    .stTextInput>div>div>input, .stSelectbox>div>div>select {
        border-color: var(--light-blue);
    }
    
    /* Sidebar styling */
    .css-1d391kg, .css-12oz5g7 {
        background-color: var(--light-grey);
    }
    </style>
    """, unsafe_allow_html=True)
    
    # Main navigation
    with st.sidebar:
        st.image("https://via.placeholder.com/200x80/0091FF/FFFFFF?text=Analytics+Lab", width=200)
        
        selected = option_menu(
            menu_title="Navigation",
            options=[
                "Home",
                "Basic Charts",
                "Advanced Charts", 
                "Interactive Dashboard",
                "Sidebar Tests",
                "Layout Experiments",
                "AI Insights"
            ],
            icons=[
                "house",
                "bar-chart",
                "graph-up",
                "speedometer2",
                "layout-sidebar",
                "grid-3x3",
                "robot"
            ],
            menu_icon="cast",
            default_index=0,
            styles={
                "container": {"padding": "0!important", "background-color": "#C7D1DA"},
                "icon": {"color": "#0091FF", "font-size": "18px"},
                "nav-link": {
                    "font-size": "16px",
                    "text-align": "left",
                    "margin": "0px",
                    "--hover-color": "#728CA3",
                    "font-family": "Segoe UI, sans-serif"
                },
                "nav-link-selected": {"background-color": "#0091FF"},
            }
        )
    
    # Route to selected page
    if selected == "Home":
        show_home_page()
    elif selected == "Basic Charts":
        basic_charts.show()
    elif selected == "Advanced Charts":
        advanced_charts.show()
    elif selected == "Interactive Dashboard":
        interactive_dashboard.show()
    elif selected == "Sidebar Tests":
        sidebar_tests.show()
    elif selected == "Layout Experiments":
        layout_experiments.show()
    elif selected == "AI Insights":
        ai_insights.show()

def show_home_page():
    """Display the home page"""
    
    st.markdown('<h1 class="main-header">📊 Streamlit Analytics Laboratory</h1>', unsafe_allow_html=True)
    st.markdown('<p class="sub-header">A comprehensive platform for data visualization testing with AI-powered insights</p>', unsafe_allow_html=True)
    
    # Overview metrics
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.markdown("""
        <div class="metric-container" style="background: linear-gradient(135deg, var(--light-blue) 0%, var(--dark-blue) 100%);">
            <h3>7</h3>
            <p>Testing Modules</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class="metric-container" style="background: linear-gradient(135deg, var(--olive-green) 0%, var(--dark-blue) 100%);">
            <h3>2</h3>
            <p>Chart Libraries</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown("""
        <div class="metric-container" style="background: linear-gradient(135deg, var(--dark-yellow) 0%, var(--dark-blue) 100%);">
            <h3>4</h3>
            <p>AI Agents</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col4:
        st.markdown("""
        <div class="metric-container" style="background: linear-gradient(135deg, var(--pink) 0%, var(--dark-blue) 100%);">
            <h3>∞</h3>
            <p>Possibilities</p>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    # Features overview
    st.header("🚀 Features Overview")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        <div class="feature-card" style="border-left: 4px solid var(--olive-green);">
            <h4 style="color: var(--dark-blue);">📈 Visualization Testing</h4>
            <ul style="color: var(--grey);">
                <li>Basic Charts (Plotly & Bokeh)</li>
                <li>Advanced Visualizations</li>
                <li>Interactive Dashboards</li>
                <li>Real-time Data Updates</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
        <div class="feature-card" style="border-left: 4px solid var(--dark-yellow);">
            <h4 style="color: var(--dark-blue);">🎨 UI/UX Experiments</h4>
            <ul style="color: var(--grey);">
                <li>Sidebar Configurations</li>
                <li>Layout Arrangements</li>
                <li>Custom Styling</li>
                <li>Responsive Design</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class="feature-card" style="border-left: 4px solid var(--pink);">
            <h4 style="color: var(--dark-blue);">🤖 AI-Powered Insights</h4>
            <ul style="color: var(--grey);">
                <li>Data Analysis Agent</li>
                <li>Chart Interpretation</li>
                <li>Insight Generation</li>
                <li>Report Writing</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
        <div class="feature-card" style="border-left: 4px solid var(--red);">
            <h4 style="color: var(--dark-blue);">⚙️ Advanced Features</h4>
            <ul style="color: var(--grey);">
                <li>Multiple LLM Support</li>
                <li>Cost Tracking</li>
                <li>Export Capabilities</li>
                <li>Modular Architecture</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)
    
    # Getting started
    st.header("🏁 Getting Started")
    
    st.markdown("""
    <h3 style="color: var(--dark-blue);">Quick Start Guide:</h3>
    
    <ol style="color: var(--grey); font-family: 'Segoe UI', sans-serif;">
        <li><strong style="color: var(--light-blue);">📊 Basic Charts</strong>: Start with simple visualizations using Plotly and Bokeh</li>
        <li><strong style="color: var(--olive-green);">📈 Advanced Charts</strong>: Explore complex visualizations and animations</li>
        <li><strong style="color: var(--dark-yellow);">🎛️ Interactive Dashboard</strong>: Build dynamic dashboards with filters</li>
        <li><strong style="color: var(--pink);">🤖 AI Insights</strong>: Let AI analyze your data and generate insights</li>
    </ol>
    
    <h3 style="color: var(--dark-blue);">Setup Instructions:</h3>
    
    <ol style="color: var(--grey); font-family: 'Segoe UI', sans-serif;">
        <li>Install dependencies: <code style="background-color: var(--light-grey); padding: 2px 5px; border-radius: 3px;">pip install -r requirements.txt</code></li>
        <li>Set up API keys in <code style="background-color: var(--light-grey); padding: 2px 5px; border-radius: 3px;">.env</code> file (optional for AI features)</li>
        <li>Run the app: <code style="background-color: var(--light-grey); padding: 2px 5px; border-radius: 3px;">streamlit run main.py</code></li>
    </ol>
    
    <h3 style="color: var(--dark-blue);">Environment Variables (Optional):</h3>
    <pre style="background-color: var(--light-grey); padding: 10px; border-radius: 5px; color: var(--dark-blue); font-family: monospace;">
OPENAI_API_KEY=your_openai_key
ANTHROPIC_API_KEY=your_anthropic_key
GOOGLE_API_KEY=your_google_key
    </pre>
    """, unsafe_allow_html=True)
    
    # Footer
    st.markdown("---")
    st.markdown("""
    <div style="text-align: center; color: var(--grey); padding: 2rem; font-family: 'Segoe UI', sans-serif;">
        <p>Built with <span style="color: var(--red);">❤️</span> using Streamlit, Plotly, Bokeh, and AI</p>
        <p>Perfect for data scientists, analysts, and visualization enthusiasts</p>
    </div>
    """, unsafe_allow_html=True)

if __name__ == "__main__":
    main()
