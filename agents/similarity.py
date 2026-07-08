def find_skill_gap(student, courses):

    required_skills = set()

    goal = student["career_goal"]

    for course in courses:
        if goal in course["career_paths"]:
            required_skills.update(course["skills"])

    student_skills = set(student["skills"])

    missing = required_skills - student_skills

    return list(missing)