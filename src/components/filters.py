"""
Filter components for news filtering
"""
import streamlit as st
from src.api.api_utils import is_valid_country_code
def country_filter() -> str:
   """
   Display country selection filter
   
   Returns:
       Selected country code
   """
   countries = {
       'United States': 'us',
       'India': 'in',
       'United Kingdom': 'gb',
       'Canada': 'ca',
       'Australia': 'au',
       'Germany': 'de',
       'France': 'fr',
       'Japan': 'jp',
       'Brazil': 'br',
       'Mexico': 'mx'
   }
   
   selected_country = st.selectbox(
       "Select Country",
       options=list(countries.keys()),
       index=0
   )
   
   return countries[selected_country]
def category_filter() -> str:
   """
   Display category selection filter
   
   Returns:
       Selected category
   """
   categories = [
       'general',
       'business',
       'entertainment',
       'health',
       'science',
       'sports',
       'technology'
   ]
   
   selected_category = st.selectbox(
       "Select Category",
       options=categories,
       index=0
   )
   
   return selected_category
def sort_filter() -> str:
   """
   Display sort option filter
   
   Returns:
       Selected sort option
   """
   sort_options = {
       'Relevance': 'relevancy',
       'Latest': 'publishedAt',
       'Popularity': 'popularity'
   }
   
   selected_sort = st.selectbox(
       "Sort By",
       options=list(sort_options.keys())
   )
   
   return sort_options[selected_sort]
def articles_per_page_filter() -> int:
   """
   Display articles per page filter
   
   Returns:
       Selected number of articles
   """
   return st.slider(
       "Articles per page",
       min_value=5,
       max_value=100,
       value=20,
       step=5
   )