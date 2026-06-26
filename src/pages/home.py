"""
Home page with latest news and trending topics
"""
import streamlit as st
from src.api.news_client import NewsAPIClient
from src.api.api_utils import format_article_response
from src.components.article_card import display_article_card
from src.components.filters import country_filter, articles_per_page_filter


def show():
    """Display home page"""
    st.title("🏠 Latest Headlines")
    
    # Sidebar filters
    with st.sidebar:
        st.subheader("Filters")
        country = country_filter()
        page_size = articles_per_page_filter()
    
    # Fetch headlines
    client = NewsAPIClient()
    
    with st.spinner("Fetching headlines..."):
        response = client.get_top_headlines(
            country=country,
            page_size=page_size
        )
    
    # Display articles
    if response.get('status') == 'ok' and response.get('articles'):
        articles = format_article_response(response)
        
        st.success(f"Found {len(articles)} articles")
        
        for article in articles:
            display_article_card(article, show_image=True)
    else:
        st.warning("No articles found. Please try again.")
