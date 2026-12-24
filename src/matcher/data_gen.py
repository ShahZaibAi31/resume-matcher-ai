import random
import json
from datetime import datetime, timedelta
from pathlib import Path

CITIES = ["Lahore", "Karachi", "Islamabad", "Peshawar", "Skardu", "Gilgit", "Faisalabad", "Multan"]
SKILLS_RAW = ["Python", "python ", "PYTHON", "FastAPI", "fastapi", "Node.js", "NodeJS", "node", "SQL", "sql ", "React", "reactjs", "scikit-learn", "sklearn", "Pandas", "pandas ", "Machine Learning", "ML", "Docker", "Git", "JavaScript", "JS"]
TITLES = ["AI Intern", "Backend Developer", "ML Engineer", "Data Analyst", "Python Developer", "FastAPI Developer"]

def generate(seed=42):
    rng = random.Random(seed)
    base_date = datetime(2025, 1, 1)
    candidates = []
    for i in range(1, 301):
        years_exp = rng.choice([0, 0, 0, 1, 1, 2, 3, 5])
        num_skills = rng.randint(1, 3) if years_exp == 0 else rng.randint(3, 7)
        raw_skills = rng.sample(SKILLS_RAW, num_skills)
        candidates.append({
            "candidate_id": f"C{i:04d}",
            "city": rng.choice(CITIES),
            "years_exp": years_exp,
            "raw_skills": raw_skills,
            "resume_text": f"Candidate with {years_exp} years experience in {', '.join(raw_skills)}. Based in Pakistan."
        })
    jobs = []
    for i in range(1, 61):
        created = base_date + timedelta(days=rng.randint(0, 180))
        jobs.append({
            "job_id": f"J{i:03d}",
            "title": rng.choice(TITLES),
            "required_skills": rng.sample(SKILLS_RAW, rng.randint(2, 4)),
            "preferred_skills": rng.sample(SKILLS_RAW, rng.randint(1, 3)),
            "created_at": created.isoformat()
        })
    outcomes = []
    for _ in range(1200):
        applied = base_date + timedelta(days=rng.randint(0, 180), hours=rng.randint(0, 23))
        outcomes.append({
            "candidate_id": rng.choice(candidates)["candidate_id"],
            "job_id": rng.choice(jobs)["job_id"],
            "applied_at": applied.isoformat(),
            "shortlisted": rng.choice([0, 0, 0, 1])
        })
    outcomes.sort(key=lambda x: x["applied_at"])
    return candidates, jobs, outcomes

def save_all(output_dir="data/synthetic", seed=42):
    candidates, jobs, outcomes = generate(seed)
    out = Path(output_dir)
    out.mkdir(parents=True, exist_ok=True)
    for name, data in [("candidates.jsonl", candidates), ("jobs.jsonl", jobs), ("outcomes.jsonl", outcomes)]:
        with open(out / name, "w", encoding="utf-8") as f:
            for row in data:
                f.write(json.dumps(row, sort_keys=True) + "\n")

if __name__ == "__main__":
    save_all()
    print("Generated 300 candidates, 60 jobs, 1200 outcomes")