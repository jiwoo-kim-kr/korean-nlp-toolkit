# Korean NLP Toolkit

A comprehensive Python toolkit for Korean natural language processing.

## Features

- **Text Preprocessing**: Korean text cleaning, normalization, and preprocessing
- **Morphological Analysis**: Morpheme extraction and analysis
- **Tokenization**: Korean text tokenization and sentence segmentation
- **POS Tagging**: Part-of-speech tagging for Korean text
- **Utils**: Utility functions for Korean NLP tasks

## Installation

```bash
pip install -r requirements.txt
python setup.py install
```

## Quick Start

```python
from korean_nlp_toolkit import KoreanTextProcessor

# Initialize the processor
processor = KoreanTextProcessor()

# Preprocess text
text = "안녕하세요! 한국어 자연어 처리 툴킷입니다."
cleaned_text = processor.preprocess(text)

# Tokenize
tokens = processor.tokenize(cleaned_text)

# POS tagging
pos_tags = processor.pos_tag(tokens)
```

## Project Structure

```
korean-nlp-toolkit/
├── src/korean_nlp_toolkit/
│   ├── preprocessing/
│   ├── morphology/
│   ├── tokenization/
│   └── utils/
├── tests/
├── examples/
├── docs/
└── data/
```

