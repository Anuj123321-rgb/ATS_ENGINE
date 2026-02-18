# app/core/score_breakdown.py

def build_score_breakdown(
    ats_score: float,
    skill_score: float,
    section_score: float,
    core_matched: list,
    core_missing: list,
    optional_missing: list
):
    """
    Explain ATS score components without recomputing the score
    """

    # 🔥 Confidence level based on skill score
    if skill_score >= 70:
        risk_level = "Low"
    elif skill_score >= 40:
        risk_level = "Medium"
    else:
        risk_level = "High"

    confidence_score = round(skill_score / 100, 2)

    return {
        "final_score": ats_score,
        "components": {
            "skills": {
                "score": skill_score,
                "weight": "70%",
                "core_matched": core_matched,
                "core_missing": core_missing,
                "optional_missing": optional_missing
            },
            "sections": {
                "score": section_score,
                "weight": "30%"
            }
        },
        "summary": {
            "strength": (
                "Strong core skill coverage"
                if len(core_missing) <= 2
                else "Moderate skill alignment"
                if len(core_missing) <= 4
                else "Missing important core skills"
            ),
            "risk_level": risk_level,
            "confidence_score": confidence_score
        }
    }