"""
Simple test charts page to verify Plotly functionality
"""

import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go

def main():
    """Simple test charts page"""
    
    st.title("🧪 Test Charts")
    st.write("Simple charts to test Plotly functionality")
    
    # Generate simple test data
    df = pd.DataFrame({
        'x': [1, 2, 3, 4, 5],
        'y': [2, 5, 3, 8, 7],
        'category': ['A', 'B', 'C', 'D', 'E']
    })
    
    st.subheader("Simple Line Chart")
    fig_line = px.line(df, x='x', y='y', title='Test Line Chart')
    st.plotly_chart(fig_line, use_container_width=True)
    
    st.subheader("Simple Bar Chart")
    fig_bar = px.bar(df, x='category', y='y', title='Test Bar Chart')
    st.plotly_chart(fig_bar, use_container_width=True)
    
    st.subheader("Simple Scatter Plot")
    fig_scatter = px.scatter(df, x='x', y='y', title='Test Scatter Plot')
    st.plotly_chart(fig_scatter, use_container_width=True)
    
    st.write("If you can see the charts above, Plotly is working correctly!")

if __name__ == "__main__":
    main()
