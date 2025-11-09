"""
Visualization utilities for creating charts and plots.

Provides helper functions for generating Plotly visualizations.
"""

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from typing import Optional, Any


def create_bar_chart(
    df: pd.DataFrame,
    x: str,
    y: str,
    title: Optional[str] = None,
    color: Optional[str] = None,
) -> go.Figure:
    """
    Create a bar chart from DataFrame.
    
    Args:
        df: pandas DataFrame
        x: Column name for x-axis
        y: Column name for y-axis
        title: Optional chart title
        color: Optional column name for color grouping
        
    Returns:
        Plotly figure
    """
    fig = px.bar(df, x=x, y=y, color=color, title=title)
    return fig


def create_line_chart(
    df: pd.DataFrame,
    x: str,
    y: str,
    title: Optional[str] = None,
    color: Optional[str] = None,
) -> go.Figure:
    """
    Create a line chart from DataFrame.
    
    Args:
        df: pandas DataFrame
        x: Column name for x-axis
        y: Column name for y-axis
        title: Optional chart title
        color: Optional column name for color grouping
        
    Returns:
        Plotly figure
    """
    fig = px.line(df, x=x, y=y, color=color, title=title)
    return fig


def create_scatter_plot(
    df: pd.DataFrame,
    x: str,
    y: str,
    title: Optional[str] = None,
    color: Optional[str] = None,
    size: Optional[str] = None,
) -> go.Figure:
    """
    Create a scatter plot from DataFrame.
    
    Args:
        df: pandas DataFrame
        x: Column name for x-axis
        y: Column name for y-axis
        title: Optional chart title
        color: Optional column name for color grouping
        size: Optional column name for point sizing
        
    Returns:
        Plotly figure
    """
    fig = px.scatter(df, x=x, y=y, color=color, size=size, title=title)
    return fig


def create_histogram(
    df: pd.DataFrame,
    x: str,
    title: Optional[str] = None,
    bins: Optional[int] = None,
) -> go.Figure:
    """
    Create a histogram from DataFrame.
    
    Args:
        df: pandas DataFrame
        x: Column name for histogram
        title: Optional chart title
        bins: Optional number of bins
        
    Returns:
        Plotly figure
    """
    fig = px.histogram(df, x=x, title=title, nbins=bins)
    return fig


def create_pie_chart(
    df: pd.DataFrame,
    names: str,
    values: str,
    title: Optional[str] = None,
) -> go.Figure:
    """
    Create a pie chart from DataFrame.
    
    Args:
        df: pandas DataFrame
        names: Column name for pie slice labels
        values: Column name for pie slice values
        title: Optional chart title
        
    Returns:
        Plotly figure
    """
    fig = px.pie(df, names=names, values=values, title=title)
    return fig

