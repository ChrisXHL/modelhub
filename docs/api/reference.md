---
title: API Reference
description: Complete API reference for AgentCompass
sidebar:
  order: 3
---

## UnifiedClient

The main class for interacting with multiple LLM providers.

### Constructor

```python
from agentcompass import UnifiedClient

client = UnifiedClient(config_path: str = "config.yaml")
```

**Parameters:**
- `config_path` (str): Path to configuration file. Default: `"config.yaml"`

### Methods

#### complete()

Send a completion request to the specified provider.

```python
response = client.complete(
    messages: List[Dict[str, str]],
    provider: Optional[str] = None,
    model: Optional[str] = None,
    system_prompt: Optional[str] = None,
    **kwargs
) -> str
```

**Parameters:**
- `messages` (List[Dict]): List of message dictionaries with `role` and `content`
- `provider` (str): Provider name (e.g., `"deepseek"`, `"openai"`, `"anthropic"`)
- `model` (str): Model name (e.g., `"deepseek-chat"`, `"gpt-4o"`)
- `system_prompt` (str): Optional system prompt
- `**kwargs`: Additional arguments (`temperature`, `max_tokens`)

**Returns:**
- `str`: The model's response text

**Example:**
```python
from agentcompass import UnifiedClient

client = UnifiedClient("config.yaml")

response = client.complete(
    messages=[
        {"role": "user", "content": "Hello, who are you?"}
    ],
    provider="deepseek",
    model="deepseek-chat",
    temperature=0.7,
    max_tokens=1000
)

print(response)
```

#### get_available_models()

Get list of all available models.

```python
models = client.get_available_models() -> List[str]
```

**Returns:**
- `List[str]`: List of model names

**Example:**
```python
print(client.get_available_models())
# ['deepseek-chat', 'gpt-4o', 'claude-3-5-sonnet', ...]
```

#### get_available_providers()

Get list of all available providers.

```python
providers = client.get_available_providers() -> List[str]
```

**Returns:**
- `List[str]`: List of provider names

**Example:**
```python
print(client.get_available_providers())
# ['deepseek', 'openai', 'anthropic', 'google', 'cohere', 'ollama']
```

## Usage Examples

### Basic Usage

```python
from agentcompass import UnifiedClient

# Initialize client
client = UnifiedClient("config.yaml")

# Simple completion
response = client.complete(
    messages=[{"role": "user", "content": "Explain quantum computing in 2 sentences."}]
)

print(response)
```

### With System Prompt

```python
client.complete(
    messages=[{"role": "user", "content": "How do I implement a binary search?"}],
    system_prompt="You are a senior software engineer. Provide clear, well-commented code examples.",
    provider="anthropic",
    model="claude-3-5-sonnet"
)
```

### Switching Providers

```python
# Using DeepSeek (default, cost-effective)
response = client.complete(
    messages=[{"role": "user", "content": "Hello"}],
    provider="deepseek",
    model="deepseek-chat"
)

# Using OpenAI GPT-4o
response = client.complete(
    messages=[{"role": "user", "content": "Hello"}],
    provider="openai",
    model="gpt-4o"
)

# Using Anthropic Claude
response = client.complete(
    messages=[{"role": "user", "content": "Hello"}],
    provider="anthropic",
    model="claude-3-5-sonnet"
)

# Using Google Gemini
response = client.complete(
    messages=[{"role": "user", "content": "Hello"}],
    provider="google",
    model="gemini-1.5-pro"
)

# Using Cohere
response = client.complete(
    messages=[{"role": "user", "content": "Hello"}],
    provider="cohere",
    model="command-r-plus"
)

# Using Local Ollama
response = client.complete(
    messages=[{"role": "user", "content": "Hello"}],
    provider="ollama",
    model="llama3"
)
```

### Streaming Responses

```python
# Note: Streaming is not yet implemented
# This is a planned feature for future releases

# response_stream = client.complete_stream(
#     messages=[{"role": "user", "content": "Tell me a story"}],
#     provider="deepseek"
# )
#
# for chunk in response_stream:
#     print(chunk, end="", flush=True)
```

## Configuration File Example

```yaml
# config.yaml
default_provider: deepseek
default_model: deepseek-chat

providers:
  deepseek:
    enabled: true
    model: deepseek-chat
    base_url: https://api.deepseek.com

  openai:
    enabled: true
    model: gpt-4o

  anthropic:
    enabled: true
    model: claude-3-5-sonnet-20241022
```

## Environment Variables

```bash
# Set API keys
export DEEPSEEK_API_KEY="sk-..."
export OPENAI_API_KEY="sk-..."
export ANTHROPIC_API_KEY="sk-..."
export GOOGLE_API_KEY="..."
export COHERE_API_KEY="..."
```

## Error Handling

```python
from agentcompass import UnifiedClient

client = UnifiedClient("config.yaml")

try:
    response = client.complete(
        messages=[{"role": "user", "content": "Hello"}],
        provider="deepseek"
    )
    print(response)
except ValueError as e:
    print(f"Configuration error: {e}")
except Exception as e:
    print(f"API error: {e}")
```

## Related

- [Configuration Guide](/configuration/) - Detailed configuration options
- [Basic Usage Examples](/examples/basic-usage/) - Common use cases
- [Environment Variables](/api/environment/) - API key management
