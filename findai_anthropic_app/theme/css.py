"""
Anthropic-inspired CSS styling for FindAI theme
"""

from .tokens import COLORS, TYPOGRAPHY, SPACING, RADIUS, SHADOWS

def get_anthropic_css():
    """Generate Anthropic-inspired CSS with FindAI branding"""
    
    return f"""
    <style>
    /* Import Segoe UI font */
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');
    
    /* Global Reset and Base Styles */
    .stApp {{
        font-family: {TYPOGRAPHY['font_family']};
        background-color: {COLORS['white']};
        color: {COLORS['dark_blue']};
    }}
    
    /* Hide Streamlit branding */
    #MainMenu {{visibility: hidden;}}
    footer {{visibility: hidden;}}
    header {{visibility: hidden;}}
    
    /* Main container styling */
    .main .block-container {{
        max-width: 1200px;
        padding-top: {SPACING['xl']};
        padding-left: {SPACING['lg']};
        padding-right: {SPACING['lg']};
        padding-bottom: {SPACING['2xl']};
    }}
    
    /* Typography Hierarchy */
    h1 {{
        font-size: {TYPOGRAPHY['font_sizes']['4xl']};
        font-weight: {TYPOGRAPHY['font_weights']['semibold']};
        line-height: {TYPOGRAPHY['line_heights']['tight']};
        color: {COLORS['dark_blue']};
        margin-bottom: {SPACING['lg']};
        margin-top: {SPACING['xl']};
    }}
    
    h2 {{
        font-size: {TYPOGRAPHY['font_sizes']['3xl']};
        font-weight: {TYPOGRAPHY['font_weights']['semibold']};
        line-height: {TYPOGRAPHY['line_heights']['tight']};
        color: {COLORS['dark_blue']};
        margin-bottom: {SPACING['md']};
        margin-top: {SPACING['xl']};
    }}
    
    h3 {{
        font-size: {TYPOGRAPHY['font_sizes']['2xl']};
        font-weight: {TYPOGRAPHY['font_weights']['medium']};
        line-height: {TYPOGRAPHY['line_heights']['normal']};
        color: {COLORS['dark_blue']};
        margin-bottom: {SPACING['md']};
        margin-top: {SPACING['lg']};
    }}
    
    h4 {{
        font-size: {TYPOGRAPHY['font_sizes']['xl']};
        font-weight: {TYPOGRAPHY['font_weights']['medium']};
        line-height: {TYPOGRAPHY['line_heights']['normal']};
        color: {COLORS['dark_blue']};
        margin-bottom: {SPACING['sm']};
    }}
    
    p, .stMarkdown {{
        font-size: {TYPOGRAPHY['font_sizes']['base']};
        line-height: {TYPOGRAPHY['line_heights']['relaxed']};
        color: {COLORS['neutral_700']};
        margin-bottom: {SPACING['md']};
    }}
    
    /* Card Components */
    .anthropic-card {{
        background: {COLORS['white']};
        border: 1px solid {COLORS['neutral_200']};
        border-radius: {RADIUS['lg']};
        padding: {SPACING['xl']};
        margin-bottom: {SPACING['lg']};
        box-shadow: {SHADOWS['sm']};
        transition: all 0.2s ease-in-out;
    }}
    
    .anthropic-card:hover {{
        border-color: {COLORS['neutral_300']};
        box-shadow: {SHADOWS['md']};
    }}
    
    .anthropic-card-header {{
        margin-bottom: {SPACING['lg']};
        padding-bottom: {SPACING['md']};
        border-bottom: 1px solid {COLORS['neutral_100']};
    }}
    
    .anthropic-card-title {{
        font-size: {TYPOGRAPHY['font_sizes']['xl']};
        font-weight: {TYPOGRAPHY['font_weights']['semibold']};
        color: {COLORS['dark_blue']};
        margin: 0;
    }}
    
    .anthropic-card-subtitle {{
        font-size: {TYPOGRAPHY['font_sizes']['sm']};
        color: {COLORS['neutral_600']};
        margin-top: {SPACING['xs']};
    }}
    
    /* Metric Cards */
    .metric-card {{
        background: linear-gradient(135deg, {COLORS['light_blue']}15, {COLORS['white']});
        border: 1px solid {COLORS['light_blue']}30;
        border-radius: {RADIUS['lg']};
        padding: {SPACING['lg']};
        text-align: center;
        transition: all 0.2s ease-in-out;
    }}
    
    .metric-card:hover {{
        transform: translateY(-2px);
        box-shadow: {SHADOWS['lg']};
    }}
    
    .metric-value {{
        font-size: {TYPOGRAPHY['font_sizes']['3xl']};
        font-weight: {TYPOGRAPHY['font_weights']['bold']};
        color: {COLORS['light_blue']};
        margin-bottom: {SPACING['xs']};
    }}
    
    .metric-label {{
        font-size: {TYPOGRAPHY['font_sizes']['sm']};
        color: {COLORS['neutral_600']};
        font-weight: {TYPOGRAPHY['font_weights']['medium']};
    }}
    
    /* Button Styling */
    .stButton > button {{
        background-color: {COLORS['light_blue']};
        color: {COLORS['white']};
        border: none;
        border-radius: {RADIUS['md']};
        padding: {SPACING['sm']} {SPACING['lg']};
        font-size: {TYPOGRAPHY['font_sizes']['base']};
        font-weight: {TYPOGRAPHY['font_weights']['medium']};
        font-family: {TYPOGRAPHY['font_family']};
        transition: all 0.2s ease-in-out;
        box-shadow: {SHADOWS['sm']};
    }}
    
    .stButton > button:hover {{
        background-color: {COLORS['dark_blue']};
        box-shadow: {SHADOWS['md']};
        transform: translateY(-1px);
    }}
    
    .stButton > button:focus {{
        outline: 2px solid {COLORS['light_blue']};
        outline-offset: 2px;
    }}
    
    /* Secondary Button */
    .secondary-button {{
        background-color: {COLORS['white']};
        color: {COLORS['dark_blue']};
        border: 1px solid {COLORS['neutral_300']};
        border-radius: {RADIUS['md']};
        padding: {SPACING['sm']} {SPACING['lg']};
        font-size: {TYPOGRAPHY['font_sizes']['base']};
        font-weight: {TYPOGRAPHY['font_weights']['medium']};
        transition: all 0.2s ease-in-out;
    }}
    
    .secondary-button:hover {{
        background-color: {COLORS['neutral_50']};
        border-color: {COLORS['neutral_400']};
    }}
    
    /* Input Styling */
    .stTextInput > div > div > input,
    .stSelectbox > div > div > select,
    .stTextArea > div > div > textarea {{
        border: 1px solid {COLORS['neutral_300']};
        border-radius: {RADIUS['md']};
        padding: {SPACING['sm']} {SPACING['md']};
        font-family: {TYPOGRAPHY['font_family']};
        font-size: {TYPOGRAPHY['font_sizes']['base']};
        transition: all 0.2s ease-in-out;
    }}
    
    .stTextInput > div > div > input:focus,
    .stSelectbox > div > div > select:focus,
    .stTextArea > div > div > textarea:focus {{
        outline: none;
        border-color: {COLORS['light_blue']};
        box-shadow: 0 0 0 3px {COLORS['light_blue']}20;
    }}
    
    /* Sidebar Styling */
    .css-1d391kg {{
        background-color: {COLORS['neutral_50']};
        border-right: 1px solid {COLORS['neutral_200']};
    }}
    
    .css-1d391kg .stSelectbox > label,
    .css-1d391kg .stTextInput > label {{
        font-weight: {TYPOGRAPHY['font_weights']['medium']};
        color: {COLORS['dark_blue']};
    }}
    
    /* Navigation Links */
    .nav-link {{
        display: block;
        padding: {SPACING['sm']} {SPACING['md']};
        color: {COLORS['neutral_700']};
        text-decoration: none;
        border-radius: {RADIUS['md']};
        margin-bottom: {SPACING['xs']};
        transition: all 0.2s ease-in-out;
        font-weight: {TYPOGRAPHY['font_weights']['medium']};
    }}
    
    .nav-link:hover {{
        background-color: {COLORS['neutral_100']};
        color: {COLORS['dark_blue']};
    }}
    
    .nav-link.active {{
        background-color: {COLORS['light_blue']}15;
        color: {COLORS['light_blue']};
        border-left: 3px solid {COLORS['light_blue']};
    }}
    
    /* Alert/Info Boxes */
    .info-box {{
        background-color: {COLORS['light_blue']}10;
        border: 1px solid {COLORS['light_blue']}30;
        border-radius: {RADIUS['md']};
        padding: {SPACING['md']};
        margin: {SPACING['md']} 0;
    }}
    
    .success-box {{
        background-color: {COLORS['olive_green']}10;
        border: 1px solid {COLORS['olive_green']}30;
        border-radius: {RADIUS['md']};
        padding: {SPACING['md']};
        margin: {SPACING['md']} 0;
    }}
    
    .warning-box {{
        background-color: {COLORS['dark_yellow']}10;
        border: 1px solid {COLORS['dark_yellow']}30;
        border-radius: {RADIUS['md']};
        padding: {SPACING['md']};
        margin: {SPACING['md']} 0;
    }}
    
    /* Code Blocks */
    .stCode {{
        background-color: {COLORS['neutral_50']};
        border: 1px solid {COLORS['neutral_200']};
        border-radius: {RADIUS['md']};
        font-family: 'Monaco', 'Menlo', 'Ubuntu Mono', monospace;
    }}
    
    /* Tables */
    .stDataFrame {{
        border: 1px solid {COLORS['neutral_200']};
        border-radius: {RADIUS['md']};
        overflow: hidden;
    }}
    
    /* Expander */
    .streamlit-expanderHeader {{
        background-color: {COLORS['neutral_50']};
        border: 1px solid {COLORS['neutral_200']};
        border-radius: {RADIUS['md']};
        font-weight: {TYPOGRAPHY['font_weights']['medium']};
    }}
    
    /* Progress Bar */
    .stProgress > div > div > div {{
        background-color: {COLORS['light_blue']};
    }}
    
    /* Tabs */
    .stTabs [data-baseweb="tab-list"] {{
        gap: {SPACING['md']};
    }}
    
    .stTabs [data-baseweb="tab"] {{
        background-color: transparent;
        border-radius: {RADIUS['md']};
        color: {COLORS['neutral_600']};
        font-weight: {TYPOGRAPHY['font_weights']['medium']};
    }}
    
    .stTabs [aria-selected="true"] {{
        background-color: {COLORS['light_blue']}15;
        color: {COLORS['light_blue']};
    }}
    
    /* Chart Container */
    .chart-container {{
        background: {COLORS['white']};
        border: 1px solid {COLORS['neutral_200']};
        border-radius: {RADIUS['lg']};
        padding: {SPACING['lg']};
        margin: {SPACING['lg']} 0;
        box-shadow: {SHADOWS['sm']};
    }}
    
    /* Hero Section */
    .hero-section {{
        text-align: center;
        padding: {SPACING['4xl']} 0;
        background: linear-gradient(135deg, {COLORS['white']} 0%, {COLORS['neutral_50']} 100%);
        border-radius: {RADIUS['xl']};
        margin-bottom: {SPACING['2xl']};
    }}
    
    .hero-title {{
        font-size: {TYPOGRAPHY['font_sizes']['5xl']};
        font-weight: {TYPOGRAPHY['font_weights']['bold']};
        color: {COLORS['dark_blue']};
        margin-bottom: {SPACING['lg']};
    }}
    
    .hero-subtitle {{
        font-size: {TYPOGRAPHY['font_sizes']['xl']};
        color: {COLORS['neutral_600']};
        max-width: 600px;
        margin: 0 auto {SPACING['2xl']};
        line-height: {TYPOGRAPHY['line_heights']['relaxed']};
    }}
    
    /* Responsive Design */
    @media (max-width: 768px) {{
        .main .block-container {{
            padding-left: {SPACING['md']};
            padding-right: {SPACING['md']};
        }}
        
        .hero-title {{
            font-size: {TYPOGRAPHY['font_sizes']['3xl']};
        }}
        
        .hero-subtitle {{
            font-size: {TYPOGRAPHY['font_sizes']['lg']};
        }}
    }}
    </style>
    """
