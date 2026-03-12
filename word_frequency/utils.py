import re
import unicodedata
from collections import Counter


def normalize_word(word: str) -> str:
    """Lowercase, strip diacritics, and remove non-alphanumeric characters."""
    lowered = word.lower()
    decomposed = unicodedata.normalize("NFD", lowered)
    without_accents = "".join(c for c in decomposed if unicodedata.category(c) != "Mn")
    return re.sub(r"[^a-z0-9]", "", without_accents)


def count_words(text: str) -> Counter:
    """Count normalized word frequencies in a text string."""
    words = (normalize_word(w) for w in text.split())
    return Counter(w for w in words if w)
