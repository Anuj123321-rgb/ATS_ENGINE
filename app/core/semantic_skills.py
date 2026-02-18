# app/core/semantic_skills.py

import spacy
from typing import Set
from app.core.skill_ontology import SKILL_SYNONYMS

nlp = spacy.load("en_core_web_sm")


def extract_semantic_skills(text: str) -> Set[str]:
    """
    Extract canonical skills safely using:
    - Exact token matching
    - Exact lemma matching
    - Safe multi-word phrase matching
    """

    text = text.lower()
    doc = nlp(text)
    found_skills = set()

    # Build reverse lookup: variant → canonical
    variant_to_canonical = {}
    for canonical, variants in SKILL_SYNONYMS.items():
        for variant in variants:
            variant_to_canonical[variant] = canonical

    # 1️⃣ Exact token / lemma match (SAFE — no substring!)
    for token in doc:
        token_text = token.text.lower()
        token_lemma = token.lemma_.lower()

        if token_text in variant_to_canonical:
            found_skills.add(variant_to_canonical[token_text])

        elif token_lemma in variant_to_canonical:
            found_skills.add(variant_to_canonical[token_lemma])

    # 2️⃣ Multi-word phrase match (safe full phrase only)
    for canonical, variants in SKILL_SYNONYMS.items():
        for variant in variants:
            if " " in variant and variant in text:
                found_skills.add(canonical)

    return found_skills