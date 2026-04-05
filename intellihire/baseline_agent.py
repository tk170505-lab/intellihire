from typing import Dict, Any
from .models import Action, Observation
from .grader import candidate_score
from .environment import IntelliHireEnv  # For job, but use obs.job

def decide(obs: Dict[str, Any]) -> str:
    """Heuristic baseline agent."""

    # Reconstruct candidate visible
    candidate_visible = obs["candidate"]

    # Temp Candidate (match_score not used for decision)
    temp_candidate = type("TempCandidate", (), candidate_visible)()

    
    score = candidate_score(candidate_visible, obs["job"])

    if score >= 0.8:
        return Action.SHORTLIST

    elif score >= 0.6:
        return Action.INTERVIEW
    else:
        return Action.REJECT

def run_baseline(env: IntelliHireEnv, task_id: int) -> float:
    """Run full episode."""
    obs = env.reset(task_id)

    done = False
    while not done:
        action = decide(obs)
        obs, reward, done, info = env.step(action)
    return env.get_episode_score()

