"""
Schema utilities for extracting and formatting DataFrame information.
"""

import pandas as pd
from typing import Any


def get_column_info(df: pd.DataFrame) -> dict[str, Any]:
    """
    Get detailed information about DataFrame columns.
    
    Args:
        df: pandas DataFrame
        
    Returns:
        Dictionary with column information including:
            - names: List of column names
            - dtypes: Dictionary of column data types
            - null_counts: Dictionary of null counts per column
            - unique_counts: Dictionary of unique value counts per column
    """
    return {
        "names": df.columns.tolist(),
        "dtypes": df.dtypes.astype(str).to_dict(),
        "null_counts": df.isnull().sum().to_dict(),
        "unique_counts": df.nunique().to_dict(),
    }


def format_column_summary(df: pd.DataFrame) -> str:
    """
    Format a concise summary of DataFrame columns for display.
    
    Args:
        df: pandas DataFrame
        
    Returns:
        Formatted string summary
    """
    info = get_column_info(df)
    lines = []
    
    for col in info["names"]:
        dtype = info["dtypes"][col]
        nulls = info["null_counts"][col]
        uniques = info["unique_counts"][col]
        
        line = f"{col} ({dtype})"
        if nulls > 0:
            line += f" - {nulls} nulls"
        if uniques < len(df):
            line += f" - {uniques} unique values"
        
        lines.append(line)
    
    return "\n".join(lines)

