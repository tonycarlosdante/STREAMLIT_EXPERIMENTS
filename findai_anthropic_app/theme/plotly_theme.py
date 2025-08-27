"""
Plotly theme configuration for FindAI Anthropic-inspired design
"""

import plotly.graph_objects as go
import plotly.io as pio
from .tokens import COLORS, TYPOGRAPHY, CHART_COLORS

def create_findai_plotly_template():
    """Create custom Plotly template with FindAI branding and Anthropic aesthetics"""
    
    template = go.layout.Template(
        layout=go.Layout(
            # Color sequence for traces
            colorway=CHART_COLORS,
            
            # Background colors (white background, Anthropic-style)
            paper_bgcolor=COLORS['white'],
            plot_bgcolor=COLORS['white'],
            
            # Font styling (Segoe UI)
            font=dict(
                family=TYPOGRAPHY['font_family'],
                color=COLORS['dark_blue'],
                size=14
            ),
            
            # Title styling
            title=dict(
                font=dict(
                    family=TYPOGRAPHY['font_family'],
                    color=COLORS['dark_blue'],
                    size=20
                ),
                x=0.02,  # Left-aligned, Anthropic style
                xanchor='left',
                pad=dict(t=20, b=20)
            ),
            
            # Axis styling
            xaxis=dict(
                linecolor=COLORS['neutral_300'],
                gridcolor=COLORS['neutral_200'],
                tickcolor=COLORS['neutral_300'],
                tickfont=dict(
                    family=TYPOGRAPHY['font_family'],
                    color=COLORS['neutral_700'],
                    size=12
                ),
                titlefont=dict(
                    family=TYPOGRAPHY['font_family'],
                    color=COLORS['dark_blue'],
                    size=14
                ),
                showgrid=True,
                gridwidth=1,
                zeroline=False
            ),
            yaxis=dict(
                linecolor=COLORS['neutral_300'],
                gridcolor=COLORS['neutral_200'],
                tickcolor=COLORS['neutral_300'],
                tickfont=dict(
                    family=TYPOGRAPHY['font_family'],
                    color=COLORS['neutral_700'],
                    size=12
                ),
                titlefont=dict(
                    family=TYPOGRAPHY['font_family'],
                    color=COLORS['dark_blue'],
                    size=14
                ),
                showgrid=True,
                gridwidth=1,
                zeroline=False
            ),
            
            # Legend styling
            legend=dict(
                font=dict(
                    family=TYPOGRAPHY['font_family'],
                    color=COLORS['dark_blue'],
                    size=12
                ),
                bgcolor='rgba(255,255,255,0.9)',
                bordercolor=COLORS['neutral_200'],
                borderwidth=1,
                orientation="v",
                x=1.02,
                xanchor="left"
            ),
            
            # Hover label styling
            hoverlabel=dict(
                bgcolor=COLORS['white'],
                bordercolor=COLORS['light_blue'],
                font=dict(
                    family=TYPOGRAPHY['font_family'],
                    color=COLORS['dark_blue'],
                    size=12
                )
            ),
            
            # Margin settings for clean layout
            margin=dict(l=60, r=60, t=80, b=60),
            
            # Annotations styling
            annotations=[]
        ),
        
        # Data styling
        data=dict(
            # Scatter plots
            scatter=[go.Scatter(
                marker=dict(
                    line=dict(width=0),
                    opacity=0.8
                )
            )],
            
            # Bar charts
            bar=[go.Bar(
                marker=dict(
                    line=dict(width=0),
                    opacity=0.8
                )
            )],
            
            # Line charts
            scattergl=[go.Scattergl(
                line=dict(width=2),
                marker=dict(size=6)
            )],
            
            # Heatmaps
            heatmap=[go.Heatmap(
                colorscale=[
                    [0, COLORS['white']],
                    [0.5, COLORS['light_blue']],
                    [1, COLORS['dark_blue']]
                ]
            )]
        )
    )
    
    return template

def setup_plotly_theme():
    """Initialize and register the FindAI Plotly theme"""
    
    # Create and register the template
    findai_template = create_findai_plotly_template()
    pio.templates["findai"] = findai_template
    pio.templates.default = "findai"
    
    print("✅ FindAI Plotly theme initialized")

def get_chart_colors(n_colors=None):
    """Get color sequence for charts"""
    if n_colors is None:
        return CHART_COLORS
    
    colors = []
    for i in range(n_colors):
        colors.append(CHART_COLORS[i % len(CHART_COLORS)])
    
    return colors
