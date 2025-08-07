import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from app.core.evaluator import evaluate_output

def test_success_output():
    output = "Hello from user code"
    assert evaluate_output(output, "123") == "✅ Code ran successfully and produced output."

def test_failure_output():
    output = "Traceback (most recent call last):\n..."
    assert "❌" in evaluate_output(output, "123")

def test_empty_output():
    assert "⚠️" in evaluate_output("   ", "123")

