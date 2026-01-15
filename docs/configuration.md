---
title: Configuration Guide
description: Configure AgentCompass for your needs
sidebar:
  order: 2
---

AgentCompass is configured via `config.yaml` file. You can also use environment variables for sensitive data.

## 📁 Configuration File

Create or edit `config.yaml` in the AgentCompass directory:

```yaml
# AgentCompass Configuration
# https://docs.agentcompass.ai/configuration

# Default provider and model
default_provider: deepseek
default_model: deepseek-chat

# Provider configurations
providers:
  # DeepSeek (default)
  deepseek:
    enabled: true
    model: deepseek-chat
    base_url: https://api.deepseek.com
    # api_key: sk-your-deepseek-api-key  # Or use AGENTCOMPASS_API_KEY env var

  # OpenAI (GPT-4, GPT-4o)
  openai:
    enabled: false
    model: gpt-4o
    # api_key: sk-your-openai-api-key

  # Anthropic (Claude 3.5 Sonnet)
  anthropic:
    enabled: false
    model: claude-3-5-sonnet-20241022
    # api_key: sk-your-anthropic-key

  # Google (Gemini Pro)
  google:
    enabled: false
    model: gemini-pro
    # api_key: your-google-key

# Behavior settings
behavior:
  # Debounce time (seconds) - wait for terminal to stabilize
  debounce_seconds: 2.0
  
  # Cooldown between AI responses (seconds)
  cooldown_seconds: 5.0
  
  # Maximum conversation history turns
  max_history_turns: 5
  
  # Error detection patterns
  error_patterns:
    - Traceback
    - Error:
    - Exception:
    - SyntaxError
    - TypeError
    - NameError
    - ValueError
```

## 🔐 Environment Variables

For security, prefer using environment variables for API keys:

```bash
# DeepSeek (default)
export AGENTCOMPASS_API_KEY="sk-your-deepseek-key"

# OpenAI (if enabled)
export OPENAI_API_KEY="sk-your-openai-key"

# Anthropic (if enabled)
export ANTHROPIC_API_KEY="sk-your-anthropic-key"

# Google (if enabled)
export GOOGLE_API_KEY="your-google-key"
```

Add these to your shell profile (`~/.bashrc`, `~/.zshrc`, etc.) for persistence.

## ⚙️ Behavior Options

| Setting | Default | Description |
|---------|---------|-------------|
| `debounce_seconds` | 2.0 | Time to wait for terminal output to stabilize |
| `cooldown_seconds` | 5.0 | Minimum time between AI responses |
| `max_history_turns` | 5 | Number of conversation turns to remember |
| `error_patterns` | (list) | Patterns that trigger error detection |

## 🔄 Switching Models

**Using DeepSeek (default):**
```yaml
default_provider: deepseek
default_model: deepseek-chat
```

**Using OpenAI GPT-4o:**
```yaml
default_provider: openai
default_model: gpt-4o
```

**Using Anthropic Claude:**
```yaml
default_provider: anthropic
default_model: claude-3-5-sonnet-20241022
```

## 💡 Tips

1. **Start with defaults** - Use DeepSeek for initial setup
2. **Switch providers** - Enable other providers in config as needed
3. **Increase history** - Set `max_history_turns` to 10 for longer context
4. **Reduce latency** - Decrease `cooldown_seconds` for faster responses

## 📖 Related

- [Quick Start](/getting-started/quick-start/) - Get up and running
- [Examples](/examples/basic-usage/) - Common use cases
- [API Reference](/api/) - Programmatic usage
