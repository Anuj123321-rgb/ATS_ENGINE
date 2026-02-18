# Main entry point for ATS Engine
from fastapi import FastAPI, UploadFile, File, Form
from fastapi.responses import JSONResponse
import shutil
import os
import uuid

from app.core.parser import parse_resume
from app.core.sections import detect_sections
from app.core.keywords import match_keywords
from app.core.scorer import calculate_ats_score
from app.core.genai_adapter import generate_genai_feedback
from app.core.job_role import resolve_job_role
from app.core.skill_scorer import calculate_weighted_skill_score
from app.core.score_breakdown import build_score_breakdown
from app.core.what_if_simulator import simulate_resume_improvement
from app.core.what_if import simulate_what_if
from app.core.multi_what_if import run_multi_scenario_what_if
from app.core.project_what_if import simulate_project_based_what_if







app = FastAPI(
    title="ATS Engine with GenAI Feedback",
    version="1.0.0"
)

UPLOAD_DIR = "temp_uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)
@app.post("/analyze")
async def analyze_resume(
    resume: UploadFile = File(...),
    jd_text: str = Form(None),
    what_if_skills: str = Form(None)  
):
    """
    Analyze resume against a job description and return ATS score + feedback
    """

    # Save resume temporarily
    file_id = str(uuid.uuid4())
    file_path = os.path.join(UPLOAD_DIR, f"{file_id}_{resume.filename}")

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(resume.file, buffer)

    try:
        # 1️⃣ Parse Resume
        parsed = parse_resume(file_path)
        if not parsed["is_parseable"]:
            return JSONResponse(
                status_code=400,
                content={"error": "Resume is not ATS parseable"}
            )

        # 2️⃣ Detect Sections
        sections = detect_sections(parsed["text"])

        # 3️⃣ Resolve Job Role (VERY IMPORTANT: before skill scoring)
        resolved_role = resolve_job_role(
            jd_text=jd_text if jd_text else None,
            resume_text=parsed["text"],
            user_role=None
        )

        print("RESOLVED ROLE:", resolved_role)

        # 4️⃣ Keyword / Skill Matching
        if jd_text:
            keywords = match_keywords(parsed["text"], jd_text)
            matched_keywords = keywords["matched_keywords"]
            missing_keywords = keywords["missing_keywords"]
        else:
            matched_keywords = []
            missing_keywords = []

        # parse user skill 
        if what_if_skills:
            skills_to_add = [
                s.strip().lower()
                for s in what_if_skills.split(",")
                if s.strip()
           ]
        else:
            skills_to_add = []

        print("MATCHED KEYWORDS SENT TO SCORER:", matched_keywords)
        # print("DEBUG RESUME SKILLS:", resume_skills)
        # print("DEBUG JD SKILLS:", jd_skills)
    
 

        # 5️⃣ Skill Weighting
        skill_result = calculate_weighted_skill_score(
            matched_skills=matched_keywords,
            job_role=resolved_role["job_role"],
            jd_text=jd_text
       )


        skill_score = skill_result["skill_score"]
        

        

        # 6️⃣ ATS Scoring (uses weighted skill score)
        score = calculate_ats_score(
            keyword_score=skill_score,
            sections_found=sections["sections_found"],
            missing_sections=sections["missing_sections"]
        )

        # run simulation only  if user provided skills to add
        what_if_result = None

        if skills_to_add:
            what_if_result = simulate_what_if(
                current_matched_skills=matched_keywords,
                skills_to_add=skills_to_add,
                job_role=resolved_role["job_role"],
                sections_found=sections["sections_found"],
                missing_sections=sections["missing_sections"],
                jd_text=jd_text
        )
            
        # project based what-if simulation
        project_what_if = simulate_project_based_what_if(
            base_matched_skills=matched_keywords,
            job_role=resolved_role["job_role"],
            sections_found=sections["sections_found"],
            missing_sections=sections["missing_sections"],
            jd_text=jd_text,
            current_ats=score["ats_score"]
      )
 


        # breakdown
        breakdown = build_score_breakdown(
            ats_score=score["ats_score"],
            skill_score=skill_score,
            section_score=score["section_score"],
            core_matched=skill_result["core_matched"],
            core_missing=skill_result["core_missing"],
            optional_missing=skill_result["optional_missing"]
        )
    



        # 7️⃣ GenAI Feedback
        genai_feedback = generate_genai_feedback(
            analysis={
                "job_role": resolved_role["job_role"],
                "job_role_source": resolved_role["source"],
                "ats_score": score["ats_score"],
                "matched_keywords": matched_keywords,
                "missing_keywords": missing_keywords,

                # 👇 PLACE SKILL DETAILS HERE
                "core_missing_skills": skill_result["core_missing"],
                "optional_missing_skills": skill_result["optional_missing"],

                "sections_found": sections["sections_found"],
                "missing_sections": sections["missing_sections"],
                "project_count": parsed["text"].lower().count("project")
            },
            jd_present=bool(jd_text)
        )

        # 8️⃣ Resume What-If Simulation (add missing core skills)
        what_if = simulate_resume_improvement(
            original_matched_skills=matched_keywords,
            skills_to_add=skill_result["core_missing"],
            job_role=resolved_role["job_role"],
            jd_text=jd_text,
            sections_found=sections["sections_found"],
            missing_sections=sections["missing_sections"]
        )

        # scenarios for multi what-if
        SCENARIOS = {
            "minimal_upgrade": [
            "tensorflow"
            ],
            "focused_ml_stack": [
            "tensorflow",
            "pytorch",
            "deep learning"
           ],
            "production_ready_ml": [
            "tensorflow",
            "pytorch",
            "deep learning",
            "data pipelines",
            "model deployment",
            "statistics"
            ]
        }
        

        # 9️⃣ Multi-Scenario What-If (predefined skill addition scenarios)
        multi_what_if = run_multi_scenario_what_if(
            base_matched_skills=matched_keywords,
            job_role=resolved_role["job_role"],
            scenarios=SCENARIOS,
            sections_found=sections["sections_found"],
            missing_sections=sections["missing_sections"],
            jd_text=jd_text,
            current_ats=score["ats_score"]
       )


        return {
    "ats_score": score["ats_score"],
    "skill_score": skill_score,
    "sections_found": sections["sections_found"],
    "missing_sections": sections["missing_sections"],

    "score_breakdown": breakdown,
    "genai_feedback": genai_feedback["raw_feedback"],
    "genai_source": genai_feedback["source"],


    # 🔹 System-driven what-if (add all missing core skills)
    "auto_what_if": {
        "current_ats": score["ats_score"],
        "simulated_ats": what_if["simulated_ats_score"],
        "improvement": round(
            what_if["simulated_ats_score"] - score["ats_score"], 2
        ),
        "skills_added": what_if["skills_added"]
    },

    # 🔹 User-controlled what-if (only if user passed skills)
    "user_what_if": what_if_result,
    "multi_what_if": multi_what_if,
    "project_what_if": project_what_if,

    "genai_trace": genai_feedback.get("genai_trace", [])

}



    finally:
        # Always cleanup temp file
        if os.path.exists(file_path):
            os.remove(file_path)
