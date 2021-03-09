"""
Day 014 - Smart Bash Scripter
src/explainer.py

Uses OpenAI to explain an existing Bash script.
"""

import os
import sys
import openai
from dotenv import load_dotenv

load_dotenv()

def explain_script(script_content: str) -> str:
    """Provides a line-by-line explanation of a bash script."""
    key = os.getenv("OPENAI_API_KEY")
    if not key:
        print("Error: OPENAI_API_KEY not set.")
        sys.exit(1)
        
    client = openai.OpenAI(api_key=key)
    
    system_prompt = (
        "You are an expert Linux Systems Administrator teaching a beginner. "
        "Read the provided bash script and explain what it does in clear, simple terms. "
        "Break down complex commands or flags."
    )
    
    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": f"Please explain this script:\n\n{script_content}"}
            ],
            temperature=0.3,
            max_tokens=1000
        )
        return response.choices[0].message.content.strip()
    except Exception as e:
        print(f"Error calling OpenAI API: {e}")
        sys.exit(1)
