# Claude Code Learning

A personal project for learning [Claude Code](https://claude.com/claude-code) — Anthropic's official CLI for Claude.

## What's in here

- `src/` — Python source files for experiments and small programs
- `tests/` — Unit tests (using `pytest`)
- `examples/` — Standalone example scripts demonstrating concepts
- `notes/` — Markdown notes on what I'm learning

## Getting started

### 1. Create a virtual environment

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### 2. Install dependencies

```powershell
pip install -r requirements.txt
```

### 3. Run the hello example

```powershell
python src/hello.py
```

### 4. Run tests

```powershell
pytest
```

## Project layout

```
claude-code-learning/
├── src/                # Source code
│   ├── __init__.py
│   ├── hello.py        # First example program
│   └── calculator.py   # Simple calculator module
├── tests/              # Unit tests
│   ├── __init__.py
│   └── test_calculator.py
├── examples/           # Standalone examples
│   └── file_io.py
├── notes/              # Learning notes
│   └── claude-code-basics.md
├── .gitignore
├── requirements.txt
└── README.md
```

## Pushing to GitHub

After making changes:

```powershell
git add .
git commit -m "Describe what you changed"
git push origin main
```

To connect to a new GitHub repo:

```powershell
git remote add origin https://github.com/<your-username>/claude-code-learning.git
git branch -M main
git push -u origin main
```
