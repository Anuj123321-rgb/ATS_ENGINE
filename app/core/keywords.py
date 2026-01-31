# Keywords module
import re
from typing import Dict, Set
import spacy

# Load spaCy English model
nlp = spacy.load("en_core_web_sm")


def _clean_text(text: str) -> str:
    text = text.lower()
    text = re.sub(r"[^a-z0-9\s]", " ", text)
    text = re.sub(r"\s+", " ", text)
    return text.strip()


def extract_keywords_from_jd(jd_text: str) -> Set[str]:
    """
    Extract ATS-relevant keywords from job description
    using NLP-based stopword filtering.
    """
    cleaned_text = _clean_text(jd_text)
    doc = nlp(cleaned_text)

    keywords = {
        token.text
        for token in doc
        if not token.is_stop           # 🔥 NLP stopword filtering
        and not token.is_punct
        and token.is_alpha
        and len(token.text) > 2
    }

    return keywords


def match_keywords(resume_text: str, jd_text: str) -> Dict:
    """
    Match JD keywords with resume text and compute ATS-style score.
    """
    resume_clean = _clean_text(resume_text)
    jd_keywords = extract_keywords_from_jd(jd_text)

    matched = {kw for kw in jd_keywords if kw in resume_clean}

    match_ratio = (
        len(matched) / len(jd_keywords)
        if jd_keywords else 0
    )

    return {
        "total_jd_keywords": len(jd_keywords),
        "matched_keywords": sorted(matched),
        "matched_count": len(matched),
        "keyword_match_score": round(match_ratio * 100, 2)
    }

