# app/core/skill_weights.py

ROLE_SKILL_WEIGHTS = {
    "machine learning engineer": {
        "core": [
            "python",
            "machine learning",
            "deep learning",
            "tensorflow",
            "pytorch",
            "data pipelines",
            "model deployment",
            "statistics"
        ],
        "optional": [
            "sql",
            "nlp",
            "computer vision",
            "spark",
            "hadoop",
            "cloud",
            "docker",
            "kubernetes"
        ]
    },

    "data scientist": {
        "core": [
            "python",
            "statistics",
            "machine learning",
            "data analysis",
            "sql"
        ],
        "optional": [
            "deep learning",
            "tensorflow",
            "pytorch",
            "nlp",
            "visualization",
            "spark"
        ]
    }
}
