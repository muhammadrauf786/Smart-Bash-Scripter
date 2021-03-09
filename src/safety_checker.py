"""
Day 014 - Smart Bash Scripter
src/safety_checker.py

Lints generated bash scripts for potentially dangerous commands.
"""

import re
from typing import List

DANGEROUS_COMMANDS = [
    r"\brm\s+-r",
    r"\bmkfs\b",
    r"\bdd\b",
    r">\s*/dev/sd[a-z]",
    r"\bchmod\s+-R\s+777",
    r"\bmv\s+.* /dev/null",
]

def check_safety(script_content: str) -> List[str]:
    """
    Checks if a script contains dangerous commands.
    Returns a list of warnings. Empty list means it's generally safe.
    """
    warnings = []
    lines = script_content.splitlines()
    
    for i, line in enumerate(lines, 1):
        if line.strip().startswith("#"):
            continue
            
        for pattern in DANGEROUS_COMMANDS:
            if re.search(pattern, line):
                warnings.append(f"Line {i}: Contains potentially dangerous command pattern '{pattern}'. (Found: {line.strip()})")
                
    return warnings
