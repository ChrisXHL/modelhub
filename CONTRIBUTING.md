# Contributing to AgentCompass

Thank you for your interest in contributing to AgentCompass! This document provides guidelines and instructions for contributing.

## 🤝 Ways to Contribute

- **Bug Reports**: Found a bug? Open an issue!
- **Feature Requests**: Have an idea? Share it!
- **Code Contributions**: Fix bugs, add features, improve code
- **Documentation**: Improve docs, add examples, fix typos
- **Tests**: Write or improve test coverage

## 🚀 Quick Start

### Prerequisites

- Python 3.9+
- Git
- A terminal (tmux recommended for development)

### Setting Up Development Environment

```bash
# Clone the repository
git clone https://github.com/yourusername/agentcompass.git
cd agentcompass

# Create virtual environment
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
pip install -r requirements-dev.txt  # Development dependencies

# Install pre-commit hooks
pre-commit install
```

### Running Tests

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=src --cov-report=html

# Run specific test
pytest tests/test_unified_client.py
```

## 📝 Coding Standards

### Code Style

We follow these standards:

- **Python**: PEP 8 with Black formatting
- **Type Hints**: All new code must have type hints
- **Docstrings**: Google-style docstrings for all public functions
- **Tests**: pytest for all tests

### Pre-commit Hooks

Before committing, run:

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

### Git Workflow

1. **Fork** the repository
2. **Create** a feature branch: `git checkout -b feature/amazing-feature`
3. **Commit** your changes: `git commit -m 'Add amazing feature'`
4. **Push** to the branch: `git push origin feature/amazing-feature`
5. **Open** a Pull Request

### Commit Messages

Follow [Conventional Commits](https://www.conventionalcommits.org/):

```
feat: add new monitoring mode
fix: resolve terminal detection issue
docs: update installation guide
refactor: simplify configuration handling
test: add unit tests for unified client
```

## 🏗️ Project Structure

```
agentcompass/
├── src/
│   ├── __init__.py          # Package entry point
│   ├── main.py              # CLI entry point
│   ├── terminal_adapter.py  # Terminal abstractions
│   ├── modern_input.py      # UI components
│   └── unified_client.py    # LLM client
├── tests/                   # Test files
├── docs/                    # Documentation
├── examples/                # Example scripts
├── config.yaml              # Default configuration
└── requirements.txt         # Dependencies
```

## 🧪 Testing Guidelines

- All new features must include tests
- Tests should be fast (< 1s each when possible)
- Use pytest fixtures for common setup
- Mock external API calls in unit tests

### Example Test

```python
import pytest
from src.unified_client import UnifiedClient

def test_client_initialization():
    client = UnifiedClient("config.yaml")
    assert client.get_available_providers() is not None
```

## 📖 Documentation

- Update README.md for user-facing changes
- Add docstrings to all public functions
- Update docs/ for significant changes
- Include examples where helpful

## 💬 Getting Help

- **Issues**: [GitHub Issues](https://github.com/yourusername/agentcompass/issues)
- **Discussions**: [GitHub Discussions](https://github.com/yourusername/agentcompass/discussions)
- **Discord**: [Join our Discord](https://discord.gg/agentcompass)

## 📜 Code of Conduct

This project follows the [Contributor Covenant](https://www.contributor-covenant.org/).

---

**Thank you for contributing to AgentCompass!** 🧭
