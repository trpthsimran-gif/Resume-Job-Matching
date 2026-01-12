# Resume–Job Matching & Skill Gap Analysis (Python)

This project compares a candidate’s **Resume (PDF)** with a **Job Description** and generates:
- ✅ Resume–Job Match Score (TF-IDF + Cosine Similarity)
- ✅ Skill Match Percentage
- ✅ Missing Skills (Skill Gap)
- ✅ Skill-wise Match Report (CSV)
- ✅ Visualization Chart (Bar graph)
- ✅ Optional SQLite Database storage

---

## 🔥 Features
- Extract resume text from PDF using `pdfplumber`
- Clean and preprocess text
- Calculate similarity score using **TF-IDF Vectorizer + Cosine Similarity**
- Extract skills from Resume + Job Description
- Generate **skill match %** and **missing skill list**
- Export results to:
  - CSV report
  - Chart image
  - SQLite database (optional)

---

## 🧰 Tech Stack
- Python 3
- pandas
- pdfplumber
- scikit-learn
- matplotlib
- sqlite3

---

## 📁 Project Structure

```bash
Project-1-Resume-Job-Matching/
│── main.py
│── utils.py
│── requirements.txt
│── README.md
│── notebook_project_1.ipynb
│── data/        # (ignored in GitHub) add your resume PDF here
│── outputs/     # generated automatically after running the script

