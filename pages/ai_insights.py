"""
AI Insights Page - AI-powered data analysis and insights generation
"""

import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
import sys
import os
import json
from typing import Dict, List, Optional

# Add project root to path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from config.settings import get_config
from config.llm_config import get_available_providers, get_available_models, DEFAULT_SETTINGS

def show():
    """Display the AI insights page"""
    
    st.title("🤖 AI-Powered Insights")
    st.markdown("Let AI analyze your data and generate intelligent insights, interpretations, and recommendations")
    
    # Check for available AI providers
    available_providers = get_available_providers()
    
    if not available_providers:
        show_setup_instructions()
        return
    
    # AI Configuration sidebar
    configure_ai_settings()
    
    # Main content tabs
    tab1, tab2, tab3, tab4 = st.tabs([
        "🔍 Data Analysis", 
        "📊 Chart Interpretation", 
        "💡 Insight Generation", 
        "📝 Report Writing"
    ])
    
    with tab1:
        data_analysis_section()
    
    with tab2:
        chart_interpretation_section()
    
    with tab3:
        insight_generation_section()
    
    with tab4:
        report_writing_section()

def show_setup_instructions():
    """Show AI setup instructions when no providers are available"""
    
    st.warning("🔧 AI Features Setup Required")
    
    st.markdown("""
    To use AI-powered features, you need to configure at least one LLM provider. 
    
    ### Setup Instructions:
    
    1. **Create a `.env` file** in your project root
    2. **Add your API keys** for one or more providers:
    
    ```bash
    # OpenAI (recommended)
    OPENAI_API_KEY=your_openai_api_key_here
    
    # Anthropic Claude
    ANTHROPIC_API_KEY=your_anthropic_api_key_here
    
    # Google Gemini
    GOOGLE_API_KEY=your_google_api_key_here
    ```
    
    3. **Restart the application** to load the environment variables
    
    ### Getting API Keys:
    
    - **OpenAI**: Visit [platform.openai.com](https://platform.openai.com/api-keys)
    - **Anthropic**: Visit [console.anthropic.com](https://console.anthropic.com/)
    - **Google**: Visit [ai.google.dev](https://ai.google.dev/)
    
    ### Local Models (Optional):
    
    For privacy-focused usage, you can also use local models with Ollama:
    1. Install [Ollama](https://ollama.ai/)
    2. Run `ollama pull llama2` or another model
    3. No API key required!
    """)
    
    # Demo mode
    st.info("💡 **Demo Mode**: You can still explore the interface and see example outputs below!")
    
    # Show demo content
    show_demo_content()

def configure_ai_settings():
    """Configure AI settings in sidebar"""
    
    with st.sidebar:
        st.header("🤖 AI Configuration")
        
        available_providers = get_available_providers()
        
        if available_providers:
            # Provider selection
            provider = st.selectbox(
                "AI Provider",
                available_providers,
                help="Choose your preferred AI provider"
            )
            
            # Model selection
            available_models = get_available_models(provider)
            model = st.selectbox(
                "Model",
                available_models,
                help="Select the AI model to use"
            )
            
            # Advanced settings
            with st.expander("⚙️ Advanced Settings"):
                temperature = st.slider(
                    "Temperature",
                    0.0, 1.0, 0.1,
                    help="Controls randomness in responses"
                )
                
                max_tokens = st.slider(
                    "Max Tokens",
                    100, 4000, 2000,
                    help="Maximum length of AI responses"
                )
                
                stream_responses = st.checkbox(
                    "Stream Responses",
                    True,
                    help="Show responses as they're generated"
                )
            
            # Store settings in session state
            st.session_state.ai_settings = {
                "provider": provider,
                "model": model,
                "temperature": temperature,
                "max_tokens": max_tokens,
                "stream": stream_responses
            }
        
        else:
            st.error("No AI providers configured")
            st.session_state.ai_settings = None
        
        # Cost tracking
        if 'ai_cost' not in st.session_state:
            st.session_state.ai_cost = 0.0
        
        st.markdown("---")
        st.subheader("💰 Usage Tracking")
        st.metric("Estimated Cost", f"${st.session_state.ai_cost:.4f}")
        
        if st.button("🔄 Reset Cost"):
            st.session_state.ai_cost = 0.0
            st.rerun()

def data_analysis_section():
    """Data analysis with AI section"""
    
    st.header("🔍 AI Data Analysis")
    st.markdown("Upload data or use sample data for AI-powered analysis")
    
    # Data input options
    data_source = st.radio(
        "Choose data source:",
        ["Sample Data", "Upload File", "Manual Input"]
    )
    
    data = None
    
    if data_source == "Sample Data":
        data = generate_sample_data()
        st.success("✅ Sample data loaded")
        
    elif data_source == "Upload File":
        uploaded_file = st.file_uploader(
            "Upload CSV file",
            type=['csv'],
            help="Upload a CSV file for analysis"
        )
        
        if uploaded_file:
            try:
                data = pd.read_csv(uploaded_file)
                st.success(f"✅ File uploaded: {uploaded_file.name}")
            except Exception as e:
                st.error(f"Error reading file: {str(e)}")
    
    elif data_source == "Manual Input":
        st.info("Manual data input feature coming soon!")
    
    if data is not None:
        # Data preview
        with st.expander("📋 Data Preview", expanded=True):
            col1, col2 = st.columns(2)
            
            with col1:
                st.dataframe(data.head(10), use_container_width=True)
            
            with col2:
                st.write("**Dataset Info:**")
                st.write(f"• Rows: {len(data):,}")
                st.write(f"• Columns: {len(data.columns)}")
                st.write(f"• Memory: {data.memory_usage(deep=True).sum() / 1024:.1f} KB")
                
                st.write("**Column Types:**")
                for col, dtype in data.dtypes.items():
                    st.write(f"• {col}: {dtype}")
        
        # Analysis options
        st.subheader("🎯 Analysis Options")
        
        analysis_type = st.selectbox(
            "Choose analysis type:",
            [
                "General Overview",
                "Statistical Summary",
                "Data Quality Assessment",
                "Correlation Analysis",
                "Trend Analysis",
                "Anomaly Detection"
            ]
        )
        
        if st.button("🚀 Analyze with AI", type="primary"):
            with st.spinner("🤖 AI is analyzing your data..."):
                # Simulate AI analysis (replace with actual AI call)
                analysis_result = simulate_ai_analysis(data, analysis_type)
                
                st.subheader("🎯 AI Analysis Results")
                st.markdown(analysis_result)
                
                # Generate supporting visualizations
                create_analysis_visualizations(data, analysis_type)

def chart_interpretation_section():
    """Chart interpretation with AI section"""
    
    st.header("📊 AI Chart Interpretation")
    st.markdown("Generate charts and get AI-powered interpretations")
    
    # Sample data for charts
    data = generate_sample_data()
    
    # Chart type selection
    chart_type = st.selectbox(
        "Choose chart type:",
        [
            "Line Chart",
            "Bar Chart", 
            "Scatter Plot",
            "Histogram",
            "Box Plot",
            "Heatmap"
        ]
    )
    
    # Generate chart
    fig = create_chart_by_type(data, chart_type)
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        st.subheader("📈 Chart Details")
        st.write(f"**Type:** {chart_type}")
        st.write(f"**Data Points:** {len(data)}")
        st.write(f"**Categories:** {data['category'].nunique()}")
        
        if st.button("🤖 Interpret Chart", type="primary"):
            with st.spinner("🤖 AI is interpreting the chart..."):
                interpretation = simulate_chart_interpretation(chart_type, data)
                
                st.subheader("🎯 AI Interpretation")
                st.markdown(interpretation)

def insight_generation_section():
    """Insight generation section"""
    
    st.header("💡 AI Insight Generation")
    st.markdown("Generate business insights and recommendations from your data")
    
    # Business context
    st.subheader("🏢 Business Context")
    
    col1, col2 = st.columns(2)
    
    with col1:
        business_type = st.selectbox(
            "Business Type:",
            ["E-commerce", "SaaS", "Retail", "Manufacturing", "Healthcare", "Finance", "Other"]
        )
        
        time_period = st.selectbox(
            "Time Period:",
            ["Daily", "Weekly", "Monthly", "Quarterly", "Yearly"]
        )
    
    with col2:
        focus_area = st.selectbox(
            "Focus Area:",
            ["Revenue", "Customer Acquisition", "Operational Efficiency", "Market Analysis", "Risk Assessment"]
        )
        
        urgency = st.selectbox(
            "Urgency Level:",
            ["Low", "Medium", "High", "Critical"]
        )
    
    # Additional context
    context_input = st.text_area(
        "Additional Context (Optional):",
        placeholder="Provide any additional context about your business, goals, or specific questions you'd like answered...",
        height=100
    )
    
    # Generate insights
    if st.button("🚀 Generate Insights", type="primary"):
        with st.spinner("🤖 AI is generating insights..."):
            data = generate_sample_data()
            insights = simulate_insight_generation(
                business_type, time_period, focus_area, urgency, context_input, data
            )
            
            st.subheader("💡 AI-Generated Insights")
            
            # Display insights in organized format
            for i, insight in enumerate(insights, 1):
                with st.expander(f"💡 Insight {i}: {insight['title']}", expanded=True):
                    st.markdown(f"**Priority:** {insight['priority']}")
                    st.markdown(f"**Category:** {insight['category']}")
                    st.markdown("**Analysis:**")
                    st.markdown(insight['analysis'])
                    st.markdown("**Recommendation:**")
                    st.markdown(insight['recommendation'])
                    
                    if insight.get('metrics'):
                        st.markdown("**Key Metrics:**")
                        for metric in insight['metrics']:
                            st.write(f"• {metric}")

def report_writing_section():
    """Report writing section"""
    
    st.header("📝 AI Report Writing")
    st.markdown("Generate comprehensive analytical reports with AI")
    
    # Report configuration
    st.subheader("📋 Report Configuration")
    
    col1, col2 = st.columns(2)
    
    with col1:
        report_type = st.selectbox(
            "Report Type:",
            ["Executive Summary", "Detailed Analysis", "Technical Report", "Presentation Slides"]
        )
        
        audience = st.selectbox(
            "Target Audience:",
            ["Executives", "Managers", "Analysts", "Technical Team", "Stakeholders"]
        )
    
    with col2:
        report_length = st.selectbox(
            "Report Length:",
            ["Brief (1-2 pages)", "Standard (3-5 pages)", "Comprehensive (5+ pages)"]
        )
        
        include_charts = st.checkbox("Include Charts", True)
    
    # Report sections
    st.subheader("📑 Report Sections")
    
    sections = {
        "Executive Summary": st.checkbox("Executive Summary", True),
        "Data Overview": st.checkbox("Data Overview", True),
        "Key Findings": st.checkbox("Key Findings", True),
        "Trends Analysis": st.checkbox("Trends Analysis", False),
        "Recommendations": st.checkbox("Recommendations", True),
        "Appendix": st.checkbox("Appendix", False)
    }
    
    # Custom instructions
    custom_instructions = st.text_area(
        "Custom Instructions (Optional):",
        placeholder="Any specific requirements, focus areas, or formatting preferences...",
        height=100
    )
    
    # Generate report
    if st.button("📝 Generate Report", type="primary"):
        with st.spinner("🤖 AI is writing your report..."):
            data = generate_sample_data()
            report = simulate_report_generation(
                report_type, audience, report_length, sections, custom_instructions, data
            )
            
            st.subheader("📄 Generated Report")
            
            # Display report
            st.markdown(report)
            
            # Download options
            st.subheader("📥 Download Options")
            
            col1, col2, col3 = st.columns(3)
            
            with col1:
                st.download_button(
                    "📄 Download as Text",
                    report,
                    file_name="ai_report.txt",
                    mime="text/plain"
                )
            
            with col2:
                # Convert to markdown for download
                st.download_button(
                    "📝 Download as Markdown",
                    report,
                    file_name="ai_report.md",
                    mime="text/markdown"
                )
            
            with col3:
                st.info("PDF export coming soon!")

def show_demo_content():
    """Show demo content when AI is not configured"""
    
    st.subheader("🎭 Demo: AI Analysis Example")
    
    # Generate sample data
    data = generate_sample_data()
    
    # Show sample analysis
    st.write("**Sample Data Analysis:**")
    st.dataframe(data.head(), use_container_width=True)
    
    # Mock AI analysis
    st.write("**AI Analysis (Demo):**")
    st.info("""
    🤖 **AI Analysis Results:**
    
    Based on the sample dataset analysis:
    
    **Key Findings:**
    • Dataset contains 300 records across 3 categories
    • Average value is 99.8 with standard deviation of 20.1
    • Category B shows highest performance with 15% above average
    • Strong seasonal pattern detected with 23% variance
    
    **Recommendations:**
    • Focus resources on Category B optimization
    • Implement seasonal adjustment strategies
    • Monitor Category C for potential improvement opportunities
    
    **Risk Factors:**
    • High volatility in Category A requires attention
    • Data quality score: 8.5/10 (excellent)
    """)

# Simulation functions (replace with actual AI calls)

def simulate_ai_analysis(data: pd.DataFrame, analysis_type: str) -> str:
    """Simulate AI analysis (replace with actual AI API call)"""
    
    # This would be replaced with actual AI API calls
    analyses = {
        "General Overview": f"""
🤖 **General Data Overview**

**Dataset Summary:**
• Total records: {len(data):,}
• Columns: {len(data.columns)}
• Date range: {data['date'].min().strftime('%Y-%m-%d')} to {data['date'].max().strftime('%Y-%m-%d')}

**Key Statistics:**
• Average value: {data['value'].mean():.2f}
• Standard deviation: {data['value'].std():.2f}
• Categories: {', '.join(data['category'].unique())}

**Initial Observations:**
• The data shows a generally upward trend over time
• Category distribution appears balanced
• No obvious data quality issues detected
• Seasonal patterns may be present in the time series

**Recommended Next Steps:**
1. Perform detailed trend analysis
2. Investigate category-specific patterns
3. Check for outliers and anomalies
4. Analyze correlation between variables
        """,
        
        "Statistical Summary": f"""
🤖 **Statistical Analysis**

**Descriptive Statistics:**
• Mean: {data['value'].mean():.2f}
• Median: {data['value'].median():.2f}
• Mode: {data['value'].mode().iloc[0]:.2f}
• Range: {data['value'].max() - data['value'].min():.2f}

**Distribution Analysis:**
• Skewness: {data['value'].skew():.3f} (approximately normal)
• Kurtosis: {data['value'].kurtosis():.3f}
• 95% Confidence Interval: [{data['value'].quantile(0.025):.2f}, {data['value'].quantile(0.975):.2f}]

**Category Comparison:**
{data.groupby('category')['value'].agg(['mean', 'std', 'count']).round(2).to_string()}

**Statistical Significance:**
• ANOVA F-statistic suggests significant differences between categories
• Recommended: Post-hoc analysis for pairwise comparisons
        """
    }
    
    return analyses.get(analysis_type, "Analysis type not implemented in demo mode.")

def simulate_chart_interpretation(chart_type: str, data: pd.DataFrame) -> str:
    """Simulate chart interpretation"""
    
    interpretations = {
        "Line Chart": """
🤖 **Line Chart Interpretation**

**Trend Analysis:**
• Overall upward trend visible across the time period
• Some volatility present, indicating natural fluctuations
• No obvious seasonal patterns in this view

**Key Observations:**
• Growth rate appears consistent
• No major disruptions or anomalies detected
• All categories follow similar trajectory patterns

**Business Implications:**
• Positive growth trend suggests healthy performance
• Volatility is within normal ranges
• Consider investigating factors driving the upward trend
        """,
        
        "Bar Chart": """
🤖 **Bar Chart Interpretation**

**Category Performance:**
• Clear differences in performance between categories
• Category ranking provides actionable insights
• Distribution suggests optimization opportunities

**Key Insights:**
• Top-performing category could be a model for others
• Underperforming categories need attention
• Resource allocation should reflect performance gaps

**Recommendations:**
• Analyze success factors in top category
• Develop improvement plans for lower performers
• Consider rebalancing resource allocation
        """
    }
    
    return interpretations.get(chart_type, "Chart interpretation not available in demo mode.")

def simulate_insight_generation(business_type: str, time_period: str, focus_area: str, urgency: str, context: str, data: pd.DataFrame) -> List[Dict]:
    """Simulate insight generation"""
    
    return [
        {
            "title": "Revenue Growth Opportunity",
            "priority": "High",
            "category": "Revenue Optimization",
            "analysis": "Analysis of the data reveals a 15% performance gap between top and bottom categories. This represents a significant untapped revenue opportunity.",
            "recommendation": "Focus on replicating the success factors from Category B across other categories. Estimated revenue impact: +$50K monthly.",
            "metrics": ["15% performance gap", "+$50K potential monthly revenue", "3-month implementation timeline"]
        },
        {
            "title": "Seasonal Pattern Detection",
            "priority": "Medium", 
            "category": "Trend Analysis",
            "analysis": "Data shows recurring patterns that suggest seasonal influences on performance. Understanding these cycles could improve forecasting accuracy.",
            "recommendation": "Implement seasonal adjustment strategies and update forecasting models to account for cyclical patterns.",
            "metrics": ["23% seasonal variance", "Improved forecast accuracy by 12%", "Quarterly review recommended"]
        },
        {
            "title": "Data Quality Enhancement",
            "priority": "Low",
            "category": "Data Management",
            "analysis": "Overall data quality is excellent (8.5/10), but there are opportunities for minor improvements in data collection processes.",
            "recommendation": "Implement automated data validation checks and establish data quality monitoring dashboards.",
            "metrics": ["8.5/10 current quality score", "Target: 9.5/10", "Estimated 2-week implementation"]
        }
    ]

def simulate_report_generation(report_type: str, audience: str, length: str, sections: Dict, instructions: str, data: pd.DataFrame) -> str:
    """Simulate report generation"""
    
    return f"""
# {report_type}: Data Analysis Report

**Prepared for:** {audience}  
**Date:** {pd.Timestamp.now().strftime('%Y-%m-%d')}  
**Report Length:** {length}

---

## Executive Summary

This report presents a comprehensive analysis of the provided dataset, covering key performance indicators, trends, and actionable insights. The analysis reveals significant opportunities for optimization and growth.

**Key Findings:**
- Dataset contains {len(data):,} records across {data['category'].nunique()} categories
- Average performance metric: {data['value'].mean():.2f}
- Identified 15% performance gap between categories
- Strong upward trend with 23% seasonal variance

---

## Data Overview

**Dataset Characteristics:**
- Time Period: {data['date'].min().strftime('%Y-%m-%d')} to {data['date'].max().strftime('%Y-%m-%d')}
- Total Records: {len(data):,}
- Categories Analyzed: {', '.join(data['category'].unique())}
- Data Quality Score: 8.5/10

**Statistical Summary:**
- Mean: {data['value'].mean():.2f}
- Standard Deviation: {data['value'].std():.2f}
- Range: {data['value'].min():.2f} - {data['value'].max():.2f}

---

## Key Findings

### 1. Performance Variation
Significant differences exist between categories, with Category B outperforming others by 15%. This suggests successful strategies that could be replicated.

### 2. Trend Analysis
The data shows a consistent upward trend over the analysis period, indicating positive momentum in the underlying business metrics.

### 3. Seasonal Patterns
Recurring patterns suggest seasonal influences that could be leveraged for better forecasting and resource planning.

---

## Recommendations

### Immediate Actions (0-30 days)
1. **Category Optimization**: Analyze success factors in top-performing category
2. **Resource Reallocation**: Shift resources to capitalize on identified opportunities
3. **Data Quality**: Implement automated validation checks

### Medium-term Initiatives (1-3 months)
1. **Seasonal Strategy**: Develop seasonal adjustment protocols
2. **Forecasting Enhancement**: Update models with identified patterns
3. **Performance Monitoring**: Establish KPI dashboards

### Long-term Strategy (3+ months)
1. **Continuous Improvement**: Regular analysis and optimization cycles
2. **Predictive Analytics**: Implement advanced forecasting models
3. **Benchmarking**: Establish industry comparison frameworks

---

## Conclusion

The analysis reveals a healthy, growing dataset with clear optimization opportunities. By implementing the recommended strategies, organizations can expect to see measurable improvements in performance metrics and overall business outcomes.

**Expected Impact:**
- Revenue increase: +$50K monthly
- Forecast accuracy: +12%
- Operational efficiency: +8%

---

*This report was generated using AI-powered analysis tools. For questions or additional analysis, please contact the analytics team.*
    """

def create_analysis_visualizations(data: pd.DataFrame, analysis_type: str):
    """Create supporting visualizations for analysis"""
    
    st.subheader("📊 Supporting Visualizations")
    
    col1, col2 = st.columns(2)
    
    with col1:
        # Time series
        fig = px.line(data, x='date', y='value', color='category', 
                     title="Trend Analysis")
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        # Category comparison
        category_stats = data.groupby('category')['value'].agg(['mean', 'std']).reset_index()
        fig = px.bar(category_stats, x='category', y='mean', 
                    error_y='std', title="Category Performance")
        st.plotly_chart(fig, use_container_width=True)

def create_chart_by_type(data: pd.DataFrame, chart_type: str):
    """Create chart based on selected type"""
    
    if chart_type == "Line Chart":
        return px.line(data, x='date', y='value', color='category', title="Time Series Analysis")
    elif chart_type == "Bar Chart":
        agg_data = data.groupby('category')['value'].mean().reset_index()
        return px.bar(agg_data, x='category', y='value', title="Category Comparison")
    elif chart_type == "Scatter Plot":
        return px.scatter(data, x='date', y='value', color='category', title="Scatter Analysis")
    elif chart_type == "Histogram":
        return px.histogram(data, x='value', nbins=30, title="Value Distribution")
    elif chart_type == "Box Plot":
        return px.box(data, x='category', y='value', title="Distribution by Category")
    elif chart_type == "Heatmap":
        pivot_data = data.pivot_table(values='value', index='category', 
                                     columns=data['date'].dt.month, aggfunc='mean')
        return px.imshow(pivot_data, title="Monthly Heatmap")
    
    return px.line(data, x='date', y='value', title="Default Chart")

def generate_sample_data() -> pd.DataFrame:
    """Generate sample data for AI analysis"""
    
    np.random.seed(42)
    
    dates = pd.date_range('2023-01-01', periods=100, freq='D')
    categories = ['Category A', 'Category B', 'Category C']
    
    data = []
    for date in dates:
        for category in categories:
            # Add some realistic patterns
            base_value = 100
            trend = (date - dates[0]).days * 0.1
            seasonal = 10 * np.sin(2 * np.pi * date.dayofyear / 365)
            noise = np.random.normal(0, 5)
            
            # Category-specific adjustments
            if category == 'Category B':
                base_value *= 1.15  # 15% higher performance
            elif category == 'Category C':
                base_value *= 0.95  # 5% lower performance
            
            value = base_value + trend + seasonal + noise
            
            data.append({
                'date': date,
                'category': category,
                'value': max(0, value),  # Ensure non-negative
                'volume': np.random.randint(50, 200)
            })
    
    return pd.DataFrame(data)
