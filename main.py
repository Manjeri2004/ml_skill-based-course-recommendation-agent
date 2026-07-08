from utils.loader import load_courses, load_student
from agents.recommender import recommend_courses
from agents.similarity import find_skill_gap
from agents.llm import generate_learning_path

courses = load_courses("data/courses.json")
student = load_student("data/student.json")

recommendations = recommend_courses(student, courses)

skill_gap = find_skill_gap(student, courses)

result = generate_learning_path(
    student,
    recommendations[:5],
    skill_gap
)

print(result)