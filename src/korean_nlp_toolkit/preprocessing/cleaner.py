"""
Korean Text Cleaner

Provides text cleaning functionality for Korean text processing.
"""

import re
import regex


class KoreanTextCleaner:
    """Korean text cleaning utilities."""
    
    def __init__(self):
        # Patterns for cleaning
        self.url_pattern = re.compile(r'https?://\S+|www\.\S+')
        self.email_pattern = re.compile(r'\S+@\S+\.\S+')
        self.html_pattern = re.compile(r'<[^>]+>')
        self.special_char_pattern = re.compile(r'[^\w\s\uac00-\ud7af\u3130-\u318f\u1100-\u11ff\ua960-\ua97f\ud7b0-\ud7ff]')
        self.multiple_spaces_pattern = re.compile(r'\s+')
        self.english_pattern = re.compile(r'[a-zA-Z]+')
        self.number_pattern = re.compile(r'\d+')
        
    def clean(self, text, remove_urls=True, remove_emails=True, remove_html=True, 
              remove_special_chars=True, remove_english=False, remove_numbers=False):
        """
        Clean Korean text.
        
        Args:
            text (str): Input text to clean
            remove_urls (bool): Remove URLs
            remove_emails (bool): Remove email addresses
            remove_html (bool): Remove HTML tags
            remove_special_chars (bool): Remove special characters
            remove_english (bool): Remove English text
            remove_numbers (bool): Remove numbers
            
        Returns:
            str: Cleaned text
        """
        if not text or not isinstance(text, str):
            return ""
        
        cleaned = text
        
        # Remove URLs
        if remove_urls:
            cleaned = self.url_pattern.sub(' ', cleaned)
        
        # Remove emails
        if remove_emails:
            cleaned = self.email_pattern.sub(' ', cleaned)
        
        # Remove HTML tags
        if remove_html:
            cleaned = self.html_pattern.sub(' ', cleaned)
        
        # Remove special characters (keep Korean, spaces, basic punctuation)
        if remove_special_chars:
            cleaned = self.special_char_pattern.sub(' ', cleaned)
        
        # Remove English text
        if remove_english:
            cleaned = self.english_pattern.sub(' ', cleaned)
        
        # Remove numbers
        if remove_numbers:
            cleaned = self.number_pattern.sub(' ', cleaned)
        
        # Normalize whitespace
        cleaned = self.multiple_spaces_pattern.sub(' ', cleaned)
        cleaned = cleaned.strip()
        
        return cleaned
    
    def remove_noise(self, text):
        """Remove common noise patterns in Korean text."""
        noise_patterns = [
            r'[\u2600-\u26FF\u2700-\u27BF]',  # Symbols and pictographs
            r'[\uFE0F]',  # Variation selectors
            r'[\u203C-\u3299]',  # Miscellaneous symbols
            r'[\u1F000-\u1F9FF]',  # Emoticons and symbols
        ]
        
        cleaned = text
        for pattern in noise_patterns:
            cleaned = re.sub(pattern, ' ', cleaned)
        
        return cleaned
    
    def filter_korean_only(self, text):
        """Keep only Korean characters and basic punctuation."""
        korean_pattern = re.compile(r'[^ \n\r\t\.,!?;:()\[\]{}"\'\uac00-\ud7af\u3130-\u318f\u1100-\u11ff\ua960-\ua97f\ud7b0-\ud7ff]')
        return korean_pattern.sub(' ', text)
