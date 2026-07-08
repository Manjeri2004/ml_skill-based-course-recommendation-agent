import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))


def generate_learning_path(student, recommendations, skill_gap):

    course_list = "\n".join(
        [
            f"- {item['course']['course_name']} ({item['course']['level']})"
            for item in recommendations
        ]
    )

    prompt = f"""
You are an expert AI Career Mentor.

Student Profile

Name: {student['name']}
Education: {student['education']}
Experience: {student['experience']}
Career Goal: {student['career_goal']}

Current Skills:
{", ".join(student['skills'])}

Missing Skills:
{", ".join(skill_gap)}

Recommended Courses:
{course_list}

Create a professional learning roadmap.

For every course explain:

1. Why this course is recommended.
2. Which skills the student will gain.
3. How it helps achieve the career goal.

Finally provide:

• Overall career advice
• Estimated total learning time
• Motivation for the student

Format the answer beautifully.
"""

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt,
    )

    return response.text