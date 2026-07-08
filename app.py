import streamlit as st
from utils.loader import load_courses
from agents.hybrid_recommender import recommend_courses
from agents.similarity import find_skill_gap
from agents.llm import generate_learning_path

# ----------------------------------
# Page Config
# ----------------------------------

st.set_page_config(
    page_title="AI Course Recommendation Agent",
    page_icon="🎓",
    layout="wide"
)

courses = load_courses("data/courses.json")

# ----------------------------------
# Sidebar
# ----------------------------------

with st.sidebar:

    st.title("🎓 AI Course Agent")

    st.write("""
Welcome to the AI-powered Course Recommendation Agent.

This application analyzes your skills,
career goals and recommends the best
learning path using Artificial Intelligence.
""")

    st.divider()

    st.success("✅ 30+ Professional Courses")
    st.success("✅ Skill Gap Analysis")
    st.success("✅ Hybrid Recommendation Engine")
    st.success("✅ Gemini AI Roadmap")

    st.divider()

    st.info("Developed for Rooman AI Challenge")

# ----------------------------------
# Main Header
# ----------------------------------

st.title("🎓 AI Course Recommendation Agent")

st.write(
    "### Personalized Learning Roadmap Generator"
)

st.write("")

# ----------------------------------
# Dashboard
# ----------------------------------

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("📚 Courses", "30")

with col2:
    st.metric("🎯 Career Paths", "10+")

with col3:
    st.metric("🤖 AI Model", "Gemini")

st.divider()

# ----------------------------------
# Student Information
# ----------------------------------

st.header("👨‍🎓 Student Information")

name = st.text_input("Full Name")

education = st.selectbox(
    "Education",
    [
        "BE Computer Science",
        "BTech",
        "BCA",
        "MCA",
        "Mechanical Engineering",
        "Commerce",
        "Other"
    ]
)

experience = st.selectbox(
    "Experience",
    [
        "Beginner",
        "Intermediate",
        "Advanced"
    ]
)

goal = st.selectbox(
    "Career Goal",
    [
        "AI Engineer",
        "Software Engineer",
        "Frontend Developer",
        "Backend Developer",
        "Full Stack Developer",
        "Data Analyst",
        "Data Scientist",
        "Cloud Engineer",
        "DevOps Engineer",
        "Cybersecurity Analyst"
    ]
)

skills = st.multiselect(
    "Current Skills",
    [
        "Python",
        "Java",
        "C++",
        "SQL",
        "HTML",
        "CSS",
        "JavaScript",
        "React",
        "Node.js",
        "Git",
        "AWS",
        "Docker",
        "Linux"
    ]
)

st.write("")

if st.button(
    "🚀 Generate Learning Path",
    use_container_width=True
):

    if name.strip() == "":
        st.error("Please enter your name.")
        st.stop()

    if len(skills) == 0:
        st.error("Please select at least one skill.")
        st.stop()

    student = {
        "name": name,
        "education": education,
        "experience": experience,
        "career_goal": goal,
        "skills": skills
    }

    recommendations = recommend_courses(
        student,
        courses
    )

    skill_gap = find_skill_gap(
        student,
        courses
    )

    with st.spinner(
        "🤖 AI is creating your roadmap..."
    ):

        roadmap = generate_learning_path(
            student,
            recommendations[:5],
            skill_gap
        )

    st.success("✅ Learning Path Generated!")

    st.divider()
        # ----------------------------------
    # Student Summary
    # ----------------------------------

    st.header("👤 Student Profile Summary")

    col1, col2 = st.columns(2)

    with col1:
        st.write(f"**Name:** {student['name']}")
        st.write(f"**Education:** {student['education']}")
        st.write(f"**Experience:** {student['experience']}")

    with col2:
        st.write(f"**Career Goal:** {student['career_goal']}")
        st.write("**Current Skills:**")
        st.write(", ".join(student["skills"]))

    st.divider()

    # ----------------------------------
    # Recommended Courses
    # ----------------------------------

    st.header("📚 Top Recommended Courses")

    for item in recommendations[:5]:

        course = item["course"]

        with st.container(border=True):

            left, right = st.columns([4, 1])

            with left:

                st.subheader(f"🎓 {course['course_name']}")

                st.write(f"**📂 Category:** {course['category']}")
                st.write(f"**📊 Level:** {course['level']}")
                st.write(f"**⏳ Duration:** {course['duration']}")

            with right:

                st.metric(
                    "Final Score",
                    f"{item['score']}%"
                )

                if "similarity" in item:

                    st.metric(
                        "AI Similarity",
                        f"{item['similarity']}%"
                    )

            st.write("### 🧠 Skills You'll Learn")

            st.info(", ".join(course["skills"]))

            if item.get("matching_skills"):

                st.success(
                    "Matching Skills: "
                    + ", ".join(item["matching_skills"])
                )

            if course["prerequisites"]:

                st.warning(
                    "Prerequisites: "
                    + ", ".join(course["prerequisites"])
                )

            else:

                st.success("No prerequisites")

            st.progress(int(min(item["score"], 100)))

    st.divider()

    # ----------------------------------
    # Skill Gap
    # ----------------------------------

    st.header("🚀 Skill Gap Analysis")

    if skill_gap:

        st.error(
            "These are the important skills you should learn."
        )

        cols = st.columns(3)

        for i, skill in enumerate(skill_gap):

            cols[i % 3].success(skill)

    else:

        st.success(
            "Excellent! You already have all the required skills."
        )

    st.divider()

    # ----------------------------------
    # Recommendation Method
    # ----------------------------------

    st.header("🧠 Recommendation Method")

    st.info(
        """
### Hybrid AI Recommendation Engine

This recommendation system combines **two AI techniques**.

### 1️⃣ Sentence Transformer Embeddings (70%)

• Understands the semantic meaning of your profile.

• Matches your skills and career goals with relevant courses.

### 2️⃣ Rule-Based Recommendation (30%)

• Career Goal Matching

• Existing Skill Matching

• Prerequisite Validation

This hybrid approach produces more accurate recommendations than traditional keyword matching.
"""
    )

    st.divider()
        # ----------------------------------
    # AI Career Mentor
    # ----------------------------------

    st.header("🤖 AI Career Mentor")

    with st.container(border=True):

        st.markdown(roadmap)

    st.divider()

    # ----------------------------------
    # Learning Statistics
    # ----------------------------------

    st.header("📊 Learning Statistics")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "Recommended Courses",
            len(recommendations[:5])
        )

    with col2:
        st.metric(
            "Missing Skills",
            len(skill_gap)
        )

    with col3:
        average_score = round(
            sum(item["score"] for item in recommendations[:5]) / 5,
            2
        )

        st.metric(
            "Average Match Score",
            f"{average_score}%"
        )

    st.divider()

    # ----------------------------------
    # AI Career Tips
    # ----------------------------------

    st.header("💡 AI Career Tips")

    tips = [
        "Build at least one project after every course.",
        "Upload all projects to GitHub.",
        "Practice coding regularly on LeetCode or HackerRank.",
        "Create a strong LinkedIn profile.",
        "Participate in hackathons and coding contests.",
        "Learn Git and version control thoroughly.",
        "Focus on problem solving rather than memorizing syntax.",
        "Keep your resume updated with every new project."
    ]

    for tip in tips:
        st.success(f"✅ {tip}")

    st.divider()

    # ----------------------------------
    # Download Report
    # ----------------------------------

    st.header("📥 Download Your Roadmap")

    st.download_button(
        label="📄 Download Learning Roadmap",
        data=roadmap,
        file_name="Learning_Roadmap.txt",
        mime="text/plain",
        use_container_width=True
    )

    st.success(
        "You can download your personalized roadmap for future reference."
    )

# ----------------------------------
# Footer
# ----------------------------------

st.divider()

st.markdown(
    """
---
### 👨‍💻 About This Project

**AI Course Recommendation Agent**

Built using:

- 🐍 Python
- 🎨 Streamlit
- 🤖 Google Gemini AI
- 🧠 Sentence Transformers
- 📊 Scikit-Learn

**Features**

- ✅ Personalized Learning Roadmap
- ✅ AI-Based Course Recommendation
- ✅ Skill Gap Analysis
- ✅ Hybrid Recommendation Engine
- ✅ Downloadable Learning Plan

Developed for the **Rooman AI Challenge** 🚀
"""
)

st.caption("© 2026 AI Course Recommendation Agent | All Rights Reserved")