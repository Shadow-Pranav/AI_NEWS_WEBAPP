"""
Main Streamlit application entry point
Handles routing and page management
"""
import streamlit as st
import os
from config import APP_CONFIG
from src.components.sidebar import (
    app_header, navigation_menu, about_section, settings_section
)
from src.utils.cache_manager import setup_caching
from src.pages import home, trending, categories, search, favorites

# =====================
# Page Configuration
# =====================
st.set_page_config(
    page_title=APP_CONFIG['app_name'],
    page_icon=APP_CONFIG['app_icon'],
    layout=APP_CONFIG['layout'],
    initial_sidebar_state="expanded"
)

# =====================
# Custom CSS (Optional)
# =====================
def load_custom_css():
    """Load custom CSS styling"""
    try:
        with open('static/css/styles.css', 'r') as f:
            st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)
    except FileNotFoundError:
        pass

load_custom_css()

# =====================
# Initialize Session State
# =====================
def initialize_session_state():
    """Initialize Streamlit session state"""
    if 'favorites' not in st.session_state:
        st.session_state.favorites = []
    if 'settings' not in st.session_state:
        st.session_state.settings = {
            'theme': 'light',
            'show_images': True
        }

initialize_session_state()

# =====================
# Setup Caching
# =====================
setup_caching()

# =====================
# Create Data Directories
# =====================
def create_data_directories():
    """Create necessary data directories"""
    directories = [
        'data/cache',
        'data/logs',
        'data/exports',
        'data/user_data'
    ]
    
    for directory in directories:
        os.makedirs(directory, exist_ok=True)

create_data_directories()

# =====================
# Sidebar Navigation
# =====================
app_header()
selected_page = navigation_menu()
about_section()
st.sidebar.divider()
settings = settings_section()
st.session_state.settings = settings

# =====================
# Page Routing
# =====================
pages = {
    'home': home,
    'trending': trending,
    'categories': categories,
    'search': search,
    'favorites': favorites
}

# Display selected page
if selected_page in pages:
    pages[selected_page].show()
else:
    st.error(f"Page '{selected_page}' not found")

# =====================
# Footer
# =====================
st.divider()
st.markdown("""
<div style='text-align: center; padding: 20px;'>
    <p>Made with ❤️ using Streamlit | Powered by NewsAPI</p>
    <p style='font-size: 0.85em;'>© 2025 AI News Hub. All rights reserved.</p>
</div>
""", unsafe_allow_html=True)
