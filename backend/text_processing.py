import re
import nltk
from typing import List
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Download required NLTK data
try:
    nltk.data.find('tokenizers/punkt')
except LookupError:
    nltk.download('punkt', quiet=True)

try:
    nltk.data.find('corpora/stopwords')
except LookupError:
    nltk.download('stopwords', quiet=True)

try:
    nltk.data.find('corpora/wordnet')
except LookupError:
    nltk.download('wordnet', quiet=True)

from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize, sent_tokenize
from nltk.stem import WordNetLemmatizer


class TextProcessor:
    """Advanced text preprocessing and cleaning utilities."""

    def __init__(self):
        """Initialize text processor with NLTK resources."""
        self.stop_words = set(stopwords.words('english'))
        self.lemmatizer = WordNetLemmatizer()
        logger.info("Text processor initialized")

    def clean_text(self, text: str) -> str:
        """
        Complete text cleaning pipeline.

        Steps:
        1. Lowercase conversion
        2. Remove special characters
        3. Remove extra whitespace
        4. Remove stopwords
        5. Lemmatization

        Args:
            text: Raw input text

        Returns:
            Cleaned text string
        """
        if not text:
            return ""

        logger.info("Starting text cleaning pipeline...")

        # Step 1: Lowercase conversion
        text = text.lower()

        # Step 2: Remove special characters (keep alphanumeric and spaces)
        text = re.sub(r'[^a-z0-9\s]', ' ', text)

        # Step 3: Remove extra whitespace
        text = re.sub(r'\s+', ' ', text).strip()

        # Step 4: Tokenize
        tokens = word_tokenize(text)

        # Step 5: Remove stopwords
        tokens = [word for word in tokens if word not in self.stop_words]

        # Step 6: Lemmatization
        tokens = [self.lemmatizer.lemmatize(word) for word in tokens]

        cleaned_text = ' '.join(tokens)
        logger.info(f"Text cleaned: {len(text)} -> {len(cleaned_text)} chars")

        return cleaned_text

    def split_sentences(self, text: str) -> List[str]:
        """
        Split text into sentences.

        Args:
            text: Input text

        Returns:
            List of sentences
        """
        try:
            sentences = sent_tokenize(text)
            return sentences
        except Exception as e:
            logger.warning(f"Sentence splitting failed: {e}")
            return text.split('.')

    def remove_stopwords(self, text: str) -> str:
        """Remove stopwords from text."""
        tokens = word_tokenize(text.lower())
        filtered = [w for w in tokens if w not in self.stop_words]
        return ' '.join(filtered)

    def lemmatize_text(self, text: str) -> str:
        """Lemmatize all words in text."""
        tokens = word_tokenize(text.lower())
        lemmatized = [self.lemmatizer.lemmatize(word) for word in tokens]
        return ' '.join(lemmatized)

    def preprocess_for_evaluation(self, text: str) -> str:
        """
        Preprocess text specifically for evaluation.
        Less aggressive cleaning to preserve meaning.

        Args:
            text: Raw text

        Returns:
            Preprocessed text
        """
        # Remove extra whitespace
        text = re.sub(r'\s+', ' ', text).strip()

        # Remove only non-alphanumeric except basic punctuation
        text = re.sub(r'[^\w\s.,!?-]', '', text)

        return text


def clean_text(text: str) -> str:
    """Convenience function for full text cleaning."""
    processor = TextProcessor()
    return processor.clean_text(text)


def preprocess_text(text: str) -> str:
    """Convenience function for evaluation preprocessing."""
    processor = TextProcessor()
    return processor.preprocess_for_evaluation(text)