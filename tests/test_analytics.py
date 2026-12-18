import pandas as pd
from src.skillgraph.analytics import load_jobs, build_skill_demand, classify_trends, recommend_skills

def sample():
    return load_jobs(pd.DataFrame([
        {"job_id":"1","date":"2026-01-10","role":"Backend","skills":"Python, SQL"},
        {"job_id":"2","date":"2026-01-15","role":"Backend","skills":"Python, FastAPI"},
        {"job_id":"3","date":"2026-02-10","role":"Backend","skills":"Python, SQL, FastAPI"},
    ]))

def test_load_and_demand():
    jobs=sample()
    demand=build_skill_demand(jobs)
    assert len(jobs)==3
    assert "python" in set(demand.skill)

def test_recommendations_exclude_current():
    result=recommend_skills(sample(),"Backend",["Python"])
    assert "python" not in set(result.recommended_skill)
