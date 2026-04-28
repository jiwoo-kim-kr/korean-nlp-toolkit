"""
Korean Text Preprocessing Module

Provides text cleaning and preprocessing functionality for Korean text.
"""

from .cleaner import KoreanTextCleaner
from .normalizer import KoreanTextNormalizer

class KoreanTextPreprocessor:
    """Main class for Korean text preprocessing."""
    
    def __init__(self):
        self.cleaner = KoreanTextCleaner()
        self.normalizer = KoreanTextNormalizer()
    
    def clean(self, text):
        """Clean Korean text by removing noise and unwanted characters."""
        return self.cleaner.clean(text)
    
    def normalize(self, text):
        """Normalize Korean text (spacing, punctuation, etc.)."""
        return self.normalizer.normalize(text)
    
    def preprocess(self, text):
        """Full preprocessing pipeline."""
        text = self.clean(text)
        text = self.normalize(text)
        return text

__all__ = [
    "KoreanTextPreprocessor",
    "KoreanTextCleaner",
    "KoreanTextNormalizer"
]
