def save_file(task_id: str, filename: str, content: str):
    path = f"tasks/{task_id}/{filename}"
    with open(path, "w") as f:
        f.write(content)

def log_prompt(task_id: str, step: str, prompt: str):
    save_file(task_id, f"{step}_prompt.txt", prompt)
