"""
Centralized configuration management
"""
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# =====================
# API Configuration
# =====================
NEWS_API_KEY = os.getenv('NEWS_API_KEY')
NEWS_API_BASE_URL = 'https://newsapi.org/v2/'

# =====================
# Application Configuration
# =====================
APP_CONFIG = {
    'app_name': 'AI News Hub',
    'app_icon': '📰',
    'version': '1.0.0',
    'debug': os.getenv('DEBUG', 'False').lower() == 'true',
    'layout': 'wide'
}

# =====================
# Cache Configuration
# =====================
CACHE_CONFIG = {
    'ttl': int(os.getenv('CACHE_TTL', '3600')),  # 1 hour
    'max_entries': int(os.getenv('MAX_CACHE_SIZE', '1000'))
}

# =====================
# Logging Configuration
# =====================
LOG_CONFIG = {
    'log_level': os.getenv('LOG_LEVEL', 'INFO'),
    'log_file': 'd'
    'ata/logs/app.log'
}

# =====================
# Data Paths
# =====================
DATA_PATHS = {
    'cache': 'data/cache',
    'logs': 'data/logs',
    'exports': 'data/exports',
    'user_data': 'data/user_data'
}

# =====================
# Validation
# =====================
if not NEWS_API_KEY:
    raise ValueError("NEWS_API_KEY not found in .env file")
