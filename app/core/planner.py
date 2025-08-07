from utils.io import save_file, log_prompt
from utils.llm import call_llm

def plan_task(prompt: str, task_id: str) -> str:
    """
    Generates a step-by-step plan from the given task prompt.
    """
    print("Planning task...")
    plan_prompt = f"Break down the following task into clear, step-by-step actions:\n\n'{prompt}'"
    log_prompt(task_id, "plan", plan_prompt)
    
    plan = call_llm(plan_prompt)
    save_file(task_id, "plan.txt", plan)

    print("Plan created.")
    return plan
