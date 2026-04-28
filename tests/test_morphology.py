#!/usr/bin/env python3
"""
Test cases for Korean morphological analysis functionality.
"""

import sys
import os
import unittest

# Add the src directory to the path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from korean_nlp_toolkit.morphology import KoreanMorphAnalyzer, KoreanPOSTagger


class TestKoreanMorphAnalyzer(unittest.TestCase):
    """Test cases for KoreanMorphAnalyzer."""
    
    def setUp(self):
        self.analyzer = KoreanMorphAnalyzer()
    
    def test_analyze_basic(self):
        """Test basic morphological analysis."""
        text = "안녕하세요"
        morphemes = self.analyzer.analyze(text)
        self.assertIsInstance(morphemes, list)
        self.assertGreater(len(morphemes), 0)
        
        for morpheme in morphemes:
            self.assertIn('morpheme', morpheme)
            self.assertIn('pos', morpheme)
            self.assertIn('type', morpheme)
            self.assertIn('features', morpheme)
    
    def test_pos_tag_basic(self):
        """Test basic POS tagging."""
        tokens = ["안녕", "하", "세요"]
        pos_tags = self.analyzer.pos_tag(tokens)
        self.assertIsInstance(pos_tags, list)
        self.assertEqual(len(pos_tags), len(tokens))
        
        for token, pos_tag in pos_tags:
            self.assertIsInstance(token, str)
            self.assertIsInstance(pos_tag, str)
    
    def test_extract_stem(self):
        """Test stem extraction."""
        word = "안녕하세요"
        stem = self.analyzer.extract_stem(word)
        self.assertIsInstance(stem, str)
        # Should remove the ending
        self.assertNotEqual(word, stem)
    
    def test_determine_pos(self):
        """Test POS determination."""
        # Test particles
        self.assertEqual(self.analyzer._determine_pos("이"), "JSU")
        self.assertEqual(self.analyzer._determine_pos("가"), "JSU")
        self.assertEqual(self.analyzer._determine_pos("은"), "JSU")
        self.assertEqual(self.analyzer._determine_pos("는"), "JSU")
        
        # Test punctuation
        self.assertEqual(self.analyzer._determine_pos("."), "PUNC")
        self.assertEqual(self.analyzer._determine_pos("!"), "PUNC")
        
        # Test numbers
        self.assertEqual(self.analyzer._determine_pos("123"), "NUM")
        
        # Test English
        self.assertEqual(self.analyzer._determine_pos("Hello"), "ENG")


class TestKoreanPOSTagger(unittest.TestCase):
    """Test cases for KoreanPOSTagger."""
    
    def setUp(self):
        self.tagger = KoreanPOSTagger()
    
    def test_tag_simple(self):
        """Test simple POS tagging."""
        text = "안녕하세요"
        pos_tags = self.tagger.tag(text, use_simple_tags=True)
        self.assertIsInstance(pos_tags, list)
        self.assertGreater(len(pos_tags), 0)
        
        for token, pos_tag in pos_tags:
            self.assertIsInstance(token, str)
            self.assertIsInstance(pos_tag, str)
    
    def test_tag_detailed(self):
        """Test detailed POS tagging."""
        text = "안녕하세요"
        pos_tags = self.tagger.tag(text, use_simple_tags=False)
        self.assertIsInstance(pos_tags, list)
        self.assertGreater(len(pos_tags), 0)
    
    def test_tag_with_details(self):
        """Test POS tagging with details."""
        text = "안녕하세요"
        pos_details = self.tagger.tag_with_details(text)
        self.assertIsInstance(pos_details, list)
        self.assertGreater(len(pos_details), 0)
        
        for detail in pos_details:
            self.assertIn('token', detail)
            self.assertIn('pos_tag', detail)
            self.assertIn('pos_name', detail)
            self.assertIn('morpheme_type', detail)
            self.assertIn('features', detail)
    
    def test_get_pos_statistics(self):
        """Test POS statistics."""
        text = "안녕하세요. 오늘은 날씨가 좋습니다."
        stats = self.tagger.get_pos_statistics(text)
        self.assertIsInstance(stats, dict)
        self.assertGreater(len(stats), 0)
        
        for pos_tag, count in stats.items():
            self.assertIsInstance(pos_tag, str)
            self.assertIsInstance(count, int)
            self.assertGreaterEqual(count, 0)
    
    def test_filter_by_pos(self):
        """Test filtering by POS tags."""
        text = "안녕하세요. 오늘은 날씨가 좋습니다."
        target_pos = ['NOUN', 'VERB']
        filtered = self.tagger.filter_by_pos(text, target_pos)
        self.assertIsInstance(filtered, list)
    
    def test_extract_nouns(self):
        """Test noun extraction."""
        text = "안녕하세요. 오늘은 날씨가 좋습니다."
        nouns = self.tagger.extract_nouns(text)
        self.assertIsInstance(nouns, list)
    
    def test_extract_verbs(self):
        """Test verb extraction."""
        text = "안녕하세요. 오늘은 날씨가 좋습니다."
        verbs = self.tagger.extract_verbs(text)
        self.assertIsInstance(verbs, list)
    
    def test_extract_adverbs(self):
        """Test adverb extraction."""
        text = "안녕하세요. 오늘은 날씨가 좋습니다."
        adverbs = self.tagger.extract_adverbs(text)
        self.assertIsInstance(adverbs, list)


if __name__ == '__main__':
    unittest.main()
