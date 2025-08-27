"""
Theme configuration for Streamlit Analytics Laboratory
Centralized color palette and chart themes for Plotly and Bokeh
"""

import plotly.graph_objects as go
import plotly.io as pio
from bokeh.themes import Theme
from bokeh.io import curdoc

# Custom Color Palette
PALETTE = {
    'light_blue': '#0091FF',
    'dark_blue': '#1D2041', 
    'olive_green': '#BFCF48',
    'dark_yellow': '#EAA319',
    'red': '#CF152C',
    'pink': '#ED7FC3',
    'grey': '#728CA3',
    'light_grey': '#C7D1DA',
    'white': '#FFFFFF',
    'black': '#000000'
}

# Color sequence for charts (ordered for good visual distinction)
COLOR_SEQUENCE = [
    PALETTE['light_blue'],
    PALETTE['olive_green'], 
    PALETTE['dark_yellow'],
    PALETTE['pink'],
    PALETTE['red'],
    PALETTE['grey'],
    PALETTE['dark_blue']
]

def create_plotly_template():
    """Create custom Plotly template with brand colors"""
    
    template = go.layout.Template(
        layout=go.Layout(
            # Color sequence for traces
            colorway=COLOR_SEQUENCE,
            
            # Background colors (transparent to blend with Streamlit)
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='rgba(0,0,0,0)',
            
            # Font styling
            font=dict(
                family='Segoe UI, sans-serif',
                color=PALETTE['dark_blue'],
                size=12
            ),
            
            # Title styling
            title=dict(
                font=dict(
                    family='Segoe UI, sans-serif',
                    color=PALETTE['dark_blue'],
                    size=16
                ),
                x=0.5,  # Center title
                xanchor='center'
            ),
            
            # Axis styling
            xaxis=dict(
                linecolor=PALETTE['grey'],
                gridcolor=PALETTE['light_grey'],
                tickcolor=PALETTE['grey'],
                tickfont=dict(
                    family='Segoe UI, sans-serif',
                    color=PALETTE['dark_blue']
                ),
                titlefont=dict(
                    family='Segoe UI, sans-serif',
                    color=PALETTE['dark_blue']
                )
            ),
            yaxis=dict(
                linecolor=PALETTE['grey'],
                gridcolor=PALETTE['light_grey'],
                tickcolor=PALETTE['grey'],
                tickfont=dict(
                    family='Segoe UI, sans-serif',
                    color=PALETTE['dark_blue']
                ),
                titlefont=dict(
                    family='Segoe UI, sans-serif',
                    color=PALETTE['dark_blue']
                )
            ),
            
            # Legend styling
            legend=dict(
                font=dict(
                    family='Segoe UI, sans-serif',
                    color=PALETTE['dark_blue']
                ),
                bgcolor='rgba(255,255,255,0.8)',
                bordercolor=PALETTE['light_grey'],
                borderwidth=1
            ),
            
            # Hover label styling
            hoverlabel=dict(
                bgcolor=PALETTE['white'],
                bordercolor=PALETTE['light_blue'],
                font=dict(
                    family='Segoe UI, sans-serif',
                    color=PALETTE['dark_blue']
                )
            )
        )
    )
    
    return template

def create_bokeh_theme():
    """Create custom Bokeh theme with brand colors"""
    
    theme_json = {
        "attrs": {
            "Figure": {
                "background_fill_alpha": 0.0,
                "border_fill_alpha": 0.0,
                "outline_line_color": None
            },
            "Axis": {
                "major_label_text_font": "Segoe UI",
                "major_label_text_font_size": "10pt",
                "major_label_text_color": PALETTE['dark_blue'],
                "axis_label_text_font": "Segoe UI",
                "axis_label_text_font_size": "12pt",
                "axis_label_text_color": PALETTE['dark_blue'],
                "axis_line_color": PALETTE['grey'],
                "major_tick_line_color": PALETTE['grey'],
                "minor_tick_line_color": PALETTE['light_grey']
            },
            "Grid": {
                "grid_line_color": PALETTE['light_grey'],
                "grid_line_alpha": 0.8
            },
            "Title": {
                "text_font": "Segoe UI",
                "text_font_size": "14pt",
                "text_color": PALETTE['dark_blue']
            },
            "Legend": {
                "label_text_font": "Segoe UI",
                "label_text_font_size": "10pt",
                "label_text_color": PALETTE['dark_blue'],
                "background_fill_alpha": 0.8,
                "background_fill_color": PALETTE['white'],
                "border_line_color": PALETTE['light_grey']
            }
        }
    }
    
    return Theme(json=theme_json)

def setup_themes():
    """Initialize and register custom themes for Plotly and Bokeh"""
    
    # Setup Plotly theme
    plotly_template = create_plotly_template()
    pio.templates["brand"] = plotly_template
    pio.templates.default = "brand"
    
    # Setup Bokeh theme
    bokeh_theme = create_bokeh_theme()
    curdoc().theme = bokeh_theme
    
    print("✅ Custom themes initialized for Plotly and Bokeh")

def get_color(color_name):
    """Get a specific color from the palette"""
    return PALETTE.get(color_name, PALETTE['light_blue'])

def get_color_sequence(n_colors=None):
    """Get color sequence for charts"""
    if n_colors is None:
        return COLOR_SEQUENCE
    
    # Cycle through colors if more colors needed than available
    colors = []
    for i in range(n_colors):
        colors.append(COLOR_SEQUENCE[i % len(COLOR_SEQUENCE)])
    
    return colors
