# API Reference

## Korean NLP Toolkit API Documentation

### Overview

The Korean NLP Toolkit provides comprehensive tools for Korean natural language processing, including text preprocessing, morphological analysis, tokenization, and utility functions.

### Main Classes

#### KoreanTextProcessor

The main interface that combines all functionality.

```python
from korean_nlp_toolkit import KoreanTextProcessor

processor = KoreanTextProcessor()
```

**Methods:**

- `preprocess(text)`: Clean and normalize Korean text
- `tokenize(text, method='mixed')`: Tokenize text using specified method
- `pos_tag(tokens)`: Perform part-of-speech tagging
- `extract_morphemes(text)`: Extract morphemes from text

### Text Preprocessing

#### KoreanTextPreprocessor

```python
from korean_nlp_toolkit.preprocessing import KoreanTextPreprocessor

preprocessor = KoreanTextPreprocessor()
```

**Methods:**

- `clean(text, **kwargs)`: Clean text by removing noise
- `normalize(text, **kwargs)`: Normalize text spacing and punctuation
- `preprocess(text)`: Full preprocessing pipeline

#### KoreanTextCleaner

**Cleaning Options:**
- `remove_urls`: Remove URLs (default: True)
- `remove_emails`: Remove email addresses (default: True)
- `remove_html`: Remove HTML tags (default: True)
- `remove_special_chars`: Remove special characters (default: True)
- `remove_english`: Remove English text (default: False)
- `remove_numbers`: Remove numbers (default: False)

#### KoreanTextNormalizer

**Normalization Options:**
- `correct_spacing`: Fix spacing issues (default: True)
- `normalize_punctuation`: Normalize punctuation (default: True)
- `decompose_hangul`: Decompose Hangul characters (default: False)
- `compose_hangul`: Compose Hangul characters (default: False)

### Morphological Analysis

#### KoreanMorphAnalyzer

```python
from korean_nlp_toolkit.morphology import KoreanMorphAnalyzer

analyzer = KoreanMorphAnalyzer()
```

**Methods:**

- `analyze(text)`: Perform morphological analysis
- `pos_tag(tokens)`: Perform POS tagging on tokens
- `extract_stem(word)`: Extract stem from inflected word

**POS Tags:**
- `NN`: Nouns (일반 명사, 고유 명사, etc.)
- `VV`: Verbs (동사)
- `VA`: Adjectives (형용사)
- `MA`: Adverbs (부사)
- `J*`: Particles (조사)
- `E*`: Endings (어미)
- `PUNC`: Punctuation
- `NUM`: Numbers
- `ENG`: English words
- `UNKNOWN`: Unknown

#### KoreanPOSTagger

```python
from korean_nlp_toolkit.morphology import KoreanPOSTagger

tagger = KoreanPOSTagger()
```

**Methods:**

- `tag(text, use_simple_tags=True)`: Perform POS tagging
- `tag_with_details(text)`: Get detailed POS information
- `get_pos_statistics(text)`: Get POS tag statistics
- `filter_by_pos(text, target_pos)`: Filter tokens by POS tags
- `extract_nouns(text)`: Extract nouns
- `extract_verbs(text)`: Extract verbs
- `extract_adverbs(text)`: Extract adverbs

### Tokenization

#### KoreanTokenizer

```python
from korean_nlp_toolkit.tokenization import KoreanTokenizer

tokenizer = KoreanTokenizer()
```

**Tokenization Methods:**
- `mixed`: Mixed approach combining multiple methods
- `morpheme`: Morpheme-based tokenization
- `syllable`: Syllable-based tokenization
- `character`: Character-based tokenization
- `word`: Word-based tokenization

**Methods:**

- `tokenize(text, method='mixed')`: Tokenize text
- `get_token_statistics(text)`: Get token statistics
- `filter_tokens(text, token_types)`: Filter tokens by type
- `extract_ngrams(text, n=2, method='mixed')`: Extract n-grams
- `sentence_tokenize(text)`: Tokenize into sentences

#### KoreanSentenceSplitter

```python
from korean_nlp_toolkit.tokenization import KoreanSentenceSplitter

splitter = KoreanSentenceSplitter()
```

**Methods:**

- `split(text, min_length=5)`: Split text into sentences
- `split_with_offsets(text)`: Split with character offsets
- `get_sentence_statistics(text)`: Get sentence statistics

### Utilities

#### KoreanTextUtils

```python
from korean_nlp_toolkit.utils import KoreanTextUtils

text_utils = KoreanTextUtils()
```

**Methods:**

- `is_korean_text(text, threshold=0.3)`: Check if text is primarily Korean
- `is_korean_char(char)`: Check if character is Korean
- `extract_korean_words(text)`: Extract Korean words
- `remove_stopwords(tokens, custom_stopwords=None)`: Remove stopwords
- `get_text_statistics(text)`: Get text statistics
- `decompose_hangul(text)`: Decompose Hangul characters
- `compose_hangul(text)`: Compose Hangul characters
- `get_jamo(char)`: Get jamo components
- `extract_chosung(text)`: Extract initial consonants
- `has_batchim(char)`: Check for final consonant
- `extract_entities(text)`: Extract named entities
- `find_similar_words(word, word_list, threshold=0.7)`: Find similar words

#### KoreanCharacterUtils

```python
from korean_nlp_toolkit.utils import KoreanCharacterUtils

char_utils = KoreanCharacterUtils()
```

**Methods:**

- `is_hangul_syllable(char)`: Check if character is Hangul syllable
- `is_hangul_jamo(char)`: Check if character is Hangul jamo
- `decompose_character(char)`: Decompose character into jamo
- `compose_character(chosung, jungsung, jongsung='')`: Compose character
- `has_batchim(char)`: Check for final consonant
- `get_batchim_type(char)`: Get batchim type
- `extract_chosung_pattern(text)`: Extract chosung pattern
- `find_words_by_chosung(pattern, word_list)`: Find words by chosung
- `get_character_frequency(text)`: Get character frequency
- `get_jamo_frequency(text)`: Get jamo frequency
- `get_character_info(char)`: Get comprehensive character info

### Examples

#### Basic Usage

```python
from korean_nlp_toolkit import KoreanTextProcessor

processor = KoreanTextProcessor()

# Preprocess text
text = "안녕하세요! 한국어 자연어 처리 툴킷입니다."
cleaned = processor.preprocess(text)

# Tokenize
tokens = processor.tokenize(cleaned)

# POS tagging
pos_tags = processor.pos_tag(tokens)

# Morphological analysis
morphemes = processor.extract_morphemes(cleaned)
```

#### Advanced Usage

```python
from korean_nlp_toolkit.preprocessing import KoreanTextPreprocessor
from korean_nlp_toolkit.morphology import KoreanPOSTagger
from korean_nlp_toolkit.tokenization import KoreanTokenizer

preprocessor = KoreanTextPreprocessor()
tagger = KoreanPOSTagger()
tokenizer = KoreanTokenizer()

# Custom preprocessing
cleaned = preprocessor.clean(text, remove_urls=True, remove_english=False)

# Different tokenization methods
mixed_tokens = tokenizer.tokenize(text, method='mixed')
syllable_tokens = tokenizer.tokenize(text, method='syllable')

# Detailed POS tagging
pos_details = tagger.tag_with_details(text)

# Extract specific parts of speech
nouns = tagger.extract_nouns(text)
verbs = tagger.extract_verbs(text)
```

### Error Handling

Most functions return empty lists or strings for invalid inputs rather than raising exceptions. Check the return values and handle edge cases appropriately.

### Performance Considerations

- Use `method='mixed'` for balanced performance and accuracy
- For large texts, consider processing in chunks
- Cache results for repeated analyses
- Use simple POS tags for faster processing

### Dependencies

The toolkit requires the following main dependencies:
- `numpy`, `pandas` for data processing
- `konlpy` for Korean NLP
- `hgtk` for Hangul processing
- `regex` for advanced pattern matching

Optional dependencies for advanced features:
- `scikit-learn`, `torch`, `transformers` for ML applications
