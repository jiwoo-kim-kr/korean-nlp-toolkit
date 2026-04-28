"""
Korean Part-of-Speech Tagger

Provides POS tagging functionality for Korean text processing.
"""

import re
from typing import List, Tuple, Dict, Optional
from .analyzer import KoreanMorphAnalyzer


class KoreanPOSTagger:
    """Korean part-of-speech tagging utilities."""
    
    def __init__(self):
        self.morph_analyzer = KoreanMorphAnalyzer()
        self.pos_mappings = {
            # Nouns
            'NNG': '일반 명사',
            'NNP': '고유 명사', 
            'NNB': '의존 명사',
            'NNM': '단위 명사',
            'NR': '수사',
            'NP': '대명사',
            
            # Verbs
            'VV': '동사',
            'VA': '형용사',
            'VX': '보조 동사',
            'VCP': '긍정 지정사',
            'VCN': '부정 지정사',
            
            # Adverbs
            'MAG': '일반 부사',
            'MAJ': '접속 부사',
            
            # Particles
            'JKS': '주격 조사',
            'JKC': '보격 조사',
            'JKG': '관형격 조사',
            'JKO': '목적격 조사',
            'JKM': '부사격 조사',
            'JKI': '호격 조사',
            'JKQ': '인용격 조사',
            'JX': '보조사',
            'JC': '접속 조사',
            
            # Endings
            'EP': '선어말어미',
            'EF': '종결어미',
            'EC': '연결어미',
            'ETN': '명사형 전성어미',
            'ETM': '관형형 전성어미',
            
            # Determiners
            'MM': '관형사',
            
            # Interjections
            'IC': '감탄사',
            
            # Punctuation
            'SF': '마침표, 물음표, 느낌표',
            'SP': '쉼표, 가운뎃점, 콜론, 빗금',
            'SS': '따옴표, 괄호표, 줄표',
            'SE': '줄임표',
            'SO': '붙임표 (물결, 숨김, 이음)',
            
            # Foreign
            'SL': '외국어',
            'SH': '한자',
            'SN': '숫자',
            
            # Others
            'UN': '분석 불능'
        }
    
    def tag(self, text: str, use_simple_tags: bool = True) -> List[Tuple[str, str]]:
        """
        Perform POS tagging on Korean text.
        
        Args:
            text (str): Input Korean text
            use_simple_tags (bool): Use simplified POS tags
            
        Returns:
            List[Tuple[str, str]]: List of (token, POS tag) pairs
        """
        if use_simple_tags:
            return self._simple_pos_tag(text)
        else:
            return self._detailed_pos_tag(text)
    
    def tag_with_details(self, text: str) -> List[Dict[str, str]]:
        """
        Perform POS tagging with detailed information.
        
        Args:
            text (str): Input Korean text
            
        Returns:
            List[Dict[str, str]]: List of detailed POS information
        """
        pos_results = []
        morphemes = self.morph_analyzer.analyze(text)
        
        for morpheme in morphemes:
            pos_info = {
                'token': morpheme['morpheme'],
                'pos_tag': morpheme['pos'],
                'pos_name': self.pos_mappings.get(morpheme['pos'], '알 수 없음'),
                'morpheme_type': morpheme['type'],
                'features': morpheme['features']
            }
            pos_results.append(pos_info)
        
        return pos_results
    
    def _simple_pos_tag(self, text: str) -> List[Tuple[str, str]]:
        """Simple POS tagging using basic rules."""
        tokens = self._tokenize(text)
        pos_tags = []
        
        for token in tokens:
            pos_tag = self._determine_simple_pos(token)
            pos_tags.append((token, pos_tag))
        
        return pos_tags
    
    def _detailed_pos_tag(self, text: str) -> List[Tuple[str, str]]:
        """Detailed POS tagging using morphological analyzer."""
        morphemes = self.morph_analyzer.analyze(text)
        return [(morph['morpheme'], morph['pos']) for morph in morphemes]
    
    def _tokenize(self, text: str) -> List[str]:
        """Tokenize text for POS tagging."""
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
    
    def _determine_simple_pos(self, token: str) -> str:
        """Determine simple POS tag for token."""
        # Punctuation
        if token in '.,!?;:()[]{}"\'':
            return 'PUNC'
        
        # Numbers
        if token.isdigit():
            return 'NUM'
        
        # English
        if re.match(r'^[a-zA-Z]+$', token):
            return 'ENG'
        
        # Korean particles
        if token in ['이', '가', '은', '는', '을', '를', '의', '에', '에서', '으로', '로', '과', '와', '도', '만']:
            return 'JOS'
        
        # Korean endings
        if token.endswith(['다', '요', '까', '자', '네', '고', '며', '지만', '는데', '아서', '어서', '해서']):
            return 'EF'
        
        # Adverbs
        if token.endswith(['게', '히', '적으로', '처럼', '만큼']):
            return 'ADV'
        
        # Verbs (simple heuristic)
        if any(token.endswith(ending) for ending in ['다', '요', '까', '자', '네']) and len(token) > 1:
            return 'VERB'
        
        # Adjectives (simple heuristic)
        if token.endswith(['하다', '되다', '없다', '있다', '같다', '답다']) and len(token) > 2:
            return 'ADJ'
        
        # Default to noun for Korean text
        if re.match(r'^[가-힣]+$', token):
            return 'NOUN'
        
        return 'UNKNOWN'
    
    def get_pos_statistics(self, text: str) -> Dict[str, int]:
        """
        Get POS tag statistics for text.
        
        Args:
            text (str): Input Korean text
            
        Returns:
            Dict[str, int]: Dictionary of POS tag counts
        """
        pos_tags = self.tag(text, use_simple_tags=False)
        stats = {}
        
        for token, pos_tag in pos_tags:
            stats[pos_tag] = stats.get(pos_tag, 0) + 1
        
        return stats
    
    def filter_by_pos(self, text: str, target_pos: List[str]) -> List[str]:
        """
        Filter tokens by POS tags.
        
        Args:
            text (str): Input Korean text
            target_pos (List[str]): Target POS tags to filter
            
        Returns:
            List[str]: List of tokens with target POS tags
        """
        pos_tags = self.tag(text, use_simple_tags=False)
        filtered_tokens = [token for token, pos_tag in pos_tags if pos_tag in target_pos]
        return filtered_tokens
    
    def extract_nouns(self, text: str) -> List[str]:
        """Extract nouns from text."""
        noun_tags = ['NNG', 'NNP', 'NNB', 'NNM', 'NP']
        return self.filter_by_pos(text, noun_tags)
    
    def extract_verbs(self, text: str) -> List[str]:
        """Extract verbs from text."""
        verb_tags = ['VV', 'VA', 'VX', 'VCP', 'VCN']
        return self.filter_by_pos(text, verb_tags)
    
    def extract_adverbs(self, text: str) -> List[str]:
        """Extract adverbs from text."""
        adverb_tags = ['MAG', 'MAJ']
        return self.filter_by_pos(text, adverb_tags)
