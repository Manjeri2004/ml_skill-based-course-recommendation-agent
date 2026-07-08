from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

model = SentenceTransformer("all-MiniLM-L6-v2")


def recommend_courses(student, courses):

    student_text = (
        student["career_goal"]
        + " "
        + " ".join(student["skills"])
    )

    student_embedding = model.encode(student_text)

    recommendations = []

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

        score = cosine_similarity(
            [student_embedding],
            [course_embedding]
        )[0][0]

        recommendations.append(
            {
                "course": course,
                "score": round(score * 100, 2)
            }
        )

    recommendations.sort(
        key=lambda x: x["score"],
        reverse=True
    )

    return recommendations