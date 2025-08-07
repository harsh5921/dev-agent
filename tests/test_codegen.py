import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
import pytest
from app.core.codegen import sanitize_user_code

def test_safe_code():
    code = "print('Hello, world!')"
    flagged = sanitize_user_code(code)
    assert flagged == []

def test_dangerous_code_eval():
    code = "eval('2 + 2')"
    flagged = sanitize_user_code(code)
    assert "eval" in flagged

def test_multiple_dangerous_keywords():
    code = "import os\nos.remove('file.txt')\neval('3 + 3')"
    flagged = sanitize_user_code(code)
    assert "os.remove" in flagged
    assert "eval" in flagged



