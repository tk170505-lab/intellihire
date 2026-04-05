import random
import json
from typing import Dict, Any, Tuple, Optional
from .models import Observation, Action, Reward, Job, Candidate
from .tasks import generate_candidates
from .grader import compute_reward, task_score

class IntelliHireEnv:
    """OpenEnv-compatible hiring RL environment."""

    def __init__(self):
        self.job = Job(
            role="Senior Software Engineer",
            required_skills=["Python", "FastAPI", "Docker", "ML"],
            min_experience=5.0,
            difficulty=1.2
        )

        self.candidates: list[Candidate] = []
        self.current_idx = 0
        self.history = []
        self.task_id = 0
        self.done = False
    
    def reset(self, task_id: int = 0) -> Dict[str, Any]:
        """Reset environment for task. Returns observation."""
        self.task_id = task_id
        self.candidates = generate_candidates(task_id)

        random.shuffle(self.candidates)
        self.current_idx = 0
        self.history = []
        self.done = False
        return self._get_observation()
    
    def step(self, action: str) -> Tuple[Dict[str, Any], float, bool, Dict[str, Any]]:
        """Step: take action, return obs, reward, done, info."""
        if self.done:
            return self._get_observation(), 0.0, True, {}

        
        candidate = self.candidates[self.current_idx]
        act = Action(action)
        reward_val = compute_reward(act, candidate, self.job)
        
        self.history.append({
            "step": self.current_idx,
            "candidate": candidate.visible_dict(),
            "action": action,
            "reward": reward_val
        })

        
        self.current_idx += 1
        self.done = self.current_idx >= len(self.candidates)
        
        obs = self._get_observation()
        info = {
            "task_score": task_score(self.history, self.task_id) if self.done else 0.0
        }

        
        return obs, reward_val, self.done, info
    
    def state(self) -> Dict[str, Any]:
        """Current state/observation."""
        return self._get_observation()

    
    def _get_observation(self) -> Dict[str, Any]:
        if self.current_idx >= len(self.candidates):
            return {"message": "Episode complete"}

        
        candidate = self.candidates[self.current_idx]
        obs = Observation(
            job=self.job,
            candidate=candidate.visible_dict(),
            step_count=self.current_idx + 1,
            history=self.history,
            task_id=self.task_id
        )
        # JSON-serializable dict
        return obs.model_dump()
    
    def get_episode_score(self) -> float:
        """Final task score."""
        return task_score(self.history, self.task_id)


