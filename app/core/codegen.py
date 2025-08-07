from utils.llm import call_llm
from utils.io import save_file
from utils.security import sanitize_user_code

def generate_code(prompt: str, plan: str, task_id: str) -> tuple[str, list]:
    """
    Generates Python code based on the given plan and prompt.
    Also checks for potentially dangerous code.
    """
    print("Generating code...")
    code_prompt = f"""Given the task:\n'{prompt}'\nAnd this plan:\n{plan}\n\nWrite the complete Python code.
No explanation, no comments.

If the code includes any manual input (like input() or getpass()), raise an error and suggest automated alternatives.
"""
    code = call_llm(code_prompt)

    new_code = code.strip().removeprefix("```python").removesuffix("```")
    flagged = sanitize_user_code(new_code)
    
    save_file(task_id, "code.py", new_code)
    print("Code generated.")
    return new_code, flagged

def generate_tests(prompt: str, code: str, task_id: str) -> str:
    """
    Generates basic pytest-style tests for the generated code.
    """
    print("Generating tests...")
    test_prompt = f"Given this code:\n\n{code}\n\nWrite minimal pytest-style unit tests to validate its correctness."
    tests = call_llm(test_prompt)
    
    save_file(task_id, "test_code.py", tests)
    print("Tests generated.")
    return tests
