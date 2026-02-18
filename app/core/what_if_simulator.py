# app/core/what_if_simulator.py

from copy import deepcopy
from app.core.skill_scorer import calculate_weighted_skill_score
from app.core.scorer import calculate_ats_score


def simulate_resume_improvement(
    original_matched_skills: list,
    skills_to_add: list,
    job_role: str,
    jd_text: str | None,
    sections_found: list,
    missing_sections: list
):
    """
    Simulate ATS score if certain skills are added to the resume
    """

    # 1️⃣ Create simulated skill set
    simulated_skills = list(set(original_matched_skills + skills_to_add))

    # 2️⃣ Recalculate skill score
    simulated_skill_result = calculate_weighted_skill_score(
        matched_skills=simulated_skills,
        job_role=job_role,
        jd_text=jd_text
    )

    simulated_skill_score = simulated_skill_result["skill_score"]

    # 3️⃣ Recalculate ATS score
    simulated_ats = calculate_ats_score(
        keyword_score=simulated_skill_score,
        sections_found=sections_found,
        missing_sections=missing_sections
    )

    return {
        "simulated_ats_score": simulated_ats["ats_score"],
        "simulated_skill_score": simulated_skill_score,
        "skills_added": skills_to_add,
        "core_missing_after": simulated_skill_result["core_missing"],
        "optional_missing_after": simulated_skill_result["optional_missing"]
    }
