"""
FindAI Anthropic-Inspired Streamlit App
A clean, minimal design with FindAI branding and Anthropic aesthetics
"""

import streamlit as st
import sys
import os

# Add theme directory to path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from theme.css import get_anthropic_css
from theme.plotly_theme import setup_plotly_theme

def main():
    """Main application function"""
    
    # Configure page
    st.set_page_config(
        page_title="FindAI Analytics Platform",
        page_icon="🔍",
        layout="wide",
        initial_sidebar_state="expanded"
    )
    
    # Initialize themes
    setup_plotly_theme()
    
    # Apply custom CSS
    st.markdown(get_anthropic_css(), unsafe_allow_html=True)
    
    # Main content
    show_home_page()

def show_home_page():
    """Display the home page with Anthropic-inspired design"""
    
    # Hero Section
    st.markdown("""
    <div class="hero-section">
        <h1 class="hero-title">FindAI Analytics Platform</h1>
        <p class="hero-subtitle">
            A clean, modern analytics platform built with Streamlit, 
            featuring custom branding and Anthropic-inspired design principles.
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    # Metrics Row
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.markdown("""
        <div class="metric-card">
            <div class="metric-value">12.5K</div>
            <div class="metric-label">Active Users</div>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class="metric-card">
            <div class="metric-value">98.2%</div>
            <div class="metric-label">Uptime</div>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown("""
        <div class="metric-card">
            <div class="metric-value">2.4M</div>
            <div class="metric-label">Data Points</div>
        </div>
        """, unsafe_allow_html=True)
    
    with col4:
        st.markdown("""
        <div class="metric-card">
            <div class="metric-value">156</div>
            <div class="metric-label">Reports</div>
        </div>
        """, unsafe_allow_html=True)
    
    # Feature Cards
    st.markdown("## Platform Features")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        <div class="anthropic-card">
            <div class="anthropic-card-header">
                <h3 class="anthropic-card-title">📊 Advanced Analytics</h3>
                <p class="anthropic-card-subtitle">Powerful data visualization and insights</p>
            </div>
            <p>Create stunning visualizations with our custom-themed charts and graphs. 
            Built with Plotly and designed to match your brand perfectly.</p>
            <ul>
                <li>Interactive dashboards</li>
                <li>Real-time data updates</li>
                <li>Custom color schemes</li>
                <li>Export capabilities</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
        <div class="anthropic-card">
            <div class="anthropic-card-header">
                <h3 class="anthropic-card-title">🎨 Design System</h3>
                <p class="anthropic-card-subtitle">Consistent, beautiful UI components</p>
            </div>
            <p>Built with a comprehensive design system featuring your brand colors, 
            Segoe UI typography, and Anthropic-inspired spacing and layout principles.</p>
            <ul>
                <li>Custom color palette</li>
                <li>Consistent typography</li>
                <li>Responsive design</li>
                <li>Accessible components</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class="anthropic-card">
            <div class="anthropic-card-header">
                <h3 class="anthropic-card-title">🚀 Performance</h3>
                <p class="anthropic-card-subtitle">Fast, reliable, and scalable</p>
            </div>
            <p>Optimized for performance with efficient data processing, 
            caching strategies, and streamlined user experience.</p>
            <ul>
                <li>Fast loading times</li>
                <li>Efficient data processing</li>
                <li>Smart caching</li>
                <li>Scalable architecture</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
        <div class="anthropic-card">
            <div class="anthropic-card-header">
                <h3 class="anthropic-card-title">🔧 Customization</h3>
                <p class="anthropic-card-subtitle">Tailored to your needs</p>
            </div>
            <p>Fully customizable platform that adapts to your workflow, 
            branding requirements, and specific use cases.</p>
            <ul>
                <li>Brand customization</li>
                <li>Flexible layouts</li>
                <li>Custom components</li>
                <li>API integration</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)
    
    # Info Boxes
    st.markdown("## Getting Started")
    
    st.markdown("""
    <div class="info-box">
        <h4>💡 Quick Start</h4>
        <p>This platform demonstrates a clean, Anthropic-inspired design system 
        built with your custom FindAI branding. Navigate through the sidebar 
        to explore different features and components.</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Action Buttons
    col1, col2, col3 = st.columns([1, 1, 2])
    
    with col1:
        if st.button("📈 View Charts", key="charts_btn"):
            st.success("Navigate to Charts page to see themed visualizations!")
    
    with col2:
        if st.button("🎨 Design System", key="design_btn"):
            st.info("Explore the design system components and styling!")
    
    # Footer
    st.markdown("---")
    st.markdown("""
    <div style="text-align: center; padding: 2rem; color: #728CA3;">
        <p>Built with ❤️ using Streamlit • FindAI Custom Theme • Anthropic-Inspired Design</p>
    </div>
    """, unsafe_allow_html=True)

if __name__ == "__main__":
    main()
