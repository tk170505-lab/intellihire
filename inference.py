import os
import json
from dotenv import load_dotenv
from openai import OpenAI
from intellihire.environment import IntelliHireEnv

load_dotenv()

MODEL = os.getenv(\"MODEL_NAME\", \"gpt-4o-mini\")
API_BASE_URL = os.getenv(\"API_BASE_URL\", \"https://api.openai.com/v1\")
API_KEY = os.getenv(\"OPENAI_API_KEY\", \"\")  # or HF_TOKEN for HF

client = OpenAI(base_url=API_BASE_URL, api_key=API_KEY)

print(f\"Running IntelliHire inference with model: {MODEL}\")

for task_id in range(3):
    print(f\"[START] task={task_id} env=intellihire model={MODEL}\")
    
    env = IntelliHireEnv()
    obs = env.reset(task_id)
    step_n = 0
    rewards = []
    
    try:
        while not env.done:
            # LLM prompt
            prompt = f\"\"\"Hiring decision for job: {json.dumps(obs['job'], indent=2)}
Current candidate: {json.dumps(obs['candidate'], indent=2)}
Experience: {obs['candidate']['experience']} years
Skills match job requirements?
History: {len(obs['history'])} steps
Task {obs['task_id']}

Respond ONLY with one word: shortlist, reject, or interview.\"\"\"
            
            resp = client.chat.completions.create(
                model=MODEL,
                messages=[{\"role\": \"user\", \"content\": prompt}],
                temperature=0.1
            )
            
            action_str = resp.choices[0].message.content.strip().lower()
            action = \"shortlist\" if \"shortlist\" in action_str else \"reject\" if \"reject\" in action_str else \"interview\"
            
            obs, rew, done, info = env.step(action)
            rewards.append(rew)
            error = None
            print(f\"[STEP] step={step_n+1} action={action} reward={rew:.2f} done={done} error={error}\")
            step_n += 1
        
        score = env.get_episode_score()
        success = score > 0.5
        rewards_str = [f\"{r:.2f}\" for r in rewards]
        print(f\"[END] success={success} steps={step_n} score={score:.2f} rewards={rewards_str}\")
    
    except Exception as e:
        error = str(e)
        print(f\"[END] success=false steps={step_n} score=0.00 rewards={ [f'{r:.2f}' for r in rewards] }\")

print(\"Inference complete for all tasks.\")

