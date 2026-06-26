"""
Search results page
"""
import streamlit as st
from src.api.news_client import NewsAPIClient
from src.api.api_utils import format_article_response
from src.components.article_card import display_article_card
from src.components.search_bar import search_bar, date_range_filter
from src.components.filters import sort_filter, articles_per_page_filter


def show():
    """Display search page"""
    st.title("🔍 Search Articles")
    
    # Search input
    search_query = search_bar("Search for news articles...")
    
    # Sidebar filters
    with st.sidebar:
        st.subheader("Search Filters")
        sort_by = sort_filter()
        page_size = articles_per_page_filter()
        from_date, to_date = date_range_filter()
    
    # Search when query is provided
    if search_query:
        client = NewsAPIClient()
        
        with st.spinner(f"Searching for '{search_query}'..."):
            response = client.search_everything(
                query=search_query,
                sort_by=sort_by,
                page_size=page_size,
                from_date=from_date,
                to_date=to_date
            )
        
        if response.get('status') == 'ok' and response.get('articles'):
            articles = format_article_response(response)
            
            st.success(f"Found {response.get('totalResults', 0)} results")
            
            for article in articles:
                display_article_card(article, show_image=True)
        else:
            st.warning(f"No results found for '{search_query}'")
    else:
        st.info("Enter a search query to find articles")
