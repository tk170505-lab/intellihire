from intellihire.environment import IntelliHireEnv
from intellihire.baseline_agent import run_baseline

# Test core env + baseline
env = IntelliHireEnv()

print("=== IntelliHire Tests ===")

for task_id in range(3):
    score = run_baseline(env, task_id)
    print(f"Task {task_id} (Easy/Med/Hard): score = {score:.3f}")

print("Tests complete. Expected: Easy>0.85, Med~0.75, Hard~0.65")


