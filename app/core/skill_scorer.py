# app/core/skill_scorer.py

from typing import List, Dict
from app.core.skill_weights import ROLE_SKILL_WEIGHTS
from app.core.jd_skills import extract_jd_skills
from app.core.skill_promotion import promote_skills


def calculate_weighted_skill_score(
    matched_skills: List[str],
    job_role: str,
    jd_text: str | None = None
) -> Dict:
    """
    Calculate ATS skill score using:
    - role-based core/optional skills
    - JD-driven skill promotion
    """

    role_config = ROLE_SKILL_WEIGHTS.get(job_role)

    # Fallback if role not configured
    if not role_config:
        return {
            "skill_score": 0,
            "core_missing": [],
            "optional_missing": [],
            "core_matched": [],
            "optional_matched": []
        }

    # Base skills
    core_skills = list(role_config["core"])
    optional_skills = list(role_config["optional"])

    # 🔁 JD-driven promotion
    if jd_text:
        known_skills = list(set(core_skills + optional_skills))
        jd_skill_counts = extract_jd_skills(jd_text, known_skills)

        promoted = promote_skills(
            base_core=core_skills,
            base_optional=optional_skills,
            jd_skill_counts=jd_skill_counts
        )

        core_skills = promoted["core"]
        optional_skills = promoted["optional"]

    # Convert to sets for scoring
    core_skills = set(core_skills)
    optional_skills = set(optional_skills)
    matched = set(matched_skills)
    
    # printing jd promoted

    print("JD PROMOTED CORE SKILLS:", core_skills)
    print("JD OPTIONAL SKILLS:", optional_skills)

    # Matches
    core_matched = core_skills & matched
    core_missing = core_skills - matched

    optional_matched = optional_skills & matched
    optional_missing = optional_skills - matched

    # Weights
    CORE_WEIGHT = 0.75
    OPTIONAL_WEIGHT = 0.25

    core_score = (
        (len(core_matched) / len(core_skills)) * CORE_WEIGHT
        if core_skills else 0
    )

    optional_score = (
        (len(optional_matched) / len(optional_skills)) * OPTIONAL_WEIGHT
        if optional_skills else 0
    )

    final_score = round((core_score + optional_score) * 100, 2)

    return {
        "skill_score": final_score,
        "core_missing": sorted(core_missing),
        "optional_missing": sorted(optional_missing),
        "core_matched": sorted(core_matched),
        "optional_matched": sorted(optional_matched)
    }
