# Installation Guide

## Prerequisites
- Python 3.8 or higher
- pip (Python package manager)
- NewsAPI key from https://newsapi.org

## Step-by-Step Installation

### 1. Clone/Download the Project
cd your-projects-directory

### 2. Create Virtual Environment
python -m venv venv

### 3. Activate Virtual Environment
**Windows:**
venv\Scripts\activate

**macOS/Linux:**
source venv/bin/activate


### 4. Install Dependencies
pip install -r requirements.txt


### 5. Configure Environment Variables
Create `.env` file in project root and add:

NEWS_API_KEY=your_api_key_here
DEBUG=True
LOG_LEVEL=INFO
CACHE_TTL=3600
MAX_CACHE_SIZE=1000


### 6. Create Data Directories
The app creates these automatically on first run.

### 7. Run the Application
streamlit run app.py


The app will open at `http://localhost:8501`

## Troubleshooting

### Issue: ModuleNotFoundError
**Solution:** Ensure virtual environment is activated and dependencies are installed.

### Issue: NEWS_API_KEY not found
**Solution:** Check `.env` file exists in project root with correct API key.

### Issue: Port already in use
**Solution:** Run on different port:

streamlit run app.py --server.port 8502
undefined