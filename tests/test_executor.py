import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import subprocess
import pytest
from app.core.executor import run_code
import os

def test_execution_output(tmp_path):
    if not is_docker_running():
        pytest.skip("Docker not running or not installed")

    # Setup: create dummy task folder and code file
    task_id = "testtask"
    task_dir = tmp_path / "tasks" / task_id
    task_dir.mkdir(parents=True)
    code_path = task_dir / "code.py"
    code_path.write_text("print('hello sandbox')")

    # Override working dir to temporary path
    os.makedirs(f"tasks/{task_id}", exist_ok=True)
    with open(f"tasks/{task_id}/code.py", "w") as f:
        f.write("print('hello sandbox')")

    output = run_code(task_id, "code.py")
    assert "hello sandbox" in output
def is_docker_running():
    try:
        subprocess.run(["docker", "info"], check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        return True
    except subprocess.CalledProcessError:
        return False
    except FileNotFoundError:
        return False