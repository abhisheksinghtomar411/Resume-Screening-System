import pdfplumber
import pandas as pd


# -------------------------
# Extract Text from PDF
# -------------------------
def extract_text_from_pdf(pdf_file):

    text = ""

    try:
        with pdfplumber.open(pdf_file) as pdf:

            for page in pdf.pages:

                page_text = page.extract_text()

                if page_text:
                    text += page_text + "\n"

        return text

    except Exception as e:

        return str(e)


# -------------------------
# Extract Skills
# -------------------------
def extract_skills(resume_text):

    skills_df = pd.read_csv("dataset/skills.csv")

    skills = skills_df["Skill"].tolist()

    resume_text = resume_text.lower()

    found_skills = []

    for skill in skills:

        if skill.lower() in resume_text:
            found_skills.append(skill)

    return sorted(list(set(found_skills)))