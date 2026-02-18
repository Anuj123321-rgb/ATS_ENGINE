# app/core/skills.py

# General skill ontology used by ATS
# This list intentionally excludes generic words like "ability", "company", etc.

SKILL_ONTOLOGY = {
    "machine learning": [
        "machine learning", "ml"
    ],
    "deep learning": [
        "deep learning", "neural network", "cnn", "rnn", "lstm"
    ],
    "python": [
        "python"
    ],
    "sql": [
        "sql", "mysql", "postgres"
    ],
    "statistics": [
        "statistics", "probability", "statistical analysis"
    ],
    "data analysis": [
        "data analysis", "data analytics", "data mining"
    ],
    "data pipelines": [
        "data pipeline", "etl", "data ingestion"
    ],
    "model training": [
        "model training", "train model", "training models"
    ],
    "model deployment": [
        "deployment", "model deployment", "production model"
    ],
    "pytorch": [
        "pytorch"
    ],
    "tensorflow": [
        "tensorflow", "keras"
    ],
    "cloud": [
        "aws", "gcp", "azure"
    ]
}


def extract_skills(text: str) -> set:
    """
    Extract normalized skills from text using the ontology
    """
    text = text.lower()
    found_skills = set()

    for skill, aliases in SKILL_ONTOLOGY.items():
        for alias in aliases:
            if alias in text:
                found_skills.add(skill)
                break

    return found_skills
