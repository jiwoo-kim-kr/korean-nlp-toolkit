"""
Korean Morphological Analyzer

Provides morphological analysis functionality for Korean text processing.
"""

import re
from typing import List, Tuple, Dict, Optional


class KoreanMorphAnalyzer:
    """Korean morphological analysis utilities."""
    
    def __init__(self):
        # Basic Korean morpheme patterns
        self.noun_pattern = re.compile(r'^[가-힣]+$')
        self.verb_pattern = re.compile(r'[가-힣]+(다|요|까|자|네|고|며|지만|하면|하여|해서|하니|하니까|하자|하자고|하자마자|하자는)$')
        self.adj_pattern = re.compile(r'[가-힣]+(다|요|까|자|네|고|며|지만|하면|하여|해서|하니|하니까|하자|하자고|하자마자|하자는)$')
        
        # Korean particles (조사)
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
        
        # Korean endings (어미)
        self.endings = {
            'declarative': ['다', '요', '입니다', 'ㅂ니다', '습니다'],
            'interrogative': ['까', 'ㅂ까', '습까', '니', '니까', '나'],
            'imperative': ['아라', '어라', '해라', '하라', '하세요', '하십시오'],
            'suggestive': ['자', 'ㅂ시다', '읍시다'],
            'connective': ['고', '며', '지만', '는데', '으니', '아서', '어서', '해서'],
        }
        
        # Common prefixes and suffixes
        self.prefixes = ['안', '못', '더', '가장', '매우', '너무']
        self.suffixes = ['적', '적인', '적으로', '스럽다', '답다', '롭다', '같다']
    
    def analyze(self, text: str) -> List[Dict[str, str]]:
        """
        Perform morphological analysis on Korean text.
        
        Args:
            text (str): Input Korean text
            
        Returns:
            List[Dict[str, str]]: List of morphemes with their properties
        """
        morphemes = []
        tokens = self._tokenize_for_analysis(text)
        
        for token in tokens:
            morpheme_info = self._analyze_morpheme(token)
            if morpheme_info:
                morphemes.append(morpheme_info)
        
        return morphemes
    
    def pos_tag(self, tokens: List[str]) -> List[Tuple[str, str]]:
        """
        Perform part-of-speech tagging on tokens.
        
        Args:
            tokens (List[str]): List of tokens
            
        Returns:
            List[Tuple[str, str]]: List of (token, POS tag) pairs
        """
        pos_tags = []
        
        for token in tokens:
            pos_tag = self._determine_pos(token)
            pos_tags.append((token, pos_tag))
        
        return pos_tags
    
    def _tokenize_for_analysis(self, text: str) -> List[str]:
        """Tokenize text for morphological analysis."""
        # Simple tokenization - split by spaces and handle punctuation
        tokens = []
        current_token = ""
        
        for char in text:
            if char.isspace():
                if current_token:
                    tokens.append(current_token)
                    current_token = ""
            elif char in '.,!?;:()[]{}"\'':
                if current_token:
                    tokens.append(current_token)
                    current_token = ""
                tokens.append(char)
            else:
                current_token += char
        
        if current_token:
            tokens.append(current_token)
        
        return tokens
    
    def _analyze_morpheme(self, token: str) -> Optional[Dict[str, str]]:
        """Analyze a single morpheme."""
        if not token or token.isspace():
            return None
        
        analysis = {
            'morpheme': token,
            'pos': self._determine_pos(token),
            'type': self._determine_morpheme_type(token),
            'features': self._extract_features(token)
        }
        
        return analysis
    
    def _determine_pos(self, token: str) -> str:
        """Determine part-of-speech tag."""
        # Check for particles first
        for particle_type, particles in self.particles.items():
            if token in particles:
                return f'J{particle_type[0].upper()}'  # J for 조사 (particle)
        
        # Check for endings
        for ending_type, endings in self.endings.items():
            for ending in endings:
                if token.endswith(ending) and len(token) > len(ending):
                    return f'E{ending_type[0].upper()}'  # E for 어미 (ending)
        
        # Check for punctuation
        if token in '.,!?;:()[]{}"\'':
            return 'PUNC'
        
        # Check for numbers
        if token.isdigit():
            return 'NUM'
        
        # Check for English words
        if re.match(r'^[a-zA-Z]+$', token):
            return 'ENG'
        
        # Korean content words
        if self._is_verb(token):
            return 'VV'
        elif self._is_adjective(token):
            return 'VA'
        elif self._is_noun(token):
            return 'NN'
        elif self._is_adverb(token):
            return 'MA'
        else:
            return 'UNKNOWN'
    
    def _determine_morpheme_type(self, token: str) -> str:
        """Determine morpheme type (content vs function word)."""
        pos = self._determine_pos(token)
        
        if pos.startswith('J') or pos.startswith('E'):
            return 'function'
        elif pos in ['NN', 'VV', 'VA', 'MA']:
            return 'content'
        else:
            return 'other'
    
    def _extract_features(self, token: str) -> Dict[str, bool]:
        """Extract morphological features."""
        features = {
            'has_hanja': bool(re.search(r'[一-龥]', token)),
            'is_compound': len(token) > 2 and self._is_compound_word(token),
            'is_loanword': self._is_likely_loanword(token),
            'has_prefix': any(token.startswith(prefix) for prefix in self.prefixes),
            'has_suffix': any(token.endswith(suffix) for suffix in self.suffixes),
        }
        return features
    
    def _is_noun(self, token: str) -> bool:
        """Check if token is likely a noun."""
        # Simple heuristic: Korean characters without endings
        if self.noun_pattern.match(token):
            return True
        return False
    
    def _is_verb(self, token: str) -> bool:
        """Check if token is likely a verb."""
        if self.verb_pattern.match(token):
            return True
        return False
    
    def _is_adjective(self, token: str) -> bool:
        """Check if token is likely an adjective."""
        if self.adj_pattern.match(token):
            return True
        return False
    
    def _is_adverb(self, token: str) -> bool:
        """Check if token is likely an adverb."""
        adverb_endings = ['게', '히', '적으로', '처럼', '만큼']
        return any(token.endswith(ending) for ending in adverb_endings)
    
    def _is_compound_word(self, token: str) -> bool:
        """Check if token is likely a compound word."""
        # Simple heuristic: longer than 4 characters and contains common noun patterns
        if len(token) > 4:
            return True
        return False
    
    def _is_likely_loanword(self, token: str) -> bool:
        """Check if token is likely a loanword."""
        # Check for common loanword patterns
        loanword_patterns = ['트', '프', '크', '스', '쉬', '쥬', '디', '바', '라', '멘']
        return any(pattern in token for pattern in loanword_patterns)
    
    def extract_stem(self, token: str) -> str:
        """Extract stem from inflected word."""
        # Remove common endings
        for ending_type, endings in self.endings.items():
            for ending in endings:
                if token.endswith(ending):
                    return token[:-len(ending)]
        
        # Remove particles
        for particle_type, particles in self.particles.items():
            if token in particles:
                return ""
            if token.endswith(tuple(particles)):
                return token[:-len(token.split(max(1, [len(p) for p in particles if token.endswith(p)]).pop())]
        
        return token
