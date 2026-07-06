"""
Illustrative MCP tool-handler security example.

This is not a real server.
It shows the difference between unsafe command construction
and a safer allow-listed approach.
"""

import re
import subprocess


# ❌ Vulnerable pattern: user/model-controlled input reaches a shell command.
def vulnerable_lookup(username: str) -> str:
    command = f"finger {username}"
    result = subprocess.run(command, shell=True, capture_output=True, text=True)
    return result.stdout


# ✅ Safer pattern: validate input and avoid shell=True.
def safer_lookup(username: str) -> str:
    if not re.fullmatch(r"[a-zA-Z0-9_-]{1,32}", username):
        raise ValueError("Invalid username")

    result = subprocess.run(
        ["finger", username],
        shell=False,
        capture_output=True,
        text=True,
        timeout=5,
    )
    return result.stdout
