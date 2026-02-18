# # app/core/embedding_matcher.py

# from sentence_transformers import SentenceTransformer, util
# import torch

# # Load once (global model)
# model = SentenceTransformer("all-MiniLM-L6-v2")


# def semantic_skill_match(resume_text: str, jd_skills: list, threshold: float = 0.65):
#     """
#     Match JD skills with resume using embedding similarity
#     """

#     if not jd_skills:
#         return {
#             "matched_skills": [],
#             "missing_skills": jd_skills
#         }

#     resume_embedding = model.encode(resume_text, convert_to_tensor=True)

#     matched = []
#     missing = []

#     for skill in jd_skills:
#         skill_embedding = model.encode(skill, convert_to_tensor=True)

#         similarity = util.cos_sim(resume_embedding, skill_embedding).item()

#         if similarity >= threshold:
#             matched.append(skill)
#         else:
#             missing.append(skill)

#     return {
#         "matched_skills": matched,
#         "missing_skills": missing
#     }
