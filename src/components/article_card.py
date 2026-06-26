"""
Article card display component
"""
import streamlit as st
from datetime import datetime
from typing import Dict
def display_article_card(article: Dict, show_image: bool = True) -> None:
# 
# Display a single article in card format
# Args:
# article: Dictionary containing article data
# show_image: Whether to display article image
# 
    with st.container():
        if show_image and article.get('urlToImage'):
            col1, col2 = st.columns([1, 3])
            with col1:
                st.image(article['urlToImage'], width=200)
            with col2:
                display_article_content(article)
        else:
            display_article_content(article)
       
        st.divider()
def display_article_content(article: Dict) -> None:
   """
   Display article content (title, description, metadata)
   
   Args:
       article: Dictionary containing article data
   """
   st.subheader(article.get('title', 'No Title'))
   
   # Publication info
   source = article.get('source', 'Unknown')
   published_at = format_date(article.get('publishedAt', ''))
   col1, col2 = st.columns(2)
   with col1:
       st.caption(f" {source}")
   with col2:
       st.caption(f" {published_at}")
   
   # Description
   st.write(article.get('description', 'No description available'))
   
   # Read more button
   url = article.get('url', '#')
   st.link_button("Read Full Article", url, use_container_width=True)
def format_date(date_string: str) -> str:
   """
   Format ISO date string to readable format
   
   Args:
       date_string: ISO format date string
       
   Returns:
       Formatted date string
   """
   try:
       date_obj = datetime.fromisoformat(date_string.replace('Z', '+00:00'))
       return date_obj.strftime('%B %d, %Y')
   except:
       return date_string