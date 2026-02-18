# app/core/what_if.py

from typing import List, Dict
from app.core.skill_scorer import calculate_weighted_skill_score
from app.core.scorer import calculate_ats_score


def simulate_what_if(
    current_matched_skills: List[str],
    skills_to_add: List[str],
    job_role: str,
    sections_found: List[str],
    missing_sections: List[str],
    jd_text: str | None = None,
) -> Dict:
    """
    Simulate ATS score if user adds selected skills
    """

    # Merge skills (no duplicates)
    simulated_skills = sorted(
        set(current_matched_skills) | set(skills_to_add)
    )

    # Recalculate skill score
    skill_result = calculate_weighted_skill_score(
        matched_skills=simulated_skills,
        job_role=job_role,
        jd_text=jd_text
    )

    simulated_skill_score = skill_result["skill_score"]

    # Recalculate ATS score
    simulated_ats = calculate_ats_score(
        keyword_score=simulated_skill_score,
        sections_found=sections_found,
        missing_sections=missing_sections
    )["ats_score"]

    return {
        "simulated_ats": simulated_ats,
        "simulated_skill_score": simulated_skill_score,
        "skills_added": skills_to_add,
        "remaining_core_missing": skill_result["core_missing"],
        "remaining_optional_missing": skill_result["optional_missing"]
    }
