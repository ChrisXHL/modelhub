# Getting Started with ModelHub

This guide will help you install and configure ModelHub in under 5 minutes.

## Prerequisites

- Python 3.8 or higher
- pip or poetry
- API keys for your chosen providers

## Installation

### Option 1: Clone and Install

```bash
git clone https://github.com/yourusername/modelhub.git
cd modelhub
pip install -r requirements.txt
```

### Option 2: Install as Package

```bash
pip install modelhub
```

## Quick Start

### 1. Create Configuration

Create a `config.yaml` file:

```yaml
default_provider: deepseek
default_model: deepseek-chat
```

### 2. Set API Keys

Set environment variables or create a `.env` file:

```bash
# For DeepSeek (default)
export DEEPSEEK_API_KEY="sk-your-deepseek-key"

# For OpenAI (optional)
export OPENAI_API_KEY="sk-your-openai-key"

# For Anthropic (optional)
export ANTHROPIC_API_KEY="sk-your-anthropic-key"
```

### 3. Test Your Setup

```bash
python -m modelhub.test
```

## Your First API Call

```python
from modelhub import UnifiedClient

# Initialize client
client = UnifiedClient("config.yaml")

# Make a simple request
response = client.complete(
    messages=[{"role": "user", "content": "Say hello in Chinese!"}],
    provider="deepseek"
)

print(response)
```

## Next Steps

- Explore all [supported providers](/docs/providers/)
- Learn about [configuration options](/docs/configuration/)
- Check out [code examples](/docs/examples/)
