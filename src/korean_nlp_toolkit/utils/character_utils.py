"""
Korean Character Utilities

Provides character-level utilities for Korean text processing.
"""

import hgtk
from typing import Dict, List, Tuple


class KoreanCharacterUtils:
    """Korean character processing utilities."""
    
    def __init__(self):
        # Korean character ranges
        self.hangul_syllable_range = (0xAC00, 0xD7AF)
        self.hangul_jamo_range = (0x3130, 0x318F)
        self.hangul_compat_jamo_range = (0x1100, 0x11FF)
        
        # Jamo groups
        self.chosung_list = ['ㄱ', 'ㄲ', 'ㄴ', 'ㄷ', 'ㄸ', 'ㄹ', 'ㅁ', 'ㅂ', 'ㅃ', 'ㅅ', 'ㅆ', 'ㅇ', 'ㅈ', 'ㅉ', 'ㅊ', 'ㅋ', 'ㅌ', 'ㅍ', 'ㅎ']
        self.jungsung_list = ['ㅏ', 'ㅐ', 'ㅑ', 'ㅒ', 'ㅓ', 'ㅔ', 'ㅕ', 'ㅖ', 'ㅗ', 'ㅘ', 'ㅙ', 'ㅚ', 'ㅛ', 'ㅜ', 'ㅝ', 'ㅞ', 'ㅟ', 'ㅠ', 'ㅡ', 'ㅢ', 'ㅣ']
        self.jongsung_list = ['', 'ㄱ', 'ㄲ', 'ㄳ', 'ㄴ', 'ㄵ', 'ㄶ', 'ㄷ', 'ㄹ', 'ㄺ', 'ㄻ', 'ㄼ', 'ㄽ', 'ㄾ', 'ㄿ', 'ㅀ', 'ㅁ', 'ㅂ', 'ㅄ', 'ㅅ', 'ㅆ', 'ㅇ', 'ㅈ', 'ㅊ', 'ㅋ', 'ㅌ', 'ㅍ', 'ㅎ']
    
    def is_hangul_syllable(self, char: str) -> bool:
        """Check if character is a Hangul syllable."""
        if not char or len(char) != 1:
            return False
        char_code = ord(char)
        return self.hangul_syllable_range[0] <= char_code <= self.hangul_syllable_range[1]
    
    def is_hangul_jamo(self, char: str) -> bool:
        """Check if character is a Hangul jamo."""
        if not char or len(char) != 1:
            return False
        char_code = ord(char)
        return (self.hangul_jamo_range[0] <= char_code <= self.hangul_jamo_range[1] or
                self.hangul_compat_jamo_range[0] <= char_code <= self.hangul_compat_jamo_range[1])
    
    def decompose_character(self, char: str) -> Tuple[str, str, str]:
        """
        Decompose a Hangul character into its components.
        
        Args:
            char (str): Single Hangul character
            
        Returns:
            Tuple[str, str, str]: (chosung, jungsung, jongsung)
        """
        if not self.is_hangul_syllable(char):
            return ('', '', '')
        
        try:
            decomposed = hgtk.letter.decompose(char)
            chosung = decomposed[0] if len(decomposed) > 0 else ''
            jungsung = decomposed[1] if len(decomposed) > 1 else ''
            jongsung = decomposed[2] if len(decomposed) > 2 else ''
            return (chosung, jungsung, jongsung)
        except:
            return ('', '', '')
    
    def compose_character(self, chosung: str, jungsung: str, jongsung: str = '') -> str:
        """
        Compose Hangul character from components.
        
        Args:
            chosung (str): Initial consonant
            jungsung (str): Vowel
            jongsung (str): Final consonant (optional)
            
        Returns:
            str: Composed Hangul character
        """
        try:
            return hgtk.letter.compose(chosung, jungsung, jongsung)
        except:
            return ''
    
    def get_chosung_index(self, chosung: str) -> int:
        """Get index of chosung in the chosung list."""
        try:
            return self.chosung_list.index(chosung)
        except ValueError:
            return -1
    
    def get_jungsung_index(self, jungsung: str) -> int:
        """Get index of jungsung in the jungsung list."""
        try:
            return self.jungsung_list.index(jungsung)
        except ValueError:
            return -1
    
    def get_jongsung_index(self, jongsung: str) -> int:
        """Get index of jongsung in the jongsung list."""
        try:
            return self.jongsung_list.index(jongsung)
        except ValueError:
            return -1
    
    def has_batchim(self, char: str) -> bool:
        """Check if character has batchim (final consonant)."""
        chosung, jungsung, jongsung = self.decompose_character(char)
        return bool(jongsung)
    
    def get_batchim_type(self, char: str) -> str:
        """
        Get type of batchim.
        
        Returns:
            str: 'none', 'simple', or 'complex'
        """
        chosung, jungsung, jongsung = self.decompose_character(char)
        if not jongsung:
            return 'none'
        
        # Check if it's a complex batchim (ㄳ, ㄵ, ㄶ, ㄺ, ㄻ, ㄼ, ㄽ, ㄾ, ㄿ, ㅀ, ㅄ)
        complex_batchim = ['ㄳ', 'ㄵ', 'ㄶ', 'ㄺ', 'ㄻ', 'ㄼ', 'ㄽ', 'ㄾ', 'ㄿ', 'ㅀ', 'ㅄ']
        if jongsung in complex_batchim:
            return 'complex'
        else:
            return 'simple'
    
    def can_combine_batchim(self, char1: str, char2: str) -> bool:
        """Check if two characters can combine their batchim."""
        batchim1 = self.decompose_character(char1)[2]
        batchim2 = self.decompose_character(char2)[2]
        
        if not batchim1 or not batchim2:
            return False
        
        # Simple batchim combination rules
        valid_combinations = {
            'ㄱ': ['ㄱ', 'ㄴ', 'ㄷ', 'ㄹ', 'ㅁ', 'ㅂ', 'ㅅ', 'ㅇ', 'ㅈ', 'ㅊ', 'ㅋ', 'ㅌ', 'ㅍ', 'ㅎ'],
            'ㄴ': ['ㄱ', 'ㄴ', 'ㄷ', 'ㄹ', 'ㅁ', 'ㅂ', 'ㅅ', 'ㅇ', 'ㅈ', 'ㅊ', 'ㅋ', 'ㅌ', 'ㅍ', 'ㅎ'],
            'ㄹ': ['ㄱ', 'ㄴ', 'ㄷ', 'ㄹ', 'ㅁ', 'ㅂ', 'ㅅ', 'ㅇ', 'ㅈ', 'ㅊ', 'ㅋ', 'ㅌ', 'ㅍ', 'ㅎ'],
            'ㅁ': ['ㄱ', 'ㄴ', 'ㄷ', 'ㄹ', 'ㅁ', 'ㅂ', 'ㅅ', 'ㅇ', 'ㅈ', 'ㅊ', 'ㅋ', 'ㅌ', 'ㅍ', 'ㅎ'],
            'ㅂ': ['ㄱ', 'ㄴ', 'ㄷ', 'ㄹ', 'ㅁ', 'ㅂ', 'ㅅ', 'ㅇ', 'ㅈ', 'ㅊ', 'ㅋ', 'ㅌ', 'ㅍ', 'ㅎ'],
        }
        
        return batchim2 in valid_combinations.get(batchim1, [])
    
    def extract_chosung_pattern(self, text: str) -> str:
        """Extract chosung pattern from text."""
        chosung_pattern = []
        for char in text:
            if self.is_hangul_syllable(char):
                chosung, _, _ = self.decompose_character(char)
                if chosung:
                    chosung_pattern.append(chosung)
            else:
                chosung_pattern.append(char)
        return ''.join(chosung_pattern)
    
    def find_words_by_chosung(self, chosung_pattern: str, word_list: List[str]) -> List[str]:
        """Find words matching a chosung pattern."""
        matching_words = []
        
        for word in word_list:
            word_chosung = self.extract_chosung_pattern(word)
            if word_chosung == chosung_pattern:
                matching_words.append(word)
        
        return matching_words
    
    def get_character_frequency(self, text: str) -> Dict[str, int]:
        """Get frequency of each Hangul character in text."""
        frequency = {}
        
        for char in text:
            if self.is_hangul_syllable(char):
                frequency[char] = frequency.get(char, 0) + 1
        
        return frequency
    
    def get_jamo_frequency(self, text: str) -> Dict[str, Dict[str, int]]:
        """Get frequency of jamo components."""
        frequency = {
            'chosung': {},
            'jungsung': {},
            'jongsung': {}
        }
        
        for char in text:
            if self.is_hangul_syllable(char):
                chosung, jungsung, jongsung = self.decompose_character(char)
                
                if chosung:
                    frequency['chosung'][chosung] = frequency['chosung'].get(chosung, 0) + 1
                if jungsung:
                    frequency['jungsung'][jungsung] = frequency['jungsung'].get(jungsung, 0) + 1
                if jongsung:
                    frequency['jongsung'][jongsung] = frequency['jongsung'].get(jongsung, 0) + 1
        
        return frequency
    
    def normalize_jamo(self, text: str) -> str:
        """Normalize jamo to compatibility form."""
        try:
            return hgtk.text.normalize(text)
        except:
            return text
    
    def check_pronunciation_rules(self, char: str, next_char: str = None) -> Dict[str, bool]:
        """
        Check basic pronunciation rules.
        
        Args:
            char (str): Current character
            next_char (str): Next character (optional)
            
        Returns:
            Dict[str, bool]: Pronunciation rule checks
        """
        chosung, jungsung, jongsung = self.decompose_character(char)
        
        rules = {
            'has_batchim': bool(jongsung),
            'is_complex_batchim': self.get_batchim_type(char) == 'complex',
            'can_assimilate': False,
            'can_palatalize': False,
        }
        
        if next_char and self.is_hangul_syllable(next_char):
            next_chosung, _, _ = self.decompose_character(next_char)
            
            # Assimilation rules (simplified)
            if jongsung == 'ㄴ' and next_chosung in ['ㄹ', 'ㅁ']:
                rules['can_assimilate'] = True
            
            # Palatalization rules (simplified)
            if jongsung == 'ㄷ' and next_chosung == 'ㅇ':
                rules['can_palatalize'] = True
        
        return rules
    
    def get_character_info(self, char: str) -> Dict[str, any]:
        """Get comprehensive information about a character."""
        if not self.is_hangul_syllable(char):
            return {
                'character': char,
                'is_hangul': False,
                'unicode': ord(char),
                'type': 'non-hangul'
            }
        
        chosung, jungsung, jongsung = self.decompose_character(char)
        
        return {
            'character': char,
            'is_hangul': True,
            'unicode': ord(char),
            'type': 'hangul_syllable',
            'chosung': chosung,
            'jungsung': jungsung,
            'jongsung': jongsung,
            'chosung_index': self.get_chosung_index(chosung),
            'jungsung_index': self.get_jungsung_index(jungsung),
            'jongsung_index': self.get_jongsung_index(jongsung),
            'has_batchim': bool(jongsung),
            'batchim_type': self.get_batchim_type(char),
            'syllable_position': self._get_syllable_position(char)
        }
    
    def _get_syllable_position(self, char: str) -> str:
        """Get syllable position information."""
        char_code = ord(char)
        start = self.hangul_syllable_range[0]
        
        if char_code < start:
            return 'invalid'
        
        position = char_code - start
        
        chosung_pos = position // (21 * 28)
        jungsung_pos = (position % (21 * 28)) // 28
        jongsung_pos = position % 28
        
        return f'chosung_{chosung_pos}_jungsung_{jungsung_pos}_jongsung_{jongsung_pos}'
