# Product Requirements Document (PRD)

**Project Title:** Day 014 - Smart Bash Scripter
**Category:** Python - AI-Assisted OS & File Automation
**Target Audience:** Linux Admins, Developers, Automation Engineers.

## 1. Executive Summary & Objective
The "Smart Bash Scripter" is a CLI tool that takes a natural language request (e.g., "write a bash script to backup my documents folder to an external drive every day at 3 AM using cron") and returns a fully functional, commented, and executable `.sh` file. It aims to bridge the gap for users who aren't fluent in Bash syntax.

## 2. Core Features & Capabilities
- **AI Bash Generation:** Uses OpenAI API to generate strict, syntactically correct Bash scripts.
- **Auto-Chmod:** Optionally runs `chmod +x` on the generated file to make it immediately executable.
- **Explanation Mode:** Can explain an *existing* Bash script line-by-line if provided a file path instead of a prompt.
- **Safety Linting:** Uses basic string matching to warn users if the generated script contains highly destructive commands (like `rm -rf /`).

## 3. Technical Specifications & Architecture
- **Language:** Python 3.9+
- **Paradigm:** Functional programming focused on subprocess and file I/O.
- **Argument Parsing:** `click`.
- **Dependencies:** `python-dotenv`, `openai`, `click`.

### 3.1 Required Directory Structure
```text
Day_014_Smart_Bash_Scripter/
├── Day_014_Smart_Bash_Scripter_PRD.md
├── README.md
├── requirements.txt
├── .gitignore
├── LICENSE
├── src/
│   ├── __init__.py
│   ├── script_generator.py
│   ├── explainer.py
│   └── safety_checker.py
└── tests/
    ├── __init__.py
    └── test_safety.py
```

## 4. Organic Git & Anti-Bot Strategy
- **README Style:** "Hacker/Terminal" style. Direct, concise, command-line focused.
- **Commit Strategy (Backdating Script):**
  - **Commit 1:** Message: `Project init: Bash Scripter`.
  - **Commit 2:** Message: `Add LLM prompt engineering for bash syntax`.
  - **Commit 3:** Message: `Add chmod auto-execution and safety linter`.

## 5. Security & Edge Cases
- **Destructive Commands:** The AI might hallucinate a dangerous command. The `safety_checker.py` must pause execution and ask for manual `y/N` confirmation if it detects `rm`, `mkfs`, or `dd`.
- **Platform Specifics:** The script should append `#!/bin/bash` automatically and ensure LF line endings, even if run on a Windows machine.
