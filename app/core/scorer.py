# Scorer module
def calculate_ats_score(
    keyword_score: float,
    sections_found: list,
    missing_sections: list
) -> dict:
    """
    Calculate final ATS score using weighted components.
    """

    # Base weights
    keyword_weight = 0.6
    section_weight = 0.4

    # Section completeness score
    total_required = len(sections_found) + len(missing_sections)
    section_score = (
        (len(sections_found) / total_required) * 100
        if total_required else 0
    )

    # Weighted ATS score
    ats_score = (
        keyword_weight * keyword_score
        + section_weight * section_score
    )

    # Penalty for missing critical sections
    penalty = len(missing_sections) * 5
    ats_score = max(0, ats_score - penalty)

    return {
        "ats_score": round(ats_score, 2),
        "section_score": round(section_score, 2),
        "penalty_applied": penalty
    }
