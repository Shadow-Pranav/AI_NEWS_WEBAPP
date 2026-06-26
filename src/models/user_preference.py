"""
User preferences model
"""
from dataclasses import dataclass, asdict
from typing import List
import json
import os


@dataclass
class UserPreferences:
    """User preferences data model"""
    
    preferred_country: str = 'us'
    preferred_categories: List[str] = None
    articles_per_page: int = 20
    show_images: bool = True
    theme: str = 'light'
    saved_searches: List[str] = None
    
    def __post_init__(self):
        if self.preferred_categories is None:
            self.preferred_categories = ['general']
        if self.saved_searches is None:
            self.saved_searches = []
    
    def to_dict(self) -> dict:
        """Convert to dictionary"""
        return asdict(self)
    
    def to_json(self) -> str:
        """Convert to JSON string"""
        return json.dumps(self.to_dict(), indent=2)
    
    @classmethod
    def from_dict(cls, data: dict) -> 'UserPreferences':
        """Create from dictionary"""
        return cls(**data)
    
    @classmethod
    def from_json(cls, json_str: str) -> 'UserPreferences':
        """Create from JSON string"""
        data = json.loads(json_str)
        return cls.from_dict(data)
    
    def save_to_file(self, filepath: str):
        """Save preferences to file"""
        os.makedirs(os.path.dirname(filepath), exist_ok=True)
        with open(filepath, 'w') as f:
            f.write(self.to_json())
    
    @classmethod
    def load_from_file(cls, filepath: str) -> 'UserPreferences':
        """Load preferences from file"""
        if os.path.exists(filepath):
            with open(filepath, 'r') as f:
                return cls.from_json(f.read())
        return cls()
