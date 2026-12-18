
import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from pathlib import Path

from src.skillgraph.analytics import (
    load_jobs,
    build_skill_demand,
    classify_trends,
    recommend_skills,
    build_skill_edges,
    build_learning_roadmap
)

# ==========================================
# 1. PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="SkillGraph AI",
    page_icon="🧠",
    layout="wide"
)

# ==========================================
# 2. CUSTOM PINK THEME
# ==========================================

st.markdown("""
<style>

.stApp {
    background-color: #fff7fb;
}

[data-testid="stSidebar"] {
    background-color: #ffe4f0;
}

h1, h2, h3 {
    color: #c44583;
}

[data-testid="stMetric"] {
    background-color: white;
    padding: 18px;
    border-radius: 14px;
    border: 1px solid #f5c6df;
    box-shadow: 0 3px 10px rgba(196, 69, 131, 0.08);
}

.stButton button,
.stDownloadButton button {
    background-color: #e879ad;
    color: white;
    border-radius: 10px;
    border: none;
}

.stButton button:hover,
.stDownloadButton button:hover {
    background-color: #c44583;
    color: white;
}

/* Pink Progress Bar */
[data-testid="stProgress"] > div > div {
    background-color: #e879ad;
}

[data-testid="stProgress"] > div {
    background-color: #fce1ee;
    border-radius: 20px;
}

/* Pink Dataframe Tables */
[data-testid="stDataFrame"] {
    border: 1px solid #f5c6df;
    border-radius: 12px;
    overflow: hidden;
}

/* Table Header */
[data-testid="stDataFrame"] th {
    background-color: #ffe4f0 !important;
    color: #a83270 !important;
    font-weight: bold;
}

/* Table Text */
[data-testid="stDataFrame"] td {
    color: #5c3650;
}

/* Expander Styling */
[data-testid="stExpander"] {
    border: 1px solid #f5c6df;
    border-radius: 12px;
}
</style>
""", unsafe_allow_html=True)


# ==========================================
# 3. DASHBOARD HEADER
# ==========================================

st.markdown("""
<div style="
    background: linear-gradient(120deg, #f8b4d2, #e8b4f8);
    padding: 30px;
    border-radius: 18px;
    margin-bottom: 20px;
">
    <h1 style="color: #782750; margin: 0;">
        🧠 SkillGraph AI
    </h1>
    <p style="color: #782750; font-size: 17px; margin-bottom: 0;">
        Discover emerging tech skills • Analyse career gaps •
        Build your future
    </p>
</div>
""", unsafe_allow_html=True)


# ==========================================
# 4. LOAD DATASET
# ==========================================

DATA_PATH = Path("data/raw/sample_jobs.csv")

uploaded = st.sidebar.file_uploader(
    "Upload job-postings CSV",
    type=["csv"]
)

if uploaded:
    jobs = load_jobs(pd.read_csv(uploaded))
else:
    jobs = load_jobs(pd.read_csv(DATA_PATH))


# ==========================================
# 5. PINK DATASET DISCLAIMER
# ==========================================

st.markdown("""
<div style="
    background-color: #fff0f6;
    color: #a83270;
    padding: 15px 20px;
    border-radius: 12px;
    border-left: 5px solid #e879ad;
    margin: 15px 0;
">
    💡 <b>Dataset Notice:</b>
    The bundled dataset contains synthetic demonstration data,
    not live job-market evidence. Upload a real, licensed dataset
    to analyse actual demand.
</div>
""", unsafe_allow_html=True)


# ==========================================
# 6. CAREER TARGET
# ==========================================

st.sidebar.header("Your career target")

role_options = sorted(
    jobs["role"].dropna().unique().tolist()
)

if not role_options:
    st.error("No valid job roles found in the dataset.")
    st.stop()

target_role = st.sidebar.selectbox(
    "Target role",
    role_options
)

current_skills = st.sidebar.text_area(
    "Your current skills (comma-separated)",
    "Python, SQL"
)

current = [
    s.strip()
    for s in current_skills.split(",")
    if s.strip()
]


# ==========================================
# 7. ANALYTICS
# ==========================================

demand = build_skill_demand(jobs)

trends = classify_trends(demand)

recommendations = recommend_skills(
    jobs,
    target_role,
    current,
    top_n=10
)


# ==========================================
# 8. DASHBOARD METRIC CARDS
# ==========================================

c1, c2, c3 = st.columns(3)

with c1:
    st.metric(
        "💼 Job Postings Analysed",
        f"{len(jobs):,}"
    )

with c2:
    st.metric(
        "🧠 Unique Skills",
        f"{jobs['skills'].explode().nunique():,}"
    )

with c3:
    st.metric(
        "🎯 Roles Covered",
        f"{jobs['role'].nunique():,}"
    )


# ==========================================
# 9. SKILL GAP ANALYSIS
# ==========================================

st.subheader("🎯 Your Skill Gap Analysis")

role_jobs = jobs[
    jobs["role"].str.lower() == target_role.strip().lower()
]

if not role_jobs.empty:

    required_skills = set(
        skill
        for skills in role_jobs["skills"]
        for skill in skills
    )

    current_set = {
        skill.strip().lower()
        for skill in current
    }

    matched_skills = required_skills.intersection(current_set)

    missing_skills = required_skills - current_set

    skill_gap = (
        len(missing_skills) / len(required_skills) * 100
        if required_skills else 0
    )

    skill_match = 100 - skill_gap

else:

    required_skills = set()
    matched_skills = set()
    missing_skills = set()

    skill_gap = 0
    skill_match = 0


if not role_jobs.empty:

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Required Skills",
        len(required_skills)
    )

    col2.metric(
        "Skills You Know",
        len(matched_skills)
    )

    col3.metric(
        "Skill Gap",
        f"{skill_gap:.1f}%"
    )

    st.metric(
        "🎯 Career Match Score",
        f"{skill_match:.1f}%"
    )

    # Career Readiness Gauge

    gauge = go.Figure(
        go.Indicator(
            mode="gauge+number",
            value=skill_match,
            title={"text": "Career Readiness"},
            gauge={
                "axis": {"range": [0, 100]},
                "bar": {"color": "#e879ad"},
                "bgcolor": "#fff0f6",
                "borderwidth": 2,
                "bordercolor": "#f5c6df"
            }
        )
    )

    st.plotly_chart(
        gauge,
        use_container_width=True
    )

    st.write("Your remaining skill gap:")

    st.progress(skill_gap / 100)

    st.write("❌ Skills you need to learn:")

    if missing_skills:
        st.write(", ".join(sorted(missing_skills)))
    else:
        st.success("You have all identified skills!")

else:

    st.warning(
        "No skill gap data available for this role."
    )


# ==========================================
# 10. GLOBAL SKILL DEMAND OVERVIEW
# ==========================================

st.subheader("Global skill demand overview")

latest = (
    demand.sort_values("month")
    .groupby("skill", as_index=False)
    .tail(1)
)

latest = latest.sort_values(
    "job_count",
    ascending=False
).head(15)

fig = px.bar(
    latest,
    x="job_count",
    y="skill",
    orientation="h",
    title="Most-mentioned skills in latest sample month",
    color_discrete_sequence=["#e879ad"]
)

st.plotly_chart(
    fig,
    use_container_width=True
)


# ==========================================
# 11. DEMAND TREND SIGNALS
# ==========================================

st.subheader("Demand trend signals")

st.caption(
    "Trend labels compare the first and last observed months "
    "in the uploaded dataset. They are descriptive signals, "
    "not forecasts of obsolescence."
)

if trends.empty:
    st.info("No demand trend data available.")
else:
    st.dataframe(
        trends.sort_values(
            "change_pct",
            ascending=False
        ),
        use_container_width=True,
        hide_index=True
    )


# ==========================================
# 12. RECOMMENDED SKILLS
# ==========================================

st.subheader(
    f"Recommended skills for: {target_role}"
)

if recommendations.empty:

    st.warning(
        "No recommendations could be calculated for this role."
    )

else:

    st.dataframe(
        recommendations,
        use_container_width=True,
        hide_index=True
    )


# ==========================================
# 13. PERSONALIZED LEARNING ROADMAP
# ==========================================

if "completed_skills" not in st.session_state:
    st.session_state.completed_skills = set()

st.subheader("Your Personalized Learning Roadmap")

roadmap = build_learning_roadmap(recommendations)

if roadmap.empty:

    st.info(
        "No learning roadmap available. "
        "Add more job data or change your target role."
    )

else:

    total_skills = len(roadmap)

    st.write(
        "Mark the skills you have completed:"
    )

    for skill in roadmap["recommended_skill"]:

        completed = st.checkbox(
            skill,
            key=f"skill_{skill}",
            value=skill in st.session_state.completed_skills
        )

        if completed:
            st.session_state.completed_skills.add(skill)
        else:
            st.session_state.completed_skills.discard(skill)

    completed_count = len(
        st.session_state.completed_skills.intersection(
            set(roadmap["recommended_skill"])
        )
    )

    progress = completed_count / total_skills

    st.metric(
        "Skills completed",
        f"{completed_count}/{total_skills}"
    )

    st.progress(progress)

    # Download Learning Roadmap

    st.download_button(
        label="📥 Download My Learning Roadmap",
        data=roadmap.to_csv(index=False),
        file_name="my_learning_roadmap.csv",
        mime="text/csv"
    )


# ==========================================
# 14. SKILL RELATIONSHIPS
# ==========================================

st.subheader("Skill relationships")

edges = build_skill_edges(
    jobs,
    target_role
)

if edges.empty:

    st.write(
        "Not enough co-occurrence data for this role."
    )

else:

    st.dataframe(
        edges.head(20),
        use_container_width=True,
        hide_index=True
    )


# ==========================================
# 15. EXPLORE ONE SKILL
# ==========================================

st.subheader("Explore one skill")

all_skills = sorted(
    jobs["skills"].explode().dropna().unique().tolist()
)

if all_skills:

    chosen = st.selectbox(
        "Choose a skill",
        all_skills
    )

    series = demand[
        demand["skill"] == chosen
    ].sort_values("month")

    if not series.empty:

        skill_fig = px.line(
            series,
            x="month",
            y="job_count",
            markers=True,
            title=f"{chosen}: mentions by month",
            color_discrete_sequence=["#c44583"]
        )

        st.plotly_chart(
            skill_fig,
            use_container_width=True
        )


# ==========================================
# 16. DATASET INFORMATION
# ==========================================

with st.expander("Dataset format"):

    st.write(
        "Required columns: `job_id`, `date`, `role`, `skills`. "
        "The `skills` column should contain comma-separated skill names."
    )

    st.code(
        'job_id,date,role,skills\n'
        '1,2026-01-15,Backend Developer,"Python, SQL, FastAPI"'
    )
