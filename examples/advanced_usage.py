#!/usr/bin/env python3
"""
Advanced Usage Example for Korean NLP Toolkit

This example demonstrates advanced functionality of the Korean NLP toolkit.
"""

import sys
import os

# Add the src directory to the path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from korean_nlp_toolkit.preprocessing import KoreanTextPreprocessor
from korean_nlp_toolkit.morphology import KoreanMorphAnalyzer, KoreanPOSTagger
from korean_nlp_toolkit.tokenization import KoreanTokenizer, KoreanSentenceSplitter
from korean_nlp_toolkit.utils import KoreanTextUtils, KoreanCharacterUtils


def main():
    """Main function demonstrating advanced usage."""
    
    print("=== Korean NLP Toolkit Advanced Usage ===\n")
    
    # Sample Korean text
    sample_text = """
    인공지능(AI) 기술이 빠르게 발전하면서 자연어 처리 분야에서도 큰 변화가 일어나고 있습니다.
    특히 한국어와 같은 고립어의 특성을 가진 언어는 영어와 다른 처리 방식이 필요합니다.
    오늘 우리는 한국어 NLP 툴킷의 고급 기능들을 살펴보겠습니다.
    이 툴킷은 형태소 분석, 품사 태깅, 문장 분리 등 다양한 기능을 제공합니다.
    contact@example.com으로 문의하시거나 https://korean-nlp-toolkit.com을 방문해보세요.
    """
    
    print(f"Original Text:\n{sample_text}\n")
    
    # 1. Advanced Text Preprocessing
    print("1. Advanced Text Preprocessing:")
    preprocessor = KoreanTextPreprocessor()
    
    # Different cleaning options
    cleaned_basic = preprocessor.clean(sample_text)
    cleaned_no_urls = preprocessor.clean(sample_text, remove_urls=True)
    cleaned_korean_only = preprocessor.cleaner.filter_korean_only(sample_text)
    
    print(f"Basic cleaning: {cleaned_basic[:100]}...")
    print(f"No URLs: {cleaned_no_urls[:100]}...")
    print(f"Korean only: {cleaned_korean_only[:100]}...\n")
    
    # 2. Normalization
    print("2. Text Normalization:")
    normalized_text = preprocessor.normalize(cleaned_basic)
    print(f"Normalized: {normalized_text[:100]}...\n")
    
    # 3. Advanced Tokenization
    print("3. Advanced Tokenization:")
    tokenizer = KoreanTokenizer()
    
    # Different tokenization methods
    mixed_tokens = tokenizer.tokenize(normalized_text, method='mixed')
    morpheme_tokens = tokenizer.tokenize(normalized_text, method='morpheme')
    syllable_tokens = tokenizer.tokenize(normalized_text, method='syllable')
    
    print(f"Mixed tokens ({len(mixed_tokens)}): {mixed_tokens[:15]}...")
    print(f"Morpheme tokens ({len(morpheme_tokens)}): {morpheme_tokens[:15]}...")
    print(f"Syllable tokens ({len(syllable_tokens)}): {syllable_tokens[:15]}...\n")
    
    # 4. Token Statistics
    print("4. Token Statistics:")
    token_stats = tokenizer.get_token_statistics(normalized_text)
    print("Token Statistics:")
    for key, value in token_stats.items():
        print(f"  {key}: {value}")
    print()
    
    # 5. Sentence Splitting
    print("5. Sentence Splitting:")
    sentence_splitter = KoreanSentenceSplitter()
    sentences = sentence_splitter.split(normalized_text)
    print(f"Sentences ({len(sentences)}):")
    for i, sentence in enumerate(sentences):
        print(f"  {i+1}. {sentence}")
    print()
    
    # 6. Advanced Morphological Analysis
    print("6. Advanced Morphological Analysis:")
    morph_analyzer = KoreanMorphAnalyzer()
    
    morphemes = morph_analyzer.analyze(normalized_text)
    print("Detailed Morphemes:")
    for morpheme in morphemes[:10]:
        print(f"  {morpheme['morpheme']}: {morpheme['pos']} ({morpheme['type']})")
        if morpheme['features']:
            print(f"    Features: {morpheme['features']}")
    print("...\n")
    
    # 7. Advanced POS Tagging
    print("7. Advanced POS Tagging:")
    pos_tagger = KoreanPOSTagger()
    
    # Simple POS tagging
    simple_pos = pos_tagger.tag(normalized_text, use_simple_tags=True)
    print("Simple POS Tags:")
    for token, pos in simple_pos[:15]:
        print(f"  {token}: {pos}")
    print("...\n")
    
    # Detailed POS tagging
    detailed_pos = pos_tagger.tag_with_details(normalized_text)
    print("Detailed POS Tags:")
    for pos_info in detailed_pos[:10]:
        print(f"  {pos_info['token']}: {pos_info['pos']} ({pos_info['pos_name']})")
    print("...\n")
    
    # 8. POS Statistics
    print("8. POS Statistics:")
    pos_stats = pos_tagger.get_pos_statistics(normalized_text)
    print("POS Distribution:")
    for pos, count in sorted(pos_stats.items(), key=lambda x: x[1], reverse=True):
        print(f"  {pos}: {count}")
    print()
    
    # 9. Extract Specific POS
    print("9. Extract Specific Parts of Speech:")
    nouns = pos_tagger.extract_nouns(normalized_text)
    verbs = pos_tagger.extract_verbs(normalized_text)
    adverbs = pos_tagger.extract_adverbs(normalized_text)
    
    print(f"Nouns: {nouns[:10]}...")
    print(f"Verbs: {verbs[:10]}...")
    print(f"Adverbs: {adverbs[:5]}...\n")
    
    # 10. N-gram Extraction
    print("10. N-gram Extraction:")
    bigrams = tokenizer.extract_ngrams(normalized_text, n=2, method='mixed')
    trigrams = tokenizer.extract_ngrams(normalized_text, n=3, method='mixed')
    
    print(f"Bigrams: {bigrams[:10]}...")
    print(f"Trigrams: {trigrams[:5]}...\n")
    
    # 11. Korean Character Utilities
    print("11. Korean Character Utilities:")
    char_utils = KoreanCharacterUtils()
    
    # Analyze a specific character
    sample_char = "한"
    char_info = char_utils.get_character_info(sample_char)
    print(f"Character Info for '{sample_char}':")
    for key, value in char_info.items():
        print(f"  {key}: {value}")
    print()
    
    # 12. Jamo Analysis
    print("12. Jamo Analysis:")
    jamo_freq = char_utils.get_jamo_frequency(normalized_text)
    print("Top Chosung:")
    for chosung, count in sorted(jamo_freq['chosung'].items(), key=lambda x: x[1], reverse=True)[:10]:
        print(f"  {chosung}: {count}")
    print()
    
    # 13. Text Utilities
    print("13. Text Utilities:")
    text_utils = KoreanTextUtils()
    
    # Stopword removal
    tokens = tokenizer.tokenize(normalized_text, method='mixed')
    filtered_tokens = text_utils.remove_stopwords(tokens)
    
    print(f"Original tokens: {len(tokens)}")
    print(f"After stopword removal: {len(filtered_tokens)}")
    print(f"Filtered tokens: {filtered_tokens[:15]}...\n")
    
    # 14. Entity Extraction
    print("14. Entity Extraction:")
    entities = text_utils.extract_entities(normalized_text)
    print("Extracted Entities:")
    for entity_type, entity_list in entities.items():
        if entity_list:
            print(f"  {entity_type}: {entity_list}")
    print()
    
    # 15. Similarity Analysis
    print("15. Similarity Analysis:")
    word_list = ["인공지능", "자연어", "처리", "기술", "분석", "텍스트"]
    target_word = "자연어"
    similar_words = text_utils.find_similar_words(target_word, word_list, threshold=0.3)
    print(f"Words similar to '{target_word}': {similar_words}\n")
    
    # 16. Chosung Pattern Matching
    print("16. Chosung Pattern Matching:")
    chosung_pattern = "ㅇㄱㅈㄴ"
    matching_words = char_utils.find_words_by_chosung(chosung_pattern, word_list)
    print(f"Words matching chosung pattern '{chosung_pattern}': {matching_words}\n")


if __name__ == "__main__":
    main()
