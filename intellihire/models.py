from enum import Enum
from typing import List, Optional, Dict, Any
from pydantic import BaseModel, Field, ConfigDict
from dataclasses import dataclass

class Action(str, Enum):
    """Available actions in the hiring environment."""
    SHORTLIST = "shortlist"
    REJECT = "reject"
    INTERVIEW = "interview"

@dataclass
class Candidate:
    """Candidate profile with hidden match_score."""
    name: str
    skills: List[str]
    experience: float
    education: str
    match_score: float

    
    def visible_dict(self) -> Dict[str, Any]:
        """Visible info to agent (hide match_score)."""
        return {
            "name": self.name,
            "skills": self.skills,
            "experience": self.experience,
            "education": self.education
        }

class Job(BaseModel):
    """Job requirements."""
    model_config = ConfigDict(json_encoders={set: list})
    
    role: str
    required_skills: List[str]
    min_experience: float = Field(default=0, ge=0)
    difficulty: float = Field(default=1.0, ge=0.5, le=2.0)  # Multiplier

class Observation(BaseModel):
    """Environment observation/state."""
    job: Job
    candidate: Dict[str, Any]  # Visible candidate info
    step_count: int
    history: List[Dict[str, Any]] = []  # Past actions/rewards
    task_id: int

    model_config = ConfigDict(arbitrary_types_allowed=True, json_encoders={set: list})

class Reward(BaseModel):
    """Step reward."""
    value: float = Field(..., ge=-1.0, le=1.0)
    explanation: Optional[str] = None

class EpisodeInfo(BaseModel):
    """Episode end info."""
    score: float
    steps: int
    success: bool

