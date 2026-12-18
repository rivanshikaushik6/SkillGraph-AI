# 🧠 SkillGraph AI

### Global Technology Skill Intelligence & Career Readiness Platform

SkillGraph AI is a data-driven career intelligence platform that helps users understand technology skill demand, identify skill gaps, discover emerging skills, and build personalized learning roadmaps based on job-posting data.

## ✨ Features

- **Global Skill Demand Analysis:** Explore the most frequently mentioned technology skills.
- **Skill Gap Analysis:** Compare your current skills against the skills required for your target role.
- **Career Readiness Score:** Calculate your skill match percentage.
- **Skill Recommendations:** Discover missing skills and their priority levels.
- **Demand Trend Analysis:** Identify rising, declining, and stable skill trends.
- **Personalized Learning Roadmap:** Track completed skills and monitor learning progress.
- **Skill Relationships:** Discover skills that frequently appear together in job postings.
- **Interactive Visualizations:** Explore skill trends through interactive charts.
- **CSV Upload:** Upload your own job-posting dataset for analysis.
- **Roadmap Export:** Download your personalized learning roadmap as a CSV file.

## 🛠️ Technologies Used

- Python
- Streamlit
- Pandas
- Plotly
- Pytest

## 📁 Project Structure

```text
skillgraph-ai/
│
├── app.py
├── requirements.txt
├── README.md
│
├── data/
│   ├── raw/
│   │   └── sample_jobs.csv
│   └── processed/
│
├── src/
│   └── skillgraph/
│       ├── __init__.py
│       ├── analytics.py
│       └── skill_extractor.py
│
└── tests/
    └── test_analytics.py
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd skillgraph-ai
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the environment

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the application

```bash
streamlit run app.py
```

The application will open in your browser.

## 📊 Dataset Format

The application accepts CSV files containing these required columns:

| Column | Description |
|---|---|
| job_id | Unique job identifier |
| date | Job posting date |
| role | Technology job role |
| skills | Comma-separated technology skills |

Example:

```csv
job_id,date,role,skills
1,2026-01-15,Backend Developer,"Python, SQL, FastAPI"
2,2026-02-10,DevOps Engineer,"Docker, AWS, Kubernetes"
```

**Note:** The bundled dataset contains synthetic demonstration data. It does not represent verified live job-market demand.

## 🧪 Running Tests

Run the automated test suite:

```bash
python -m pytest
```

## 🎯 Project Objective

The goal of SkillGraph AI is to make technology career planning more data-driven by connecting job-market skill requirements with individual learning needs.

It helps learners identify what they already know, what they need to learn, and how to organize their learning journey.

## 🚀 Future Enhancements

- Integration with real-time job-market datasets.
- Machine learning-based skill demand forecasting.
- AI-powered personalized career recommendations.
- Automated skill extraction from job descriptions.
- Advanced skill relationship visualizations.

---

**Built with Python, Streamlit & Plotly. 💗**