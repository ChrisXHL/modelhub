---
title: Quick Start
description: Get started with AgentCompass in 5 minutes
sidebar:
  order: 1
---

import { Steps } from '@astrojs/starlight/components';

## Prerequisites

Before installing AgentCompass, make sure you have:

- **Python 3.9+** - Check with `python3 --version`
- **Git** - For cloning the repository
- **A terminal** - tmux, iTerm2, or Windows Terminal

<Steps>

1.  ### Install AgentCompass

    **One-command installation:**
    ```bash
    curl -fsSL https://agentcompass.ai/install | bash
    ```

    **Or manual installation:**
    ```bash
    git clone https://github.com/yourusername/agentcompass.git
    cd agentcompass
    pip install -r requirements.txt
    ```

2.  ### Configure Your API Key

    AgentCompass uses DeepSeek by default. Get your API key from [platform.deepseek.com](https://platform.deepseek.com/).

    **Option 1: Environment variable (recommended)**
    ```bash
    export AGENTCOMPASS_API_KEY="sk-your-api-key-here"
    ```

    **Option 2: Edit config.yaml**
    ```yaml
    providers:
      deepseek:
        api_key: "sk-your-api-key-here"
    ```

3.  ### Run AgentCompass

    **Auto-detect terminal:**
    ```bash
    agentcompass
    ```

    **Force tmux mode:**
    ```bash
    agentcompass --terminal tmux
    ```

4.  ### Set Your Goal

    When prompted, enter your project goal:

    ```
    🧭 AgentCompass - AI Agent Supervisor

    Select operating mode:
    1. 🧠 Guidance Mode (Advice only, no code)
    2. ⚡ Execution Mode (Executable code and commands)

    Enter choice [1/2]: 2

    Enter your goal: Build a RESTful API for user authentication
    ```

</Steps>

## 🎯 What Happens Next?

1. AgentCompass starts monitoring your terminal
2. Split your terminal pane (left for your AI agent, right for AgentCompass)
3. Run your AI agent (OpenCode, Cursor, etc.) in the left pane
4. AgentCompass will provide guidance based on your goal

## 🔧 Troubleshooting

**"API key not found" error?**
- Make sure you've set `AGENTCOMPASS_API_KEY` environment variable
- Or edit `config.yaml` to add your API key

**"Terminal not detected" error?**
- Run inside tmux: `tmux new-session -s myproject`
- Or use iTerm2 with split panes
- Check supported terminals: iTerm2, tmux, Windows Terminal

**Need help?**
- 📖 [Full Documentation](https://docs.agentcompass.ai)
- 🐛 [Report Issues](https://github.com/yourusername/agentcompass/issues)
- 💬 [Discussions](https://github.com/yourusername/agentcompass/discussions)
