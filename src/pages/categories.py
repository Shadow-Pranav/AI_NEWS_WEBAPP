"""
Category-based news browsing
"""
import streamlit as st
from src.api.news_client import NewsAPIClient
from src.api.api_utils import format_article_response
from src.components.article_card import display_article_card
from src.components.filters import category_filter


def show():
    """Display categories page"""
    st.title("🏷️ Browse by Category")
    
    # Sidebar filter
    with st.sidebar:
        st.subheader("Filters")
        category = category_filter()
    
    client = NewsAPIClient()
    
    with st.spinner(f"Fetching {category} news..."):
        response = client.get_top_headlines(
            category=category,
            page_size=30
        )
    
    if response.get('status') == 'ok' and response.get('articles'):
        articles = format_article_response(response)
        
        st.success(f"Found {len(articles)} articles in {category}")
        
        for article in articles:
            display_article_card(article, show_image=True)
    else:
        st.warning(f"No articles found in {category} category.")
