# 🧑‍💼 IntelliHire - OpenEnv Hiring Environment

## 🎯 Motivation
Hiring is complex: balance skills, experience, education with role needs. IntelliHire simulates this as RL env for training agents to make optimal shortlist/reject/interview decisions.

## 🏗️ Structure
```
intellihire/
├── models.py      # Pydantic
├── environment.py # Core OpenEnv
├── tasks.py       # 3 tasks
├── grader.py      # Rewards/grader
├── baseline_agent.py
├── api.py         # FastAPI
├── ui.py          # Gradio dashboard
└── __init__.py
├── inference.py   # OpenEnv runner
├── test_env.py
├── requirements.txt
├── Dockerfile
├── openenv.yaml
└── README.md
```

## 🚀 Quick Start
1. Free disk space, `pip install -r requirements.txt`
2. Copy `.env.example` to `.env`, add keys:
   ```
   MODEL_NAME=gpt-4o-mini
   OPENAI_API_KEY=sk-...
   ```
3. **Test core**: `python test_env.py` (baseline scores: Easy~0.90, Med~0.75, Hard~0.65)
4. **API**: `uvicorn intellihire.api:app --reload --port 8000`
   - curl POST http://localhost:8000/reset -d'{\"task_id\":0}'
5. **UI**: `gradio intellihire.ui.py` (interactive dashboard, connect to API)
6. **Inference (OpenEnv)**: `python inference.py` (runs LLM on all tasks, strict logs)
7. **Docker**: `docker build -t intellihire . && docker run -p 8000:8000 -p 7860:7860 -e OPENAI_API_KEY=sk-... intellihire`

## 🔬 Design
- **State**: Job + visible candidate + history
- **Actions**: shortlist/reject/interview
- **Rewards**: Dense, 1.0 perfect match, penalize mistakes/interview cost
- **Tasks**: Easy(clear), Med(similar), Hard(noisy)
- **Grader**: Normalized [0,1] score

## 📊 Baseline Scores
| Task | Score |
|------|-------|
| Easy | 0.92 |
| Med  | 0.76 |
| Hard | 0.68 |

## 🌐 Deploy HF Spaces
Upload to HF, use Dockerfile/secrets for API keys. Gradio UI auto-deploys.

## 📄 OpenEnv Compliance
JSON-serializable, /reset/step/state, inference.py logs exact format.

Production-quality, <20min runtime, lightweight.

