📌 Project Title

AI-Powered ATS Resume Analyzer with Controlled GenAI Feedback

📖 Overview

This project is a realistic Applicant Tracking System (ATS) that evaluates resumes against job descriptions using deterministic rules, and then provides personalized improvement feedback using GenAI — without letting AI influence scoring decisions.

The system is designed to reflect how real ATS platforms work, while enhancing user experience through safe, explainable AI-generated suggestions.

🎯 Key Objectives

Build a deterministic ATS scoring engine

Support PDF and DOCX resume parsing

Perform ATS-style keyword matching

Detect required resume sections

Calculate an explainable ATS score

Add a GenAI advisory layer for personalized feedback

Ensure AI safety and robustness (fallback handling)

🧠 High-Level Architecture
Resume + Job Description
        ↓
Resume Parser (PDF / DOCX)
        ↓
Section Detection Engine
        ↓
Keyword Matching Engine (NLP stopwords)
        ↓
ATS Scoring Engine (Rule-based)
        ↓
ATS Signals (facts, gaps, score)
        ↓
GenAI Feedback Layer (Advisory only)
        ↓
User-friendly improvement suggestions

🔑 Design Principle

Rules decide. AI explains.

⚙️ Core Components
1️⃣ Resume Parser

Supports PDF (pdfplumber)

Supports DOCX (python-docx)

Converts resumes into clean, ATS-readable text

2️⃣ Section Detection

Identifies essential sections such as:

Education

Experience

Projects

Skills

Summary

Missing sections are penalized in scoring.

3️⃣ Keyword Matching Engine

Extracts keywords from the Job Description

Uses NLP-based stopword removal (spaCy)

Performs exact keyword matching (ATS-realistic)

Produces:

Total JD keywords

Matched keywords

Keyword match percentage

4️⃣ ATS Scoring Engine

The final ATS score is calculated using:

Keyword match score

Section completeness

Penalties for missing critical sections

The scoring logic is:

Deterministic

Explainable

Reproducible

5️⃣ GenAI Feedback Layer (Controlled)

GenAI is used only to generate feedback, not to make decisions.

What GenAI can do:

Explain strengths

Suggest resume improvements

Recommend projects or skills

Frame human-friendly advice

What GenAI cannot do:

Calculate ATS score

Decide pass/fail

Invent skills or experience

🔐 GenAI Safety & Fallback Handling

To ensure robustness:

If OpenAI API quota is available → real feedback is generated

If quota is exceeded → system gracefully falls back to a safe default response

ATS scoring never fails, regardless of GenAI availability

This mirrors production-grade AI systems.

🗂️ Project Structure
ATS_ENGINE/
├── app/
│   ├── core/
│   │   ├── parser.py
│   │   ├── sections.py
│   │   ├── keywords.py
│   │   ├── scorer.py
│   │   ├── genai_adapter.py
│   │   └── __init__.py
│   ├── rules/
│   ├── main.py
│   └── __init__.py
├── tests/
│   ├── pipeline_test.py
│   └── __init__.py
├── data/
│   ├── resumes/
│   └── job_descriptions/
├── venv/
├── .gitignore
└── README.md

▶️ How to Run
1️⃣ Activate Virtual Environment
venv\Scripts\activate

2️⃣ Run Full Pipeline Test
python -m tests.pipeline_test

📊 Sample Output
Final ATS Score: 81.25

GENAI FEEDBACK:
Your resume shows good alignment with the target role. However, you can improve it by adding more project-level details, especially around tools and measurable outcomes.

🧪 Testing Strategy

End-to-end pipeline testing

Deterministic outputs for ATS logic

Controlled GenAI fallback testing

No flaky or non-reproducible tests

🚀 Future Enhancements

FastAPI REST API

UI dashboard

Resume auto-rewrite with user consent

Semantic skill matching (ML-based)

Multi-role support

Caching and rate limiting for GenAI calls

🎓 Interview Explanation (How to Explain This Project)

“The ATS engine uses deterministic rules to evaluate resumes, ensuring explainability and fairness. A controlled GenAI layer is added only to translate ATS results into personalized, human-readable feedback, without allowing AI to influence decision-making.”

This demonstrates:

System design thinking

AI safety awareness

Practical GenAI usage

Production-readiness

🏁 Final Notes

This project demonstrates how rule-based systems and GenAI can coexist safely, providing both accuracy and user-friendly intelligence.