import os
import io
import re

import streamlit as st
import pdfplumber
from dotenv import load_dotenv

# Gemini API
from google import genai


# ============================================================
# PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="Resume Analyzer & AI Interview Coach",
    page_icon="📄",
    layout="wide"
)


# ============================================================
# LOAD ENVIRONMENT VARIABLES
# ============================================================

load_dotenv()

GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")

if GOOGLE_API_KEY:
    client = genai.Client(api_key=GOOGLE_API_KEY)
else:
    client = None


# ============================================================
# COMMON SKILLS
# ============================================================

COMMON_SKILLS = [
    "python",
    "java",
    "c",
    "c++",
    "c#",
    "javascript",
    "typescript",
    "html",
    "css",
    "react",
    "angular",
    "node.js",
    "sql",
    "mysql",
    "postgresql",
    "mongodb",
    "oracle",
    "git",
    "github",
    "docker",
    "aws",
    "azure",
    "google cloud",
    "machine learning",
    "deep learning",
    "artificial intelligence",
    "data science",
    "data analysis",
    "pandas",
    "numpy",
    "matplotlib",
    "tensorflow",
    "pytorch",
    "streamlit",
    "flask",
    "django",
    "fastapi",
    "rest api",
    "api",
    "power bi",
    "tableau",
    "excel",
    "n8n",
    "communication",
    "leadership",
    "teamwork",
    "problem solving"
]


# ============================================================
# FUNCTIONS
# ============================================================

def extract_text_from_pdf(uploaded_file):
    """
    Extract text from an uploaded PDF resume.
    """

    text = ""

    try:
        pdf_bytes = uploaded_file.read()

        with pdfplumber.open(io.BytesIO(pdf_bytes)) as pdf:
            for page in pdf.pages:
                page_text = page.extract_text()

                if page_text:
                    text += page_text + "\n"

    except Exception as e:
        st.error(f"Error reading PDF: {e}")
        return ""

    return text.strip()


def normalize_text(text):
    """
    Convert text to lowercase and remove unnecessary spaces.
    """

    text = text.lower()
    text = re.sub(r"\s+", " ", text)

    return text


def extract_skills(text):
    """
    Find common technical and soft skills from the text.
    """

    normalized_text = normalize_text(text)

    found_skills = []

    for skill in COMMON_SKILLS:

        # Escape special characters before creating regex
        pattern = r"(?<!\w)" + re.escape(skill.lower()) + r"(?!\w)"

        if re.search(pattern, normalized_text):
            found_skills.append(skill)

    return sorted(set(found_skills))


def calculate_match_score(resume_text, job_description):
    """
    Calculate a simple keyword-based resume/JD match score.
    """

    resume_skills = set(extract_skills(resume_text))
    job_skills = set(extract_skills(job_description))

    if not job_skills:
        return 0, [], []

    matched_skills = sorted(resume_skills.intersection(job_skills))
    missing_skills = sorted(job_skills.difference(resume_skills))

    score = (len(matched_skills) / len(job_skills)) * 100

    return round(score, 2), matched_skills, missing_skills


def generate_ai_response(prompt):
    """
    Generate a response using Gemini.
    """

    if client is None:
        return (
            "Gemini API key is not configured.\n\n"
            "Please create a .env file and add:\n\n"
            "GOOGLE_API_KEY=your_api_key_here"
        )

    try:
        response = client.models.generate_content(
            model="gemini-3.6-flash",
            contents=prompt
        )

        if response and response.text:
            return response.text

        return "No response was generated."

    except Exception as e:
        return f"Gemini API error: {e}"


def create_resume_analysis_prompt(resume_text, job_description):
    """
    Create a prompt for AI-based resume analysis.
    """

    return f"""
You are an experienced technical recruiter and resume analyst.

Analyze the candidate's resume against the provided job description.

RESUME:
{resume_text}

JOB DESCRIPTION:
{job_description}

Provide the analysis in the following sections:

1. Overall Resume Summary
2. Key Technical Skills
3. Key Soft Skills
4. Relevant Projects
5. Strengths
6. Missing or Weak Skills
7. Resume Improvement Suggestions
8. Job Relevance
9. Important Keywords to Add
10. Final Recruiter Recommendation

Keep the explanation clear and suitable for a college student preparing for placements.
Do not invent qualifications or experience that are not present in the resume.
"""


def create_interview_prompt(resume_text, job_description, interview_type):
    """
    Create a prompt for AI interview questions.
    """

    return f"""
You are an experienced interviewer and AI interview coach.

Create interview preparation questions for the candidate using ONLY
the information available in the resume and job description.

RESUME:
{resume_text}

JOB DESCRIPTION:
{job_description}

INTERVIEW TYPE:
{interview_type}

Generate:

1. 10 likely interview questions.
2. Why each question may be asked.
3. A simple sample answer for each question.
4. Important points the candidate should mention.
5. Common mistakes to avoid.

If the interview type is Technical, focus on programming,
projects, databases, APIs, and technical concepts.

If the interview type is HR, focus on introduction, strengths,
weaknesses, teamwork, goals, communication, and behavioral questions.

If the interview type is Project, focus on project explanation,
technologies, methodology, challenges, results, and future improvements.

Keep answers simple and suitable for a fresher.
"""


# ============================================================
# HEADER
# ============================================================

st.title("📄 Resume Analyzer & AI Interview Coach")

st.write(
    "Upload your resume, provide a job description, analyze your "
    "resume, and prepare for interviews using AI."
)


# ============================================================
# SIDEBAR
# ============================================================

with st.sidebar:

    st.header("⚙️ Project Information")

    st.write(
        "This application analyzes a resume and compares it with "
        "a job description."
    )

    st.write("### Technologies")

    st.write(
        """
        - Python
        - Streamlit
        - pdfplumber
        - Google Gemini API
        - python-dotenv
        - Regular Expressions
        """
    )

    st.divider()

    if GOOGLE_API_KEY:
        st.success("Gemini API: Connected")
    else:
        st.warning("Gemini API: Not configured")


# ============================================================
# RESUME UPLOAD
# ============================================================

st.header("📤 Upload Your Resume")

uploaded_resume = st.file_uploader(
    "Upload your resume in PDF format",
    type=["pdf"]
)


# ============================================================
# JOB DESCRIPTION
# ============================================================

st.header("💼 Job Description")

job_description = st.text_area(
    "Paste the job description here",
    height=250,
    placeholder=(
        "Example:\n"
        "We are looking for a Software Developer with knowledge "
        "of Python, SQL, Git and problem solving..."
    )
)


# ============================================================
# PROCESS RESUME
# ============================================================

resume_text = ""

if uploaded_resume:

    with st.spinner("Reading your resume..."):

        resume_text = extract_text_from_pdf(uploaded_resume)

    if resume_text:

        st.success("✅ Resume uploaded and text extracted successfully.")

        with st.expander("👀 View Extracted Resume Text"):

            st.text_area(
                "Resume Text",
                resume_text,
                height=300
            )

    else:

        st.error(
            "❌ Could not extract text from the PDF. "
            "Please upload a text-based PDF resume."
        )


# ============================================================
# RESUME ANALYSIS
# ============================================================

st.header("🔍 Resume Analysis")

analyze_button = st.button(
    "📊 Analyze Resume",
    use_container_width=True
)


if analyze_button:

    if not uploaded_resume:

        st.warning("⚠️ Please upload your resume first.")

    elif not resume_text:

        st.warning("⚠️ No resume text could be extracted.")

    elif not job_description.strip():

        st.warning("⚠️ Please enter a job description.")

    else:

        # ----------------------------------------------------
        # BASIC SKILL ANALYSIS
        # ----------------------------------------------------

        resume_skills = extract_skills(resume_text)
        job_skills = extract_skills(job_description)

        score, matched_skills, missing_skills = (
            calculate_match_score(
                resume_text,
                job_description
            )
        )

        st.subheader("📈 Resume–Job Match Score")

        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric(
                "Match Score",
                f"{score}%"
            )

        with col2:
            st.metric(
                "Matched Skills",
                len(matched_skills)
            )

        with col3:
            st.metric(
                "Missing Skills",
                len(missing_skills)
            )

        st.progress(min(score / 100, 1.0))

        # ----------------------------------------------------
        # SKILLS
        # ----------------------------------------------------

        col1, col2 = st.columns(2)

        with col1:

            st.subheader("✅ Skills Found in Resume")

            if resume_skills:

                for skill in resume_skills:
                    st.write(f"• {skill.title()}")

            else:

                st.write("No common skills detected.")

        with col2:

            st.subheader("🎯 Skills Required by Job")

            if job_skills:

                for skill in job_skills:
                    st.write(f"• {skill.title()}")

            else:

                st.write("No common skills detected.")

        # ----------------------------------------------------
        # MATCHED / MISSING
        # ----------------------------------------------------

        col1, col2 = st.columns(2)

        with col1:

            st.subheader("🟢 Matched Skills")

            if matched_skills:

                for skill in matched_skills:
                    st.write(f"✓ {skill.title()}")

            else:

                st.write("No matching skills found.")

        with col2:

            st.subheader("🔴 Skills to Improve")

            if missing_skills:

                for skill in missing_skills:
                    st.write(f"• {skill.title()}")

            else:

                st.write("No major missing skills detected.")

        # ----------------------------------------------------
        # AI ANALYSIS
        # ----------------------------------------------------

        st.subheader("🤖 AI Resume Analysis")

        with st.spinner("Gemini is analyzing your resume..."):

            prompt = create_resume_analysis_prompt(
                resume_text,
                job_description
            )

            ai_analysis = generate_ai_response(prompt)

        st.markdown(ai_analysis)


# ============================================================
# AI INTERVIEW COACH
# ============================================================

st.divider()

st.header("🤖 AI Interview Coach")

st.write(
    "Generate personalized interview questions based on your "
    "resume and the job description."
)


interview_type = st.selectbox(
    "Select Interview Type",
    [
        "Technical Interview",
        "HR Interview",
        "Project Interview"
    ]
)


generate_questions_button = st.button(
    "🎯 Generate Interview Questions",
    use_container_width=True
)


if generate_questions_button:

    if not uploaded_resume:

        st.warning("⚠️ Please upload your resume first.")

    elif not resume_text:

        st.warning("⚠️ Resume text could not be extracted.")

    elif not job_description.strip():

        st.warning("⚠️ Please enter a job description.")

    else:

        with st.spinner(
            "Preparing your personalized interview questions..."
        ):

            prompt = create_interview_prompt(
                resume_text,
                job_description,
                interview_type
            )

            interview_response = generate_ai_response(prompt)

        st.subheader("📝 Your Interview Preparation")

        st.markdown(interview_response)


# ============================================================
# FOOTER
# ============================================================

st.divider()

st.caption(
    "Resume Analyzer & AI Interview Coach | "
    "Built using Python, Streamlit and Google Gemini"
)