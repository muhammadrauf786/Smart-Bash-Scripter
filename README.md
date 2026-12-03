# Smart Bash Scripter

Describe what you want in plain English — get a working Bash script.

## What it does

- Takes a natural language request (e.g. "write a bash script to backup my documents folder to an external drive every day at 3 AM using cron") and returns a fully functional, commented, executable `.sh` file
- Bridges the gap for users who are not fluent in Bash syntax

## Features

- **AI Bash generation:** Uses the OpenAI API to generate strict, syntactically correct Bash scripts
- **Auto-chmod:** Optionally runs `chmod +x` on the generated file so it is immediately executable
- **Explanation mode:** Explain an *existing* Bash script line-by-line when given a file path instead of a prompt
- **Safety linting:** Warns if the generated script contains highly destructive commands (like `rm -rf /`)

## Tech Stack

- Python 3.9+
- `click` for the command-line interface
- `python-dotenv`, `openai`

## Usage

1. Install dependencies: `pip install -r requirements.txt`
2. Add your OpenAI API key to a `.env` file
3. Run the tool with your request in quotes — the script is generated and saved as a `.sh` file

## License

MIT — see the LICENSE file.
