"""
Data processing utilities
"""
import pandas as pd
from typing import List, Dict


def articles_to_dataframe(articles: List[Dict]) -> pd.DataFrame:
    """
    Convert list of articles to pandas DataFrame
    
    Args:
        articles: List of article dictionaries
        
    Returns:
        DataFrame with article data
    """
    if not articles:
        return pd.DataFrame()
    
    df = pd.DataFrame(articles)
    return df


def filter_articles_by_date(articles: List[Dict], 
                           from_date: str = None,
                           to_date: str = None) -> List[Dict]:
    """
    Filter articles by date range
    
    Args:
        articles: List of articles
        from_date: Start date (YYYY-MM-DD)
        to_date: End date (YYYY-MM-DD)
        
    Returns:
        Filtered list of articles
    """
    filtered = articles
    
    if from_date or to_date:
        df = articles_to_dataframe(articles)
        df['publishedAt'] = pd.to_datetime(df['publishedAt'])
        
        if from_date:
            df = df[df['publishedAt'] >= from_date]
        if to_date:
            df = df[df['publishedAt'] <= to_date]
        
        filtered = df.to_dict('records')
    
    return filtered


def remove_duplicates(articles: List[Dict]) -> List[Dict]:
    """
    Remove duplicate articles based on title
    
    Args:
        articles: List of articles
        
    Returns:
        List with duplicates removed
    """
    seen = set()
    unique_articles = []
    
    for article in articles:
        title = article.get('title', '')
        if title not in seen:
            seen.add(title)
            unique_articles.append(article)
    
    return unique_articles


def get_article_statistics(articles: List[Dict]) -> Dict:
    """
    Get statistics about articles
    
    Args:
        articles: List of articles
        
    Returns:
        Dictionary with statistics
    """
    if not articles:
        return {}
    
    df = articles_to_dataframe(articles)
    
    stats = {
        'total_articles': len(articles),
        'unique_sources': df['source'].nunique() if 'source' in df.columns else 0,
        'date_range': {
            'earliest': df['publishedAt'].min() if 'publishedAt' in df.columns else None,
            'latest': df['publishedAt'].max() if 'publishedAt' in df.columns else None
        }
    }
    
    return stats
