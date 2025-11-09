"""
LLM client wrapper for OpenAI API interactions.

Handles code generation and explanation generation using OpenAI models.
"""

from typing import Optional
from openai import OpenAI
from src.config import Config


class LLMClient:
    """Client for interacting with OpenAI LLM models."""
    
    def __init__(self, api_key: Optional[str] = None, model: Optional[str] = None):
        """
        Initialize the LLM client.
        
        Args:
            api_key: OpenAI API key (defaults to Config.OPENAI_API_KEY)
            model: Model name (defaults to Config.OPENAI_MODEL)
        """
        self.api_key = api_key or Config.OPENAI_API_KEY
        self.model = model or Config.OPENAI_MODEL
        self.client = OpenAI(api_key=self.api_key)
    
    def generate_pandas_code(
        self,
        question: str,
        schema_info: str,
        conversation_history: Optional[list] = None,
    ) -> str:
        """
        Generate pandas code to answer a natural language question.
        
        Args:
            question: User's natural language question
            schema_info: Schema description of the DataFrame
            conversation_history: Optional list of previous messages for context
            
        Returns:
            Generated Python/pandas code as a string
        """
        system_prompt = """You are an expert data analyst assistant. Your task is to generate Python/pandas code to answer questions about tabular data.

IMPORTANT RULES:
1. The DataFrame variable is ALWAYS named 'df' - do not create or load it, it already exists
2. Only use pandas, numpy, and plotly for visualizations
3. Do NOT import os, subprocess, sys, requests, or any file I/O modules
4. Do NOT use open(), file operations, eval(), exec(), or subprocess
5. If the user asks for a visualization, use plotly.express (px) or plotly.graph_objects (go)
6. Return ONLY the Python code, no explanations or markdown formatting
7. CRITICAL: Always assign your final result to a variable named 'result'
   - For DataFrames: result = df.groupby(...)
   - For Series: result = df['column'].mean()
   - For scalars: result = df['column'].sum()
8. If creating a plot, assign it to a variable named 'fig' (e.g., fig = px.bar(...))
9. Keep code concise and focused on answering the question

Example format for data analysis:
```python
result = df.groupby('category')['sales'].mean()
```

Example format for visualizations:
```python
import plotly.express as px
fig = px.bar(df, x='category', y='sales')
result = None  # No data result when creating visualization
```"""

        user_prompt = f"""DataFrame Schema:
{schema_info}

User Question: {question}

Generate pandas code to answer this question. Remember:
- Use 'df' as the DataFrame variable
- Return only the code, no markdown or explanations
- If visualization is needed, create 'fig' with plotly"""

        messages = [{"role": "system", "content": system_prompt}]
        
        # Add conversation history if provided
        if conversation_history:
            messages.extend(conversation_history)
        
        messages.append({"role": "user", "content": user_prompt})
        
        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=messages,
                temperature=0.3,  # Lower temperature for more deterministic code
                max_tokens=2000,
            )
            
            code = response.choices[0].message.content.strip()
            
            # Remove markdown code blocks if present
            if code.startswith("```python"):
                code = code[9:]
            elif code.startswith("```"):
                code = code[3:]
            if code.endswith("```"):
                code = code[:-3]
            
            return code.strip()
            
        except Exception as e:
            raise RuntimeError(f"Error generating code: {e}")
    
    def explain_result(
        self,
        question: str,
        result_summary: str,
        code_executed: Optional[str] = None,
    ) -> str:
        """
        Generate a natural language explanation of the analysis result.
        
        Args:
            question: Original user question
            result_summary: Summary of the result (e.g., "Average sales by region")
            code_executed: Optional code that was executed
            
        Returns:
            Natural language explanation
        """
        system_prompt = """You are a helpful data analyst assistant. Explain analysis results in clear, concise natural language.
Keep explanations brief (2-3 sentences) and focus on key insights."""

        user_prompt = f"""User Question: {question}

Result Summary: {result_summary}

{f"Code Executed: {code_executed}" if code_executed else ""}

Provide a brief, clear explanation of what the analysis shows."""

        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_prompt},
                ],
                temperature=0.7,
                max_tokens=300,
            )
            
            return response.choices[0].message.content.strip()
            
        except Exception as e:
            return f"Analysis completed. {result_summary} (Explanation generation failed: {e})"

