import pandas as pd
import pdfplumber
import matplotlib.pyplot as plt
import sqlite3

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from utils import clean_text, extract_skills, skill_match_score, get_missing_skills


# --------- CONFIG ----------
RESUME_PDF_PATH = "data/my_resume.pdf"

JOB_DESCRIPTION = """
We are looking for a Data Analyst with skills in Python, SQL, Machine Learning,
Data Visualization, Pandas, NumPy, Tableau, and Excel.
"""

SKILLS_LIST = [
    "python", "sql", "excel", "tableau", "machine learning", "data visualization",
    "pandas", "numpy", "aws"
]

DB_PATH = "outputs/resume_job_match.db"
CSV_OUTPUT = "outputs/skill_match.csv"
CHART_OUTPUT = "outputs/skill_match_chart.png"
# ---------------------------


def extract_text_from_pdf(pdf_path: str) -> str:
    text = ""
    with pdfplumber.open(pdf_path) as pdf:
        for page in pdf.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text + "\n"
    return text.strip()


def main():
    # 1) Extract resume text
    resume_text = extract_text_from_pdf(RESUME_PDF_PATH)

    # 2) Clean texts
    clean_resume = clean_text(resume_text)
    clean_jd = clean_text(JOB_DESCRIPTION)

    # 3) TF-IDF similarity score
    vectorizer = TfidfVectorizer(stop_words="english", ngram_range=(1, 2), max_features=5000)
    tfidf_matrix = vectorizer.fit_transform([clean_resume, clean_jd])

    similarity_score = cosine_similarity(tfidf_matrix[0], tfidf_matrix[1])[0][0] * 100
    similarity_score = round(similarity_score, 2)

    # 4) Skill extraction + skill match
    resume_skills = extract_skills(resume_text, SKILLS_LIST)
    job_skills = extract_skills(JOB_DESCRIPTION, SKILLS_LIST)

    match_percent = skill_match_score(resume_skills, job_skills)
    missing_skills = get_missing_skills(resume_skills, job_skills)

    # 5) Skill-wise match table
    skill_results = []
    for skill in job_skills:
        match = 100 if skill in resume_skills else 0
        skill_results.append((skill.title(), match))

    df_skills = pd.DataFrame(skill_results, columns=["Skill", "Match Percentage"])

    print("\n Resume vs Job Analysis")
    print(f"TF-IDF Similarity Score: {similarity_score}%")
    print(f"Skill Match Score: {match_percent}%")
    print("Missing Skills:", missing_skills)

    # 6) Save CSV
    df_skills.to_csv(CSV_OUTPUT, index=False)
    print(f"\n Skill match CSV saved: {CSV_OUTPUT}")

    # 7) Save chart
    plt.figure(figsize=(10, 5))
    plt.bar(df_skills["Skill"], df_skills["Match Percentage"])
    plt.xticks(rotation=45, ha="right")
    plt.ylabel("Match Percentage")
    plt.title("Skill-wise Resume vs Job Description Match")
    plt.tight_layout()
    plt.savefig(CHART_OUTPUT)
    plt.close()
    print(f" Chart saved: {CHART_OUTPUT}")

    # 8) Save to SQLite DB
    conn = sqlite3.connect(DB_PATH)
    df_skills.to_sql("skill_match", conn, if_exists="replace", index=False)
    conn.close()
    print(f" SQLite DB saved: {DB_PATH}")


if __name__ == "__main__":
    main()
