# app/core/skill_promotion.py

def promote_skills(
    base_core: list,
    base_optional: list,
    jd_skill_counts: dict,
    promotion_threshold: int = 2
):
    """
    Promote optional skills to core if emphasized in JD
    """

    promoted_core = set(base_core)
    remaining_optional = set(base_optional)

    for skill, count in jd_skill_counts.items():
        if count >= promotion_threshold and skill in remaining_optional:
            promoted_core.add(skill)
            remaining_optional.remove(skill)

    return {
        "core": list(promoted_core),
        "optional": list(remaining_optional)
    }
