#!/usr/bin/env python3
"""
Test cases for Korean text preprocessing functionality.
"""

import sys
import os
import unittest

# Add the src directory to the path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from korean_nlp_toolkit.preprocessing import KoreanTextPreprocessor, KoreanTextCleaner, KoreanTextNormalizer


class TestKoreanTextCleaner(unittest.TestCase):
    """Test cases for KoreanTextCleaner."""
    
    def setUp(self):
        self.cleaner = KoreanTextCleaner()
    
    def test_clean_basic(self):
        """Test basic text cleaning."""
        text = "안녕하세요! 한국어 텍스트입니다."
        cleaned = self.cleaner.clean(text)
        self.assertIsInstance(cleaned, str)
        self.assertIn("안녕하세요", cleaned)
        self.assertIn("한국어", cleaned)
    
    def test_remove_urls(self):
        """Test URL removal."""
        text = "홈페이지는 https://example.com 입니다."
        cleaned = self.cleaner.clean(text, remove_urls=True)
        self.assertNotIn("https://example.com", cleaned)
        self.assertIn("홈페이지는", cleaned)
    
    def test_remove_emails(self):
        """Test email removal."""
        text = "연락처는 test@example.com 입니다."
        cleaned = self.cleaner.clean(text, remove_emails=True)
        self.assertNotIn("test@example.com", cleaned)
        self.assertIn("연락처는", cleaned)
    
    def test_remove_html(self):
        """Test HTML tag removal."""
        text = "이것은 <b>굵은</b> 글씨입니다."
        cleaned = self.cleaner.clean(text, remove_html=True)
        self.assertNotIn("<b>", cleaned)
        self.assertNotIn("</b>", cleaned)
        self.assertIn("굵은", cleaned)
    
    def test_filter_korean_only(self):
        """Test Korean-only filtering."""
        text = "안녕 Hello 123 World"
        filtered = self.cleaner.filter_korean_only(text)
        self.assertIn("안녕", filtered)
        self.assertNotIn("Hello", filtered)
        self.assertNotIn("123", filtered)


class TestKoreanTextNormalizer(unittest.TestCase):
    """Test cases for KoreanTextNormalizer."""
    
    def setUp(self):
        self.normalizer = KoreanTextNormalizer()
    
    def test_normalize_basic(self):
        """Test basic normalization."""
        text = "안녕하세요"
        normalized = self.normalizer.normalize(text)
        self.assertIsInstance(normalized, str)
        self.assertIn("안녕하세요", normalized)
    
    def test_correct_spacing(self):
        """Test spacing correction."""
        text = "안녕하세요Hello World"
        normalized = self.normalizer.normalize(text, correct_spacing=True)
        self.assertIn("안녕하세요 Hello", normalized)
    
    def test_normalize_punctuation(self):
        """Test punctuation normalization."""
        text = "안녕하세요.반갑습니다!"
        normalized = self.normalizer.normalize(text, normalize_punctuation=True)
        self.assertIn("안녕하세요.", normalized)
        self.assertIn("반갑습니다!", normalized)


class TestKoreanTextPreprocessor(unittest.TestCase):
    """Test cases for KoreanTextPreprocessor."""
    
    def setUp(self):
        self.preprocessor = KoreanTextPreprocessor()
    
    def test_preprocess_basic(self):
        """Test basic preprocessing."""
        text = "안녕하세요! <b>한국어</b> 텍스트입니다. https://example.com"
        processed = self.preprocessor.preprocess(text)
        self.assertIsInstance(processed, str)
        self.assertIn("안녕하세요", processed)
        self.assertIn("한국어", processed)
        self.assertNotIn("<b>", processed)
        self.assertNotIn("https://example.com", processed)
    
    def test_clean_pipeline(self):
        """Test cleaning pipeline."""
        text = "Visit https://example.com and email test@example.com for info."
        cleaned = self.preprocessor.clean(text)
        self.assertNotIn("https://example.com", cleaned)
        self.assertNotIn("test@example.com", cleaned)
    
    def test_normalize_pipeline(self):
        """Test normalization pipeline."""
        text = "안녕HelloWorld"
        normalized = self.preprocessor.normalize(text)
        self.assertIn("안녕 Hello", normalized)


if __name__ == '__main__':
    unittest.main()
