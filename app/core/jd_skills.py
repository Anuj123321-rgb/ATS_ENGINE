# app/core/jd_skills.py

from collections import Counter
import re

def extract_jd_skills(jd_text: str, known_skills: list) -> dict:
    """
    Count how strongly each known skill appears in the JD
    """
    jd_text = jd_text.lower()
    skill_counts = Counter()

    for skill in known_skills:
        # simple phrase match
        pattern = re.escape(skill.lower())
        matches = re.findall(pattern, jd_text)
        if matches:
            skill_counts[skill] = len(matches)

    return dict(skill_counts)
