"""
Trending news page
"""
import streamlit as st
from src.api.news_client import NewsAPIClient
from src.api.api_utils import format_article_response
from src.components.article_card import display_article_card


def show():
    """Display trending page"""
    st.title("🔥 Trending Now")
    
    st.info("Showing most popular articles from the past week")
    
    client = NewsAPIClient()
    
    with st.spinner("Fetching trending articles..."):
        response = client.get_top_headlines(
            country='us',
            page_size=50
        )
    
    if response.get('status') == 'ok' and response.get('articles'):
        articles = format_article_response(response)[:10]  # Top 10
        
        st.success(f"Top {len(articles)} trending articles")
        
        for article in articles:
            display_article_card(article, show_image=True)
    else:
        st.warning("Unable to fetch trending articles.")
