import gradio as gr
import requests
import json

API_BASE = \"http://localhost:8000\"

def reset(task_id):
    resp = requests.post(f\"{API_BASE}/reset\", json={\"task_id\": task_id})
    if resp.status_code == 200:
        return resp.json()[\"observation\"]
    return {\"error\": resp.text}

def step(action):
    resp = requests.post(f\"{API_BASE}/step\", json={\"action\": action})
    if resp.status_code == 200:
        data = resp.json()
        return data[\"observation\"], data[\"reward\"], data[\"done\"], data[\"info\"]
    return {\"error\": resp.text}, 0, False, {}

def get_state():
    resp = requests.get(f\"{API_BASE}/state\")
    return resp.json() if resp.status_code == 200 else {\"error\": resp.text}

def color_candidate(obs):
    if \"candidate\" not in obs:
        return \"gray\", \"N/A\"
    skills = obs[\"candidate\"][\"skills\"
    exp = obs[\"candidate\"][\"experience\"]
    # Simple color: assume score ~ avg skill len + exp
    score_proxy = len(skills)/5 + min(exp/10,1)
    if score_proxy > 0.7:
        return \"green\", \"Strong\"
    elif score_proxy > 0.4:
        return \"yellow\", \"Moderate\"
    return \"red\", \"Weak\"

with gr.Blocks(title=\"IntelliHire - AI Hiring Dashboard\", theme=gr.themes.Soft()) as demo:
    gr.Markdown(\"# 🧑‍💼 IntelliHire Dashboard\\nAI-Powered Hiring Decisions - OpenEnv\")
    
    with gr.Row():
        with gr.Column(scale=1):
            task_dropdown = gr.Dropdown([\"0 - Easy\", \"1 - Medium\", \"2 - Hard\"], value=\"0 - Easy\", label=\"Select Task\")
            reset_btn = gr.Button(\"Reset Environment\", variant=\"primary\")
        
        with gr.Column(scale=2):
            state_json = gr.JSON(label=\"Current State/Observation\")
    
    with gr.Row():
        candidate_card = gr.HTML(label=\"Candidate Card\")
    
    with gr.Row():
        action_dropdown = gr.Dropdown([\"shortlist\", \"reject\", \"interview\"], label=\"Action\")
        step_btn = gr.Button(\"Take Action\", variant=\"secondary\")
    
    reward_out = gr.Number(label=\"Reward\", precision=2)
    done_out = gr.Checkbox(label=\"Episode Done\")
    score_out = gr.Number(label=\"Task Score\", precision=2)
    
    history_chat = gr.Chatbot(label=\"Decision History\", height=200)
    
    # Events
    task_dropdown.change(lambda v: int(v.split()[0]), task_dropdown, reset_btn.click(lambda t: reset(int(t.split()[0])), task_dropdown, state_json))
    
    reset_btn.click(
        reset,
        inputs=task_dropdown,
        outputs=state_json
    ).then(
        update_card,
        state_json,
        candidate_card
    )
    
    step_btn.click(
        step,
        action_dropdown,
        [state_json, reward_out, done_out, score_out]
    ).then(
        lambda s, r, h: h + [[f\"Action: {action_dropdown.value}\", f\"Reward: {r}, State: {json.dumps(s, indent=2)}\")]],
        [state_json, reward_out, history_chat],
        history_chat
    ).then(
        update_card,
        state_json,
        candidate_card
    )
    
    state_btn = gr.Button(\"Refresh State\")
    state_btn.click(get_state, outputs=state_json)
    
def update_card(obs):
    if \"error\" in obs:
        return gr.HTML(\"<div>Error</div>\")
    
    candidate = obs.get(\"candidate\", {})
    name = candidate.get(\"name\", \"N/A\")
    skills = candidate.get(\"skills\", [])
    exp = candidate.get(\"experience\", 0)
    color, strength = color_candidate(obs)
    
    html = f'''
    <div style=\"border: 2px solid {color}; border-radius: 10px; padding: 20px; background: linear-gradient(135deg, {color}10, white);\">
        <h2 style=\"color: {color};\">{name}</h2>
        <p><strong>Strength:</strong> {strength}</p>
        <p><strong>Experience:</strong> {exp} years</p>
        <div style=\"margin: 10px 0;\">
            <strong>Skills:</strong> <gr.Chips value=\"{skills}\"></gr.Chips>
        </div>
    </div>
    '''
    return html

if __name__ == \"__main__\":
    demo.launch(share=True, server_port=7860)

