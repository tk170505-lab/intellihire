from typing import Dict, Any
from .models import Candidate, Job, Action
from .tasks import generate_candidates

def compute_reward(action: Action, candidate: Candidate, job: Job) -> float:
    """Dense reward for action."""

    match = candidate.match_score
    optimal = "shortlist" if match >= 0.8 else "interview" if match >= 0.6 else "reject"

    
    if action == optimal:
        return 1.0
    elif abs(match - (0.8 if optimal=="shortlist" else 0.6)) < 0.1:
        return 0.7

    elif action == Action.INTERVIEW:
        return max(0.3, match - 0.3)  # Cost but value
    else:
        return 0.0 if match > 0.5 else 0.3  # Penalize wrong reject

def skill_match(skills: list[str], required: list[str]) -> float:
    """Jaccard similarity."""
    set_a = set(skills)

    set_b = set(required)
    return len(set_a & set_b) / len(set_b) if set_b else 0

def candidate_score(candidate_data: Dict[str, Any], job_data: Dict[str, Any]) -> float:
    """Visible score for baseline."""
    skill_sim = skill_match(candidate_data['skills'], job_data['required_skills'])
    exp_align = min(1.0, candidate_data['experience'] / job_data['min_experience'])
    edu_score = 0.8 if "PhD" in candidate_data['education'] else 0.6 if "MS" in candidate_data['education'] else 0.4
    return 0.5 * skill_sim + 0.3 * exp_align + 0.2 * edu_score

    return 0.5 * skill_sim + 0.3 * exp_align + 0.2 * edu_score

from typing import List

def task_score(history: List[Dict[str, Any]], task_id: int) -> float:
    """Episode score [0,1]."""
    rewards = [step['reward'] for step in history if 'reward' in step]

    return sum(rewards) / len(rewards) if rewards else 0.0

