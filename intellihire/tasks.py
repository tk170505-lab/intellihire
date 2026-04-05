from typing import List
from .models import Candidate, Job

def generate_candidates(task_id: int) -> List[Candidate]:
    """Generate candidate pool for task."""

    job_example = Job(
        role="Senior Software Engineer",
        required_skills=["Python", "FastAPI", "Docker", "ML"],
        min_experience=5.0,
        difficulty=1.2
    )

    
    candidates = []
    
    if task_id == 0:  # Easy
        # 5 good, 5 bad
        good_names = ["Alice", "Bob", "Charlie", "Diana", "Eve"]
        bad_names = ["Frank", "Grace", "Henry", "Ivy", "Jack"]
        for name in good_names:
            candidates.append(Candidate(
                name=name,
                skills=["Python", "FastAPI", "Docker", "ML", "RL"],
                experience=7.0,
                education="PhD CS",
                match_score=0.9
            ))

        for name in bad_names:
            candidates.append(Candidate(
                name=name,
                skills=["Java", "Spring"],
                experience=2.0,
                education="High School",
                match_score=0.2
            ))

    
    elif task_id == 1:  # Medium - similar
        names = ["Alex", "Blake", "Casey", "Drew", "Eli" , "Fiona", "Gabe", "Harper", "Jordan", "Kelly"]
        scores = [0.75, 0.72, 0.68, 0.82, 0.65, 0.78, 0.71, 0.84, 0.69, 0.76]
        for i, name in enumerate(names):
            skills = job_example.required_skills.copy()
            if scores[i] < 0.7:
                skills.pop(-1)  # Missing one
            candidates.append(Candidate(
                name=name,
                skills=skills,
                experience=4.5 + (scores[i]-0.65)*2,
                education="MS CS",
                match_score=scores[i]
            ))

    
    elif task_id == 2:  # Hard - noisy/tradeoffs
        names = ["Logan", "Morgan", "Riley", "Taylor", "Quinn", "River", "Sage", "Tyler", "Upton", "Vera"]
        for i, name in enumerate(names):
            skills_overlap = 0.6 + (i%3-1)*0.2
            exp_trade = 8 - i*0.5
            score = min(1.0, 0.5*skills_overlap + 0.3*(exp_trade/job_example.min_experience) + 0.2*(0.8 + (i%2)*0.2))
            skills_len = int(len(job_example.required_skills) * skills_overlap)
            skills = job_example.required_skills[:skills_len] + ["Bonus" if i%2 else "Irrelevant"]
            edu = "PhD" if i<5 else "BS"
            candidates.append(Candidate(
                name=name,
                skills=skills,
                experience=max(0, exp_trade + (0.5-i*0.1)),
                education=edu,
                match_score=score
            ))

    
    return candidates[:10]  # Fixed 10 per task

