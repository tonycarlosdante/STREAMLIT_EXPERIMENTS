"""
Configuration settings for the Streamlit Analytics Lab
"""
import os
from typing import Dict, Any

# App Configuration
APP_CONFIG = {
    "title": "Streamlit Analytics Laboratory",
    "page_icon": "📊",
    "layout": "wide",
    "initial_sidebar_state": "expanded"
}

# Chart Configuration
CHART_CONFIG = {
    "plotly_theme": "plotly_white",
    "bokeh_theme": "light_minimal",
    "default_height": 400,
    "default_width": None,
    "color_palette": [
        "#1f77b4", "#ff7f0e", "#2ca02c", "#d62728", "#9467bd",
        "#8c564b", "#e377c2", "#7f7f7f", "#bcbd22", "#17becf"
    ]
}

# Data Configuration
DATA_CONFIG = {
    "max_file_size": 200,  # MB
    "supported_formats": [".csv", ".xlsx", ".json", ".parquet"],
    "sample_data_path": "data/sample_data/",
    "cache_ttl": 3600  # seconds
}

# UI Configuration
UI_CONFIG = {
    "sidebar_width": 300,
    "show_code": False,
    "show_data_preview": True,
    "max_rows_preview": 100,
    "theme": "light"
}

# Export Configuration
EXPORT_CONFIG = {
    "formats": ["png", "html", "pdf", "svg"],
    "dpi": 300,
    "width": 1200,
    "height": 800
}

def get_config(section: str) -> Dict[str, Any]:
    """Get configuration for a specific section"""
    configs = {
        "app": APP_CONFIG,
        "chart": CHART_CONFIG,
        "data": DATA_CONFIG,
        "ui": UI_CONFIG,
        "export": EXPORT_CONFIG
    }
    return configs.get(section, {})
