#!/usr/bin/env python3
"""
Basic Usage Example for Korean NLP Toolkit

This example demonstrates the basic functionality of the Korean NLP toolkit.
"""

import sys
import os

# Add the src directory to the path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from korean_nlp_toolkit import KoreanTextProcessor


def main():
    """Main function demonstrating basic usage."""
    
    # Initialize the processor
    processor = KoreanTextProcessor()
    
    # Sample Korean text
    sample_text = """
    안녕하세요! 한국어 자연어 처리 툴킷에 오신 것을 환영합니다.
    이 툴킷은 한국어 텍스트 전처리, 형태소 분석, 토큰화 등 다양한 기능을 제공합니다.
    오늘은 날씨가 정말 좋네요! 함께 공부해봐요.
    """
    
    print("=== Korean NLP Toolkit Basic Usage ===\n")
    print(f"Original Text:\n{sample_text}\n")
    
    # 1. Text Preprocessing
    print("1. Text Preprocessing:")
    cleaned_text = processor.preprocess(sample_text)
    print(f"Cleaned Text:\n{cleaned_text}\n")
    
    # 2. Tokenization
    print("2. Tokenization:")
    tokens = processor.tokenize(cleaned_text)
    print(f"Tokens: {tokens}")
    print(f"Number of tokens: {len(tokens)}\n")
    
    # 3. POS Tagging
    print("3. POS Tagging:")
    pos_tags = processor.pos_tag(tokens)
    print("POS Tags:")
    for token, pos_tag in pos_tags[:10]:  # Show first 10
        print(f"  {token}: {pos_tag}")
    print("...\n")
    
    # 4. Morphological Analysis
    print("4. Morphological Analysis:")
    morphemes = processor.extract_morphemes(cleaned_text)
    print("Morphemes:")
    for morpheme in morphemes[:10]:  # Show first 10
        print(f"  {morpheme['morpheme']}: {morpheme['pos']} ({morpheme['type']})")
    print("...\n")
    
    # 5. Text Statistics
    print("5. Text Statistics:")
    stats = processor.text_utils.get_text_statistics(cleaned_text)
    print("Statistics:")
    for key, value in stats.items():
        print(f"  {key}: {value}")
    print()
    
    # 6. Korean Text Detection
    print("6. Korean Text Detection:")
    is_korean = processor.text_utils.is_korean_text(cleaned_text)
    print(f"Is primarily Korean: {is_korean}")
    
    # 7. Entity Extraction
    print("\n7. Entity Extraction:")
    entities = processor.text_utils.extract_entities(cleaned_text)
    print("Extracted Entities:")
    for entity_type, entity_list in entities.items():
        if entity_list:
            print(f"  {entity_type}: {entity_list}")


if __name__ == "__main__":
    main()
