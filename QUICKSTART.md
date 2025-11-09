# Quick Start Guide

## Step-by-Step Instructions to Run the App

### Step 1: Install Dependencies

```bash
pip install -r requirements.txt
```

Or if you prefer using pip3:

```bash
pip3 install -r requirements.txt
```

### Step 2: Set Up Environment Variables

Create a `.env` file with your OpenAI API key:

```bash
python3 setup_env.py
```

Then edit the `.env` file and replace `your_openai_api_key_here` with your actual OpenAI API key.

**OR** create it manually:

```bash
echo "OPENAI_API_KEY=your_actual_api_key_here" > .env
echo "OPENAI_MODEL=gpt-4o" >> .env
```

> **Get your API key**: https://platform.openai.com/api-keys

### Step 3: Run the Application

```bash
streamlit run src/app_streamlit.py
```

The app will automatically open in your browser at `http://localhost:8501`

### Step 4: Use the App

1. **Load Data**: Click "📊 Load Sample Dataset" in the sidebar, or upload your own CSV file
2. **Ask Questions**: Type questions like:
   - "What is the average sales by region?"
   - "Show me the top 10 products by profit"
   - "Plot monthly total sales"
3. **View Results**: See tables, charts, and explanations!

## Troubleshooting

### "ModuleNotFoundError"
- Make sure you installed dependencies: `pip install -r requirements.txt`

### "OPENAI_API_KEY is not set"
- Make sure you created a `.env` file with your API key
- Check that the `.env` file is in the project root directory

### "Streamlit command not found"
- Install streamlit: `pip install streamlit`
- Or use: `python3 -m streamlit run src/app_streamlit.py`

