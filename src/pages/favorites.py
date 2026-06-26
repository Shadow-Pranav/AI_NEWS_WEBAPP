"""
Favorites/Saved articles page
"""
import streamlit as st
from src.components.article_card import display_article_card
import json
import os


def show():
    """Display favorites page"""
    st.title("⭐ Saved Articles")
    
    # Load saved articles from session state or local storage
    favorites_file = 'data/user_data/favorites.json'
    
    if os.path.exists(favorites_file):
        with open(favorites_file, 'r') as f:
            favorites = json.load(f)
    else:
        favorites = []
    
    if favorites:
        st.success(f"You have {len(favorites)} saved articles")
        
        for article in favorites:
            col1, col2 = st.columns([10, 1])
            with col1:
                display_article_card(article, show_image=True)
            with col2:
                if st.button("❌", key=article['url']):
                    remove_favorite(article)
                    st.rerun()
    else:
        st.info("You haven't saved any articles yet. Start exploring and click 'Save Article' to add to favorites!")


def save_favorite(article: dict):
    """Save article to favorites"""
    favorites_file = 'data/user_data/favorites.json'
    
    # Ensure directory exists
    os.makedirs(os.path.dirname(favorites_file), exist_ok=True)
    
    # Load existing favorites
    if os.path.exists(favorites_file):
        with open(favorites_file, 'r') as f:
            favorites = json.load(f)
    else:
        favorites = []
    
    # Add new favorite if not already present
    if article not in favorites:
        favorites.append(article)
        
        with open(favorites_file, 'w') as f:
            json.dump(favorites, f, indent=2)
        
        st.success("Article saved to favorites!")


def remove_favorite(article: dict):
    """Remove article from favorites"""
    favorites_file = 'data/user_data/favorites.json'
    
    if os.path.exists(favorites_file):
        with open(favorites_file, 'r') as f:
            favorites = json.load(f)
        
        favorites = [fav for fav in favorites if fav['url'] != article['url']]
        
        with open(favorites_file, 'w') as f:
            json.dump(favorites, f, indent=2)
