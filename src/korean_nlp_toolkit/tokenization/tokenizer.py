"""
Korean Tokenizer

Provides tokenization functionality for Korean text processing.
"""

import re
from typing import List, Dict, Optional, Tuple
from ..morphology.analyzer import KoreanMorphAnalyzer


class KoreanTokenizer:
    """Korean text tokenization utilities."""
    
    def __init__(self):
        self.morph_analyzer = KoreanMorphAnalyzer()
        
        # Korean character ranges
        self.hangul_syllable_range = (0xAC00, 0xD7AF)
        self.hangul_jamo_range = (0x3130, 0x318F)
        self.hangul_compat_jamo_range = (0x1100, 0x11FF)
        
        # Tokenization patterns
        self.korean_pattern = re.compile(r'[가-힣]+')
        self.english_pattern = re.compile(r'[a-zA-Z]+')
        self.number_pattern = re.compile(r'\d+')
        self.punctuation_pattern = re.compile(r'[.,!?;:(){}\[\]"\'-]')
        self.url_pattern = re.compile(r'https?://\S+|www\.\S+')
        self.email_pattern = re.compile(r'\S+@\S+\.\S+')
        self.hashtag_pattern = re.compile(r'#[\w-]+')
        self.mention_pattern = re.compile(r'@[\w-]+')
        
        # Korean-specific patterns
        self.korean_particle_pattern = re.compile(r'(이|가|은|는|을|를|의|에|에서|으로|로|과|와|도|만|까지|부터|조차|마저)')
        self.korean_ending_pattern = re.compile(r'(다|요|까|자|네|고|며|지만|는데|아서|어서|해서|하면|하여|해도|하더라도|하니까|하자)')
        
    def tokenize(self, text: str, method: str = 'mixed') -> List[str]:
        """
        Tokenize Korean text using specified method.
        
        Args:
            text (str): Input Korean text
            method (str): Tokenization method ('mixed', 'morpheme', 'syllable', 'character')
            
        Returns:
            List[str]: List of tokens
        """
        if method == 'mixed':
            return self._mixed_tokenization(text)
        elif method == 'morpheme':
            return self._morpheme_tokenization(text)
        elif method == 'syllable':
            return self._syllable_tokenization(text)
        elif method == 'character':
            return self._character_tokenization(text)
        elif method == 'word':
            return self._word_tokenization(text)
        else:
            raise ValueError(f"Unknown tokenization method: {method}")
    
    def _mixed_tokenization(self, text: str) -> List[str]:
        """Mixed tokenization combining multiple approaches."""
        tokens = []
        
        # Handle URLs and emails first
        text = self._extract_special_tokens(text, tokens)
        
        # Split by spaces and tokenize each part
        parts = text.split()
        for part in parts:
            part_tokens = self._tokenize_mixed_part(part)
            tokens.extend(part_tokens)
        
        return [token for token in tokens if token.strip()]
    
    def _tokenize_mixed_part(self, part: str) -> List[str]:
        """Tokenize a single part in mixed mode."""
        tokens = []
        current_token = ""
        i = 0
        
        while i < len(part):
            char = part[i]
            
            # Handle URLs, emails, hashtags, mentions
            if char in ['@', '#']:
                if current_token:
                    tokens.append(current_token)
                    current_token = ""
                
                # Extract the full token
                remaining = part[i:]
                if char == '@' and self.mention_pattern.match(remaining):
                    match = self.mention_pattern.match(remaining)
                    tokens.append(match.group())
                    i += len(match.group())
                    continue
                elif char == '#' and self.hashtag_pattern.match(remaining):
                    match = self.hashtag_pattern.match(remaining)
                    tokens.append(match.group())
                    i += len(match.group())
                    continue
            
            # Handle punctuation
            if self.punctuation_pattern.match(char):
                if current_token:
                    tokens.append(current_token)
                    current_token = ""
                tokens.append(char)
                i += 1
                continue
            
            # Handle numbers
            if char.isdigit():
                if current_token and not current_token.isdigit():
                    tokens.append(current_token)
                    current_token = ""
                current_token += char
                i += 1
                continue
            
            # Handle English
            if char.isalpha():
                if current_token and not self._is_english_token(current_token):
                    tokens.append(current_token)
                    current_token = ""
                current_token += char
                i += 1
                continue
            
            # Handle Korean
            if self._is_korean_char(char):
                if current_token and not self._is_korean_token(current_token):
                    tokens.append(current_token)
                    current_token = ""
                current_token += char
                i += 1
                continue
            
            # Other characters
            current_token += char
            i += 1
        
        if current_token:
            tokens.append(current_token)
        
        return tokens
    
    def _morpheme_tokenization(self, text: str) -> List[str]:
        """Morpheme-based tokenization."""
        morphemes = self.morph_analyzer.analyze(text)
        return [morph['morpheme'] for morph in morphemes]
    
    def _syllable_tokenization(self, text: str) -> List[str]:
        """Syllable-based tokenization."""
        syllables = []
        for char in text:
            if self._is_korean_char(char):
                syllables.append(char)
            elif not char.isspace():
                syllables.append(char)
        return syllables
    
    def _character_tokenization(self, text: str) -> List[str]:
        """Character-based tokenization."""
        return [char for char in text if not char.isspace()]
    
    def _word_tokenization(self, text: str) -> List[str]:
        """Simple word-based tokenization."""
        # Split by spaces and punctuation
        tokens = re.findall(r'\S+', text)
        return tokens
    
    def _extract_special_tokens(self, text: str, tokens: List[str]) -> str:
        """Extract special tokens (URLs, emails) from text."""
        # Extract URLs
        urls = self.url_pattern.findall(text)
        for url in urls:
            tokens.append(url)
            text = text.replace(url, ' ')
        
        # Extract emails
        emails = self.email_pattern.findall(text)
        for email in emails:
            tokens.append(email)
            text = text.replace(email, ' ')
        
        return text
    
    def _is_korean_char(self, char: str) -> bool:
        """Check if character is Korean."""
        char_code = ord(char)
        return (self.hangul_syllable_range[0] <= char_code <= self.hangul_syllable_range[1] or
                self.hangul_jamo_range[0] <= char_code <= self.hangul_jamo_range[1] or
                self.hangul_compat_jamo_range[0] <= char_code <= self.hangul_compat_jamo_range[1])
    
    def _is_korean_token(self, token: str) -> bool:
        """Check if token contains Korean characters."""
        return any(self._is_korean_char(char) for char in token)
    
    def _is_english_token(self, token: str) -> bool:
        """Check if token is primarily English."""
        return all(char.isalpha() or char.isdigit() for char in token)
    
    def sentence_tokenize(self, text: str) -> List[str]:
        """Tokenize text into sentences."""
        from .sentence_splitter import KoreanSentenceSplitter
        splitter = KoreanSentenceSplitter()
        return splitter.split(text)
    
    def get_token_statistics(self, text: str) -> Dict[str, int]:
        """Get token type statistics."""
        tokens = self.tokenize(text)
        stats = {
            'total_tokens': len(tokens),
            'korean_tokens': sum(1 for token in tokens if self._is_korean_token(token)),
            'english_tokens': sum(1 for token in tokens if self._is_english_token(token)),
            'number_tokens': sum(1 for token in tokens if token.isdigit()),
            'punctuation_tokens': sum(1 for token in tokens if self.punctuation_pattern.match(token)),
            'unique_tokens': len(set(tokens))
        }
        return stats
    
    def filter_tokens(self, text: str, token_types: List[str]) -> List[str]:
        """
        Filter tokens by type.
        
        Args:
            text (str): Input text
            token_types (List[str]): Token types to keep ('korean', 'english', 'number', 'punctuation')
            
        Returns:
            List[str]: Filtered tokens
        """
        tokens = self.tokenize(text)
        filtered = []
        
        for token in tokens:
            if 'korean' in token_types and self._is_korean_token(token):
                filtered.append(token)
            elif 'english' in token_types and self._is_english_token(token):
                filtered.append(token)
            elif 'number' in token_types and token.isdigit():
                filtered.append(token)
            elif 'punctuation' in token_types and self.punctuation_pattern.match(token):
                filtered.append(token)
        
        return filtered
    
    def extract_ngrams(self, text: str, n: int = 2, method: str = 'mixed') -> List[str]:
        """
        Extract n-grams from text.
        
        Args:
            text (str): Input text
            n (int): N-gram size
            method (str): Tokenization method
            
        Returns:
            List[str]: List of n-grams
        """
        tokens = self.tokenize(text, method)
        ngrams = []
        
        for i in range(len(tokens) - n + 1):
            ngram = ' '.join(tokens[i:i+n])
            ngrams.append(ngram)
        
        return ngrams
