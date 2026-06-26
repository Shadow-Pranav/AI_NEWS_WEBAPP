"""
Sidebar components
"""
import streamlit as st


def app_header():
    """Display application header in sidebar"""
    st.sidebar.title("📰 AI News Hub")
    st.sidebar.markdown("Your personal news aggregator powered by AI")


def navigation_menu():
    """
    Display navigation menu
    
    Returns:
        Selected page
    """
    pages = {
        "🏠 Home": "home",
        "🔥 Trending": "trending",
        "🏷️ Categories": "categories",
        "🔍 Search": "search",
        "⭐ Favorites": "favorites"
    }
    
    selected_page = st.sidebar.radio(
        "Navigation",
        options=list(pages.keys())
    )
    
    return pages[selected_page]


def about_section():
    """Display about section in sidebar"""
    with st.sidebar.expander("ℹ️ About"):
        st.write("""
        **AI News Hub** is a web application that:
        - Fetches latest news from around the world
        - Provides advanced search and filtering
        - Allows you to save favorite articles
        - Offers category-based browsing
        """)


def settings_section():
    """Display settings in sidebar"""
    with st.sidebar.expander("⚙️ Settings"):
        theme = st.selectbox(
            "Theme",
            options=["Light", "Dark"],
            index=0
        )
        articles_display = st.checkbox(
            "Show article images",
            value=True
        )
        return {
            'theme': theme,
            'show_images': articles_display
        }
