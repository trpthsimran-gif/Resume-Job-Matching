import re

def clean_text(text: str) -> str:
    """
    Cleans and normalizes text (lowercase + removes special chars).
    Keeps C++, C#, etc.
    """
    text = str(text).lower()
    text = re.sub(r"\s+", " ", text)
    text = re.sub(r"[^a-z0-9+#.\s]", " ", text)
    return text.strip()


def extract_skills(text: str, skills_list: list) -> list:
    """
    Extract skills from text using exact matching (regex word boundaries).
    """
    text = text.lower()
    found = []

    for skill in skills_list:
        pattern = r"\b" + re.escape(skill.lower()) + r"\b"
        if re.search(pattern, text):
            found.append(skill)

    return sorted(list(set(found)))


def skill_match_score(resume_skills: list, job_skills: list) -> float:
    """
    Skill match percentage between resume skills and job skills.
    """
    resume_set = set(resume_skills)
    job_set = set(job_skills)

    if len(job_set) == 0:
        return 0.0

    return round((len(resume_set & job_set) / len(job_set)) * 100, 2)


def get_missing_skills(resume_skills: list, job_skills: list) -> list:
    """
    Skills required in job description but missing in resume.
    """
    return sorted(list(set(job_skills) - set(resume_skills)))
