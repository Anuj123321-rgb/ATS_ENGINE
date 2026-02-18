# app/core/project_what_if.py

from typing import Dict, List
from app.core.project_mapper import PROJECT_TEMPLATES
from app.core.what_if import simulate_what_if


def simulate_project_based_what_if(
    base_matched_skills: List[str],
    job_role: str,
    sections_found: List[str],
    missing_sections: List[str],
    jd_text: str | None,
    current_ats: float
) -> Dict:
    """
    Simulate ATS improvement by adding realistic projects
    """

    scenarios = {}

    for project_name, config in PROJECT_TEMPLATES.items():
        scenarios[project_name] = config["covers"]

    results = []

    for project, skills_covered in scenarios.items():
        sim = simulate_what_if(
            current_matched_skills=base_matched_skills,
            skills_to_add=skills_covered,
            job_role=job_role,
            sections_found=sections_found,
            missing_sections=missing_sections,
            jd_text=jd_text
        )

        improvement = round(sim["simulated_ats"] - current_ats, 2)

        results.append({
            "project": project,
            "skills_covered": skills_covered,
            "simulated_ats": sim["simulated_ats"],
            "improvement": improvement,
            "remaining_core_missing": sim["remaining_core_missing"]
        })

    results.sort(key=lambda x: x["improvement"], reverse=True)

    return {
        "best_project": results[0],
        "all_project_scenarios": results
    }
