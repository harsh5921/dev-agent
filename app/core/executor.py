import subprocess
import os
from utils.io import save_file
import platform
import platform
import shutil

def prepare_sandbox(task_id: str, filename: str) -> str:
    sandbox_dir = os.path.abspath(f"sandbox/{task_id}")
    os.makedirs(sandbox_dir, exist_ok=True)

    src_path = os.path.abspath(f"tasks/{task_id}/{filename}")
    dst_path = os.path.join(sandbox_dir, filename)
    shutil.copyfile(src_path, dst_path)

    return sandbox_dir

def run_code(task_id: str, filename: str) -> str:
    print("running code start")

    sandbox_dir = prepare_sandbox(task_id, filename)

    # Determine Docker mount path
    if platform.system() == "Linux":
        docker_mount_path = f"{sandbox_dir}:/usr/src/app:ro"
    else:
        docker_mount_path = f"{sandbox_dir.replace(os.sep, '/')}:/usr/src/app:ro"

    docker_cmd = [
        "docker", "run", "--rm",
        "--network", "none",         # no internet
        "--memory", "256m",          # memory limit
        "--cpus", "0.5",             # CPU limit
        "--pids-limit", "50",              # limit max processes
        "--security-opt", "no-new-privileges", # prevent privilege escalation
        "-v", docker_mount_path,     # mount code directory (readonly)
        "-w", "/usr/src/app",
        "python:3.10", "python", filename
    ]

    result = subprocess.run(docker_cmd, capture_output=True, text=True,timeout=10)
    output = result.stdout + result.stderr

    # Detect likely input() error
    if "EOFError" in output or "input" in output.lower() or "stdin" in output.lower():
        explanation = (
            "\n\n⚠️ The code seems to request user input using `input()`, "
            "but interactive input is not supported in this environment. "
            "Please modify your code to provide values programmatically."
        )
        output += explanation

    save_file(task_id, "output_docker.txt", output)
    print(output)
    print("running code end")

    return output


def run_tests(task_id):
    print("running tests start")

    task_dir = os.path.abspath(f"tasks/{task_id}")
    test_filename = "test_code.py"

    # Use Linux-style path inside Docker
    if platform.system() == "Linux":
        docker_mount_path = f"{task_dir}:/usr/src/app"
    else:
        docker_mount_path = f"{task_dir.replace(os.sep, '/')}:/usr/src/app"

    docker_cmd = [
        "docker", "run", "--rm",
        "-v", docker_mount_path,
        "-w", "/usr/src/app",
        "python:3.10",
        "pytest", test_filename
    ]

    print(f"[RUNNING TESTS] Docker command: {' '.join(docker_cmd)}")

    result = subprocess.run(docker_cmd, capture_output=True, text=True)
    output = result.stdout + result.stderr

    save_file(task_id, "test_output.txt", output)

    print("running tests end")
    return output
