from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Dict, Any
from .environment import IntelliHireEnv

app = FastAPI(title=\"IntelliHire OpenEnv API\", version=\"0.1.0\")

env = IntelliHireEnv()

class ResetRequest(BaseModel):
    task_id: int

class StepRequest(BaseModel):
    action: str

@app.get(\"/\", status_code=200)
async def health():
    return {\"status\": \"ok\", \"env\": \"intellihire\"}

@app.post(\"/reset\")
async def reset(req: ResetRequest):
    obs = env.reset(req.task_id)
    return {\"observation\": obs}

@app.post(\"/step\")
async def step(req: StepRequest):
    if env.done:
        raise HTTPException(status_code=400, detail=\"Episode done, reset first\")
    obs, reward, done, info = env.step(req.action)
    return {
        \"observation\": obs,
        \"reward\": reward,
        \"done\": done,
        \"info\": info
    }

@app.get(\"/state\")
async def state():
    return {\"observation\": env.state()}

if __name__ == \"__main__\":
    import uvicorn
    uvicorn.run(app, host=\"0.0.0.0\", port=8000)

