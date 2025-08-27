"""
Design tokens for FindAI Anthropic-inspired theme
"""

# Color Palette
COLORS = {
    'light_blue': '#0091FF',
    'dark_blue': '#1D2041', 
    'olive_green': '#BFCF48',
    'dark_yellow': '#EAA319',
    'red': '#CF152C',
    'pink': '#ED7FC3',
    'grey': '#728CA3',
    'light_grey': '#C7D1DA',
    'white': '#FFFFFF',
    'black': '#000000',
    
    # Additional neutral shades for Anthropic-style UI
    'neutral_50': '#F8F9FA',
    'neutral_100': '#F1F3F4',
    'neutral_200': '#E8EAED',
    'neutral_300': '#DADCE0',
    'neutral_400': '#BDC1C6',
    'neutral_500': '#9AA0A6',
    'neutral_600': '#80868B',
    'neutral_700': '#5F6368',
    'neutral_800': '#3C4043',
    'neutral_900': '#202124',
}

# Typography Scale (Anthropic-inspired)
TYPOGRAPHY = {
    'font_family': '"Segoe UI", -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif',
    'font_sizes': {
        'xs': '0.75rem',    # 12px
        'sm': '0.875rem',   # 14px
        'base': '1rem',     # 16px
        'lg': '1.125rem',   # 18px
        'xl': '1.25rem',    # 20px
        '2xl': '1.5rem',    # 24px
        '3xl': '1.875rem',  # 30px
        '4xl': '2.25rem',   # 36px
        '5xl': '3rem',      # 48px
    },
    'line_heights': {
        'tight': '1.25',
        'normal': '1.5',
        'relaxed': '1.75',
    },
    'font_weights': {
        'normal': '400',
        'medium': '500',
        'semibold': '600',
        'bold': '700',
    }
}

# Spacing Scale (Anthropic-inspired generous spacing)
SPACING = {
    'xs': '0.25rem',   # 4px
    'sm': '0.5rem',    # 8px
    'md': '1rem',      # 16px
    'lg': '1.5rem',    # 24px
    'xl': '2rem',      # 32px
    '2xl': '3rem',     # 48px
    '3xl': '4rem',     # 64px
    '4xl': '6rem',     # 96px
}

# Border Radius
RADIUS = {
    'none': '0',
    'sm': '0.25rem',   # 4px
    'md': '0.5rem',    # 8px
    'lg': '0.75rem',   # 12px
    'xl': '1rem',      # 16px
    'full': '9999px',
}

# Shadows (subtle, Anthropic-style)
SHADOWS = {
    'none': 'none',
    'sm': '0 1px 2px 0 rgba(0, 0, 0, 0.05)',
    'md': '0 4px 6px -1px rgba(0, 0, 0, 0.1), 0 2px 4px -1px rgba(0, 0, 0, 0.06)',
    'lg': '0 10px 15px -3px rgba(0, 0, 0, 0.1), 0 4px 6px -2px rgba(0, 0, 0, 0.05)',
}

# Chart Color Sequence
CHART_COLORS = [
    COLORS['light_blue'],
    COLORS['olive_green'], 
    COLORS['dark_yellow'],
    COLORS['pink'],
    COLORS['red'],
    COLORS['grey'],
    COLORS['dark_blue']
]

def get_color(color_name):
    """Get a color from the palette"""
    return COLORS.get(color_name, COLORS['light_blue'])

def get_chart_colors(n_colors=None):
    """Get color sequence for charts"""
    if n_colors is None:
        return CHART_COLORS
    
    colors = []
    for i in range(n_colors):
        colors.append(CHART_COLORS[i % len(CHART_COLORS)])
    
    return colors
