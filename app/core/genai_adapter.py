import os
import requests
import subprocess


# ---------- OpenAI ----------
def _try_openai(prompt: str):
    try:
        from openai import OpenAI
        client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": "You are an ATS resume improvement assistant."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.4
        )

        return {"success": True, "source": "openai", "text": response.choices[0].message.content}

    except Exception as e:
        return {
            "success": False,
            "source": "openai",
            "reason": "quota_exhausted_or_api_error",
            "error": str(e)
        }


# ---------- Gemini ----------
def _try_gemini(prompt: str):
    try:
        from google import genai
        client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

        response = client.models.generate_content(
            model="models/gemini-pro-latest",
            contents=prompt
        )

        return {"success": True, "source": "gemini", "text": response.text}

    except Exception as e:
        return {
            "success": False,
            "source": "gemini",
            "reason": "free_tier_quota_or_model_access",
            "error": str(e)
        }


# ---------- Hugging Face ----------
def _try_huggingface(prompt: str):
    try:
        API_URL = "https://api-inference.huggingface.co/models/HuggingFaceH4/zephyr-7b-beta"
        headers = {"Authorization": f"Bearer {os.getenv('HF_API_TOKEN')}"}

        payload = {
            "inputs": prompt,
            "options": {"wait_for_model": True},
            "parameters": {"max_new_tokens": 200, "temperature": 0.4}
        }

        r = requests.post(API_URL, headers=headers, json=payload, timeout=30)
        r.raise_for_status()
        data = r.json()

        if isinstance(data, list) and "generated_text" in data[0]:
            return {"success": True, "source": "huggingface", "text": data[0]["generated_text"]}

        raise RuntimeError("Unexpected HF response format")

    except Exception as e:
        return {
            "success": False,
            "source": "huggingface",
            "reason": "cold_start_rate_limit_or_timeout",
            "error": str(e)
        }


# ---------- Ollama ----------
def _try_ollama(prompt: str):
    try:
        p = subprocess.run(
            ["ollama", "run", "mistral"],
            input=prompt,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="ignore",
            timeout=300
        )

        if p.returncode == 0 and p.stdout.strip():
            return {"success": True, "source": "ollama", "text": p.stdout.strip()}

        raise RuntimeError("Ollama returned empty output")

    except Exception as e:
        return {
            "success": False,
            "source": "ollama",
            "reason": "ollama_not_running_or_timeout",
            "error": str(e)
        }


# ---------- Static fallback ----------
def _static_fallback():
    return {
        "source": "fallback",
        "text": (
            "Your resume is reasonably structured, but you can improve it by adding "
            "clearer project descriptions, tools used, and measurable outcomes."
        )
    }


# ---------- Orchestrator ----------
def generate_genai_feedback(analysis: dict, jd_present: bool = True) -> dict:
    prompt = f"""
You are an ATS resume expert.

TARGET JOB ROLE (MANDATORY):
{analysis['job_role'].upper()}

RULES:
- Treat the above job role as FINAL and CORRECT.
- Do NOT infer or assume any other role from the resume text.
- All feedback must be strictly aligned to this role.

ATS ANALYSIS:
- ATS Score: {analysis['ats_score']}
- Matched Skills: {analysis.get('matched_keywords', [])}
- Missing Skills: {analysis.get('missing_keywords', [])}
- Sections Found: {analysis.get('sections_found', [])}
- Missing Sections: {analysis.get('missing_sections', [])}

TASK:
Give clear, concise improvement suggestions for THIS ROLE ONLY.
"""


    genai_trace = []

    for provider in (_try_openai, _try_gemini, _try_huggingface, _try_ollama):
        result = provider(prompt)

        if result["success"]:
            genai_trace.append({
                "provider": result["source"],
                "status": "success"
            })
            return {
                "source": result["source"],
                "raw_feedback": result["text"],
                "genai_trace": genai_trace
            }

        genai_trace.append({
            "provider": result["source"],
            "status": "skipped",
            "reason": result.get("reason"),
            "error": result.get("error")
        })

    fb = _static_fallback()
    genai_trace.append({
        "provider": "fallback",
        "status": "used"
    })

    return {
        "source": "fallback",
        "raw_feedback": fb["text"],
        "genai_trace": genai_trace
    }
