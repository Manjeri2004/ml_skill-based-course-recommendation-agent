from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

# Load embedding model once
model = SentenceTransformer("all-MiniLM-L6-v2")


def recommend_courses(student, courses):

    student_text = (
        student["career_goal"]
        + " "
        + " ".join(student["skills"])
    )

    student_embedding = model.encode(student_text)

    recommendations = []

    student_skills = set(student["skills"])
    goal = student["career_goal"]

    for course in courses:

        course_text = (
            course["course_name"]
            + " "
            + course["category"]
            + " "
            + " ".join(course["skills"])
            + " "
            + " ".join(course["career_paths"])
        )

        course_embedding = model.encode(course_text)

        # -----------------------------
        # Embedding Similarity (70%)
        # -----------------------------
        similarity = cosine_similarity(
            [student_embedding],
            [course_embedding]
        )[0][0]

        embedding_score = similarity * 70

        # -----------------------------
        # Rule-Based Score (30%)
        # -----------------------------
        rule_score = 0

        # Career Goal
        if goal in course["career_paths"]:
            rule_score += 15

        # Matching Skills
        matching_skills = student_skills.intersection(
            set(course["skills"])
        )

        rule_score += len(matching_skills) * 3

        # Prerequisites
        prerequisites = set(course["prerequisites"])

        if prerequisites.issubset(student_skills):
            rule_score += 10

        # Final Score
        final_score = min(
            round(embedding_score + rule_score, 2),
            100
        )

        recommendations.append({
            "course": course,
            "score": final_score,
            "similarity": round(similarity * 100, 2),
            "matching_skills": list(matching_skills)
        })

    recommendations.sort(
        key=lambda x: x["score"],
        reverse=True
    )

    return recommendations