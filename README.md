# Google Cloud AI Hackathon — Week 1

**Challenge:** Challenge 32 — Google Cloud AI Hackathon  
**Organizer:** Evonence  
**Domain:** Domain 1 – AI & Data Intelligence  
**Student:** Dharshana S (`7376251CS158`), CSE, 2nd Year  
**Week 1 Period:** 21.12.2026 – 26.12.2026

> **Scope note:** Week 1 focuses on baseline assessment, Python fundamentals, environment verification, and setting up a GitHub repository. The local Streamlit assessment app (`app.py`) does **not** connect to external Google Cloud AI services.

---

## Week 1 Mandatory Task

- Create a GitHub repository.
- Complete and record baseline results.
- Prepare a learning report with supporting proofs.

## Current Baseline Results

- **Attempted:** 3 of 5 questions (**2 questions pending**)
- **Score on attempted questions:** **2.5 / 3**
- **Full record:** See [`week1/baseline_results.md`](week1/baseline_results.md)

## Completed & Pending Activities

- [x] Reused existing `Google_Cloud_AI_Hackathon` workspace folder.
- [x] Verified Python (`3.14.7`) and `pip` (`26.2.1`) via `week1/env_check.py`.
- [x] Verified syntax and ran Week 1 Python scripts (`variables.py`, `input_output.py`, `conditions.py`, `loops.py`, `practice_exercises.py`).
- [x] Recorded partial baseline results honestly (`2.5 / 3` attempted).
- [x] Created Week 1 learning log and learning report.
- [ ] Install **Git** and **Jupyter** (not currently found on `PATH`).
- [ ] Finish remaining 2 baseline questions (Logical Thinking & Data Literacy).
- [ ] Create GitHub repo under `Dharshana1310` and push (pending confirmation).
- [ ] Capture genuine screenshots for the BIT Weekly Progress Report.

---

## Folder Structure

```text
Google_Cloud_AI_Hackathon/
├── app.py                     # Optional local Streamlit baseline quiz app
├── questions.py               # Question bank & sample dataset for Streamlit app
├── scoring.py                 # Grading & summary logic for Streamlit app
├── requirements.txt           # Python dependencies for Streamlit app
├── README.md                  # Project overview & setup instructions
├── WEEK1_LEARNING_REPORT.md   # Week 1 learning report
├── assets/
│   └── hero_banner.svg        # Banner image for Streamlit app
└── week1/
    ├── env_check.py           # Environment verification script
    ├── variables.py           # Variables & data types practice
    ├── input_output.py        # input(), print(), and type conversion
    ├── conditions.py          # if / elif / else and comparisons
    ├── loops.py               # for loops, while loops, and range()
    ├── practice_exercises.py  # Five beginner Python exercises
    ├── baseline_results.md    # Recorded real baseline results
    └── learning_log.md        # Week 1 learning log
```

---

## How to Run Locally

1. Open PowerShell inside this folder:
   ```powershell
   cd d:\50.Antigravity\Google_Cloud_AI_Hackathon
   ```
2. Verify your environment:
   ```powershell
   python week1\env_check.py
   ```
3. Run the Week 1 practice files:
   ```powershell
   python week1\variables.py
   python week1\input_output.py
   python week1\conditions.py
   python week1\loops.py
   python week1\practice_exercises.py
   ```
4. *(Optional)* Run the Streamlit quiz app (requires installing packages from `requirements.txt`):
   ```powershell
   pip install -r requirements.txt
   streamlit run app.py
   ```

---

## GitHub Upload Steps (After Installing Git)

```powershell
git init
git add .
git commit -m "Week 1: Google Cloud AI Hackathon baseline and Python practice"
git branch -M main
git remote add origin https://github.com/Dharshana1310/google-cloud-ai-hackathon-week1.git
git push -u origin main
```
*(Do not commit `.venv/`, `__pycache__/`, passwords, or API keys.)*
