"""
Main agent logic for executing LLM-generated code and managing analysis workflow.

Orchestrates the interaction between LLM, code execution, and result formatting.
"""

import pandas as pd
import numpy as np
from typing import Any, Optional, Tuple
import plotly.express as px
import plotly.graph_objects as go

from src.llm_client import LLMClient
from src.data_loader import get_schema_info
from src.utils.safety import validate_code_safety
from src.config import Config


class DataAnalystAgent:
    """Agent that uses LLM to analyze data via natural language."""
    
    def __init__(self, llm_client: Optional[LLMClient] = None):
        """
        Initialize the data analyst agent.
        
        Args:
            llm_client: Optional LLMClient instance (creates default if not provided)
        """
        self.llm_client = llm_client or LLMClient()
        self.conversation_history: list[dict] = []
    
    def analyze(
        self,
        question: str,
        df: pd.DataFrame,
        max_retries: int = 2,
    ) -> dict[str, Any]:
        """
        Analyze data based on a natural language question.
        
        Args:
            question: User's natural language question
            df: pandas DataFrame to analyze
            max_retries: Maximum number of retries if code generation/execution fails
            
        Returns:
            Dictionary containing:
                - result: DataFrame, scalar, or None
                - figure: Plotly figure or None
                - explanation: Natural language explanation
                - code: Generated code that was executed
                - error: Error message if execution failed
        """
        schema_info = get_schema_info(df)
        
        # Build conversation history for context
        recent_history = self.conversation_history[-4:] if len(self.conversation_history) > 4 else self.conversation_history
        
        for attempt in range(max_retries + 1):
            try:
                # Generate code
                code = self.llm_client.generate_pandas_code(
                    question=question,
                    schema_info=schema_info,
                    conversation_history=recent_history,
                )
                
                # Validate code safety
                is_safe, errors = validate_code_safety(code)
                if not is_safe:
                    error_msg = f"Code safety check failed: {'; '.join(errors)}"
                    if attempt < max_retries:
                        # Ask LLM to regenerate with safety feedback
                        question = f"{question} (Previous attempt failed safety check: {error_msg}. Please generate safer code.)"
                        continue
                    else:
                        return {
                            "result": None,
                            "figure": None,
                            "explanation": f"Unable to generate safe code: {error_msg}",
                            "code": code,
                            "error": error_msg,
                        }
                
                # Execute code in a restricted environment
                result, figure = self._execute_code_safely(code, df)
                
                # Generate explanation
                result_summary = self._summarize_result(result, figure)
                explanation = self.llm_client.explain_result(
                    question=question,
                    result_summary=result_summary,
                    code_executed=code,
                )
                
                # Update conversation history
                self.conversation_history.append({
                    "role": "user",
                    "content": question,
                })
                self.conversation_history.append({
                    "role": "assistant",
                    "content": explanation,
                })
                
                return {
                    "result": result,
                    "figure": figure,
                    "explanation": explanation,
                    "code": code,
                    "error": None,
                }
                
            except Exception as e:
                error_msg = str(e)
                if attempt < max_retries:
                    # Retry with error context
                    question = f"{question} (Previous attempt failed: {error_msg}. Please fix the code.)"
                    continue
                else:
                    return {
                        "result": None,
                        "figure": None,
                        "explanation": f"Analysis failed: {error_msg}",
                        "code": code if 'code' in locals() else None,
                        "error": error_msg,
                    }
        
        return {
            "result": None,
            "figure": None,
            "explanation": "Failed to generate valid code after multiple attempts.",
            "code": None,
            "error": "Max retries exceeded",
        }
    
    def _execute_code_safely(
        self, code: str, df: pd.DataFrame
    ) -> Tuple[Any, Optional[Any]]:
        """
        Execute code in a restricted environment.
        
        Args:
            code: Python code to execute
            df: DataFrame to make available as 'df'
            
        Returns:
            Tuple of (result, figure)
            - result: DataFrame, Series, scalar, or None
            - figure: Plotly figure or None
        """
        # Create a restricted execution environment
        safe_globals = {
            "df": df,
            "pd": pd,
            "np": np,
            "px": px,
            "go": go,
            "DataFrame": pd.DataFrame,
            "Series": pd.Series,
            "__builtins__": {
                "len": len,
                "str": str,
                "int": int,
                "float": float,
                "list": list,
                "dict": dict,
                "tuple": tuple,
                "range": range,
                "enumerate": enumerate,
                "zip": zip,
                "sum": sum,
                "max": max,
                "min": min,
                "abs": abs,
                "round": round,
                "sorted": sorted,
                "print": print,
            },
        }
        
        safe_locals = {}
        
        # Execute the code
        exec(code, safe_globals, safe_locals)
        
        # Extract result and figure
        result = None
        figure = None
        
        # First, check for explicit 'result' variable (preferred)
        if "result" in safe_locals:
            result = safe_locals["result"]
        
        # Check for figure
        if "fig" in safe_locals:
            figure = safe_locals["fig"]
        
        # Fallback: Check for common result variable names
        if result is None:
            for var_name in ["df_result", "data", "output", "answer"]:
                if var_name in safe_locals:
                    value = safe_locals[var_name]
                    # Don't treat plotly figures as results
                    if not (hasattr(value, "__class__") and "plotly" in str(type(value))):
                        result = value
                        break
        
        # If still no result, check if any new DataFrame/Series was created
        if result is None and figure is None:
            for key, value in safe_locals.items():
                if key not in ["df", "pd", "np", "px", "go", "DataFrame", "Series"]:
                    if isinstance(value, (pd.DataFrame, pd.Series)):
                        result = value
                        break
                    elif hasattr(value, "__class__") and "plotly" in str(type(value)):
                        figure = value
                        break
        
        return result, figure
    
    def _summarize_result(self, result: Any, figure: Any) -> str:
        """
        Generate a summary of the analysis result.
        
        Args:
            result: Analysis result (DataFrame, Series, scalar, etc.)
            figure: Optional Plotly figure
            
        Returns:
            String summary
        """
        if figure is not None:
            return "Generated visualization chart"
        
        if result is None:
            return "No result returned"
        
        if isinstance(result, pd.DataFrame):
            return f"DataFrame with {len(result)} rows and {len(result.columns)} columns"
        elif isinstance(result, pd.Series):
            return f"Series with {len(result)} values"
        elif isinstance(result, (int, float)):
            return f"Numerical result: {result}"
        elif isinstance(result, str):
            return f"Text result: {result}"
        else:
            return f"Result of type {type(result).__name__}"
    
    def reset_conversation(self) -> None:
        """Reset the conversation history."""
        self.conversation_history = []

