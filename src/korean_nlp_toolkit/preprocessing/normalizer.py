"""
Korean Text Normalizer

Provides text normalization functionality for Korean text processing.
"""

import re
import hgtk


class KoreanTextNormalizer:
    """Korean text normalization utilities."""
    
    def __init__(self):
        self.spacing_pattern = re.compile(r'([^\s])([^\s])')
        self.punctuation_pattern = re.compile(r'([.,!?;:])')
        
    def normalize(self, text, correct_spacing=True, normalize_punctuation=True, 
                  decompose_hangul=False, compose_hangul=False):
        """
        Normalize Korean text.
        
        Args:
            text (str): Input text to normalize
            correct_spacing (bool): Correct spacing issues
            normalize_punctuation (bool): Normalize punctuation
            decompose_hangul (bool): Decompose Hangul characters
            compose_hangul (bool): Compose Hangul characters
            
        Returns:
            str: Normalized text
        """
        if not text or not isinstance(text, str):
            return ""
        
        normalized = text
        
        if correct_spacing:
            normalized = self._correct_spacing(normalized)
        
        if normalize_punctuation:
            normalized = self._normalize_punctuation(normalized)
        
        if decompose_hangul:
            normalized = self._decompose_hangul(normalized)
        elif compose_hangul:
            normalized = self._compose_hangul(normalized)
        
        return normalized
    
    def _correct_spacing(self, text):
        """Correct spacing issues in Korean text."""
        # Add space between Korean and English/numbers
        text = re.sub(r'([가-힣])([a-zA-Z0-9])', r'\1 \2', text)
        text = re.sub(r'([a-zA-Z0-9])([가-힣])', r'\1 \2', text)
        
        # Fix multiple spaces
        text = re.sub(r'\s+', ' ', text)
        
        return text.strip()
    
    def _normalize_punctuation(self, text):
        """Normalize punctuation in Korean text."""
        # Convert various quotation marks to standard ones
        text = text.replace('"', '"').replace('"', '"')
        text = text.replace(''', "'").replace(''', "'")
        text = text.replace('`', "'")
        
        # Ensure proper spacing around punctuation
        text = re.sub(r'\s*([.,!?;:])\s*', r'\1 ', text)
        text = re.sub(r'\s+', ' ', text)
        
        return text.strip()
    
    def _decompose_hangul(self, text):
        """Decompose Hangul characters into jamo."""
        try:
            return hgtk.text.decompose(text)
        except:
            return text
    
    def _compose_hangul(self, text):
        """Compose jamo into Hangul characters."""
        try:
            return hgtk.text.compose(text)
        except:
            return text
    
    def normalize_spacing_around_parentheses(self, text):
        """Normalize spacing around parentheses."""
        # Ensure proper spacing around parentheses
        text = re.sub(r'\s*\(\s*', ' (', text)
        text = re.sub(r'\s*\)\s*', ') ', text)
        text = re.sub(r'\s+', ' ', text)
        return text.strip()
    
    def fix_korean_spacing(self, text):
        """Fix common Korean spacing issues."""
        # Korean particles should be attached to preceding words
        particles = ['이', '가', '은', '는', '을', '를', '의', '에', '에서', '으로', '로', '과', '와', '도', '만']
        
        for particle in particles:
            # Remove space before particle
            text = re.sub(f'\\s+{particle}\\b', particle, text)
        
        return text
