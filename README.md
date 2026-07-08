# 🎓 AI Course Recommendation Agent

An AI-powered course recommendation system that generates a **personalized learning roadmap** based on a student's background, current skills, experience, and career goals.

This project was developed as part of the **Rooman Technologies - Junior AI Research Associate 24-Hour AI Agent Challenge**.

---

# 🚀 Features

- 👨‍🎓 Accepts student profile as input
- 📚 Uses a course catalog with prerequisites
- 🧠 Identifies missing skills (Skill Gap Analysis)
- 🎯 Recommends the most suitable courses
- 🤖 Uses Google Gemini AI to generate a personalized learning roadmap
- 📈 Hybrid Recommendation Engine
  - Semantic Similarity using Sentence Transformers
  - Rule-Based Recommendation
- 📥 Download learning roadmap
- 🌐 Modern Streamlit Web Interface

---

# 🛠 Tech Stack

| Technology | Purpose |
|------------|---------|
| Python | Programming Language |
| Streamlit | Web Application |
| Google Gemini | AI Career Mentor |
| Sentence Transformers | Semantic Similarity |
| Scikit-Learn | Cosine Similarity |
| JSON | Course Dataset |
| Python Dotenv | API Key Management |

---

# 📂 Project Structure

```text
AI-Course-Recommendation-Agent/
│
├── agents/
│   ├── hybrid_recommender.py
│   ├── llm.py
│   ├── similarity.py
│   └── prerequisite.py
│
├── data/
│   ├── courses.json
│   └── sample_students.json
│
├── sample_outputs/
│
├── screenshots/
│
├── utils/
│   └── loader.py
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
└── .env
```

---

# ⚙️ Installation

Clone the repository

```bash
git clone https://github.com/817099/ai-course-recommendation-agent.git
```

Go to the project folder

```bash
cd ai-course-recommendation-agent
```

Create a virtual environment

```bash
python -m venv venv
```

Activate the virtual environment

### Windows

```bash
venv\Scripts\activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

---

# 🔑 API Key Setup

Create a `.env` file in the project root.

Add your Gemini API key.

```env
GEMINI_API_KEY=YOUR_API_KEY
```

You can generate a Gemini API Key from:

https://aistudio.google.com/

---

# ▶️ Run the Project

```bash
streamlit run app.py
```

The application will open in your browser.

---

# 🧠 How the Recommendation Engine Works

The recommendation system uses a **Hybrid AI Recommendation Engine**.

## Step 1 – Student Profile

The user enters:

- Name
- Education
- Experience
- Career Goal
- Current Skills

↓

## Step 2 – Semantic Similarity

Sentence Transformers generate embeddings for:

- Student Profile
- Course Information

Cosine Similarity calculates the relevance score.

↓

## Step 3 – Rule-Based Scoring

Additional score is assigned using:

- Career Goal Match
- Skill Match
- Prerequisite Validation

↓

## Step 4 – Skill Gap Analysis

Missing skills are identified by comparing:

Student Skills

vs

Required Skills

↓

## Step 5 – Gemini AI

Google Gemini generates:

- Personalized Learning Roadmap
- Course Explanations
- Career Advice
- Motivation
- Estimated Learning Duration

---

# 📚 Sample Student Profiles

### Profile 1

Education

- BE Computer Science

Skills

- Java
- SQL
- HTML
- CSS

Career Goal

- AI Engineer

---

### Profile 2

Education

- BCA

Skills

- HTML
- CSS
- JavaScript

Career Goal

- Frontend Developer

---

### Profile 3

Education

- Mechanical Engineering

Skills

- Excel
- SQL

Career Goal

- Data Analyst

---

### Profile 4

Education

- Commerce

Skills

- Python

Career Goal

- Software Engineer

---

# 📊 Output

The AI Agent generates:

- Personalized Learning Roadmap
- Top Recommended Courses
- Skill Gap Analysis
- AI Career Advice
- Learning Statistics
- Downloadable Report

---

# 📸 Screenshots

Add screenshots here.

Example

```
screenshots/
screenshot1.png
screenshot2.png
screenshot3.png
screenshot4.png
screenshot5.png
screenshot6.png
```

---

# 📈 Future Improvements

- User Login
- Progress Tracking
- Course Completion Tracking
- Real-time Coursera/Udemy API Integration
- PDF Report Generation
- Resume Skill Analysis
- AI Interview Preparation
- Learning Dashboard
- Multi-language Support
- Learning Progress Analytics

---

# 🎯 Challenge Requirements Covered

✅ Student Profile Input

✅ Course Catalogue

✅ Prerequisite Validation

✅ Personalized Learning Path

✅ Explanation for Every Recommendation

✅ Skill Gap Analysis

✅ Hybrid NLP Recommendation

✅ AI Generated Learning Roadmap

---

# 👨‍💻 Author

**Likhith Gowda H R**

Developed for the

**Rooman Technologies**

**Junior AI Research Associate**

**24-Hour AI Agent Challenge**

---

# 📄 License

This project is developed for educational and assessment purposes.
