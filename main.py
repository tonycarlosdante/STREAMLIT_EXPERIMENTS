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
    
    # Custom CSS
    st.markdown("""
    <style>
    .main-header {
        font-size: 3rem;
        font-weight: bold;
        text-align: center;
        margin-bottom: 2rem;
        background: linear-gradient(90deg, #1f77b4, #ff7f0e);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
    }
    
    .sub-header {
        font-size: 1.2rem;
        text-align: center;
        margin-bottom: 3rem;
        color: #666;
    }
    
    .feature-card {
        background: #f8f9fa;
        padding: 1.5rem;
        border-radius: 10px;
        border-left: 4px solid #1f77b4;
        margin: 1rem 0;
    }
    
    .metric-container {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 1rem;
        border-radius: 10px;
        color: white;
        text-align: center;
    }
    </style>
    """, unsafe_allow_html=True)
    
    # Main navigation
    with st.sidebar:
        st.image("https://via.placeholder.com/200x80/1f77b4/white?text=Analytics+Lab", width=200)
        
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
                "container": {"padding": "0!important", "background-color": "#fafafa"},
                "icon": {"color": "#1f77b4", "font-size": "18px"},
                "nav-link": {
                    "font-size": "16px",
                    "text-align": "left",
                    "margin": "0px",
                    "--hover-color": "#eee"
                },
                "nav-link-selected": {"background-color": "#1f77b4"},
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
        <div class="metric-container">
            <h3>7</h3>
            <p>Testing Modules</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class="metric-container">
            <h3>2</h3>
            <p>Chart Libraries</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown("""
        <div class="metric-container">
            <h3>4</h3>
            <p>AI Agents</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col4:
        st.markdown("""
        <div class="metric-container">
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
        <div class="feature-card">
            <h4>📈 Visualization Testing</h4>
            <ul>
                <li>Basic Charts (Plotly & Bokeh)</li>
                <li>Advanced Visualizations</li>
                <li>Interactive Dashboards</li>
                <li>Real-time Data Updates</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
        <div class="feature-card">
            <h4>🎨 UI/UX Experiments</h4>
            <ul>
                <li>Sidebar Configurations</li>
                <li>Layout Arrangements</li>
                <li>Custom Styling</li>
                <li>Responsive Design</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class="feature-card">
            <h4>🤖 AI-Powered Insights</h4>
            <ul>
                <li>Data Analysis Agent</li>
                <li>Chart Interpretation</li>
                <li>Insight Generation</li>
                <li>Report Writing</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
        <div class="feature-card">
            <h4>⚙️ Advanced Features</h4>
            <ul>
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
    ### Quick Start Guide:
    
    1. **📊 Basic Charts**: Start with simple visualizations using Plotly and Bokeh
    2. **📈 Advanced Charts**: Explore complex visualizations and animations
    3. **🎛️ Interactive Dashboard**: Build dynamic dashboards with filters
    4. **🤖 AI Insights**: Let AI analyze your data and generate insights
    
    ### Setup Instructions:
    
    1. Install dependencies: `pip install -r requirements.txt`
    2. Set up API keys in `.env` file (optional for AI features)
    3. Run the app: `streamlit run main.py`
    
    ### Environment Variables (Optional):
    ```
    OPENAI_API_KEY=your_openai_key
    ANTHROPIC_API_KEY=your_anthropic_key
    GOOGLE_API_KEY=your_google_key
    ```
    """)
    
    # Footer
    st.markdown("---")
    st.markdown("""
    <div style="text-align: center; color: #666; padding: 2rem;">
        <p>Built with ❤️ using Streamlit, Plotly, Bokeh, and AI</p>
        <p>Perfect for data scientists, analysts, and visualization enthusiasts</p>
    </div>
    """, unsafe_allow_html=True)

if __name__ == "__main__":
    main()
