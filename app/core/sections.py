# Sections module
import re
from typing import Dict, List


# Standard ATS sections and their accepted variants
SECTION_KEYWORDS = {
    "skills": [
        "skills", "technical skills", "key skills", "core skills"
    ],
    "experience": [
        "experience", "work experience", "professional experience",
        "employment history", "industry experience"
    ],
    "education": [
        "education", "academic background", "educational qualifications"
    ],
    "projects": [
        "projects", "academic projects", "personal projects"
    ],
    "certifications": [
        "certifications", "certificates", "licenses"
    ],
    "summary": [
        "summary", "professional summary", "profile", "about me"
    ]
}


def detect_sections(resume_text: str) -> Dict[str, List[str]]:
    """
    Detect ATS-relevant sections from resume text.
    Returns found and missing sections.
    """

    detected_sections = set()
    lines = resume_text.splitlines()

    for line in lines:
        clean_line = line.strip().lower()

        # Skip empty or very long lines (likely content, not headings)
        if not clean_line or len(clean_line.split()) > 6:
            continue

        # Remove special characters
        clean_line = re.sub(r"[^a-z\s]", "", clean_line)

        for section, variants in SECTION_KEYWORDS.items():
            if clean_line in variants:
                detected_sections.add(section)

    required_sections = {"skills", "experience", "education"}
    missing_sections = required_sections - detected_sections

    return {
        "sections_found": sorted(detected_sections),
        "missing_sections": sorted(missing_sections)
    }
