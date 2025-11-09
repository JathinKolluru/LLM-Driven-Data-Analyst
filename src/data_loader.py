"""
Data loading utilities for CSV files and data profiling.

Provides functions to load CSV files into pandas DataFrames
and generate basic data profiles.
"""

import pandas as pd
from typing import IO, Union
from pathlib import Path


def load_csv_to_df(path_or_buffer: Union[str, IO, Path]) -> pd.DataFrame:
    """
    Load a CSV file into a pandas DataFrame.
    
    Args:
        path_or_buffer: Path to CSV file, file-like object, or Path object
        
    Returns:
        pandas DataFrame with the loaded data
        
    Raises:
        FileNotFoundError: If the file path doesn't exist
        pd.errors.EmptyDataError: If the CSV is empty
        pd.errors.ParserError: If the CSV cannot be parsed
    """
    try:
        df = pd.read_csv(path_or_buffer)
        return df
    except FileNotFoundError:
        raise FileNotFoundError(f"File not found: {path_or_buffer}")
    except pd.errors.EmptyDataError:
        raise ValueError(f"CSV file is empty: {path_or_buffer}")
    except pd.errors.ParserError as e:
        raise ValueError(f"Error parsing CSV file: {e}")


def get_basic_profile(df: pd.DataFrame) -> dict:
    """
    Generate a basic profile of the DataFrame.
    
    Args:
        df: pandas DataFrame to profile
        
    Returns:
        Dictionary containing:
            - num_rows: Number of rows
            - num_columns: Number of columns
            - column_names: List of column names
            - dtypes: Dictionary mapping column names to data types
            - memory_usage: Memory usage in bytes
            - null_counts: Dictionary mapping column names to null counts
            - sample_rows: First 5 rows as a dictionary
    """
    return {
        "num_rows": len(df),
        "num_columns": len(df.columns),
        "column_names": df.columns.tolist(),
        "dtypes": df.dtypes.astype(str).to_dict(),
        "memory_usage": df.memory_usage(deep=True).sum(),
        "null_counts": df.isnull().sum().to_dict(),
        "sample_rows": df.head(5).to_dict("records"),
    }


def get_schema_info(df: pd.DataFrame) -> str:
    """
    Generate a human-readable schema description for LLM prompts.
    
    Args:
        df: pandas DataFrame
        
    Returns:
        String description of the DataFrame schema
    """
    profile = get_basic_profile(df)
    
    schema_lines = [
        f"DataFrame has {profile['num_rows']} rows and {profile['num_columns']} columns.",
        "",
        "Columns:",
    ]
    
    for col in profile["column_names"]:
        dtype = profile["dtypes"][col]
        null_count = profile["null_counts"][col]
        schema_lines.append(
            f"  - {col} ({dtype})" + (f" - {null_count} nulls" if null_count > 0 else "")
        )
    
    schema_lines.append("")
    schema_lines.append("Sample data (first 3 rows):")
    schema_lines.append(df.head(3).to_string())
    
    return "\n".join(schema_lines)

