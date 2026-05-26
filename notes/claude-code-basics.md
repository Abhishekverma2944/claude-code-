# Claude Code Basics — My Learning Notes

## What Claude Code is

Claude Code is Anthropic's official CLI tool. It lets Claude read, write, and edit files in your project, run commands, and help you build software directly from your terminal.

## Useful commands to try

| Command | What it does |
|---------|--------------|
| `/help` | Show built-in help |
| `/clear` | Clear the current conversation |
| `/config` | Open settings |
| `/init` | Create a CLAUDE.md for the project |
| `/review` | Review a pull request |

## Things to practice

- [ ] Ask Claude to explain a file in this project
- [ ] Ask Claude to add a new function to `src/calculator.py` (e.g., `power(a, b)`)
- [ ] Ask Claude to write tests for the new function
- [ ] Ask Claude to refactor `hello.py` to accept a command-line argument
- [ ] Ask Claude to add a new module in `src/` (e.g., a string utilities module)
- [ ] Commit your changes with Git and push to GitHub

## Tips I'm learning

- Be specific about what you want — vague requests get vague answers.
- Read the diff before approving changes.
- Use `/init` early to give Claude context about your project.
- Keep `.gitignore` healthy so secrets and venv folders never get committed.
