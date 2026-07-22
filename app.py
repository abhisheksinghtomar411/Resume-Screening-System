import streamlit as st
from skill_extractor import extract_text_from_pdf, extract_skills
from ats_score import calculate_ats_score
from recommender import recommend_job
from resume_analyzer import analyze_resume
# -------------------------
# Page Configuration
# -------------------------
st.set_page_config(
    page_title="AI Resume Screening System",
    page_icon="📄",
    layout="wide"
)

# -------------------------
# Custom CSS
# -------------------------
st.markdown("""
<style>

.main{
    background-color:#F8F9FA;
}

.title{
    text-align:center;
    font-size:42px;
    color:#0E76A8;
    font-weight:bold;
}

.subtitle{
    text-align:center;
    color:gray;
    font-size:18px;
    margin-bottom:20px;
}

.skill{
    background:#0E76A8;
    color:white;
    padding:8px 15px;
    border-radius:20px;
    display:inline-block;
    margin:5px;
    font-size:15px;
    font-weight:bold;
}

</style>
""", unsafe_allow_html=True)

# -------------------------
# Header
# -------------------------
st.markdown(
    "<div class='title'>📄 AI Resume Screening System</div>",
    unsafe_allow_html=True
)

st.markdown(
    "<div class='subtitle'>Upload Resume • Extract Skills • ATS Score • Job Recommendation</div>",
    unsafe_allow_html=True
)

st.markdown("---")

# -------------------------
# Upload Resume
# -------------------------
uploaded_file = st.file_uploader(
    "📤 Upload Resume",
    type=["pdf"]
)

if uploaded_file:

    resume_text = extract_text_from_pdf(uploaded_file)

    skills = extract_skills(resume_text)

    col1, col2 = st.columns([2,1])

    # -------------------------
    # Left Side
    # -------------------------
    with col1:

        st.subheader("📄 Resume Preview")

        st.text_area(
            "",
            resume_text,
            height=500
        )

    # -------------------------
    # Right Side
    # -------------------------
    with col2:

        st.subheader("📋 Resume Information")

        st.success("Resume Uploaded Successfully")

        st.write("📄 File Name:", uploaded_file.name)

        st.write("📦 File Size:", round(uploaded_file.size/1024,2), "KB")

        st.markdown("---")

        # -------------------------
        # Skills
        # -------------------------
        st.subheader("🧠 Skills Detected")

        if len(skills) == 0:

            st.warning("No Skills Found")

        else:

            for skill in skills:

                st.markdown(
                    f"<span class='skill'>{skill}</span>",
                    unsafe_allow_html=True
                )

        # -------------------------
        # ATS Score
        # -------------------------
        st.markdown("---")

        st.subheader("📊 ATS Score")

        ats_score = calculate_ats_score(skills)

        st.progress(ats_score / 100)

        if ats_score >= 80:
            st.success(f"Excellent ATS Score : {ats_score}%")
        elif ats_score >= 60:
            st.warning(f"Good ATS Score : {ats_score}%")
        else:
            st.error(f"Low ATS Score : {ats_score}%")

        # -------------------------
               # -------------------------
        # Job Recommendation
        # -------------------------

        st.markdown("---")

        st.subheader("💼 Recommended Job")

        job = recommend_job(skills)

        st.success(job)

        # -------------------------
        # Resume Analysis
        # -------------------------

        st.markdown("---")

        st.subheader("📈 Resume Analysis")

        missing_skills, suggestions = analyze_resume(skills)

        st.write("### ❌ Missing Skills")

        if len(missing_skills) == 0:
            st.success("No Missing Skills")
        else:
            for skill in missing_skills:
                st.write("•", skill.title())

        st.markdown("---")

        st.write("### 💡 Resume Improvement Suggestions")

        for tip in suggestions:
            st.info(tip)

else:

    st.info("👆 Upload your Resume to start AI Analysis.")