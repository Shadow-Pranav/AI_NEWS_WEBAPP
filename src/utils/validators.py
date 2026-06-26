"""
Input validation utilities
"""
import re


def validate_search_query(query: str) -> tuple:
    """
    Validate search query
    
    Args:
        query: Search query string
        
    Returns:
        Tuple of (is_valid, error_message)
    """
    if not query:
        return False, "Search query cannot be empty"
    
    if len(query) < 2:
        return False, "Search query must be at least 2 characters"
    
    if len(query) > 500:
        return False, "Search query cannot exceed 500 characters"
    
    return True, ""


def validate_api_key(api_key: str) -> bool:
    """
    Validate NewsAPI key format
    
    Args:
        api_key: API key to validate
        
    Returns:
        Boolean indicating validity
    """
    if not api_key or len(api_key) < 10:
        return False
    return True


def sanitize_input(user_input: str) -> str:
    """
    Sanitize user input to prevent injection
    
    Args:
        user_input: User input string
        
    Returns:
        Sanitized string
    """
    # Remove special characters except basic punctuation
    sanitized = re.sub(r'[<>\"\'%;()&+]', '', user_input)
    return sanitized.strip()


def validate_page_size(page_size: int) -> bool:
    """
    Validate page size for API requests
    
    Args:
        page_size: Number of items per page
        
    Returns:
        Boolean indicating validity
    """
    return 1 <= page_size <= 100
