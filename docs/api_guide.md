# API Integration Guide

## NewsAPI Endpoints Used

### 1. Top Headlines Endpoint
Fetch current top headlines.

**File Location:** `src/api/news_client.py` - `get_top_headlines()` method

**Parameters:**
- `country` (string): ISO 3166-1 alpha-2 country code
- `category` (string): Article category
- `page_size` (integer): Number of articles (1-100)

**Example Usage:**
from src.api.news_client import NewsAPIClient

client = NewsAPIClient()
response = client.get_top_headlines(
country='us',
category='technology',
page_size=20
)


### 2. Everything Endpoint
Search all articles matching a query.

**File Location:** `src/api/news_client.py` - `search_everything()` method

**Parameters:**
- `query` (string): Search keywords
- `sort_by` (string): relevancy, popularity, publishedAt
- `page_size` (integer): Number of articles
- `from_date` (string): Start date (YYYY-MM-DD)
- `to_date` (string): End date (YYYY-MM-DD)

**Example Usage:**
response = client.search_everything(
query='artificial intelligence',
sort_by='publishedAt',
page_size=30,
from_date='2025-01-01',
to_date='2025-01-31'
)


## API Response Handling

All responses are standardized through `format_article_response()` in `src/api/api_utils.py`

**Response Format:**
{
'title': 'Article Title',
'description': 'Brief description',
'url': 'https://example.com/article',
'urlToImage': 'https://example.com/image.jpg',
'publishedAt': '2025-01-01T12:00:00Z',
'source': 'Source Name',
'author': 'Author Name',
'content': 'Full article content'
}


## Error Handling

The client automatically handles:
- Network timeouts
- Invalid API keys
- Rate limiting
- Invalid parameters

Errors are caught and user-friendly messages displayed through Streamlit.
