"""
Streamlit application for the LLM-Driven Data Analyst Agent.

Main entry point for the web UI.
"""

import streamlit as st
import pandas as pd
import plotly.graph_objects as go
from pathlib import Path
import sys

# Add src to path for imports
sys.path.insert(0, str(Path(__file__).parent.parent))

from src.config import Config
from src.data_loader import load_csv_to_df, get_basic_profile
from src.agent import DataAnalystAgent
from src.utils.logging_utils import setup_logger

# Setup logger
logger = setup_logger(__name__)

# Page configuration
st.set_page_config(
    page_title="LLM Data Analyst",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded",
)


def initialize_session_state():
    """Initialize Streamlit session state variables."""
    if "df" not in st.session_state:
        st.session_state.df = None
    if "agent" not in st.session_state:
        try:
            Config.validate()
            st.session_state.agent = DataAnalystAgent()
        except ValueError as e:
            st.session_state.agent = None
            st.error(f"Configuration error: {e}")
    if "chat_history" not in st.session_state:
        st.session_state.chat_history = []
    if "data_profile" not in st.session_state:
        st.session_state.data_profile = None


def load_sample_data():
    """Load sample dataset from data directory."""
    sample_path = Path(__file__).parent.parent / "data" / "sample_superstore.csv"
    if sample_path.exists():
        try:
            df = load_csv_to_df(sample_path)
            st.session_state.df = df
            st.session_state.data_profile = get_basic_profile(df)
            st.session_state.agent.reset_conversation()
            st.session_state.chat_history = []
            st.success(f"✅ Loaded sample dataset: {len(df)} rows, {len(df.columns)} columns")
            return True
        except Exception as e:
            st.error(f"Error loading sample data: {e}")
            return False
    else:
        st.error("Sample dataset not found. Please upload a CSV file.")
        return False


def main():
    """Main application function."""
    initialize_session_state()
    
    # Sidebar
    with st.sidebar:
        st.title("📊 LLM Data Analyst")
        st.markdown("---")
        st.markdown(
            """
            **Analyze your data with natural language!**
            
            Upload a CSV file or use the sample dataset to get started.
            Ask questions like:
            - "What is the average sales by region?"
            - "Show me top 10 products by profit"
            - "Plot monthly revenue trends"
            """
        )
        st.markdown("---")
        
        # File uploader
        st.subheader("📁 Load Data")
        uploaded_file = st.file_uploader(
            "Upload CSV file",
            type=["csv"],
            help="Upload a CSV file to analyze",
        )
        
        if uploaded_file is not None:
            try:
                df = load_csv_to_df(uploaded_file)
                st.session_state.df = df
                st.session_state.data_profile = get_basic_profile(df)
                st.session_state.agent.reset_conversation()
                st.session_state.chat_history = []
                st.success(f"✅ Loaded: {len(df)} rows, {len(df.columns)} columns")
            except Exception as e:
                st.error(f"Error loading file: {e}")
        
        # Load sample data button
        st.markdown("---")
        if st.button("📊 Load Sample Dataset", use_container_width=True):
            load_sample_data()
        
        # Dataset info
        if st.session_state.df is not None:
            st.markdown("---")
            st.subheader("📈 Dataset Info")
            profile = st.session_state.data_profile
            st.metric("Rows", f"{profile['num_rows']:,}")
            st.metric("Columns", profile['num_columns'])
            st.metric("Memory", f"{profile['memory_usage'] / 1024:.1f} KB")
            
            if st.button("🔄 Reset Conversation", use_container_width=True):
                st.session_state.agent.reset_conversation()
                st.session_state.chat_history = []
                st.rerun()
    
    # Main area
    st.title("🤖 Data Analyst Chat")
    
    # Check if data is loaded
    if st.session_state.df is None:
        st.info("👆 Please upload a CSV file or load the sample dataset from the sidebar to begin.")
        st.markdown("---")
        
        # Show example queries
        with st.expander("💡 Example Queries (after loading data)"):
            st.markdown("""
            - **Basic Analysis**: "What is the average sales by region?"
            - **Top Items**: "Show me the top 10 products by profit"
            - **Visualizations**: "Plot monthly total sales for 2023"
            - **Grouping**: "Group sales by category and show totals"
            - **Filtering**: "Show all orders with sales greater than $1000"
            - **Comparisons**: "Compare average sales between regions"
            """)
        return
    
    # Check if agent is initialized
    if st.session_state.agent is None:
        st.error("⚠️ Agent not initialized. Please check your .env file and ensure OPENAI_API_KEY is set.")
        return
    
    # Display dataset summary
    with st.expander("📋 Dataset Summary", expanded=False):
        profile = st.session_state.data_profile
        col1, col2 = st.columns(2)
        with col1:
            st.write("**Columns:**")
            for col in profile["column_names"]:
                dtype = profile["dtypes"][col]
                nulls = profile["null_counts"][col]
                st.write(f"- `{col}` ({dtype})" + (f" - {nulls} nulls" if nulls > 0 else ""))
        with col2:
            st.write("**Preview:**")
            st.dataframe(st.session_state.df.head(10), use_container_width=True)
    
    st.markdown("---")
    
    # Chat interface
    st.subheader("💬 Ask a Question")
    
    # Question input
    question = st.text_input(
        "Enter your question:",
        placeholder="e.g., Show total sales by category",
        key="question_input",
    )
    
    col1, col2 = st.columns([1, 5])
    with col1:
        ask_button = st.button("🚀 Ask", type="primary", use_container_width=True)
    
    # Process question
    if ask_button and question:
        with st.spinner("🤔 Analyzing your data..."):
            result = st.session_state.agent.analyze(question, st.session_state.df)
            
            # Add to chat history
            st.session_state.chat_history.append({
                "role": "user",
                "content": question,
            })
            st.session_state.chat_history.append({
                "role": "assistant",
                "content": result["explanation"],
                "result": result["result"],
                "figure": result["figure"],
                "code": result["code"],
                "error": result["error"],
            })
    
    # Display chat history
    if st.session_state.chat_history:
        st.markdown("---")
        st.subheader("💭 Conversation History")
        
        for i, msg in enumerate(st.session_state.chat_history):
            if msg["role"] == "user":
                with st.chat_message("user"):
                    st.write(msg["content"])
            else:
                with st.chat_message("assistant"):
                    st.write(msg["content"])
                    
                    # Show error if any
                    if msg.get("error"):
                        st.error(f"❌ Error: {msg['error']}")
                    
                    # Show code (collapsible)
                    if msg.get("code"):
                        with st.expander("🔍 View Generated Code"):
                            st.code(msg["code"], language="python")
                    
                    # Show result table
                    if msg.get("result") is not None:
                        result = msg["result"]
                        if isinstance(result, pd.DataFrame):
                            st.dataframe(result, use_container_width=True)
                        elif isinstance(result, pd.Series):
                            st.dataframe(result.to_frame(), use_container_width=True)
                        elif isinstance(result, (int, float, str)):
                            st.metric("Result", result)
                    
                    # Show visualization
                    if msg.get("figure") is not None:
                        st.plotly_chart(msg["figure"], use_container_width=True)
    
    # Footer
    st.markdown("---")
    st.caption("💡 Tip: You can ask follow-up questions that reference previous results!")


if __name__ == "__main__":
    main()

