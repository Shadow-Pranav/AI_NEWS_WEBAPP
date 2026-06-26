"""
API utility functions
"""
from typing import Dict, List
def format_article_response(raw_response: Dict) -> List[Dict]:
   """
   Format raw API response into standardized article format
   
   Args:
       raw_response: Raw response from NewsAPI
       
   Returns:
       List of formatted articles
   """
   articles = raw_response.get('articles', [])
   
   formatted = []
   for article in articles:
       formatted_article = {
           'title': article.get('title', 'No Title'),
           'description': article.get('description', 'No Description'),
           'url': article.get('url', '#'),
           'urlToImage': article.get('urlToImage', None),
           'publishedAt': article.get('publishedAt', ''),
           'source': article.get('source', {}).get('name', 'Unknown'),
           'author': article.get('author', 'Unknown Author'),
           'content': article.get('content', '')
       }
       formatted.append(formatted_article)
   
   return formatted
def is_valid_country_code(country_code: str) -> bool:
   """
   Validate if country code is valid ISO 3166-1 alpha-2 code
   
   Args:
       country_code: Country code to validate
       
   Returns:
       Boolean indicating validity
   """
   valid_countries = [
       'ae', 'ar', 'at', 'au', 'be', 'bg', 'br', 'ca', 'ch', 'cn',
       'co', 'cu', 'cz', 'de', 'eg', 'fr', 'gb', 'gr', 'hk', 'hu',
       'id', 'ie', 'il', 'in', 'it', 'jp', 'kr', 'lt', 'lv', 'ma',
       'mx', 'my', 'ng', 'nl', 'no', 'nz', 'ph', 'pl', 'pt', 'ro',
       'ru', 'sa', 'se', 'sg', 'sk', 'th', 'tr', 'tw', 'ua', 'us',
       've', 'za'
   ]
   return country_code.lower() in valid_countries