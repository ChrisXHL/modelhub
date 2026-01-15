# AgentCompass - AI Agent Supervisor & Guide

<div align="center">

![AgentCompass Logo](docs/assets/logo.svg)

**The intelligent AI agent supervisor that guides your coding assistants to success.**

[![Python 3.9+](https://img.shields.io/badge/python-3.9+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](https://opensource.org/licenses/MIT)
[![GitHub Stars](https://img.shields.io/github/stars/yourusername/agentcompass?style=social)](https://github.com/yourusername/agentcompass)

</div>

---

## ✨ What is AgentCompass?

AgentCompass is an **intelligent AI agent supervisor** that monitors and guides other AI coding assistants (like OpenCode, Cursor, Claude Code, etc.) to ensure high-quality, goal-oriented development.

Think of it as a **senior engineer looking over the shoulder** of your AI coding assistant, providing:
- 🎯 **Goal-oriented supervision** - Ensures every action aligns with your project objectives
- 🧠 **Contextual memory** - Remembers previous conversations and decisions
- ⚡ **Dual modes** - Choose between "Guidance Mode" (advice only) or "Execution Mode" (hands-on)
- 🔇 **Error awareness** - Intelligently detects and handles errors in guidance mode
- 🌐 **Multi-terminal support** - Works with iTerm2, tmux, and Windows Terminal

## 🚀 Quick Start

### One-Command Installation

```bash
curl -fsSL https://agentcompass.ai/install | bash
```

### Manual Installation

```bash
# Clone the repository
git clone https://github.com/yourusername/agentcompass.git
cd agentcompass

# Install dependencies
pip install -r requirements.txt

# Run AgentCompass
python -m agentcompass.main
```

### Configure Your API Key

Edit `config.yaml`:

```yaml
# AgentCompass Configuration
# Get your API key from https://platform.deepseek.com/

api_key: "your-api-key-here"
model: "deepseek-chat"
base_url: "https://api.deepseek.com"

# Or use environment variables:
# export AGENTCOMPASS_API_KEY="your-api-key"
```

## 🎯 Features

### 🎯 Goal-Oriented Supervision
Set your project goal once, and AgentCompass ensures every AI action stays on track.

### 🧠 Contextual Memory
AgentCompass remembers previous conversations, preventing repetitive advice and maintaining logical continuity.

### ⚡ Dual Operating Modes

| Mode | Description | Best For |
|------|-------------|----------|
| **Guidance Mode** 🧠 | Provides feedback and suggestions only | Learning, code review |
| **Execution Mode** ⚡ | Offers executable code and commands | Rapid prototyping |

### 🌐 Universal Terminal Support

- **iTerm2** (macOS)
- **tmux** (macOS/Linux/WSL)
- **Windows Terminal** (Windows)

### 🔧 Multi-Model Support

Built-in support for multiple LLM providers:

```python
# config.yaml
providers:
  deepseek:
    enabled: true
    model: "deepseek-chat"
    
  openai:
    enabled: true
    model: "gpt-4"
    
  anthropic:
    enabled: true
    model: "claude-3-5-sonnet"
```

## 📖 Documentation

Full documentation is available at **[docs.agentcompass.ai](https://docs.agentcompass.ai)**

- [Getting Started](https://docs.agentcompass.ai/getting-started)
- [Configuration Guide](https://docs.agentcompass.ai/configuration)
- [API Reference](https://docs.agentcompass.ai/api)
- [Examples](https://docs.agentcompass.ai/examples)
- [Contributing Guide](https://docs.agentcompass.ai/contributing)

## 🛠️ Usage

### Basic Usage

```bash
# Auto-detect terminal and start
python -m agentcompass.main

# Force specific terminal mode
python -m agentcompass.main --terminal tmux
```

### Programmatic Usage

```python
from agentcompass import DeepSeekClient, ModernInput

# Configure and run
client = DeepSeekClient(config_path="config.yaml")
input_ui = ModernInput()

goal, mode = input_ui.get_user_input()
print(f"Starting AgentCompass in {mode} mode for: {goal}")
```

## 🤝 Contributing

We welcome contributions! Please see our [Contributing Guide](CONTRIBUTING.md) for details.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- [OpenCode](https://opencode.ai) - Inspiration for the project structure
- [DeepSeek](https://deepseek.com) - For the excellent API
- All contributors and users of AgentCompass

---

<div align="center">

**Made with ❤️ by the AgentCompass Team**

[Website](https://agentcompass.ai) | [GitHub](https://github.com/yourusername/agentcompass) | [Documentation](https://docs.agentcompass.ai)

</div>
