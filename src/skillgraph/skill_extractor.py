
import re
import pandas as pd
from pathlib import Path

SKILLS = {
    "Python": ["python"],
    "Java": ["java"],
    "JavaScript": ["javascript", "js"],
    "TypeScript": ["typescript"],
    "C++": ["c++"],
    "C#": ["c#", "c sharp"],
    "PHP": ["php"],
    "SQL": ["sql"],
    "HTML": ["html"],
    "CSS": ["css"],
    "React": ["react", "react.js"],
    "Angular": ["angular"],
    "Vue.js": ["vue", "vue.js"],
    "Node.js": ["node.js", "nodejs"],
    "Django": ["django"],
    "Flask": ["flask"],
    "FastAPI": ["fastapi"],
    "Spring": ["spring framework", "spring boot"],
    ".NET": [".net", "dotnet"],
    "AWS": ["aws", "amazon web services"],
    "Azure": ["azure"],
    "Google Cloud": ["google cloud", "gcp"],
    "Docker": ["docker"],
    "Kubernetes": ["kubernetes"],
    "Terraform": ["terraform"],
    "Git": ["git", "github"],
    "Linux": ["linux"],
    "Jenkins": ["jenkins"],
    "PostgreSQL": ["postgresql", "postgres"],
    "MySQL": ["mysql"],
    "MongoDB": ["mongodb"],
    "Redis": ["redis"],
    "Power BI": ["power bi"],
    "Tableau": ["tableau"],
    "Excel": ["excel", "microsoft excel"],
    "Machine Learning": ["machine learning"],
    "Deep Learning": ["deep learning"],
    "TensorFlow": ["tensorflow"],
    "PyTorch": ["pytorch"],
    "NLP": ["natural language processing", "nlp"],
    "Generative AI": ["generative ai", "genai"],
    "Data Analysis": ["data analysis", "data analytics"],
    "Cybersecurity": ["cybersecurity", "cyber security"],
    "Networking": ["networking", "computer networks"],
    "SAP": ["sap"]
}


def extract_skills(description):
    if pd.isna(description):
        return []

    text = str(description).lower()
    found = []

    for skill, keywords in SKILLS.items():
        for keyword in keywords:
            pattern = r"(?<!\w)" + re.escape(keyword) + r"(?!\w)"

            if re.search(pattern, text):
                found.append(skill)
                break

    return found


def main():
    input_file = Path("data/processed/it_jobs.csv")
    output_file = Path("data/processed/it_jobs_with_skills.csv")
    summary_file = Path("data/processed/skill_counts.csv")

    jobs = pd.read_csv(input_file)

    jobs["extracted_skills"] = jobs["description_excerpt"].apply(
        extract_skills
    )

    jobs["extracted_skills"] = jobs["extracted_skills"].apply(
        lambda skills: ", ".join(skills)
    )

    jobs.to_csv(output_file, index=False)

    skill_counts = (
        jobs["extracted_skills"]
        .str.split(", ")
        .explode()
        .value_counts()
        .rename_axis("skill")
        .reset_index(name="job_count")
    )

    skill_counts = skill_counts[skill_counts["skill"] != ""]

    skill_counts.to_csv(summary_file, index=False)

    print("Skill extraction completed!")
    print("Jobs analysed:", len(jobs))
    print("Jobs containing skills:",
          (jobs["extracted_skills"] != "").sum())
    print("\nSkill frequency:")
    print(skill_counts.to_string(index=False))


if __name__ == "__main__":
    main()
