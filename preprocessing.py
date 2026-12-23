import re
import ftfy

def clean_passenger_review(text):

    # Handle missing or non-string values
    if not isinstance(text, str):
        return text

    # 1. Encoding repair
    text = ftfy.fix_text(text)
    text = text.replace("Ã…", "Å")

    # 2. Lowercase and whitespace normalization
    text = re.sub(r"\s+", " ", text.lower()).strip()

    # 3. Initial verification metadata removal
    initial_pattern = (
        r"^\s*[✅❌]?\s*"
        r"(?:trip verified|not verified)"
        r"\s*\|\s*"
    )

    text = re.sub(
        initial_pattern,
        "",
        text,
        flags=re.IGNORECASE
    ).strip()

    # 4. Expand negative contractions
    negative_contractions = {
        r"\bdon't\b": "do not",
        r"\bdoesn't\b": "does not",
        r"\bdidn't\b": "did not",
        r"\bcan't\b": "cannot",
        r"\bcannot\b": "cannot",
        r"\bcouldn't\b": "could not",
        r"\bwouldn't\b": "would not",
        r"\bshouldn't\b": "should not",
        r"\bwon't\b": "will not",
        r"\bwasn't\b": "was not",
        r"\bweren't\b": "were not",
        r"\bisn't\b": "is not",
        r"\baren't\b": "are not",
        r"\bhaven't\b": "have not",
        r"\bhasn't\b": "has not",
        r"\bhadn't\b": "had not",
        r"\bmustn't\b": "must not"
    }

    for pattern, replacement in negative_contractions.items():
        text = re.sub(pattern, replacement, text)

    # Expand contractions without apostrophes
    missing_apostrophe_contractions = {
        r"\bdont\b": "do not",
        r"\bdoesnt\b": "does not",
        r"\bdidnt\b": "did not",
        r"\bcant\b": "cannot",
        r"\bcouldnt\b": "could not",
        r"\bwouldnt\b": "would not",
        r"\bshouldnt\b": "should not",
        r"\bwont\b": "will not",
        r"\bwasnt\b": "was not",
        r"\bwerent\b": "were not",
        r"\bisnt\b": "is not",
        r"\barent\b": "are not",
        r"\bhavent\b": "have not",
        r"\bhasnt\b": "has not",
        r"\bhadnt\b": "had not"
    }

    for pattern, replacement in missing_apostrophe_contractions.items():
        text = re.sub(pattern, replacement, text)

    # 5. Final verification metadata cleanup
    final_pattern = (
        r"\s*[✅❎❌]?\s*"
        r"(?:verified review|trip verified|not verified|unverified)"
        r"\s*\|\s*"
    )

    text = re.sub(
        final_pattern,
        " ",
        text,
        flags=re.IGNORECASE
    )

    text = re.sub(r"\s+", " ", text).strip()

    return text
