# app/core/job_role.py

from typing import Optional, Dict

CANONICAL_ROLES = {
    "data scientist": ["data scientist", "data science"],
    "machine learning engineer": ["machine learning engineer", "ml engineer", "ai engineer"],
    "data analyst": ["data analyst", "business analyst"],
    "backend developer": ["backend developer", "backend engineer"],
    "frontend developer": ["frontend developer", "frontend engineer"],
    "full stack developer": ["full stack developer", "fullstack developer"],
    "software engineer": ["software engineer", "software developer"],
    "devops engineer": ["devops engineer", "site reliability engineer", "sre"],
}


def resolve_job_role(
    jd_text: Optional[str],
    resume_text: str,
    user_role: Optional[str] = None
) -> Dict[str, str]:

    def find_roles(text: str):
        matches = []
        text = text.lower()
        for canonical, variants in CANONICAL_ROLES.items():
            for variant in variants:
                if variant in text:
                    matches.append(canonical)
                    break
        return matches

    # 1️⃣ JD priority
    if jd_text:
        jd_matches = find_roles(jd_text)

        if jd_matches:
            # Prefer the longest (most specific) role name
            best_role = max(jd_matches, key=len)
            return {"job_role": best_role, "source": "jd"}

    # 2️⃣ Resume fallback
    resume_matches = find_roles(resume_text)
    if resume_matches:
        best_role = max(resume_matches, key=len)
        return {"job_role": best_role, "source": "resume"}

    # 3️⃣ User override
    if user_role:
        return {"job_role": user_role.lower(), "source": "user"}

    

    # ---------- 4️⃣ Unknown ----------
    return {
        "job_role": "unknown",
        "source": "unknown"
    }
