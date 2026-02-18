import spacy
from typing import Set
from app.core.skills import SKILL_ONTOLOGY

nlp = spacy.load("en_core_web_sm")

# Only allow skill-like head nouns
VALID_HEADS = {
    "learning", "model", "models", "pipeline", "pipelines",
    "deployment", "framework", "frameworks",
    "algorithm", "algorithms",
    "system", "systems",
    "statistics", "architecture",
    "python", "tensorflow", "pytorch"
}


def extract_dynamic_jd_skills(jd_text: str) -> Set[str]:
    """
    Extract dynamic JD skills but map them to canonical ontology.
    """

    doc = nlp(jd_text.lower())
    dynamic_skills = set()

    # Flatten ontology for lookup
    canonical_skills = SKILL_ONTOLOGY.keys()
    alias_map = {
        alias: skill
        for skill, aliases in SKILL_ONTOLOGY.items()
        for alias in aliases
    }

    for chunk in doc.noun_chunks:
        phrase = chunk.text.strip()

        # 1️⃣ Remove long noisy phrases
        if len(phrase.split()) > 4:
            continue

        # 2️⃣ Skip non-technical phrases
        if any(word in phrase for word in ["engineer", "role", "company"]):
            continue

        # 3️⃣ Match against ontology aliases
        for alias, canonical in alias_map.items():
            if alias in phrase:
                dynamic_skills.add(canonical)

    return dynamic_skills
