# app/core/multi_what_if.py

from typing import List, Dict
from app.core.what_if import simulate_what_if


def run_multi_scenario_what_if(
    base_matched_skills: List[str],
    job_role: str,
    scenarios: Dict[str, List[str]],
    sections_found: List[str],
    missing_sections: List[str],
    jd_text: str | None = None,
    current_ats: float = 0.0
) -> List[Dict]:
    """
    Run multiple what-if simulations and rank them by ATS improvement
    """

    results = []

    for scenario_name, skills_to_add in scenarios.items():
        sim = simulate_what_if(
            current_matched_skills=base_matched_skills,
            skills_to_add=skills_to_add,
            job_role=job_role,
            sections_found=sections_found,
            missing_sections=missing_sections,
            jd_text=jd_text
        )

        improvement = round(sim["simulated_ats"] - current_ats, 2)

        results.append({
            "scenario": scenario_name,
            "skills_added": skills_to_add,
            "simulated_ats": sim["simulated_ats"],
            "improvement": improvement,
            "remaining_core_missing": sim["remaining_core_missing"],
            "remaining_optional_missing": sim["remaining_optional_missing"]
        })

    # sort by best improvement
    results.sort(key=lambda x: x["improvement"], reverse=True)

    return results
