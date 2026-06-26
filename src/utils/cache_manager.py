"""
Cache management utilities
"""
import streamlit as st
from datetime import datetime, timedelta
import os
import json


def setup_caching():
    """Initialize caching configuration"""
    if 'cache' not in st.session_state:
        st.session_state.cache = {}
    if 'cache_timestamps' not in st.session_state:
        st.session_state.cache_timestamps = {}


@st.cache_data(ttl=3600)
def cache_api_response(query: str, response: dict) -> dict:
    """
    Cache API response with TTL
    
    Args:
        query: Query string as cache key
        response: API response to cache
        
    Returns:
        Cached response
    """
    return response


def get_cache_file_path(cache_type: str, filename: str) -> str:
    """
    Get path for cache file
    
    Args:
        cache_type: Type of cache (articles, searches, etc)
        filename: Filename for cache
        
    Returns:
        Full path to cache file
    """
    cache_dir = f"data/cache/{cache_type}"
    os.makedirs(cache_dir, exist_ok=True)
    return os.path.join(cache_dir, f"{filename}.json")


def save_to_cache(cache_type: str, filename: str, data: dict):
    """
    Save data to cache file
    
    Args:
        cache_type: Type of cache
        filename: Filename for cache
        data: Data to cache
    """
    cache_path = get_cache_file_path(cache_type, filename)
    
    with open(cache_path, 'w') as f:
        json.dump({
            'data': data,
            'timestamp': datetime.now().isoformat()
        }, f, indent=2)


def load_from_cache(cache_type: str, filename: str, ttl: int = 3600) -> dict:
    """
    Load data from cache file if not expired
    
    Args:
        cache_type: Type of cache
        filename: Filename to load
        ttl: Time to live in seconds
        
    Returns:
        Cached data or None if expired/not found
    """
    cache_path = get_cache_file_path(cache_type, filename)
    
    if not os.path.exists(cache_path):
        return None
    
    with open(cache_path, 'r') as f:
        cache_data = json.load(f)
    
    # Check if cache is expired
    timestamp = datetime.fromisoformat(cache_data['timestamp'])
    if datetime.now() - timestamp > timedelta(seconds=ttl):
        return None
    
    return cache_data['data']