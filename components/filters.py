"""
Reusable filter components for the Streamlit Analytics Laboratory
"""

import streamlit as st
import pandas as pd
import numpy as np
from typing import Dict, List, Optional, Any, Tuple, Union
from datetime import datetime, timedelta
import plotly.express as px

def date_range_filter(
    data: pd.DataFrame, 
    date_column: str,
    key: str = "date_filter",
    label: str = "Date Range",
    default_range: Optional[Tuple[datetime, datetime]] = None
) -> Tuple[pd.DataFrame, Tuple[datetime, datetime]]:
    """Create a date range filter"""
    
    if date_column not in data.columns:
        st.error(f"Column '{date_column}' not found in data")
        return data, (datetime.now(), datetime.now())
    
    # Convert to datetime if needed
    if not pd.api.types.is_datetime64_any_dtype(data[date_column]):
        data[date_column] = pd.to_datetime(data[date_column])
    
    min_date = data[date_column].min().date()
    max_date = data[date_column].max().date()
    
    if default_range is None:
        default_range = (min_date, max_date)
    
    selected_range = st.date_input(
        label,
        value=default_range,
        min_value=min_date,
        max_value=max_date,
        key=key
    )
    
    if len(selected_range) == 2:
        start_date, end_date = selected_range
        filtered_data = data[
            (data[date_column].dt.date >= start_date) &
            (data[date_column].dt.date <= end_date)
        ]
        return filtered_data, (start_date, end_date)
    
    return data, (min_date, max_date)

def categorical_filter(
    data: pd.DataFrame,
    column: str,
    key: str = "categorical_filter",
    label: Optional[str] = None,
    default_all: bool = True,
    multiselect: bool = True
) -> Tuple[pd.DataFrame, List[str]]:
    """Create a categorical filter"""
    
    if column not in data.columns:
        st.error(f"Column '{column}' not found in data")
        return data, []
    
    if label is None:
        label = column.replace('_', ' ').title()
    
    unique_values = sorted(data[column].dropna().unique())
    
    if multiselect:
        default_values = unique_values if default_all else []
        selected_values = st.multiselect(
            label,
            options=unique_values,
            default=default_values,
            key=key
        )
        
        if selected_values:
            filtered_data = data[data[column].isin(selected_values)]
        else:
            filtered_data = data
            
        return filtered_data, selected_values
    
    else:
        default_value = unique_values[0] if unique_values else None
        selected_value = st.selectbox(
            label,
            options=["All"] + unique_values,
            index=0 if default_all else 1,
            key=key
        )
        
        if selected_value == "All":
            return data, unique_values
        else:
            filtered_data = data[data[column] == selected_value]
            return filtered_data, [selected_value]

def numeric_range_filter(
    data: pd.DataFrame,
    column: str,
    key: str = "numeric_filter",
    label: Optional[str] = None,
    step: Optional[float] = None
) -> Tuple[pd.DataFrame, Tuple[float, float]]:
    """Create a numeric range filter"""
    
    if column not in data.columns:
        st.error(f"Column '{column}' not found in data")
        return data, (0.0, 0.0)
    
    if not pd.api.types.is_numeric_dtype(data[column]):
        st.error(f"Column '{column}' is not numeric")
        return data, (0.0, 0.0)
    
    if label is None:
        label = column.replace('_', ' ').title()
    
    min_val = float(data[column].min())
    max_val = float(data[column].max())
    
    if step is None:
        step = (max_val - min_val) / 100
    
    selected_range = st.slider(
        label,
        min_value=min_val,
        max_value=max_val,
        value=(min_val, max_val),
        step=step,
        key=key
    )
    
    filtered_data = data[
        (data[column] >= selected_range[0]) &
        (data[column] <= selected_range[1])
    ]
    
    return filtered_data, selected_range

def text_search_filter(
    data: pd.DataFrame,
    column: str,
    key: str = "text_filter",
    label: Optional[str] = None,
    case_sensitive: bool = False
) -> Tuple[pd.DataFrame, str]:
    """Create a text search filter"""
    
    if column not in data.columns:
        st.error(f"Column '{column}' not found in data")
        return data, ""
    
    if label is None:
        label = f"Search {column.replace('_', ' ').title()}"
    
    search_term = st.text_input(label, key=key)
    
    if search_term:
        if case_sensitive:
            filtered_data = data[data[column].astype(str).str.contains(search_term, na=False)]
        else:
            filtered_data = data[data[column].astype(str).str.contains(search_term, case=False, na=False)]
    else:
        filtered_data = data
    
    return filtered_data, search_term

def top_n_filter(
    data: pd.DataFrame,
    group_column: str,
    value_column: str,
    key: str = "top_n_filter",
    label: str = "Show Top N",
    default_n: int = 10,
    aggregation: str = "sum"
) -> Tuple[pd.DataFrame, int]:
    """Create a top N filter based on aggregated values"""
    
    if group_column not in data.columns or value_column not in data.columns:
        st.error(f"Columns '{group_column}' or '{value_column}' not found in data")
        return data, default_n
    
    max_n = data[group_column].nunique()
    
    n = st.slider(
        label,
        min_value=1,
        max_value=max_n,
        value=min(default_n, max_n),
        key=key
    )
    
    # Aggregate data
    if aggregation == "sum":
        agg_data = data.groupby(group_column)[value_column].sum()
    elif aggregation == "mean":
        agg_data = data.groupby(group_column)[value_column].mean()
    elif aggregation == "count":
        agg_data = data.groupby(group_column)[value_column].count()
    else:
        agg_data = data.groupby(group_column)[value_column].sum()
    
    # Get top N
    top_n_groups = agg_data.nlargest(n).index.tolist()
    filtered_data = data[data[group_column].isin(top_n_groups)]
    
    return filtered_data, n

def outlier_filter(
    data: pd.DataFrame,
    column: str,
    key: str = "outlier_filter",
    method: str = "iqr",
    label: Optional[str] = None
) -> Tuple[pd.DataFrame, Dict[str, Any]]:
    """Create an outlier filter"""
    
    if column not in data.columns:
        st.error(f"Column '{column}' not found in data")
        return data, {}
    
    if not pd.api.types.is_numeric_dtype(data[column]):
        st.error(f"Column '{column}' is not numeric")
        return data, {}
    
    if label is None:
        label = f"Filter Outliers in {column.replace('_', ' ').title()}"
    
    remove_outliers = st.checkbox(label, key=key)
    
    if remove_outliers:
        if method == "iqr":
            Q1 = data[column].quantile(0.25)
            Q3 = data[column].quantile(0.75)
            IQR = Q3 - Q1
            lower_bound = Q1 - 1.5 * IQR
            upper_bound = Q3 + 1.5 * IQR
            
            outliers = (data[column] < lower_bound) | (data[column] > upper_bound)
            filtered_data = data[~outliers]
            
            info = {
                "method": "IQR",
                "lower_bound": lower_bound,
                "upper_bound": upper_bound,
                "outliers_removed": outliers.sum(),
                "outlier_percentage": (outliers.sum() / len(data)) * 100
            }
        
        elif method == "zscore":
            z_scores = np.abs((data[column] - data[column].mean()) / data[column].std())
            outliers = z_scores > 3
            filtered_data = data[~outliers]
            
            info = {
                "method": "Z-Score",
                "threshold": 3,
                "outliers_removed": outliers.sum(),
                "outlier_percentage": (outliers.sum() / len(data)) * 100
            }
        
        else:
            filtered_data = data
            info = {"method": "none"}
        
        if info.get("outliers_removed", 0) > 0:
            st.info(f"Removed {info['outliers_removed']} outliers ({info['outlier_percentage']:.1f}%)")
    
    else:
        filtered_data = data
        info = {"method": "none", "outliers_removed": 0}
    
    return filtered_data, info

def advanced_filter_panel(
    data: pd.DataFrame,
    key_prefix: str = "advanced_filter"
) -> pd.DataFrame:
    """Create an advanced filter panel with multiple filter types"""
    
    st.subheader("🔍 Advanced Filters")
    
    filtered_data = data.copy()
    
    # Get column types
    numeric_columns = data.select_dtypes(include=[np.number]).columns.tolist()
    categorical_columns = data.select_dtypes(include=['object', 'category']).columns.tolist()
    datetime_columns = data.select_dtypes(include=['datetime64']).columns.tolist()
    
    # Filter configuration
    with st.expander("Filter Configuration", expanded=True):
        
        # Date filters
        if datetime_columns:
            st.write("**📅 Date Filters**")
            for col in datetime_columns:
                filtered_data, _ = date_range_filter(
                    filtered_data, 
                    col, 
                    key=f"{key_prefix}_date_{col}",
                    label=f"{col.replace('_', ' ').title()}"
                )
        
        # Categorical filters
        if categorical_columns:
            st.write("**📊 Categorical Filters**")
            for col in categorical_columns:
                if filtered_data[col].nunique() <= 20:  # Only show if reasonable number of categories
                    filtered_data, _ = categorical_filter(
                        filtered_data,
                        col,
                        key=f"{key_prefix}_cat_{col}",
                        label=f"{col.replace('_', ' ').title()}"
                    )
        
        # Numeric filters
        if numeric_columns:
            st.write("**🔢 Numeric Filters**")
            for col in numeric_columns:
                filtered_data, _ = numeric_range_filter(
                    filtered_data,
                    col,
                    key=f"{key_prefix}_num_{col}",
                    label=f"{col.replace('_', ' ').title()}"
                )
    
    # Filter summary
    original_rows = len(data)
    filtered_rows = len(filtered_data)
    
    if filtered_rows != original_rows:
        st.info(f"📊 Showing {filtered_rows:,} of {original_rows:,} rows ({filtered_rows/original_rows:.1%})")
    
    return filtered_data

def quick_filter_buttons(
    data: pd.DataFrame,
    column: str,
    key: str = "quick_filter",
    label: Optional[str] = None,
    max_buttons: int = 6
) -> Tuple[pd.DataFrame, Optional[str]]:
    """Create quick filter buttons for categorical data"""
    
    if column not in data.columns:
        st.error(f"Column '{column}' not found in data")
        return data, None
    
    if label is None:
        label = f"Quick Filter: {column.replace('_', ' ').title()}"
    
    st.write(f"**{label}**")
    
    # Get top categories by count
    value_counts = data[column].value_counts().head(max_buttons)
    
    # Create buttons
    cols = st.columns(min(len(value_counts), 4))
    selected_value = None
    
    # All button
    if cols[0].button("All", key=f"{key}_all"):
        selected_value = "All"
    
    # Category buttons
    for i, (value, count) in enumerate(value_counts.items()):
        col_idx = (i + 1) % len(cols)
        if cols[col_idx].button(f"{value} ({count})", key=f"{key}_{value}"):
            selected_value = value
    
    # Filter data based on selection
    if selected_value and selected_value != "All":
        filtered_data = data[data[column] == selected_value]
    else:
        filtered_data = data
    
    return filtered_data, selected_value

def dynamic_filter_builder(
    data: pd.DataFrame,
    key: str = "dynamic_filter"
) -> pd.DataFrame:
    """Create a dynamic filter builder interface"""
    
    st.subheader("🔧 Dynamic Filter Builder")
    
    # Initialize session state for filters
    if f"{key}_filters" not in st.session_state:
        st.session_state[f"{key}_filters"] = []
    
    filtered_data = data.copy()
    
    # Add new filter button
    if st.button("➕ Add Filter", key=f"{key}_add"):
        st.session_state[f"{key}_filters"].append({
            "id": len(st.session_state[f"{key}_filters"]),
            "column": None,
            "operator": "equals",
            "value": None
        })
    
    # Display existing filters
    filters_to_remove = []
    
    for i, filter_config in enumerate(st.session_state[f"{key}_filters"]):
        with st.container():
            col1, col2, col3, col4 = st.columns([3, 2, 3, 1])
            
            with col1:
                # Column selection
                column = st.selectbox(
                    "Column",
                    options=data.columns.tolist(),
                    key=f"{key}_col_{i}",
                    index=0 if filter_config["column"] is None else data.columns.tolist().index(filter_config["column"]) if filter_config["column"] in data.columns else 0
                )
                filter_config["column"] = column
            
            with col2:
                # Operator selection
                if pd.api.types.is_numeric_dtype(data[column]):
                    operators = ["equals", "not equals", "greater than", "less than", "between"]
                else:
                    operators = ["equals", "not equals", "contains", "starts with"]
                
                operator = st.selectbox(
                    "Operator",
                    options=operators,
                    key=f"{key}_op_{i}",
                    index=operators.index(filter_config["operator"]) if filter_config["operator"] in operators else 0
                )
                filter_config["operator"] = operator
            
            with col3:
                # Value input
                if pd.api.types.is_numeric_dtype(data[column]):
                    if operator == "between":
                        min_val = float(data[column].min())
                        max_val = float(data[column].max())
                        value = st.slider(
                            "Value",
                            min_value=min_val,
                            max_value=max_val,
                            value=(min_val, max_val),
                            key=f"{key}_val_{i}"
                        )
                    else:
                        value = st.number_input(
                            "Value",
                            value=float(data[column].mean()),
                            key=f"{key}_val_{i}"
                        )
                else:
                    if operator in ["equals", "not equals"]:
                        unique_values = data[column].dropna().unique()
                        value = st.selectbox(
                            "Value",
                            options=unique_values,
                            key=f"{key}_val_{i}"
                        )
                    else:
                        value = st.text_input(
                            "Value",
                            key=f"{key}_val_{i}"
                        )
                
                filter_config["value"] = value
            
            with col4:
                # Remove filter button
                if st.button("🗑️", key=f"{key}_remove_{i}"):
                    filters_to_remove.append(i)
    
    # Remove filters
    for i in reversed(filters_to_remove):
        st.session_state[f"{key}_filters"].pop(i)
        st.rerun()
    
    # Apply filters
    for filter_config in st.session_state[f"{key}_filters"]:
        if filter_config["column"] and filter_config["value"] is not None:
            column = filter_config["column"]
            operator = filter_config["operator"]
            value = filter_config["value"]
            
            if operator == "equals":
                filtered_data = filtered_data[filtered_data[column] == value]
            elif operator == "not equals":
                filtered_data = filtered_data[filtered_data[column] != value]
            elif operator == "greater than":
                filtered_data = filtered_data[filtered_data[column] > value]
            elif operator == "less than":
                filtered_data = filtered_data[filtered_data[column] < value]
            elif operator == "between":
                filtered_data = filtered_data[
                    (filtered_data[column] >= value[0]) & 
                    (filtered_data[column] <= value[1])
                ]
            elif operator == "contains":
                filtered_data = filtered_data[
                    filtered_data[column].astype(str).str.contains(str(value), case=False, na=False)
                ]
            elif operator == "starts with":
                filtered_data = filtered_data[
                    filtered_data[column].astype(str).str.startswith(str(value), na=False)
                ]
    
    # Show filter summary
    if st.session_state[f"{key}_filters"]:
        original_rows = len(data)
        filtered_rows = len(filtered_data)
        st.info(f"Applied {len(st.session_state[f'{key}_filters'])} filters. Showing {filtered_rows:,} of {original_rows:,} rows.")
    
    return filtered_data

def filter_summary_widget(
    original_data: pd.DataFrame,
    filtered_data: pd.DataFrame,
    show_details: bool = True
) -> None:
    """Display a summary of applied filters"""
    
    original_rows = len(original_data)
    filtered_rows = len(filtered_data)
    
    if filtered_rows == original_rows:
        st.success("📊 No filters applied - showing all data")
        return
    
    # Summary metrics
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.metric(
            "Original Rows",
            f"{original_rows:,}",
            delta=None
        )
    
    with col2:
        st.metric(
            "Filtered Rows", 
            f"{filtered_rows:,}",
            delta=f"{filtered_rows - original_rows:,}"
        )
    
    with col3:
        percentage = (filtered_rows / original_rows) * 100
        st.metric(
            "Percentage Shown",
            f"{percentage:.1f}%",
            delta=f"{percentage - 100:.1f}%"
        )
    
    if show_details and filtered_rows != original_rows:
        # Show column-wise changes
        with st.expander("📋 Detailed Filter Impact"):
            for column in original_data.columns:
                if column in filtered_data.columns:
                    orig_unique = original_data[column].nunique()
                    filt_unique = filtered_data[column].nunique()
                    
                    if orig_unique != filt_unique:
                        st.write(f"**{column}**: {filt_unique}/{orig_unique} unique values remaining")
