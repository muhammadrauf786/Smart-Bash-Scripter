"""
Day 014 - Smart Bash Scripter
src/__main__.py

CLI entry point using click.
"""

import sys
import stat
from pathlib import Path

import click

from .script_generator import generate_bash_script
from .safety_checker import check_safety
from .explainer import explain_script

@click.group()
def cli():
    """Smart Bash Scripter - Generate and understand bash scripts using AI."""
    pass

@cli.command()
@click.argument("prompt")
@click.option("--output", "-o", type=click.Path(), required=True, help="Path to save the generated script.")
@click.option("--chmod/--no-chmod", default=True, help="Automatically make the script executable (chmod +x).")
def generate(prompt, output, chmod):
    """Generates a Bash script from a natural language prompt."""
    click.echo(f"🤖 Generating bash script for: '{prompt}'...")
    script_content = generate_bash_script(prompt)
    
    warnings = check_safety(script_content)
    if warnings:
        click.secho("\n⚠️ DANGEROUS COMMANDS DETECTED ⚠️", fg="red", bold=True)
        for warn in warnings:
            click.secho(f"  - {warn}", fg="red")
            
        if not click.confirm("\nDo you still want to save this potentially destructive script?"):
            click.echo("Aborted.")
            sys.exit(0)
            
    out_path = Path(output)
    try:
        out_path.write_text(script_content, encoding="utf-8")
        click.secho(f"\n✅ Script saved to {out_path}", fg="green")
        
        if chmod:
            # Make executable
            out_path.chmod(out_path.stat().st_mode | stat.S_IEXEC)
            click.echo("🔧 Applied execute permissions (chmod +x).")
            
    except Exception as e:
        click.secho(f"❌ Failed to save script: {e}", fg="red")
        sys.exit(1)

@cli.command()
@click.argument("script_file", type=click.Path(exists=True))
def explain(script_file):
    """Explains an existing bash script line-by-line."""
    path = Path(script_file)
    content = path.read_text(encoding="utf-8")
    
    click.echo(f"🤖 Analyzing {path.name}...")
    explanation = explain_script(content)
    
    click.echo("\n" + "="*50)
    click.echo(click.style("📜 SCRIPT EXPLANATION", bold=True, fg="cyan"))
    click.echo("="*50)
    click.echo(explanation)
    click.echo("="*50 + "\n")

if __name__ == "__main__":
    cli()
