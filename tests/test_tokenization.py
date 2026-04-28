#!/usr/bin/env python3
"""
Test cases for Korean tokenization functionality.
"""

import sys
import os
import unittest

# Add the src directory to the path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from korean_nlp_toolkit.tokenization import KoreanTokenizer, KoreanSentenceSplitter


class TestKoreanTokenizer(unittest.TestCase):
    """Test cases for KoreanTokenizer."""
    
    def setUp(self):
        self.tokenizer = KoreanTokenizer()
    
    def test_tokenize_mixed(self):
        """Test mixed tokenization."""
        text = "안녕하세요 Hello World 123"
        tokens = self.tokenizer.tokenize(text, method='mixed')
        self.assertIsInstance(tokens, list)
        self.assertGreater(len(tokens), 0)
        
        # Should contain Korean, English, and number tokens
        token_str = ' '.join(tokens)
        self.assertIn("안녕하세요", token_str)
        self.assertIn("Hello", token_str)
        self.assertIn("123", token_str)
    
    def test_tokenize_morpheme(self):
        """Test morpheme tokenization."""
        text = "안녕하세요"
        tokens = self.tokenizer.tokenize(text, method='morpheme')
        self.assertIsInstance(tokens, list)
        self.assertGreater(len(tokens), 0)
    
    def test_tokenize_syllable(self):
        """Test syllable tokenization."""
        text = "안녕"
        tokens = self.tokenizer.tokenize(text, method='syllable')
        self.assertIsInstance(tokens, list)
        self.assertEqual(len(tokens), 2)  # 안, 녕
        self.assertIn("안", tokens)
        self.assertIn("녕", tokens)
    
    def test_tokenize_character(self):
        """Test character tokenization."""
        text = "안녕"
        tokens = self.tokenizer.tokenize(text, method='character')
        self.assertIsInstance(tokens, list)
        self.assertEqual(len(tokens), 2)  # 안, 녕
        self.assertIn("안", tokens)
        self.assertIn("녕", tokens)
    
    def test_tokenize_word(self):
        """Test word tokenization."""
        text = "안녕하세요 오늘은"
        tokens = self.tokenizer.tokenize(text, method='word')
        self.assertIsInstance(tokens, list)
        self.assertGreater(len(tokens), 0)
    
    def test_invalid_method(self):
        """Test invalid tokenization method."""
        text = "안녕하세요"
        with self.assertRaises(ValueError):
            self.tokenizer.tokenize(text, method='invalid')
    
    def test_get_token_statistics(self):
        """Test token statistics."""
        text = "안녕하세요 Hello World 123"
        stats = self.tokenizer.get_token_statistics(text)
        self.assertIsInstance(stats, dict)
        
        expected_keys = ['total_tokens', 'korean_tokens', 'english_tokens', 
                       'number_tokens', 'punctuation_tokens', 'unique_tokens']
        for key in expected_keys:
            self.assertIn(key, stats)
            self.assertIsInstance(stats[key], int)
            self.assertGreaterEqual(stats[key], 0)
    
    def test_filter_tokens(self):
        """Test token filtering."""
        text = "안녕하세요 Hello World 123"
        
        # Filter Korean tokens
        korean_tokens = self.tokenizer.filter_tokens(text, ['korean'])
        self.assertIsInstance(korean_tokens, list)
        
        # Filter English tokens
        english_tokens = self.tokenizer.filter_tokens(text, ['english'])
        self.assertIsInstance(english_tokens, list)
        
        # Filter number tokens
        number_tokens = self.tokenizer.filter_tokens(text, ['number'])
        self.assertIsInstance(number_tokens, list)
    
    def test_extract_ngrams(self):
        """Test n-gram extraction."""
        text = "안녕하세요 오늘은 날씨가 좋습니다"
        bigrams = self.tokenizer.extract_ngrams(text, n=2, method='mixed')
        self.assertIsInstance(bigrams, list)
        self.assertGreater(len(bigrams), 0)
        
        trigrams = self.tokenizer.extract_ngrams(text, n=3, method='mixed')
        self.assertIsInstance(trigrams, list)
        self.assertGreater(len(trigrams), 0)
    
    def test_is_korean_char(self):
        """Test Korean character detection."""
        self.assertTrue(self.tokenizer._is_korean_char('안'))
        self.assertTrue(self.tokenizer._is_korean_char('녕'))
        self.assertFalse(self.tokenizer._is_korean_char('A'))
        self.assertFalse(self.tokenizer._is_korean_char('1'))
        self.assertFalse(self.tokenizer._is_korean_char(' '))
    
    def test_is_korean_token(self):
        """Test Korean token detection."""
        self.assertTrue(self.tokenizer._is_korean_token('안녕'))
        self.assertFalse(self.tokenizer._is_korean_token('Hello'))
        self.assertFalse(self.tokenizer._is_korean_token('123'))
    
    def test_is_english_token(self):
        """Test English token detection."""
        self.assertTrue(self.tokenizer._is_english_token('Hello'))
        self.assertTrue(self.tokenizer._is_english_token('World123'))
        self.assertFalse(self.tokenizer._is_english_token('안녕'))
        self.assertFalse(self.tokenizer._is_english_token('123'))


class TestKoreanSentenceSplitter(unittest.TestCase):
    """Test cases for KoreanSentenceSplitter."""
    
    def setUp(self):
        self.splitter = KoreanSentenceSplitter()
    
    def test_split_basic(self):
        """Test basic sentence splitting."""
        text = "안녕하세요. 오늘은 날씨가 좋습니다! 내일도 좋겠죠?"
        sentences = self.splitter.split(text)
        self.assertIsInstance(sentences, list)
        self.assertGreater(len(sentences), 1)
        
        for sentence in sentences:
            self.assertIsInstance(sentence, str)
            self.assertGreater(len(sentence.strip()), 0)
    
    def test_split_empty_text(self):
        """Test splitting empty text."""
        sentences = self.splitter.split("")
        self.assertEqual(sentences, [])
        
        sentences = self.splitter.split("   ")
        self.assertEqual(sentences, [])
    
    def test_split_single_sentence(self):
        """Test splitting single sentence."""
        text = "안녕하세요"
        sentences = self.splitter.split(text)
        self.assertEqual(len(sentences), 1)
        self.assertEqual(sentences[0].strip(), "안녕하세요")
    
    def test_split_with_min_length(self):
        """Test splitting with minimum length."""
        text = "안녕. 하이. 안녕하세요"
        sentences = self.splitter.split(text, min_length=3)
        
        # Should filter out short sentences
        for sentence in sentences:
            self.assertGreaterEqual(len(sentence), 3)
    
    def test_split_with_offsets(self):
        """Test splitting with character offsets."""
        text = "안녕하세요. 오늘은 날씨가 좋습니다!"
        sentences_with_offsets = self.splitter.split_with_offsets(text)
        self.assertIsInstance(sentences_with_offsets, list)
        
        for sentence, start, end in sentences_with_offsets:
            self.assertIsInstance(sentence, str)
            self.assertIsInstance(start, int)
            self.assertIsInstance(end, int)
            self.assertLessEqual(start, end)
            self.assertLessEqual(end, len(text))
    
    def test_get_sentence_statistics(self):
        """Test sentence statistics."""
        text = "안녕하세요. 오늘은 날씨가 좋습니다! 내일도 좋겠죠?"
        stats = self.splitter.get_sentence_statistics(text)
        self.assertIsInstance(stats, dict)
        
        expected_keys = ['total_sentences', 'avg_sentence_length', 
                       'min_sentence_length', 'max_sentence_length', 'total_characters']
        for key in expected_keys:
            self.assertIn(key, stats)
            self.assertIsInstance(stats[key], (int, float))
            self.assertGreaterEqual(stats[key], 0)
    
    def test_has_meaningful_content(self):
        """Test meaningful content detection."""
        self.assertTrue(self.splitter._has_meaningful_content("안녕하세요"))
        self.assertFalse(self.splitter._has_meaningful_content("..."))
        self.assertFalse(self.splitter._has_meaningful_content("123"))
        self.assertFalse(self.splitter._has_meaningful_content("   "))
    
    def test_is_abbreviation(self):
        """Test abbreviation detection."""
        self.assertTrue(self.splitter._is_abbreviation("약."))
        self.assertTrue(self.splitter._is_abbreviation("등."))
        self.assertFalse(self.splitter._is_abbreviation("안녕."))
        self.assertFalse(self.splitter._is_abbreviation("Hello."))


if __name__ == '__main__':
    unittest.main()
