# CLAUDE.md

This file provides guidance to Claude Code and other AI assistants when working with this repository.

## Project Overview

AgentCompass is an AI Agent Supervisor that monitors and guides other AI coding assistants (like OpenCode, Cursor, Claude Code). Think of it as a senior engineer looking over the shoulder of your AI coding assistant.

## Key Features

- **Goal-oriented supervision**: Ensures every AI action aligns with project objectives
- **Contextual memory**: Remembers previous conversations and decisions
- **Dual modes**: Guidance Mode (advice only) vs Execution Mode (hands-on code)
- **Multi-terminal support**: Works with iTerm2, tmux, and Windows Terminal
- **Multi-model support**: DeepSeek, OpenAI, Anthropic, Google Gemini

## Development Commands

### Setup
```bash
# Create virtual environment
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### Running
```bash
# Run with auto-detection
python -m agentcompass.main

# Force tmux mode
python -m agentcompass.main --terminal tmux

# Get help
python -m agentcompass.main --help
```

### Testing
```bash
# Run all tests
pytest tests/

# Run with coverage
pytest --cov=src --cov-report=html
```

### Linting & Type Checking
```bash
# Format code
black src/ tests/

# Sort imports
isort src/ tests/

# Lint
flake8 src/ tests/

# Type check
mypy src/
```

## Architecture

```
agentcompass/
├── src/
│   ├── __init__.py           # Package entry point
│   ├── main.py               # CLI entry point with argument parsing
│   ├── terminal_adapter.py   # Terminal abstraction layer (iTerm2, tmux, Windows)
│   ├── modern_input.py       # Modern UI for goal/mode selection
│   └── unified_client.py     # Multi-model LLM client (OpenAI, DeepSeek, Anthropic)
├── config.yaml               # Configuration file
├── requirements.txt          # Dependencies
└── tests/                    # Test files
```

## Configuration

- Default config: `config.yaml`
- Environment variables take precedence
- Sensitive data (API keys) should use env vars: `AGENTCOMPASS_API_KEY`, `OPENAI_API_KEY`, etc.

## Coding Standards

- Python 3.9+
- Type hints required for all public functions
- Google-style docstrings
- PEP 8 with Black formatting
- pytest for testing

## Important Notes

- The project uses async/await for terminal operations
- Terminal adapters handle different terminal environments
- The unified client supports multiple LLM providers with a consistent interface
- Error patterns are configurable for different development environments

## Common Tasks

### Adding a New LLM Provider
1. Add provider to `Provider` enum in `src/unified_client.py`
2. Add model configuration to `UnifiedClient.DEFAULT_MODELS`
3. Implement provider-specific logic in `_get_client()` and `complete()`
4. Update `config.yaml` with example configuration
5. Add tests for the new provider

### Adding a New Terminal Adapter
1. Create new adapter class inheriting from `TerminalAdapter`
2. Implement all abstract methods: `get_screen_content()`, `send_text()`, `is_available()`, `setup()`
3. Update `detect_terminal()` function to detect the new terminal type
4. Add tests for the new adapter

## GitHub & CI/CD

- CI runs on every push/PR to main/develop
- Linting, type checking, and tests run automatically
- Docs build and deploy to GitHub Pages on main branch
