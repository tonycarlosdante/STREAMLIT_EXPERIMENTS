"""
Utility functions for the Streamlit Analytics Laboratory
"""

import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from typing import Dict, List, Optional, Any, Tuple
import json
import io
import base64
from datetime import datetime, timedelta

def format_number(value: float, format_type: str = "auto") -> str:
    """Format numbers for display"""
    
    if pd.isna(value):
        return "N/A"
    
    if format_type == "currency":
        return f"${value:,.2f}"
    elif format_type == "percentage":
        return f"{value:.1%}"
    elif format_type == "integer":
        return f"{int(value):,}"
    elif format_type == "decimal":
        return f"{value:.2f}"
    elif format_type == "auto":
        if abs(value) >= 1000000:
            return f"{value/1000000:.1f}M"
        elif abs(value) >= 1000:
            return f"{value/1000:.1f}K"
        else:
            return f"{value:.2f}"
    else:
        return str(value)

def create_download_link(data: Any, filename: str, file_type: str = "csv") -> str:
    """Create a download link for data"""
    
    if file_type == "csv" and isinstance(data, pd.DataFrame):
        csv = data.to_csv(index=False)
        b64 = base64.b64encode(csv.encode()).decode()
        href = f'<a href="data:file/csv;base64,{b64}" download="{filename}">Download {filename}</a>'
    elif file_type == "json":
        if isinstance(data, pd.DataFrame):
            json_str = data.to_json(orient='records', indent=2)
        else:
            json_str = json.dumps(data, indent=2)
        b64 = base64.b64encode(json_str.encode()).decode()
        href = f'<a href="data:file/json;base64,{b64}" download="{filename}">Download {filename}</a>'
    else:
        href = "Download not available"
    
    return href

def validate_data(data: pd.DataFrame) -> Dict[str, Any]:
    """Validate data quality and return assessment"""
    
    assessment = {
        "total_rows": len(data),
        "total_columns": len(data.columns),
        "missing_values": data.isnull().sum().sum(),
        "duplicate_rows": data.duplicated().sum(),
        "data_types": data.dtypes.to_dict(),
        "memory_usage": data.memory_usage(deep=True).sum(),
        "quality_score": 0.0,
        "issues": []
    }
    
    # Calculate quality score
    score = 10.0
    
    # Deduct for missing values
    missing_percentage = (assessment["missing_values"] / (len(data) * len(data.columns))) * 100
    if missing_percentage > 0:
        score -= min(missing_percentage / 10, 3.0)
        assessment["issues"].append(f"Missing values: {missing_percentage:.1f}%")
    
    # Deduct for duplicates
    duplicate_percentage = (assessment["duplicate_rows"] / len(data)) * 100
    if duplicate_percentage > 0:
        score -= min(duplicate_percentage / 10, 2.0)
        assessment["issues"].append(f"Duplicate rows: {duplicate_percentage:.1f}%")
    
    # Check for data type consistency
    for col in data.columns:
        if data[col].dtype == 'object':
            # Check if numeric data is stored as string
            try:
                pd.to_numeric(data[col], errors='raise')
                assessment["issues"].append(f"Column '{col}' contains numeric data stored as text")
                score -= 0.5
            except:
                pass
    
    assessment["quality_score"] = max(0.0, score)
    
    return assessment

def generate_color_palette(n_colors: int, palette_type: str = "default") -> List[str]:
    """Generate color palette for visualizations"""
    
    palettes = {
        "default": px.colors.qualitative.Plotly,
        "viridis": px.colors.sequential.Viridis,
        "plasma": px.colors.sequential.Plasma,
        "blues": px.colors.sequential.Blues,
        "reds": px.colors.sequential.Reds,
        "greens": px.colors.sequential.Greens,
        "pastel": px.colors.qualitative.Pastel,
        "dark": px.colors.qualitative.Dark24
    }
    
    base_palette = palettes.get(palette_type, palettes["default"])
    
    if n_colors <= len(base_palette):
        return base_palette[:n_colors]
    else:
        # Repeat colors if needed
        repeated_palette = []
        for i in range(n_colors):
            repeated_palette.append(base_palette[i % len(base_palette)])
        return repeated_palette

def calculate_statistics(data: pd.Series) -> Dict[str, float]:
    """Calculate comprehensive statistics for a data series"""
    
    stats = {
        "count": len(data),
        "mean": data.mean(),
        "median": data.median(),
        "std": data.std(),
        "min": data.min(),
        "max": data.max(),
        "q25": data.quantile(0.25),
        "q75": data.quantile(0.75),
        "skewness": data.skew(),
        "kurtosis": data.kurtosis(),
        "missing": data.isnull().sum(),
        "unique": data.nunique()
    }
    
    # Calculate additional metrics
    stats["range"] = stats["max"] - stats["min"]
    stats["iqr"] = stats["q75"] - stats["q25"]
    stats["cv"] = stats["std"] / stats["mean"] if stats["mean"] != 0 else 0
    stats["missing_pct"] = (stats["missing"] / stats["count"]) * 100
    
    return stats

def detect_outliers(data: pd.Series, method: str = "iqr") -> Tuple[pd.Series, Dict[str, Any]]:
    """Detect outliers in data using specified method"""
    
    if method == "iqr":
        Q1 = data.quantile(0.25)
        Q3 = data.quantile(0.75)
        IQR = Q3 - Q1
        lower_bound = Q1 - 1.5 * IQR
        upper_bound = Q3 + 1.5 * IQR
        outliers = (data < lower_bound) | (data > upper_bound)
        
        info = {
            "method": "IQR",
            "lower_bound": lower_bound,
            "upper_bound": upper_bound,
            "outlier_count": outliers.sum(),
            "outlier_percentage": (outliers.sum() / len(data)) * 100
        }
    
    elif method == "zscore":
        z_scores = np.abs((data - data.mean()) / data.std())
        outliers = z_scores > 3
        
        info = {
            "method": "Z-Score",
            "threshold": 3,
            "outlier_count": outliers.sum(),
            "outlier_percentage": (outliers.sum() / len(data)) * 100
        }
    
    else:
        outliers = pd.Series([False] * len(data), index=data.index)
        info = {"method": "none", "outlier_count": 0, "outlier_percentage": 0}
    
    return outliers, info

def create_summary_table(data: pd.DataFrame) -> pd.DataFrame:
    """Create a summary table for the dataset"""
    
    summary_data = []
    
    for column in data.columns:
        col_data = data[column]
        
        if pd.api.types.is_numeric_dtype(col_data):
            stats = calculate_statistics(col_data)
            summary_data.append({
                "Column": column,
                "Type": "Numeric",
                "Count": stats["count"],
                "Missing": stats["missing"],
                "Mean": f"{stats['mean']:.2f}",
                "Std": f"{stats['std']:.2f}",
                "Min": f"{stats['min']:.2f}",
                "Max": f"{stats['max']:.2f}",
                "Unique": stats["unique"]
            })
        else:
            summary_data.append({
                "Column": column,
                "Type": "Categorical",
                "Count": len(col_data),
                "Missing": col_data.isnull().sum(),
                "Mean": "N/A",
                "Std": "N/A",
                "Min": "N/A",
                "Max": "N/A",
                "Unique": col_data.nunique()
            })
    
    return pd.DataFrame(summary_data)

def format_dataframe_for_display(df: pd.DataFrame, max_rows: int = 100) -> pd.DataFrame:
    """Format dataframe for better display in Streamlit"""
    
    display_df = df.copy()
    
    # Limit rows
    if len(display_df) > max_rows:
        display_df = display_df.head(max_rows)
    
    # Format numeric columns
    for col in display_df.columns:
        if pd.api.types.is_numeric_dtype(display_df[col]):
            if display_df[col].dtype in ['int64', 'int32']:
                display_df[col] = display_df[col].apply(lambda x: f"{x:,}" if pd.notna(x) else "")
            else:
                display_df[col] = display_df[col].apply(lambda x: f"{x:.2f}" if pd.notna(x) else "")
        elif pd.api.types.is_datetime64_any_dtype(display_df[col]):
            display_df[col] = display_df[col].dt.strftime('%Y-%m-%d %H:%M:%S')
    
    return display_df

def create_metric_card(title: str, value: Any, delta: Optional[Any] = None, 
                      delta_color: str = "normal") -> None:
    """Create a styled metric card"""
    
    # Custom CSS for metric cards
    st.markdown("""
    <style>
    .metric-card {
        background: white;
        padding: 1rem;
        border-radius: 0.5rem;
        box-shadow: 0 1px 3px rgba(0,0,0,0.12), 0 1px 2px rgba(0,0,0,0.24);
        border-left: 4px solid #1f77b4;
        margin: 0.5rem 0;
    }
    .metric-title {
        font-size: 0.875rem;
        color: #6b7280;
        margin-bottom: 0.25rem;
    }
    .metric-value {
        font-size: 1.875rem;
        font-weight: bold;
        color: #111827;
        margin-bottom: 0.25rem;
    }
    .metric-delta {
        font-size: 0.875rem;
        font-weight: 500;
    }
    .metric-delta.positive { color: #10b981; }
    .metric-delta.negative { color: #ef4444; }
    .metric-delta.normal { color: #6b7280; }
    </style>
    """, unsafe_allow_html=True)
    
    delta_class = f"metric-delta {delta_color}" if delta else "metric-delta normal"
    delta_text = f'<div class="{delta_class}">{delta}</div>' if delta else ""
    
    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-title">{title}</div>
        <div class="metric-value">{value}</div>
        {delta_text}
    </div>
    """, unsafe_allow_html=True)

def export_chart_as_image(fig, filename: str = "chart.png", width: int = 1200, height: int = 800):
    """Export Plotly chart as image"""
    
    try:
        img_bytes = fig.to_image(format="png", width=width, height=height)
        
        st.download_button(
            label="📥 Download Chart as PNG",
            data=img_bytes,
            file_name=filename,
            mime="image/png"
        )
    except Exception as e:
        st.error(f"Error exporting chart: {str(e)}")

def create_progress_indicator(current: int, total: int, label: str = "Progress") -> None:
    """Create a progress indicator with label"""
    
    progress = current / total if total > 0 else 0
    
    st.write(f"**{label}**")
    st.progress(progress)
    st.write(f"{current}/{total} ({progress:.1%})")

def safe_divide(numerator: float, denominator: float, default: float = 0.0) -> float:
    """Safely divide two numbers, returning default if denominator is zero"""
    
    try:
        if denominator == 0:
            return default
        return numerator / denominator
    except (TypeError, ZeroDivisionError):
        return default

def truncate_text(text: str, max_length: int = 50, suffix: str = "...") -> str:
    """Truncate text to specified length"""
    
    if len(text) <= max_length:
        return text
    return text[:max_length - len(suffix)] + suffix

def create_info_box(title: str, content: str, box_type: str = "info") -> None:
    """Create styled information box"""
    
    box_styles = {
        "info": {"color": "#1f77b4", "bg": "#e8f4fd", "icon": "ℹ️"},
        "success": {"color": "#10b981", "bg": "#d1fae5", "icon": "✅"},
        "warning": {"color": "#f59e0b", "bg": "#fef3c7", "icon": "⚠️"},
        "error": {"color": "#ef4444", "bg": "#fee2e2", "icon": "❌"}
    }
    
    style = box_styles.get(box_type, box_styles["info"])
    
    st.markdown(f"""
    <div style="
        background-color: {style['bg']};
        border-left: 4px solid {style['color']};
        padding: 1rem;
        border-radius: 0.25rem;
        margin: 1rem 0;
    ">
        <h4 style="margin: 0 0 0.5rem 0; color: {style['color']};">
            {style['icon']} {title}
        </h4>
        <p style="margin: 0; color: #374151;">
            {content}
        </p>
    </div>
    """, unsafe_allow_html=True)

def calculate_correlation_strength(correlation: float) -> str:
    """Determine correlation strength category"""
    
    abs_corr = abs(correlation)
    
    if abs_corr >= 0.8:
        return "Very Strong"
    elif abs_corr >= 0.6:
        return "Strong"
    elif abs_corr >= 0.4:
        return "Moderate"
    elif abs_corr >= 0.2:
        return "Weak"
    else:
        return "Very Weak"

def generate_date_range_options() -> Dict[str, Tuple[datetime, datetime]]:
    """Generate common date range options"""
    
    today = datetime.now()
    
    return {
        "Last 7 days": (today - timedelta(days=7), today),
        "Last 30 days": (today - timedelta(days=30), today),
        "Last 90 days": (today - timedelta(days=90), today),
        "Last 6 months": (today - timedelta(days=180), today),
        "Last year": (today - timedelta(days=365), today),
        "Year to date": (datetime(today.year, 1, 1), today),
        "This month": (datetime(today.year, today.month, 1), today),
        "Last month": (
            datetime(today.year, today.month - 1, 1) if today.month > 1 
            else datetime(today.year - 1, 12, 1),
            datetime(today.year, today.month, 1) - timedelta(days=1)
        )
    }

def create_comparison_table(data1: pd.Series, data2: pd.Series, 
                          labels: Tuple[str, str] = ("Series 1", "Series 2")) -> pd.DataFrame:
    """Create comparison table for two data series"""
    
    stats1 = calculate_statistics(data1)
    stats2 = calculate_statistics(data2)
    
    comparison_data = []
    
    metrics = ["count", "mean", "median", "std", "min", "max", "missing"]
    
    for metric in metrics:
        value1 = stats1.get(metric, 0)
        value2 = stats2.get(metric, 0)
        
        if metric in ["mean", "median", "std", "min", "max"]:
            diff = value2 - value1
            pct_change = safe_divide(diff, value1) * 100
            
            comparison_data.append({
                "Metric": metric.title(),
                labels[0]: f"{value1:.2f}",
                labels[1]: f"{value2:.2f}",
                "Difference": f"{diff:+.2f}",
                "% Change": f"{pct_change:+.1f}%"
            })
        else:
            comparison_data.append({
                "Metric": metric.title(),
                labels[0]: f"{value1:,}",
                labels[1]: f"{value2:,}",
                "Difference": f"{value2 - value1:+,}",
                "% Change": f"{safe_divide(value2 - value1, value1) * 100:+.1f}%"
            })
    
    return pd.DataFrame(comparison_data)
