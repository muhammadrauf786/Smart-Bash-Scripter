"""
Day 014 - Smart Bash Scripter
src/script_generator.py

Uses OpenAI to generate a Bash script from a natural language prompt.
"""

import os
import sys
import openai
from dotenv import load_dotenv

load_dotenv()

def generate_bash_script(prompt: str) -> str:
    """Sends the prompt to OpenAI and expects a raw bash script back."""
    key = os.getenv("OPENAI_API_KEY")
    if not key:
        print("Error: OPENAI_API_KEY not set.")
        sys.exit(1)
        
    client = openai.OpenAI(api_key=key)
    
    system_prompt = (
        "You are an expert Linux Systems Administrator. Write a bash script based on the user's request.\n"
        "Rules:\n"
        "1. Start the script with #!/bin/bash\n"
        "2. Add comments explaining complex parts.\n"
        "3. Output ONLY the raw bash script code, no markdown blocks or explanation text."
    )
    
    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": prompt}
            ],
            temperature=0.1,
            max_tokens=1500
        )
        script = response.choices[0].message.content.strip()
        
        # Strip markdown if the AI ignored rule 3
        if script.startswith("```bash"):
            script = script[7:]
        if script.startswith("```"):
            script = script[3:]
        if script.endswith("```"):
            script = script[:-3]
            
        # Enforce LF line endings
        script = script.replace("\r\n", "\n")
        
        return script.strip()
    except Exception as e:
        print(f"Error calling OpenAI API: {e}")
        sys.exit(1)
