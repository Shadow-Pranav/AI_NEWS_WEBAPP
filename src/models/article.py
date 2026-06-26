"""
Article data model
"""
from dataclasses import dataclass
from datetime import datetime
from typing import Optional


@dataclass
class Article:
    """Article data model"""
    
    title: str
    description: str
    url: str
    urlToImage: Optional[str] = None
    publishedAt: Optional[str] = None
    source: Optional[str] = None
    author: Optional[str] = None
    content: Optional[str] = None
    category: Optional[str] = None
    
    def to_dict(self) -> dict:
        """Convert to dictionary"""
        return {
            'title': self.title,
            'description': self.description,
            'url': self.url,
            'urlToImage': self.urlToImage,
            'publishedAt': self.publishedAt,
            'source': self.source,
            'author': self.author,
            'content': self.content,
            'category': self.category
        }
    
    @classmethod
    def from_dict(cls, data: dict) -> 'Article':
        """Create from dictionary"""
        return cls(
            title=data.get('title', ''),
            description=data.get('description', ''),
            url=data.get('url', ''),
            urlToImage=data.get('urlToImage'),
            publishedAt=data.get('publishedAt'),
            source=data.get('source'),
            author=data.get('author'),
            content=data.get('content'),
            category=data.get('category')
        )
