"""
Korean NLP Toolkit

A comprehensive Python toolkit for Korean natural language processing.
"""

from .preprocessing import KoreanTextPreprocessor
from .morphology import KoreanMorphAnalyzer
from .tokenization import KoreanTokenizer
from .utils import KoreanTextUtils

__version__ = "0.1.0"
__author__ = "Korean NLP Toolkit Team"

class KoreanTextProcessor:
    """Main interface for Korean NLP processing."""
    
    def __init__(self):
        self.preprocessor = KoreanTextPreprocessor()
        self.morph_analyzer = KoreanMorphAnalyzer()
        self.tokenizer = KoreanTokenizer()
        self.text_utils = KoreanTextUtils()
    
    def preprocess(self, text):
        """Preprocess Korean text."""
        return self.preprocessor.clean(text)
    
    def tokenize(self, text):
        """Tokenize Korean text."""
        return self.tokenizer.tokenize(text)
    
    def pos_tag(self, tokens):
        """Perform POS tagging on tokens."""
        return self.morph_analyzer.pos_tag(tokens)
    
    def extract_morphemes(self, text):
        """Extract morphemes from text."""
        return self.morph_analyzer.analyze(text)

__all__ = [
    "KoreanTextProcessor",
    "KoreanTextPreprocessor", 
    "KoreanMorphAnalyzer",
    "KoreanTokenizer",
    "KoreanTextUtils"
]
