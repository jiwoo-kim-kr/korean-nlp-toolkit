#!/usr/bin/env python3
"""
Test cases for Korean utility functions.
"""

import sys
import os
import unittest

# Add the src directory to the path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from korean_nlp_toolkit.utils import KoreanTextUtils, KoreanCharacterUtils


class TestKoreanTextUtils(unittest.TestCase):
    """Test cases for KoreanTextUtils."""
    
    def setUp(self):
        self.text_utils = KoreanTextUtils()
    
    def test_is_korean_text(self):
        """Test Korean text detection."""
        korean_text = "안녕하세요. 한국어 텍스트입니다."
        mixed_text = "안녕하세요 Hello World"
        english_text = "Hello World"
        empty_text = ""
        
        self.assertTrue(self.text_utils.is_korean_text(korean_text))
        self.assertTrue(self.text_utils.is_korean_text(mixed_text, threshold=0.2))
        self.assertFalse(self.text_utils.is_korean_text(english_text))
        self.assertFalse(self.text_utils.is_korean_text(empty_text))
    
    def test_is_korean_char(self):
        """Test Korean character detection."""
        self.assertTrue(self.text_utils.is_korean_char('안'))
        self.assertTrue(self.text_utils.is_korean_char('녕'))
        self.assertFalse(self.text_utils.is_korean_char('A'))
        self.assertFalse(self.text_utils.is_korean_char('1'))
        self.assertFalse(self.text_utils.is_korean_char(' '))
        self.assertFalse(self.text_utils.is_korean_char(''))
    
    def test_extract_korean_words(self):
        """Test Korean word extraction."""
        text = "안녕하세요 Hello World 123"
        korean_words = self.text_utils.extract_korean_words(text)
        self.assertIsInstance(korean_words, list)
        self.assertIn("안녕하세요", korean_words)
        self.assertNotIn("Hello", korean_words)
        self.assertNotIn("123", korean_words)
    
    def test_remove_stopwords(self):
        """Test stopword removal."""
        tokens = ["안녕", "하다", "오늘", "날씨", "좋다", "이", "가"]
        filtered = self.text_utils.remove_stopwords(tokens)
        self.assertIsInstance(filtered, list)
        self.assertLess(len(filtered), len(tokens))
        
        # Should remove particles like '이', '가'
        self.assertNotIn("이", filtered)
        self.assertNotIn("가", filtered)
        
        # Should keep content words
        self.assertIn("안녕", filtered)
        self.assertIn("오늘", filtered)
        self.assertIn("날씨", filtered)
    
    def test_get_text_statistics(self):
        """Test text statistics."""
        text = "안녕하세요 Hello World 123"
        stats = self.text_utils.get_text_statistics(text)
        self.assertIsInstance(stats, dict)
        
        expected_keys = ['total_chars', 'korean_chars', 'english_chars', 
                       'number_chars', 'space_chars', 'punctuation_chars', 
                       'words', 'korean_words']
        for key in expected_keys:
            self.assertIn(key, stats)
            self.assertIsInstance(stats[key], int)
            self.assertGreaterEqual(stats[key], 0)
    
    def test_decompose_hangul(self):
        """Test Hangul decomposition."""
        text = "안녕"
        decomposed = self.text_utils.decompose_hangul(text)
        self.assertIsInstance(decomposed, str)
        # Should contain jamo characters
        self.assertIn("ㅇ", decomposed)
        self.assertIn("ㄴ", decomposed)
    
    def test_compose_hangul(self):
        """Test Hangul composition."""
        jamo_text = "ㅇㅏㄴㄴㅕㅇ"
        composed = self.text_utils.compose_hangul(jamo_text)
        self.assertIsInstance(composed, str)
    
    def test_get_jamo(self):
        """Test jamo extraction."""
        char = "안"
        jamo = self.text_utils.get_jamo(char)
        self.assertIsInstance(jamo, dict)
        
        expected_keys = ['chosung', 'jungsung', 'jongsung']
        for key in expected_keys:
            self.assertIn(key, jamo)
            self.assertIsInstance(jamo[key], str)
        
        self.assertEqual(jamo['chosung'], 'ㅇ')
        self.assertEqual(jamo['jungsung'], 'ㅏ')
        self.assertEqual(jamo['jongsung'], 'ㄴ')
    
    def test_extract_chosung(self):
        """Test chosung extraction."""
        text = "안녕하세요"
        chosung = self.text_utils.extract_chosung(text)
        self.assertIsInstance(chosung, str)
        self.assertIn("ㅇ", chosung)  # from 안
        self.assertIn("ㄴ", chosung)  # from 녕
    
    def test_has_batchim(self):
        """Test batchim detection."""
        self.assertTrue(self.text_utils.has_batchim('안'))  # has ㄴ
        self.assertTrue(self.text_utils.has_batchim('한'))  # has ㄴ
        self.assertFalse(self.text_utils.has_batchim('가'))  # no batchim
        self.assertFalse(self.text_utils.has_batchim('오'))  # no batchim
        self.assertFalse(self.text_utils.has_batchim('A'))  # not Korean
    
    def test_extract_entities(self):
        """Test entity extraction."""
        text = "김철수 박사님은 서울대학교에서 연구합니다. 2023년 10월 5일에 만납시다."
        entities = self.text_utils.extract_entities(text)
        self.assertIsInstance(entities, dict)
        
        expected_keys = ['persons', 'places', 'organizations', 'dates', 'numbers']
        for key in expected_keys:
            self.assertIn(key, entities)
            self.assertIsInstance(entities[key], list)
    
    def test_find_similar_words(self):
        """Test similar word finding."""
        word_list = ["인공지능", "자연어", "처리", "기술", "분석"]
        target_word = "자연어"
        similar = self.text_utils.find_similar_words(target_word, word_list, threshold=0.3)
        self.assertIsInstance(similar, list)
        self.assertIn(target_word, similar)


class TestKoreanCharacterUtils(unittest.TestCase):
    """Test cases for KoreanCharacterUtils."""
    
    def setUp(self):
        self.char_utils = KoreanCharacterUtils()
    
    def test_is_hangul_syllable(self):
        """Test Hangul syllable detection."""
        self.assertTrue(self.char_utils.is_hangul_syllable('안'))
        self.assertTrue(self.char_utils.is_hangul_syllable('녕'))
        self.assertFalse(self.char_utils.is_hangul_syllable('ㅇ'))
        self.assertFalse(self.char_utils.is_hangul_syllable('ㅏ'))
        self.assertFalse(self.char_utils.is_hangul_syllable('A'))
        self.assertFalse(self.char_utils.is_hangul_syllable('1'))
    
    def test_is_hangul_jamo(self):
        """Test Hangul jamo detection."""
        self.assertTrue(self.char_utils.is_hangul_jamo('ㅇ'))
        self.assertTrue(self.char_utils.is_hangul_jamo('ㅏ'))
        self.assertFalse(self.char_utils.is_hangul_jamo('안'))
        self.assertFalse(self.char_utils.is_hangul_jamo('A'))
        self.assertFalse(self.char_utils.is_hangul_jamo('1'))
    
    def test_decompose_character(self):
        """Test character decomposition."""
        char = "안"
        chosung, jungsung, jongsung = self.char_utils.decompose_character(char)
        self.assertEqual(chosung, 'ㅇ')
        self.assertEqual(jungsung, 'ㅏ')
        self.assertEqual(jongsung, 'ㄴ')
        
        # Test character without batchim
        char = "가"
        chosung, jungsung, jongsung = self.char_utils.decompose_character(char)
        self.assertEqual(chosung, 'ㄱ')
        self.assertEqual(jungsung, 'ㅏ')
        self.assertEqual(jongsung, '')
    
    def test_compose_character(self):
        """Test character composition."""
        # With batchim
        composed = self.char_utils.compose_character('ㅇ', 'ㅏ', 'ㄴ')
        self.assertEqual(composed, '안')
        
        # Without batchim
        composed = self.char_utils.compose_character('ㄱ', 'ㅏ')
        self.assertEqual(composed, '가')
    
    def test_get_chosung_index(self):
        """Test chosung index."""
        self.assertEqual(self.char_utils.get_chosung_index('ㄱ'), 0)
        self.assertEqual(self.char_utils.get_chosung_index('ㅇ'), 11)
        self.assertEqual(self.char_utils.get_chosung_index('ㅎ'), 18)
        self.assertEqual(self.char_utils.get_chosung_index('X'), -1)  # invalid
    
    def test_get_jungsung_index(self):
        """Test jungsung index."""
        self.assertEqual(self.char_utils.get_jungsung_index('ㅏ'), 0)
        self.assertEqual(self.char_utils.get_jungsung_index('ㅣ'), 20)
        self.assertEqual(self.char_utils.get_jungsung_index('X'), -1)  # invalid
    
    def test_get_jongsung_index(self):
        """Test jongsung index."""
        self.assertEqual(self.char_utils.get_jongsung_index(''), 0)  # no batchim
        self.assertEqual(self.char_utils.get_jongsung_index('ㄱ'), 1)
        self.assertEqual(self.char_utils.get_jongsung_index('ㅎ'), 27)
        self.assertEqual(self.char_utils.get_jongsung_index('X'), -1)  # invalid
    
    def test_has_batchim(self):
        """Test batchim detection."""
        self.assertTrue(self.char_utils.has_batchim('안'))  # has ㄴ
        self.assertFalse(self.char_utils.has_batchim('가'))  # no batchim
        self.assertFalse(self.char_utils.has_batchim('A'))  # not Korean
    
    def test_get_batchim_type(self):
        """Test batchim type detection."""
        self.assertEqual(self.char_utils.get_batchim_type('안'), 'simple')
        self.assertEqual(self.char_utils.get_batchim_type('가'), 'none')
        self.assertEqual(self.char_utils.get_batchim_type('A'), 'none')
    
    def test_extract_chosung_pattern(self):
        """Test chosung pattern extraction."""
        text = "안녕하세요"
        pattern = self.char_utils.extract_chosung_pattern(text)
        self.assertIsInstance(pattern, str)
        self.assertIn("ㅇ", pattern)  # from 안
        self.assertIn("ㄴ", pattern)  # from 녕
    
    def test_find_words_by_chosung(self):
        """Test word finding by chosung pattern."""
        word_list = ["안녕", "가나", "다라", "마바"]
        pattern = "ㅇㄴ"  # 안녕 pattern
        matches = self.char_utils.find_words_by_chosung(pattern, word_list)
        self.assertIsInstance(matches, list)
        self.assertIn("안녕", matches)
    
    def test_get_character_frequency(self):
        """Test character frequency."""
        text = "안녕 안녕"
        freq = self.char_utils.get_character_frequency(text)
        self.assertIsInstance(freq, dict)
        self.assertEqual(freq.get('안', 0), 2)
        self.assertEqual(freq.get('녕', 0), 2)
    
    def test_get_jamo_frequency(self):
        """Test jamo frequency."""
        text = "안녕"
        freq = self.char_utils.get_jamo_frequency(text)
        self.assertIsInstance(freq, dict)
        
        self.assertIn('chosung', freq)
        self.assertIn('jungsung', freq)
        self.assertIn('jongsung', freq)
        
        self.assertEqual(freq['chosung'].get('ㅇ', 0), 1)  # from 안
        self.assertEqual(freq['chosung'].get('ㄴ', 0), 1)  # from 녕
        self.assertEqual(freq['jongsung'].get('ㄴ', 0), 2)  # from 안 and 녕
    
    def test_get_character_info(self):
        """Test character information."""
        char = "안"
        info = self.char_utils.get_character_info(char)
        self.assertIsInstance(info, dict)
        
        expected_keys = ['character', 'is_hangul', 'unicode', 'type', 
                       'chosung', 'jungsung', 'jongsung', 'chosung_index',
                       'jungsung_index', 'jongsung_index', 'has_batchim',
                       'batchim_type', 'syllable_position']
        for key in expected_keys:
            self.assertIn(key, info)
        
        self.assertTrue(info['is_hangul'])
        self.assertEqual(info['chosung'], 'ㅇ')
        self.assertEqual(info['jungsung'], 'ㅏ')
        self.assertEqual(info['jongsung'], 'ㄴ')
        self.assertTrue(info['has_batchim'])
        self.assertEqual(info['batchim_type'], 'simple')


if __name__ == '__main__':
    unittest.main()
