"""
Korean Text Utilities

Provides utility functions for Korean text processing.
"""

import re
import hgtk
from typing import List, Dict, Set


class KoreanTextUtils:
    """Korean text processing utilities."""
    
    def __init__(self):
        # Korean character ranges
        self.hangul_syllable_range = (0xAC00, 0xD7AF)
        self.hangul_jamo_range = (0x3130, 0x318F)
        self.hangul_compat_jamo_range = (0x1100, 0x11FF)
        
        # Common Korean stopwords
        self.stopwords = {
            '이', '가', '은', '는', '을', '를', '의', '에', '에서', '으로', '로', '과', '와', '도', '만',
            '하다', '되다', '있다', '없다', '같다', '되어다', '이다', '아니다', '그렇다', '어떻다',
            '이것', '그것', '저것', '것', '수', '때', '명', '위', '중', '및', '등', '후', '전', '동안',
            '매우', '너무', '아주', '정말', '진짜', '참', '훨씬', '더', '가장', '제일', '가득',
            '그리고', '그래서', '하지만', '그러나', '또한', '또', '즉', '바로', '곧', '이제',
            '나', '너', '우리', '자기', '당신', '그대', '여러분', '모두', '각자', '제각각'
        }
        
        # Korean particles
        self.particles = {
            'subjective': ['이', '가'],
            'objective': ['을', '를'],
            'topic': ['은', '는'],
            'possessive': ['의'],
            'locative': ['에', '에서', '에게', '께', '한테'],
            'directional': ['으로', '로'],
            'comitative': ['과', '와', '랑', '하고'],
            'honorific': ['께서', '께서는'],
            'vocative': ['아', '야'],
        }
    
    def is_korean_text(self, text: str, threshold: float = 0.3) -> bool:
        """
        Check if text is primarily Korean.
        
        Args:
            text (str): Input text
            threshold (float): Minimum ratio of Korean characters
            
        Returns:
            bool: True if text is primarily Korean
        """
        if not text:
            return False
        
        korean_chars = sum(1 for char in text if self.is_korean_char(char))
        total_chars = sum(1 for char in text if not char.isspace())
        
        if total_chars == 0:
            return False
        
        return korean_chars / total_chars >= threshold
    
    def is_korean_char(self, char: str) -> bool:
        """Check if character is Korean."""
        if not char or len(char) != 1:
            return False
        
        char_code = ord(char)
        return (self.hangul_syllable_range[0] <= char_code <= self.hangul_syllable_range[1] or
                self.hangul_jamo_range[0] <= char_code <= self.hangul_jamo_range[1] or
                self.hangul_compat_jamo_range[0] <= char_code <= self.hangul_compat_jamo_range[1])
    
    def extract_korean_words(self, text: str) -> List[str]:
        """Extract Korean words from text."""
        korean_pattern = re.compile(r'[가-힣]+')
        return korean_pattern.findall(text)
    
    def remove_stopwords(self, tokens: List[str], custom_stopwords: Set[str] = None) -> List[str]:
        """
        Remove stopwords from token list.
        
        Args:
            tokens (List[str]): List of tokens
            custom_stopwords (Set[str]): Additional stopwords to remove
            
        Returns:
            List[str]: Tokens without stopwords
        """
        if custom_stopwords:
            all_stopwords = self.stopwords.union(custom_stopwords)
        else:
            all_stopwords = self.stopwords
        
        return [token for token in tokens if token not in all_stopwords]
    
    def get_text_statistics(self, text: str) -> Dict[str, int]:
        """Get basic text statistics."""
        stats = {
            'total_chars': len(text),
            'korean_chars': sum(1 for char in text if self.is_korean_char(char)),
            'english_chars': sum(1 for char in text if char.isalpha()),
            'number_chars': sum(1 for char in text if char.isdigit()),
            'space_chars': sum(1 for char in text if char.isspace()),
            'punctuation_chars': sum(1 for char in text if not char.isalnum() and not char.isspace()),
            'words': len(text.split()),
            'korean_words': len(self.extract_korean_words(text))
        }
        return stats
    
    def decompose_hangul(self, text: str) -> str:
        """Decompose Hangul characters into jamo."""
        try:
            return hgtk.text.decompose(text)
        except:
            return text
    
    def compose_hangul(self, text: str) -> str:
        """Compose jamo into Hangul characters."""
        try:
            return hgtk.text.compose(text)
        except:
            return text
    
    def get_jamo(self, char: str) -> Dict[str, str]:
        """Get jamo components of a Hangul character."""
        if not self.is_korean_char(char):
            return {'chosung': '', 'jungsung': '', 'jongsung': ''}
        
        try:
            decomposed = hgtk.letter.decompose(char)
            return {
                'chosung': decomposed[0] if len(decomposed) > 0 else '',
                'jungsung': decomposed[1] if len(decomposed) > 1 else '',
                'jongsung': decomposed[2] if len(decomposed) > 2 else ''
            }
        except:
            return {'chosung': '', 'jungsung': '', 'jongsung': ''}
    
    def extract_chosung(self, text: str) -> str:
        """Extract initial consonants (chosung) from Korean text."""
        chosung_list = []
        for char in text:
            if self.is_korean_char(char):
                jamo = self.get_jamo(char)
                if jamo['chosung']:
                    chosung_list.append(jamo['chosung'])
            else:
                chosung_list.append(char)
        return ''.join(chosung_list)
    
    def has_batchim(self, char: str) -> bool:
        """Check if character has batchim (final consonant)."""
        jamo = self.get_jamo(char)
        return bool(jamo['jongsung'])
    
    def get_reading(self, text: str) -> str:
        """Get Korean reading pronunciation (simplified)."""
        # This is a simplified version - proper Korean reading rules are complex
        reading_rules = {
            'ㅂ': 'ㅂ', 'ㅃ': 'ㅃ', 'ㅅ': 'ㅅ', 'ㅆ': 'ㅆ', 'ㅈ': 'ㅈ', 'ㅉ': 'ㅉ',
            'ㄷ': 'ㄷ', 'ㄸ': 'ㄸ', 'ㄱ': 'ㄱ', 'ㄲ': 'ㄲ', 'ㅁ': 'ㅁ', 'ㄴ': 'ㄴ',
            'ㅇ': 'ㅇ', 'ㄹ': 'ㄹ', 'ㅎ': 'ㅎ', 'ㅏ': 'ㅏ', 'ㅐ': 'ㅐ', 'ㅑ': 'ㅑ',
            'ㅒ': 'ㅒ', 'ㅓ': 'ㅓ', 'ㅔ': 'ㅔ', 'ㅕ': 'ㅕ', 'ㅖ': 'ㅖ', 'ㅗ': 'ㅗ',
            'ㅘ': 'ㅘ', 'ㅙ': 'ㅙ', 'ㅚ': 'ㅚ', 'ㅛ': 'ㅛ', 'ㅜ': 'ㅜ', 'ㅝ': 'ㅝ',
            'ㅞ': 'ㅞ', 'ㅟ': 'ㅟ', 'ㅠ': 'ㅠ', 'ㅡ': 'ㅡ', 'ㅢ': 'ㅢ', 'ㅣ': 'ㅣ'
        }
        
        decomposed = self.decompose_hangul(text)
        reading = []
        
        for char in decomposed:
            if char in reading_rules:
                reading.append(reading_rules[char])
            else:
                reading.append(char)
        
        return ''.join(reading)
    
    def find_similar_words(self, word: str, word_list: List[str], threshold: float = 0.7) -> List[str]:
        """Find similar words using simple character overlap."""
        similar_words = []
        
        for candidate in word_list:
            similarity = self._calculate_similarity(word, candidate)
            if similarity >= threshold:
                similar_words.append(candidate)
        
        return similar_words
    
    def _calculate_similarity(self, word1: str, word2: str) -> float:
        """Calculate similarity between two words."""
        if not word1 or not word2:
            return 0.0
        
        # Simple character overlap similarity
        set1 = set(word1)
        set2 = set(word2)
        
        intersection = len(set1.intersection(set2))
        union = len(set1.union(set2))
        
        if union == 0:
            return 0.0
        
        return intersection / union
    
    def extract_entities(self, text: str) -> Dict[str, List[str]]:
        """Extract simple named entities (basic implementation)."""
        entities = {
            'persons': [],
            'places': [],
            'organizations': [],
            'dates': [],
            'numbers': []
        }
        
        # Simple patterns for entity extraction
        person_patterns = [
            r'[가-힣]{2,4}(?:씨|님|박사|교수|선생님|사장|부장|차장|과장|대리|사원)',
            r'[가-힣]{2,4}(?:군|양|여사|선생)',
        ]
        
        place_patterns = [
            r'[가-힣]{2,4}(?:시|도|군|구|동|리|면|읍|가|길|로|대로|광장|공원|산|강|바다)',
        ]
        
        org_patterns = [
            r'[가-힣]{2,8}(?:회사|학교|병원|은행|정부|부처|기관|센터|연구소|대학교|고등학교|중학교|초등학교)',
        ]
        
        date_patterns = [
            r'\d{4}년\s*\d{1,2}월\s*\d{1,2}일',
            r'\d{1,2}월\s*\d{1,2}일',
            r'\d{4}년',
        ]
        
        number_patterns = [
            r'\d+(?:,\d{3})*(?:\.\d+)?',
        ]
        
        # Extract entities
        for pattern in person_patterns:
            entities['persons'].extend(re.findall(pattern, text))
        
        for pattern in place_patterns:
            entities['places'].extend(re.findall(pattern, text))
        
        for pattern in org_patterns:
            entities['organizations'].extend(re.findall(pattern, text))
        
        for pattern in date_patterns:
            entities['dates'].extend(re.findall(pattern, text))
        
        for pattern in number_patterns:
            entities['numbers'].extend(re.findall(pattern, text))
        
        # Remove duplicates
        for key in entities:
            entities[key] = list(set(entities[key]))
        
        return entities
