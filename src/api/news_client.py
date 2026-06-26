"""
NewsAPI client wrapper with error handling and caching
"""
import requests
import streamlit as st
from typing import Dict, List, Optional
from config import NEWS_API_KEY, NEWS_API_BASE_URL
class NewsAPIClient:
   """Handles all NewsAPI interactions"""
   
   def __init__(self):
       self.api_key = NEWS_API_KEY
       self.base_url = NEWS_API_BASE_URL
       self.timeout = 10  # Request timeout in seconds
       
   def get_top_headlines(self, country: str = 'us', 
                        category: str = None, 
                        page_size: int = 20) -> Dict:
       """
       Fetch top headlines from NewsAPI
       
       Args:
           country: ISO 3166-1 alpha-2 country code (e.g., 'us', 'in')
           category: News category (business, entertainment, health, science, sports, te
           page_size: Number of articles to fetch (max 100)
           
       Returns:
           Dictionary with articles and metadata
       """
       endpoint = f"{self.base_url}top-headlines"
       
       params = {
           'apiKey': self.api_key,
           'country': country,
           'pageSize': min(page_size, 100)
       }
       
       if category:
           params['category'] = category
           
       try:
           response = requests.get(endpoint, params=params, timeout=self.timeout)
           response.raise_for_status()
           return response.json()
       except requests.exceptions.RequestException as e:
           st.error(f"Error fetching headlines: {str(e)}")
           return {'articles': [], 'status': 'error'}
   
   def search_everything(self, query: str, 
                        sort_by: str = 'relevancy',
                        page_size: int = 20,
                        from_date: str = None,
                        to_date: str = None) -> Dict:
       """
       Search for articles using NewsAPI everything endpoint
       
       Args:
           query: Search query string
           sort_by: Sort results by relevancy, popularity, or publishedAt
           page_size: Number of articles to fetch
           from_date: Start date (YYYY-MM-DD)
           to_date: End date (YYYY-MM-DD)
           
       Returns:
           Dictionary with articles and metadata
       """
       endpoint = f"{self.base_url}everything"
       
       params = {
           'q': query,
           'apiKey': self.api_key,
           'sortBy': sort_by,
           'pageSize': min(page_size, 100),
           'language': 'en'
       }
       
       if from_date:
           params['from'] = from_date
       if to_date:
           params['to'] = to_date
           
       try:
           response = requests.get(endpoint, params=params, timeout=self.timeout)
           response.raise_for_status()
           return response.json()
       except requests.exceptions.RequestException as e:
           st.error(f"Error searching articles: {str(e)}")
           return {'articles': [], 'status': 'error'}