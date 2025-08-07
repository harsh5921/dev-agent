import re

def sanitize_user_code(code: str) -> list:
    """Detect dangerous patterns in user code."""
    patterns = {
        r"\bos\.remove\b": "os.remove",
        r"\bos\.rmdir\b": "os.rmdir",
        r"\bshutil\.rmtree\b": "shutil.rmtree",
        r"\bsubprocess\b": "subprocess",
        r"\beval\b": "eval",
        r"\bexec\b": "exec",
        r"open\([\"']\/": "absolute file open",
        r"\brm\s+-rf\b": "rm -rf",
        r"\bimport\s+socket\b": "import socket",
        r"\bimport\s+ftplib\b": "import ftplib",
        r"\bimport\s+telnetlib\b": "import telnetlib",
        r"\bsys\.exit\b": "sys.exit",
        r"\bkill\b": "kill command",
        r"\bsignal\b": "signal usage",
        r"\bimport\s+threading\b": "threading import",
        r"\.kill\(\)": "kill() method",
        r"\.terminate\(\)": "terminate() method"
    }
    return [desc for pattern, desc in patterns.items() if re.search(pattern, code)]
