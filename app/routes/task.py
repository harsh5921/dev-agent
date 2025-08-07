from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
import uuid, os
import logging

from core.planner import plan_task
from core.codegen import generate_code
from core.executor import run_code
from core.evaluator import evaluate_output
from utils.io import log_prompt, save_file
from utils.llm import call_llm

logger = logging.getLogger("uvicorn.error")

router = APIRouter()

class TaskRequest(BaseModel):
    prompt: str

@router.post("/run-task")
def handle_task(req: TaskRequest):
    prompt = req.prompt
    task_id = str(uuid.uuid4())

    try:
        os.makedirs(f"tasks/{task_id}", exist_ok=True)

        # Step 1: Plan
        plan = plan_task(prompt, task_id)

        # Step 2: Code
        code, flagged = generate_code(prompt, plan, task_id)
        if flagged:
            return {"flagged": f"Code contains potentially unsafe instructions: {flagged}"}

        # Step 3: Run
        output = run_code(task_id, "code.py")

        # Step 4: Evaluate
        evaluation = evaluate_output(output, task_id)

        # Step 5: Retry loop if failed
        retries, bug_explanation = 0, None
        MAX_RETRIES = 3
        seen_errors = set()

        while "❌" in evaluation or "Traceback" in output:
            if retries >= MAX_RETRIES or output.strip() in seen_errors:
                evaluation += "\n⛔ Retry stopped."
                break
            seen_errors.add(output.strip())
            retries += 1

            fix_prompt = (
                f"You generated the following Python code that failed:\n\n{code}\n\nError Output:\n{output}\n\n"
                "Fix the code without changing the core logic. No reasoning, no explanation. Just code."
            )
            log_prompt(task_id, f"fix_attempt_{retries}", fix_prompt)
            fixed_code = call_llm(fix_prompt)
            cleaned_code = fixed_code.strip().removeprefix("```python").removesuffix("```")

            save_file(task_id, f"code_fixed_r{retries}.py", cleaned_code)

            # Explanation
            explanation_prompt = f"Explain this error:\n\n{output}"
            bug_explanation = call_llm(explanation_prompt)
            save_file(task_id, "bug_explanation.txt", bug_explanation)

            # Re-run
            output = run_code(task_id, f"code_fixed_r{retries}.py")
            evaluation = evaluate_output(output, task_id)
            code = cleaned_code


        return {
            "task_id": task_id,
            "task": prompt,
            "plan": plan,
            "code": code,
            "output": output,
            "evaluation": evaluation,
            "bug_explanation": bug_explanation,
            "flagged": flagged
        }

    except Exception as e:
        logger.exception(f"Task {task_id} failed: {e}")
        raise HTTPException(status_code=500, detail=str(e))
