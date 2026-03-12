import streamlit as st
import pdfplumber
import string
import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
import matplotlib.pyplot as plt
import numpy as np
from fpdf import FPDF
from streamlit_lottie import st_lottie
import requests
def load_lottie(url):
    r = requests.get(url)
    if r.status_code != 200:
        return None
    return r.json()
login_animation = load_lottie(
"https://assets4.lottiefiles.com/packages/lf20_jcikwtux.json"
)

nltk.download('punkt')
nltk.download('stopwords')

st.set_page_config(page_title="AI Resume Analyzer", layout="wide")
st.markdown("""
<style>
            /* HOW IT WORKS SECTION */

.steps-section{
padding:40px;
margin-top:40px;
}

.steps-container{
display:flex;
gap:20px;
justify-content:center;
}

.step-card{
background:white;
padding:25px;
border-radius:12px;
box-shadow:0 8px 20px rgba(0,0,0,0.08);
width:300px;
transition:0.3s;
}

.step-card:hover{
transform:translateY(-6px);
box-shadow:0 12px 30px rgba(0,0,0,0.15);
}

.step-number{
background:#6367FF;
color:white;
padding:6px 12px;
border-radius:20px;
font-size:12px;
display:inline-block;
margin-bottom:10px;
}

.stApp{
background:#FFDBFD;
font-family:'Segoe UI', sans-serif;
}

/* NAVBAR */
.navbar{
background:#6367FF;
padding:18px;
border-radius:10px;
color:white;
margin-bottom:30px;
}

/* BUTTONS */
.stButton>button{
background:#6367FF;
color:white;
border-radius:8px;
border:none;
padding:10px 20px;
font-weight:600;
}

.stButton>button:hover{
background:#8494FF;
color:white;
}

/* CARDS */
.card{
background:white;
padding:30px;
border-radius:12px;
box-shadow:0 8px 20px rgba(0,0,0,0.08);
}

/* SKILL TAGS */
.skill-tag{
background:#6367FF;
color:white;
padding:8px 16px;
border-radius:20px;
margin:5px;
display:inline-block;
font-size:14px;
}

/* RECOMMENDED SKILLS */
.skill-missing{
background:#C9BEFF;
color:#333;
padding:8px 16px;
border-radius:20px;
margin:5px;
display:inline-block;
font-size:14px;
}

/* SCORE CARD */
.score-card{
background:#8494FF;
padding:25px;
border-radius:12px;
color:white;
text-align:center;
}

</style>
""", unsafe_allow_html=True)

# ---------- SESSION ----------
if "page" not in st.session_state:
    st.session_state.page = "home"

# ---------- NAVIGATION ----------
def go_home():
    st.session_state.page = "home"

def go_login():
    st.session_state.page = "login"

def go_signup():
    st.session_state.page = "signup"

def go_dashboard():
    st.session_state.page = "dashboard"


# ---------- NAVBAR ----------
col1, col2, col3 = st.columns([6,1,1])

with col1:
    st.markdown("## AI Resume Analyzer")

with col2:
    st.button("Login", key="nav_login", on_click=go_login)

with col3:
    st.button("Signup", key="nav_signup", on_click=go_signup)


# ---------- HOME ----------
if st.session_state.page == "home":

    st.markdown("""
    <div style='text-align:center;padding:40px'>
    <h1 style="font-size:48px;">AI Resume Analyzer</h1>
    <p style='font-size:20px;color:#555'>
    Upload your resume and get AI-powered skill analysis,
    ATS score, and career recommendations instantly.
    </p>
    </div>
    """, unsafe_allow_html=True)

    # ---------- HERO SECTION ----------
    st_lottie(login_animation, height=220)
    col1, col2 = st.columns([1,1])

    with col1:
        st.image(
        "https://images.unsplash.com/photo-1551288049-bebda4e38f71",
        use_container_width=True
        )

    with col2:
        st.markdown("""
        ### Features

        ✔ ATS Resume Score  
        ✔ Skill Detection  
        ✔ Career Role Prediction  
        ✔ Resume Improvement Suggestions  
        ✔ Skill Radar Chart  
        ✔ Download Resume Report
        """)

    st.markdown("<br><br>", unsafe_allow_html=True)

    # ---------- HOW IT WORKS ----------
    st.markdown("""
    <div style="text-align:center;margin-top:40px">

    <h2 style="font-size:36px;">How It Works</h2>
    <p style="color:#555;font-size:18px;">
    Analyze your resume in 3 simple AI-powered steps
    </p>

    </div>
    """, unsafe_allow_html=True)

    step1, step2, step3 = st.columns(3)

    with step1:
        st.markdown("""
        <div style="background:white;padding:25px;border-radius:15px;
        box-shadow:0px 6px 18px rgba(0,0,0,0.1);text-align:center">

        <h4 style="color:#6367FF;">Step 1</h4>
        <h3>Upload Resume</h3>
        <p style="color:#555">
        Upload your PDF resume securely. Our system extracts
        text, skills and experience using AI parsing.
        </p>

        </div>
        """, unsafe_allow_html=True)

    with step2:
        st.markdown("""
        <div style="background:white;padding:25px;border-radius:15px;
        box-shadow:0px 6px 18px rgba(0,0,0,0.1);text-align:center">

        <h4 style="color:#6367FF;">Step 2</h4>
        <h3>AI Resume Analysis</h3>
        <p style="color:#555">
        Our NLP engine detects technical skills,
        calculates ATS score and analyzes your resume quality.
        </p>

        </div>
        """, unsafe_allow_html=True)

    with step3:
        st.markdown("""
        <div style="background:white;padding:25px;border-radius:15px;
        box-shadow:0px 6px 18px rgba(0,0,0,0.1);text-align:center">

        <h4 style="color:#6367FF;">Step 3</h4>
        <h3>Get Insights</h3>
        <p style="color:#555">
        Receive career role prediction,
        skill gap analysis and resume improvement suggestions.
        </p>

        </div>
        """, unsafe_allow_html=True)

# ---------- LOGIN ----------
if st.session_state.page == "login":

    col1, col2 = st.columns([1,1])

    with col1:

        st.markdown("""
        <h1 style='color:#6367FF;'>Welcome Back</h1>
        <p style='font-size:18px;color:#444;'>
        Login to analyze your resume and discover
        your ATS score, skills, and career insights.
        </p>
        """, unsafe_allow_html=True)

        username = st.text_input("Username")

        password = st.text_input("Password", type="password")

        if st.button("Login", key="login_button"):
            st.success("Login Successful 🚀")
            st.session_state.page = "dashboard"

    with col2:
        st_lottie(login_animation, height=350)


# ---------- SIGNUP ----------
if st.session_state.page == "signup":

    col1, col2 = st.columns([1,1])

    with col1:

        st.markdown("""
        <h1 style='color:#6367FF;'>Create Your Account</h1>
        <p style='font-size:18px;color:#444;'>
        Start optimizing your resume with AI-powered analysis.
        </p>
        """, unsafe_allow_html=True)

        username = st.text_input("Create Username")
        password = st.text_input("Create Password", type="password")

        if st.button("Signup", key="signup_button"):
            st.success("Account Created 🎉")
            st.session_state.page = "dashboard"

    with col2:
        st_lottie(login_animation, height=350)


# ---------- RADAR CHART ----------
def skill_analysis_chart(detected, skills):

    skill_scores = []
    
    for skill in skills:
        if skill in detected:
            skill_scores.append(1)
        else:
            skill_scores.append(0)

    fig, ax = plt.subplots(figsize=(8,4))

    ax.barh(skills, skill_scores)

    ax.set_title("Skill Presence Analysis")
    ax.set_xlabel("Skill Match")
    ax.set_ylabel("Skills")

    return fig


# ---------- DASHBOARD ----------
if st.session_state.page == "dashboard":

    st.title("Resume Analyzer Dashboard")

    uploaded_file = st.file_uploader("Upload Resume (PDF)", type=["pdf"])

    if uploaded_file is not None:

        resume_text = ""

        # Extract text from PDF
        with pdfplumber.open(uploaded_file) as pdf:
            for page in pdf.pages:
                page_text = page.extract_text()
                if page_text:
                    resume_text += page_text

        text = resume_text.lower()

        # NLP preprocessing
        tokens = word_tokenize(text)
        stop_words = set(stopwords.words('english'))

        filtered_words = [
            word for word in tokens
            if word not in stop_words and word not in string.punctuation
        ]

        # Skill database
        skills = [
            "python","machine learning","sql","html","css",
            "javascript","react","nodejs","django","flask",
            "deep learning","nlp","data analysis","power bi","tableau"
        ]

        # Detect skills
        detected = [skill for skill in skills if skill in text]
        missing = [skill for skill in skills if skill not in detected]

        # Score
        score = min(len(detected) * 10, 100)

        # ---------- JOB MATCHING ----------
        job_roles = {
            "Machine Learning Engineer": ["python","machine learning","deep learning","nlp"],
            "Frontend Developer": ["html","css","javascript","react"],
            "Backend Developer": ["python","django","flask","sql"],
            "Data Analyst": ["python","sql","data analysis","power bi","tableau"]
        }

        job_matches = {}

        for role_name, role_skills in job_roles.items():

            match_count = 0

            for skill in role_skills:
                if skill in detected:
                    match_count += 1

            match_percentage = int((match_count / len(role_skills)) * 100)

            job_matches[role_name] = match_percentage

        # ---------- SKILL TAGS ----------
        skills_html = ""
        for skill in detected:
            skills_html += f'<span class="skill-tag">{skill}</span>'

        missing_html = ""
        for skill in missing[:5]:
            missing_html += f'<span class="skill-missing">{skill}</span>'

        # ---------- JOB ROLE PREDICTION ----------
        if "machine learning" in text or "deep learning" in text:
            role = "Machine Learning Engineer"

        elif "react" in text or "javascript" in text:
            role = "Frontend Developer"

        elif "sql" in text or "data analysis" in text:
            role = "Data Analyst"

        else:
            role = "Software Developer"

        # ---------- RESUME SUGGESTIONS ----------
        suggestions = []

        if "project" not in text:
            suggestions.append("Add more project descriptions.")

        if "github" not in text:
            suggestions.append("Include your GitHub profile.")

        if "experience" not in text:
            suggestions.append("Add internship or work experience.")

        if len(detected) < 5:
            suggestions.append("Improve your technical skill section.")

        # ---------- DISPLAY ----------
        col1, col2 = st.columns([1,1])

        with col1:

            st.subheader("Detected Skills")
            st.markdown(skills_html, unsafe_allow_html=True)

            st.subheader("Recommended Skills")
            st.markdown(missing_html, unsafe_allow_html=True)

            st.subheader("Skill Analysis")
            fig = skill_analysis_chart(detected, skills)
            st.pyplot(fig)

            # Skill Coverage
            total_skills = len(skills)
            detected_count = len(detected)
            coverage = int((detected_count / total_skills) * 100)

            st.metric("Skill Coverage", f"{coverage}%")

            # ---------- JOB MATCH DISPLAY ----------
            st.subheader("Top Job Matches")

            for role_name, percent in job_matches.items():
                st.progress(percent/100)
                st.write(f"{role_name} — {percent}% match")

            # Career Role
            st.subheader("Recommended Career Role")
            st.success(role)

            # Suggestions
            st.subheader("Resume Improvement Suggestions")

            if len(suggestions) == 0:
                st.success("Your resume looks strong. No major improvements needed.")
            else:
                for s in suggestions:
                    st.warning(s)

        with col2:

            st.subheader("Resume Score")

            st.markdown(f"""
            <div class="score-card">
            <h3>ATS Resume Score</h3>
            <h1>{score}/100</h1>
            </div>
            """, unsafe_allow_html=True)

            st.progress(score/100)

            # ---------- DOWNLOAD REPORT ----------
            def generate_report():

                pdf = FPDF()
                pdf.add_page()

                pdf.set_font("Arial", size=14)

                pdf.cell(200,10,"Resume Analysis Report",ln=True)
                pdf.cell(200,10,f"Resume Score: {score}/100",ln=True)

                pdf.cell(200,10,"Detected Skills:",ln=True)

                for s in detected:
                    pdf.cell(200,10,s,ln=True)

                pdf.cell(200,10,f"Recommended Role: {role}",ln=True)

                pdf.output("resume_report.pdf")

            if st.button("Generate Resume Report"):

                generate_report()

                with open("resume_report.pdf","rb") as f:
                    st.download_button(
                        label="Download Report",
                        data=f,
                        file_name="resume_report.pdf"
                    )

    else:
        st.info("Upload a PDF resume to start analysis.")