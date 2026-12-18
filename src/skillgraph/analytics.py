import re
import pandas as pd
from itertools import combinations
from collections import Counter

REQUIRED_COLUMNS = {"job_id", "date", "role", "skills"}

def normalise_skill(value: str) -> str:
    return re.sub(r"\s+", " ", str(value).strip()).lower()

def load_jobs(frame: pd.DataFrame) -> pd.DataFrame:
    missing = REQUIRED_COLUMNS - set(frame.columns)
    if missing:
        raise ValueError(f"CSV is missing required columns: {', '.join(sorted(missing))}")
    data = frame.copy()
    data["date"] = pd.to_datetime(data["date"], errors="coerce", utc=True)
    data = data.dropna(subset=["date", "role", "skills"])
    data["role"] = data["role"].astype(str).str.strip()
    data["skills"] = data["skills"].apply(
        lambda x: sorted({normalise_skill(s) for s in str(x).split(",") if normalise_skill(s)})
    )
    data["month"] = (
       data["date"]
       .dt.tz_convert(None)
       .dt.to_period("M")
       .astype(str)
    )
    return data

def build_skill_demand(jobs: pd.DataFrame) -> pd.DataFrame:
    rows = []
    for _, job in jobs.iterrows():
        for skill in job["skills"]:
            rows.append({"month": job["month"], "skill": skill, "job_id": job["job_id"]})
    if not rows:
        return pd.DataFrame(columns=["month", "skill", "job_count"])
    long = pd.DataFrame(rows).drop_duplicates(["month", "skill", "job_id"])
    return long.groupby(["month", "skill"], as_index=False)["job_id"].nunique().rename(columns={"job_id":"job_count"})

def classify_trends(demand: pd.DataFrame) -> pd.DataFrame:
    results = []
    for skill, group in demand.groupby("skill"):
        group = group.sort_values("month")
        first = int(group.iloc[0]["job_count"])
        last = int(group.iloc[-1]["job_count"])
        change = ((last-first)/first*100) if first else 0.0
        if change >= 20:
            label = "Rising"
        elif change <= -20:
            label = "Declining"
        else:
            label = "Stable"
        results.append({"skill":skill, "first_month_jobs":first, "latest_month_jobs":last,
                        "change_pct":round(change,1), "trend":label})
    return pd.DataFrame(results)


def recommend_skills(jobs: pd.DataFrame, target_role: str, current_skills, top_n=10) -> pd.DataFrame:
    subset = jobs[jobs["role"].str.lower() == target_role.strip().lower()]

    if subset.empty:
        return pd.DataFrame()

    counts = Counter(
        skill for skills in subset["skills"] for skill in skills
    )

    total = len(subset)
    current = {normalise_skill(s) for s in current_skills}

    rows = []

    for skill, count in counts.items():
        if skill not in current:
            percentage = round(count / total * 100, 1)

            if percentage >= 70:
                priority = "High"
            elif percentage >= 40:
                priority = "Medium"
            else:
                priority = "Low"

            rows.append({
                "recommended_skill": skill,
                "role_postings_with_skill": count,
                "share_of_role_postings_pct": percentage,
                "priority": priority,
                "reason": f"Appears in {count} of {total} job postings"
            })

    return pd.DataFrame(rows).sort_values(
        "share_of_role_postings_pct",
        ascending=False
    ).head(top_n).reset_index(drop=True) if rows else pd.DataFrame()

def build_skill_edges(jobs: pd.DataFrame, target_role: str, min_count=2) -> pd.DataFrame:
    subset=jobs[jobs["role"] == target_role]
    pairs=Counter()
    for skills in subset["skills"]:
        for a,b in combinations(sorted(set(skills)),2):
            pairs[(a,b)] += 1
    rows=[{"skill_a":a,"skill_b":b,"co_occurrence_jobs":n} for (a,b),n in pairs.items() if n>=min_count]
    return pd.DataFrame(rows).sort_values("co_occurrence_jobs",ascending=False) if rows else pd.DataFrame(columns=["skill_a","skill_b","co_occurrence_jobs"])

def build_learning_roadmap(recommendations: pd.DataFrame) -> pd.DataFrame:

    if recommendations.empty:
        return pd.DataFrame()

    roadmap = recommendations.copy()

    phase_map = {
        "High": "Phase 1 - Essential Skills",
        "Medium": "Phase 2 - Intermediate Skills",
        "Low": "Phase 3 - Additional Skills"
    }

    roadmap["learning_stage"] = roadmap["priority"].map(phase_map)

    roadmap["learning_order"] = range(1, len(roadmap) + 1)

    return roadmap[
        ["learning_order", "recommended_skill", "priority", "learning_stage"]
    ]
