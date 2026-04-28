"""
Korean Sentence Splitter

Provides sentence segmentation functionality for Korean text.
"""

import re
from typing import List, Tuple


class KoreanSentenceSplitter:
    """Korean sentence splitting utilities."""
    
    def __init__(self):
        # Sentence ending patterns
        self.sentence_endings = [
            r'[.!?]+',  # Basic punctuation
            r'[.!?]\s*[가-힣]+',  # Punctuation followed by Korean
            r'[.!?]\s*["\']',  # Punctuation followed by quotes
            r'[.!?]\s*\n',  # Punctuation followed by newline
        ]
        
        # Korean-specific sentence endings
        self.korean_endings = [
            r'다\.\s*',  # 다.
            r'다!\s*',  # 다!
            r'다\?\s*',  # 다?
            r'요\.\s*',  # 요.
            r'요!\s*',  # 요!
            r'요\?\s*',  # 요?
            r'까\?\s*',  # 까?
            r'죠\.\s*',  # 죠.
            r'죠!\s*',  # 죠!
            r'네\.\s*',  # 네.
            r'네!\s*',  # 네!
        ]
        
        # Abbreviation patterns that don't end sentences
        self.abbreviations = [
            r'약\.',  # 약.
            r'등\.',  # 등.
            r'외\.',  # 외.
            r'등등\.',  # 등등.
            r'즉\.',  # 즉.
            r'예\.',  # 예.
            r'아\.',  # 아.
            r'오\.',  # 오.
        ]
        
        # Combined patterns
        self.ending_pattern = re.compile('|'.join(self.sentence_endings + self.korean_endings))
        self.abbreviation_pattern = re.compile('|'.join(self.abbreviations))
    
    def split(self, text: str, min_length: int = 5) -> List[str]:
        """
        Split Korean text into sentences.
        
        Args:
            text (str): Input Korean text
            min_length (int): Minimum sentence length
            
        Returns:
            List[str]: List of sentences
        """
        if not text or not text.strip():
            return []
        
        # Preprocess text
        text = self._preprocess_text(text)
        
        # Find sentence boundaries
        boundaries = self._find_sentence_boundaries(text)
        
        # Split sentences
        sentences = self._split_at_boundaries(text, boundaries)
        
        # Filter and clean sentences
        sentences = self._filter_sentences(sentences, min_length)
        
        return sentences
    
    def _preprocess_text(self, text: str) -> str:
        """Preprocess text for sentence splitting."""
        # Normalize whitespace
        text = re.sub(r'\s+', ' ', text)
        text = text.strip()
        
        # Ensure proper spacing around punctuation
        text = re.sub(r'([.!?])([가-힣])', r'\1 \2', text)
        text = re.sub(r'([.!?])(["\'])', r'\1 \2', text)
        
        return text
    
    def _find_sentence_boundaries(self, text: str) -> List[int]:
        """Find sentence boundary positions."""
        boundaries = []
        
        # Find all potential sentence endings
        for match in self.ending_pattern.finditer(text):
            end_pos = match.end()
            
            # Check if this is not an abbreviation
            preceding_text = text[:end_pos]
            if not self._is_abbreviation(preceding_text):
                boundaries.append(end_pos)
        
        return boundaries
    
    def _is_abbreviation(self, text: str) -> bool:
        """Check if text ending is an abbreviation."""
        # Look for abbreviation patterns before the last punctuation
        for match in self.abbreviation_pattern.finditer(text):
            if match.end() == len(text):
                return True
        return False
    
    def _split_at_boundaries(self, text: str, boundaries: List[int]) -> List[str]:
        """Split text at boundary positions."""
        sentences = []
        start = 0
        
        for boundary in boundaries:
            if boundary > start:
                sentence = text[start:boundary].strip()
                if sentence:
                    sentences.append(sentence)
                start = boundary
        
        # Add remaining text
        if start < len(text):
            remaining = text[start:].strip()
            if remaining:
                sentences.append(remaining)
        
        return sentences
    
    def _filter_sentences(self, sentences: List[str], min_length: int) -> List[str]:
        """Filter sentences by length and quality."""
        filtered = []
        
        for sentence in sentences:
            sentence = sentence.strip()
            
            # Check minimum length
            if len(sentence) < min_length:
                continue
            
            # Check if sentence contains meaningful content
            if not self._has_meaningful_content(sentence):
                continue
            
            # Clean up spacing
            sentence = re.sub(r'\s+', ' ', sentence)
            sentence = sentence.strip()
            
            filtered.append(sentence)
        
        return filtered
    
    def _has_meaningful_content(self, sentence: str) -> bool:
        """Check if sentence has meaningful content."""
        # Check for Korean characters
        if not re.search(r'[가-힣]', sentence):
            return False
        
        # Check for at least one content word (simple heuristic)
        content_patterns = [
            r'[가-힣]{2,}',  # Korean words of 2+ characters
            r'[a-zA-Z]{2,}',  # English words of 2+ characters
        ]
        
        for pattern in content_patterns:
            if re.search(pattern, sentence):
                return True
        
        return False
    
    def split_with_offsets(self, text: str) -> List[Tuple[str, int, int]]:
        """
        Split text into sentences with character offsets.
        
        Args:
            text (str): Input Korean text
            
        Returns:
            List[Tuple[str, int, int]]: List of (sentence, start_offset, end_offset)
        """
        sentences_with_offsets = []
        boundaries = self._find_sentence_boundaries(text)
        
        start = 0
        for boundary in boundaries:
            if boundary > start:
                sentence = text[start:boundary].strip()
                if sentence and self._has_meaningful_content(sentence):
                    sentences_with_offsets.append((sentence, start, boundary))
                start = boundary
        
        # Add remaining text
        if start < len(text):
            remaining = text[start:].strip()
            if remaining and self._has_meaningful_content(remaining):
                sentences_with_offsets.append((remaining, start, len(text)))
        
        return sentences_with_offsets
    
    def get_sentence_statistics(self, text: str) -> dict:
        """
        Get sentence statistics for text.
        
        Args:
            text (str): Input Korean text
            
        Returns:
            dict: Sentence statistics
        """
        sentences = self.split(text)
        
        if not sentences:
            return {
                'total_sentences': 0,
                'avg_sentence_length': 0,
                'min_sentence_length': 0,
                'max_sentence_length': 0,
                'total_characters': len(text)
            }
        
        lengths = [len(sentence) for sentence in sentences]
        
        return {
            'total_sentences': len(sentences),
            'avg_sentence_length': sum(lengths) / len(lengths),
            'min_sentence_length': min(lengths),
            'max_sentence_length': max(lengths),
            'total_characters': len(text)
        }
