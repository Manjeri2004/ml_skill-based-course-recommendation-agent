def recommend_courses(student, courses):
    student_skills = set(student["skills"])
    goal = student["career_goal"]

    recommendations = []

    for course in courses:
        score = 0

        # Career goal match
        if goal in course["career_paths"]:
            score += 50

        # Already known skills in this course
        matching = student_skills.intersection(set(course["skills"]))
        score += len(matching) * 10

        # Prerequisite bonus
        prerequisites = set(course["prerequisites"])

        if prerequisites.issubset(student_skills):
            score += 20

        recommendations.append({
            "course": course,
            "score": score,
            "matching_skills": list(matching)
        })

    recommendations.sort(key=lambda x: x["score"], reverse=True)

    return recommendations[:10]