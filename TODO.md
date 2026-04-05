# IntelliHire Project - Implementation TODO

## Approved Plan Summary
- Project: OpenEnv-compatible hiring RL environment.
- UI Change: Use Gradio instead of Streamlit for unique, interactive, HF Space-ready dashboard (custom cards, colors, real-time).
- Structure: All files under `intellihire/` + root inference.py/Dockerfile/etc.
- Tech: Pydantic, FastAPI, Gradio, OpenAI.

✅ **Step 1: Create requirements.txt and install dependencies**  
   - List: fastapi, uvicorn, pydantic, gradio, openai, python-multipart, typer (cli?), python-dotenv.  
   - Run `pip install -r requirements.txt`.

✅ **Step 2: Create core models (`intellihire/models.py`)**  
   - Pydantic: Candidate, Job, Observation, Action, Reward.

⏳ **Step 3: Create tasks and grader (`intellihire/tasks.py`, `intellihire/grader.py`)**  
   - 3 tasks pools.  
   - Reward/compute_reward, task_score.

⏳ **Step 4: Create environment and baseline (`intellihire/environment.py`, `intellihire/baseline_agent.py`)**  
   - IntelliHireEnv: reset/step/state.  
   - Heuristic agent.

⏳ **Step 5: Test core env**  
   - Simple test script or manual runs.

⏳ **Step 6: Create API (`intellihire/api.py`)**  
   - FastAPI with /reset, /step, /state.

⏳ **Step 7: Create Gradio UI (`intellihire/ui.py`)**  
   - Interactive dashboard: task selector, candidate cards, actions, live state.

⏳ **Step 8: Create inference.py (root)**  
   - OpenAI runner, strict logs for all tasks.

⏳ **Step 9: Supporting files**  
   - `intellihire/__init__.py`  
   - Dockerfile  
   - openenv.yaml  
   - README.md

⏳ **Step 10: Full tests**  
   - Run API/UI/inference/Docker.  
   - Validate scores/logs.

⏳ **Step 11: Complete project**
