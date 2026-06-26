"""
Date utility functions
"""
from datetime import datetime, timedelta


def format_date(date_string: str, format_str: str = '%B %d, %Y') -> str:
    """
    Format ISO date string to readable format
    
    Args:
        date_string: ISO format date string
        format_str: Output format string
        
    Returns:
        Formatted date string
    """
    try:
        date_obj = datetime.fromisoformat(date_string.replace('Z', '+00:00'))
        return date_obj.strftime(format_str)
    except:
        return date_string


def get_date_range(days_back: int = 7) -> tuple:
    """
    Get date range for last N days
    
    Args:
        days_back: Number of days to look back
        
    Returns:
        Tuple of (start_date, end_date) as strings
    """
    end_date = datetime.now()
    start_date = end_date - timedelta(days=days_back)
    
    return str(start_date.date()), str(end_date.date())


def is_date_valid(date_string: str) -> bool:
    """
    Validate if date string is valid
    
    Args:
        date_string: Date string to validate (YYYY-MM-DD)
        
    Returns:
        Boolean indicating validity
    """
    try:
        datetime.strptime(date_string, '%Y-%m-%d')
        return True
    except:
        return False


def time_ago(date_string: str) -> str:
    """
    Convert date to relative time (e.g., "2 hours ago")
    
    Args:
        date_string: ISO format date string
        
    Returns:
        Relative time string
    """
    try:
        date_obj = datetime.fromisoformat(date_string.replace('Z', '+00:00'))
        now = datetime.now(date_obj.tzinfo)
        diff = now - date_obj
        
        seconds = diff.total_seconds()
        
        if seconds < 60:
            return "just now"
        elif seconds < 3600:
            return f"{int(seconds // 60)} minutes ago"
        elif seconds < 86400:
            return f"{int(seconds // 3600)} hours ago"
        else:
            return f"{int(seconds // 86400)} days ago"
    except:
        return date_string
