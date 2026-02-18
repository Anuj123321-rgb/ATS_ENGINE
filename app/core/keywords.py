# Keywords module
import re
from typing import Dict, Set
import spacy
from app.core.skills import extract_skills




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


# app/core/keywords.py

from app.core.dynamic_jd_skills import extract_dynamic_jd_skills


def match_keywords(resume_text: str, jd_text: str) -> dict:
    """
    Hybrid skill matching:
    1. Canonical ontology skills
    2. Dynamic JD-extracted skills
    """

    # 🔹 Canonical skills
    resume_skills = extract_skills(resume_text)
    jd_skills_static = extract_skills(jd_text)

    # 🔹 Dynamic JD skills
    jd_skills_dynamic = extract_dynamic_jd_skills(jd_text)

    # Merge static + dynamic
    jd_skills = set(jd_skills_static) | set(jd_skills_dynamic)

    matched_skills = []
    missing_skills = []

    for skill in jd_skills:
        if skill in resume_text.lower():
            matched_skills.append(skill)
        else:
            missing_skills.append(skill)

    total_required = len(jd_skills)
    matched_count = len(matched_skills)

    keyword_score = (
        round((matched_count / total_required) * 100, 2)
        if total_required > 0 else 0
    )

    print("DYNAMIC JD SKILLS:", jd_skills_dynamic)

    return {
        "jd_skills": list(jd_skills),
        "matched_keywords": matched_skills,
        "missing_keywords": missing_skills,
        "total_jd_keywords": total_required,
        "matched_count": matched_count,
        "keyword_match_score": keyword_score
    }

