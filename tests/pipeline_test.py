from app.core.parser import parse_resume
from app.core.sections import detect_sections
from app.core.keywords import match_keywords
from app.core.scorer import calculate_ats_score


def run_ats_pipeline(resume_path: str, jd_path: str):
    print("\n========== ATS PIPELINE START ==========\n")

    # 1. Parse Resume
    resume = parse_resume(resume_path)
    if not resume["is_parseable"]:
        print("Resume is not ATS parseable")
        return

    print("Resume parsed successfully")

    # 2. Detect Sections
    sections = detect_sections(resume["text"])
    print("\nSection Detection")
    print("Sections Found:", sections["sections_found"])
    print("Missing Sections:", sections["missing_sections"])

    # 3. Read Job Description
    with open(jd_path, "r", encoding="utf-8") as f:
        jd_text = f.read()

    # 4. Keyword Matching
    keywords = match_keywords(resume["text"], jd_text)
    print("\nKeyword Matching")
    print("Total JD Keywords:", keywords["total_jd_keywords"])
    print("Matched Keywords:", keywords["matched_keywords"])
    print("Keyword Match Score:", keywords["keyword_match_score"], "%")

    # 5. ATS Scoring
    score = calculate_ats_score(
        keyword_score=keywords["keyword_match_score"],
        sections_found=sections["sections_found"],
        missing_sections=sections["missing_sections"]
    )

    print("\nATS SCORE SUMMARY")
    print("Final ATS Score:", score["ats_score"])
    print("Section Score:", score["section_score"])
    print("Penalty Applied:", score["penalty_applied"])

    print("\n========== ATS PIPELINE END ==========\n")


if __name__ == "__main__":
    run_ats_pipeline(
        resume_path="data/resumes/test_RESUME.pdf",
        jd_path="data/job_descriptions/jd_text.txt"
    )
