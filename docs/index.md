# ModelHub Documentation

Welcome to ModelHub's documentation. This guide will help you get started with our unified multi-model LLM client.

## Quick Links

- [Getting Started](/docs/getting-started/) - Install and configure ModelHub
- [API Reference](/docs/api/) - Complete API documentation
- [Examples](/docs/examples/) - Code examples for common use cases
- [Configuration](/docs/configuration/) - Full configuration options
- [Providers](/docs/providers/) - Supported LLM providers

## What is ModelHub?

ModelHub is a unified interface for accessing 19+ LLM providers worldwide, including:

### International Providers
- **OpenAI** - GPT-4, GPT-4o, GPT-3.5 Turbo
- **Anthropic** - Claude 3.5 Sonnet, Opus, Haiku
- **Google** - Gemini Pro, Gemini Ultra
- **DeepSeek** - Cost-effective Chat and Reasoner models
- **Cohere** - Command-R series
- **Azure OpenAI** - Enterprise deployment
- **AWS Bedrock** - Claude via AWS
- **Ollama** - Local models

### Chinese Providers
- **智谱AI (ChatGLM)** - 北京
- **月之暗面 (Kimi)** - 北京
- **阿里 (Qwen)** - 杭州
- **百度 (ERNIE)** - 北京
- **腾讯 (Hunyuan)** - 深圳
- **MiniMax** - 上海
- **零一万物 (Yi)** - 北京
- **天工AI (Skywork)** - 北京
- **字节跳动 (Doubao)** - 北京
- **阶跃星辰 (StepFun)** - 上海

## Installation

```bash
# Clone the repository
git clone https://github.com/yourusername/modelhub.git
cd modelhub

# Install dependencies
pip install -r requirements.txt

# Configure API keys (see Configuration below)
```

## Basic Usage

```python
from modelhub import UnifiedClient

# Initialize with default configuration
client = UnifiedClient("config.yaml")

# Simple completion
response = client.complete(
    messages=[{"role": "user", "content": "Hello, World!"}],
    provider="deepseek",
    model="deepseek-chat"
)
print(response)

# Switch providers easily
response = client.complete(
    messages=[{"role": "user", "content": "Hello!"}],
    provider="openai",
    model="gpt-4o"
)
```

## Configuration

Create a `config.yaml` file in your project root:

```yaml
default_provider: deepseek
default_model: deepseek-chat

providers:
  deepseek:
    enabled: true
    model: deepseek-chat
```

Set your API keys as environment variables:

```bash
export DEEPSEEK_API_KEY="sk-your-key"
export OPENAI_API_KEY="sk-your-key"
# ... etc
```

Or use a `.env` file with the provided template.

## Features

- **Unified Interface** - Same API for all providers
- **Cost Optimization** - Easy switching between providers
- **Hot Model Switching** - Change models without code changes
- **Provider Fallback** - Automatic failover support
- **Local Models** - Ollama integration for local inference
- **Chinese Providers** - Full support for Chinese LLM APIs

## Contributing

See [CONTRIBUTING.md](/CONTRIBUTING.md) for contribution guidelines.

## License

MIT License - See [LICENSE](/LICENSE) for details.
