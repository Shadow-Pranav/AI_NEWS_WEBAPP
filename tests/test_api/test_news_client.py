"""
Tests for NewsAPI client
"""
import pytest
from src.api.news_client import NewsAPIClient
from src.api.api_utils import is_valid_country_code


class TestNewsAPIClient:
    """Test cases for NewsAPIClient"""
    
    def setup_method(self):
        """Setup test fixtures"""
        self.client = NewsAPIClient()
    
    def test_client_initialization(self):
        """Test client initializes correctly"""
        assert self.client.api_key is not None
        assert self.client.base_url == 'https://newsapi.org/v2/'
    
    def test_get_top_headlines(self):
        """Test fetching top headlines"""
        response = self.client.get_top_headlines(
            country='us',
            page_size=5
        )
        
        assert response is not None
        assert 'articles' in response
    
    def test_search_everything(self):
        """Test searching articles"""
        response = self.client.search_everything(
            query='technology',
            page_size=5
        )
        
        assert response is not None
        assert 'articles' in response


class TestCountryValidation:
    """Test cases for country code validation"""
    
    def test_valid_country_code(self):
        """Test valid country codes"""
        assert is_valid_country_code('us') == True
        assert is_valid_country_code('in') == True
        assert is_valid_country_code('gb') == True
    
    def test_invalid_country_code(self):
        """Test invalid country codes"""
        assert is_valid_country_code('xx') == False
        assert is_valid_country_code('invalid') == False
