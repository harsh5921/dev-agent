def evaluate_output(output: str, task_id: str) -> str:
    """
    Evaluates the output of the executed code.
    Returns success/failure messages.
    """
    print("Evaluating output...")

    if "error" in output.lower() or "traceback" in output.lower():
        return "❌ Code failed to run. Needs debugging."
    elif output.strip() == "":
        return "⚠️ Code ran but returned no output."
    else:
        return "✅ Code ran successfully and produced output."
