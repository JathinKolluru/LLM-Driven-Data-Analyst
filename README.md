# LLM-Driven Data Analyst Agent

A ChatGPT-like application that analyzes tabular data via natural language. Upload a CSV file or connect to a database, ask questions in plain English, and get instant insights with visualizations.

## 🚀 Features

- **Natural Language Queries**: Ask questions about your data in plain English
- **CSV Upload**: Upload and analyze CSV files through a simple web interface
- **LLM-Powered Analysis**: Uses OpenAI GPT-4 to generate and execute pandas code
- **Interactive Visualizations**: Automatic generation of charts and graphs (bar charts, line charts, scatter plots, etc.)
- **Conversational Context**: Maintains conversation history for follow-up questions
- **Safe Code Execution**: Built-in safety checks to prevent malicious code execution
- **Sample Dataset**: Includes a sample dataset to get started immediately

## 📋 Tech Stack

- **Python 3.10+**
- **Streamlit**: Web UI framework
- **OpenAI API**: LLM integration (GPT-4o)
- **Pandas**: Data manipulation and analysis
- **Plotly**: Interactive visualizations
- **python-dotenv**: Environment variable management

## 🛠️ Installation

### Prerequisites

- Python 3.10 or higher
- OpenAI API key ([Get one here](https://platform.openai.com/api-keys))

### Setup Steps

1. **Clone or download this repository**

2. **Create a virtual environment** (recommended):
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On macOS/Linux
   # or
   venv\Scripts\activate  # On Windows
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables**:
   
   Option A - Use the setup script:
   ```bash
   python3 setup_env.py
   ```
   Then edit `.env` and add your OpenAI API key.
   
   Option B - Create manually:
   Create a `.env` file in the project root:
   ```bash
   touch .env
   ```
   
   Edit `.env` and add your OpenAI API key:
   ```
   OPENAI_API_KEY=your_openai_api_key_here
   OPENAI_MODEL=gpt-4o
   ```

## 🎯 Usage

### Running the Application

Start the Streamlit app:
```bash
streamlit run src/app_streamlit.py
```

The application will open in your default web browser at `http://localhost:8501`.

### Getting Started

1. **Load Data**:
   - Click "📊 Load Sample Dataset" in the sidebar to use the included sample data, OR
   - Upload your own CSV file using the file uploader

2. **Ask Questions**:
   - Type your question in natural language
   - Examples:
     - "What is the average sales by region?"
     - "Show me the top 10 products by profit"
     - "Plot monthly total sales for 2023"
     - "Compare average sales between regions"
     - "Group sales by category and show totals"

3. **View Results**:
   - See the analysis explanation
   - View data tables
   - Explore interactive visualizations
   - Check the generated code (expandable)

### Example Queries

- **Basic Analysis**: "What is the average sales by region?"
- **Top Items**: "Show me the top 10 products by profit"
- **Visualizations**: "Plot monthly total sales for 2023"
- **Grouping**: "Group sales by category and show totals"
- **Filtering**: "Show all orders with sales greater than $1000"
- **Comparisons**: "Compare average sales between regions"
- **Time Series**: "Show sales trends over time by month"

## 📁 Project Structure

```
.
├── README.md
├── requirements.txt
├── .env.example
├── data/
│   └── sample_superstore.csv
└── src/
    ├── __init__.py
    ├── config.py              # Configuration management
    ├── data_loader.py         # CSV loading and profiling
    ├── llm_client.py          # OpenAI API wrapper
    ├── agent.py               # Main analysis agent
    ├── visualization.py       # Plotting utilities
    ├── app_streamlit.py       # Streamlit UI
    └── utils/
        ├── __init__.py
        ├── logging_utils.py   # Logging setup
        ├── schema_utils.py    # Schema extraction
        └── safety.py          # Code safety validation
```

## 🔒 Safety Features

The application includes multiple safety mechanisms:

- **Static Code Analysis**: Validates generated code before execution
- **Restricted Execution Environment**: Only allows safe operations
- **Whitelisted Modules**: Only pandas, numpy, and plotly are allowed
- **Blocked Operations**: Prevents file I/O, network requests, and system calls

## 🎨 Features in Detail

### Data Loading
- Upload CSV files through the web UI
- Automatic data profiling (rows, columns, dtypes, null counts)
- Preview of loaded data

### LLM-Powered Analysis
- Generates pandas code based on natural language questions
- Executes code safely in a restricted environment
- Handles errors gracefully with retry logic

### Visualizations
- Automatic chart generation based on query intent
- Support for bar charts, line charts, scatter plots, histograms, pie charts
- Interactive Plotly visualizations

### Conversational Context
- Maintains conversation history
- Supports follow-up questions
- Context-aware code generation

## 🔮 Future Extensions

Potential enhancements for future versions:

- **SQL Database Support**: Connect to SQLite, PostgreSQL, MySQL, etc.
- **RAG Integration**: Enhanced context with document retrieval
- **Multi-file Analysis**: Analyze multiple datasets simultaneously
- **Export Results**: Download analysis results and visualizations
- **Custom Visualizations**: More chart types and customization options
- **Authentication**: User authentication and session management
- **Model Selection**: Support for other LLM providers (Anthropic, local models, etc.)
- **Code History**: Save and replay previous analyses
- **Batch Processing**: Analyze multiple questions at once

## 🐛 Troubleshooting

### Common Issues

1. **"OPENAI_API_KEY is not set"**
   - Make sure you've created a `.env` file with your API key
   - Check that the `.env` file is in the project root directory

2. **Import errors**
   - Ensure all dependencies are installed: `pip install -r requirements.txt`
   - Check that you're using Python 3.10+

3. **Code execution errors**
   - The LLM may generate code that doesn't work perfectly. Try rephrasing your question
   - Check the "View Generated Code" section to see what was executed

4. **Streamlit not starting**
   - Make sure Streamlit is installed: `pip install streamlit`
   - Check that you're running from the correct directory

## 📝 License

This project is provided as-is for educational and portfolio purposes.

## 🤝 Contributing

This is a portfolio project, but suggestions and improvements are welcome!

## 📧 Contact

For questions or issues, please open an issue in the repository.

---

**Built with ❤️ using Python, Streamlit, and OpenAI**

