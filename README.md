# Smart Bash Scripter: English to Bash Script, Honest Limits

A small Python sketch: describe a job in plain English, get a model-written Bash script saved to a chosen path, executable by default. A six-pattern safety scan warns about some destructive spellings and asks for confirmation before saving a flagged script. A second command sends an existing script to a model for a plain-English explanation.

Write-up with honest limits: https://muhammadrauf.com/smart-bash-scripter-english-to-bash-script/

## Honest scope

- Credit: separate generate and explain commands, low generation temperature, raw-code prompt, bash fence stripping, LF normalisation, safety scan before saving with line numbers, confirmation gate, chmod can be switched off, missing key fails.
- Six regex patterns are not a safety linter. Verified no warning for recursive deletion with reversed flags, long options or capital R, find with delete, shred, truncate, NVMe device writes, download piped to a shell, shutdown, kill all, fork bomb, filesystem wipe tools, or a variable holding the command name. A quoted echo sentence mentioning a dangerous spelling false-alarms, verified. Comment lines are skipped.
- The reply is saved, not verified. No Bash syntax check, ShellCheck, strict mode requirement, quoting review or test run. Verified accepted: no-shebang reply, empty reply, prose around a fence, sh fence leaving sh as the first line, lone carriage return surviving. Reply cap 1500 tokens, finish reason unchecked, so truncation can save mid-script.
- Saving edges, static trace: existing output file overwritten with no confirmation or backup, parent folders not created, no extension or system-location guard, owner execute bit only, declining a dangerous script exits with success status.
- Explain mode sends the whole script to a third party model with no line numbers, size limit, redaction or preview. No safety scan or ShellCheck in explain mode. Reply cap 1000 tokens, truncation unchecked. Script comments are unfenced model input. Binary or non-UTF-8 files crash on decode, static trace.
- Licence file was empty although the README claimed MIT. The ignore file had a leading space before the environment filename, so it was not actually ignored, fixed in this cleanup. Client construction sits outside the provider error guard in both model paths.

## Installation

```bash
git clone https://github.com/muhammadrauf786/Smart-Bash-Scripter.git
cd Smart-Bash-Scripter
pip install -r requirements.txt
python -m src generate "backup my documents folder" --output backup.sh
```

Read every generated line, lint it, and test on invented files before running it for real. Nothing here installs or schedules a cron job.

## Testing

Checked 28 December 2026. All seven Python files compile. Direct safety execution verified warnings and the bypass list above. Stubbed generator and explainer execution verified fence handling, empty and no-shebang replies, line endings and whole-script sending with no line numbers. Existing test suite not run, click, pytest, model library and dotenv not installed. No live model call, no generated script executed.

## Build order

1. Bash syntax check plus ShellCheck before saving, findings shown, errors block or warn.
2. Parser-aware safety checks for deletion, overwrite, device writes, permission loosening, download execution, shutdown and process killing in all common spellings.
3. Reply validation: shebang, non-empty, fence variants, prose handling, truncation check.
4. Safe habits required and verified: strict mode, quoted expansions, guarded destructive variables, dry-run support.
5. Output protection: no silent overwrite, parent checked before the model call, temporary write then rename, explicit permissions, distinct exit codes.
6. Throwaway-folder test run before calling a script functional.
7. Grounded explain mode: line numbers, local inventory, safety scan, redaction, size limits, send preview.
8. Tests for flag order, long options, find delete, false positives, fence variants, empty replies, overwrite refusal and exit codes.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Keep honest limits explicit in any change.

## License

MIT, see [LICENSE](LICENSE).
