# API Reference

## UnifiedClient

The main class for interacting with all LLM providers.

### Constructor

```python
client = UnifiedClient(config_path: str = "config.yaml")
```

**Parameters:**
- `config_path` (str): Path to YAML configuration file. Defaults to `"config.yaml"`.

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
- `messages` (List[Dict]): List of message dicts with `role` and `content`
- `provider` (str, optional): Provider name (e.g., "deepseek", "openai")
- `model` (str, optional): Model name (e.g., "deepseek-chat", "gpt-4o")
- `system_prompt` (str, optional): System prompt for the conversation
- `**kwargs`: Additional arguments (temperature, max_tokens, etc.)

**Returns:**
- `str`: The model's response text

**Example:**
```python
response = client.complete(
    messages=[
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": "What is the capital of France?"}
    ],
    provider="deepseek",
    model="deepseek-chat",
    temperature=0.7
)
print(response)  # "The capital of France is Paris."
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
models = client.get_available_models()
print(models)  # ["deepseek-chat", "gpt-4o", "claude-3-5-sonnet", ...]
```

#### get_available_providers()

Get list of all supported providers.

```python
providers = client.get_available_providers() -> List[str]
```

**Returns:**
- `List[str]`: List of provider names

**Example:**
```python
providers = client.get_available_providers()
print(providers)  # ["deepseek", "openai", "anthropic", ...]
```

## Provider Enum

All supported providers are available via the `Provider` enum:

```python
from unified_client import Provider

# International providers
Provider.OPENAI
Provider.DEEPSEEK
Provider.ANTHROPIC
Provider.GOOGLE
Provider.COHERE
Provider.AZURE
Provider.BEDROCK
Provider.OLLAMA

# Chinese providers
Provider.ZHIPU
Provider.MOONSHOT
Provider.ALIBABA
Provider.BAIDU
Provider.TENCENT
Provider.MINIMAX
Provider.LINGYI
Provider.SKYWORK
Provider.BYTEDANCE
Provider.STEPFUN
```

## ModelConfig

Configuration dataclass for each model:

```python
@dataclass
class ModelConfig:
    name: str              # Model display name
    provider: Provider     # Provider enum
    model: str             # Actual model ID for API
    api_key_env: str       # Environment variable for API key
    base_url: str          # API endpoint URL
    max_tokens: int        # Max tokens in response (default: 4096)
    temperature: float     # Temperature setting (default: 0.7)
```

## Configuration File

### Full Example

```yaml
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
    model: claude-3-5-sonnet

behavior:
  debounce_seconds: 2.0
  cooldown_seconds: 5.0
  max_history_turns: 5
  streaming: true
  max_tokens: 4096
  temperature: 0.7

ui:
  colors: true
  modern_interface: true

logging:
  level: INFO
  format: "%(asctime)s | %(levelname)-8s | %(message)s"
```

## Error Handling

```python
from modelhub import UnifiedClient

client = UnifiedClient()

try:
    response = client.complete(
        messages=[{"role": "user", "content": "Hello!"}],
        provider="deepseek"
    )
except ValueError as e:
    print(f"Configuration error: {e}")
except ImportError as e:
    print(f"Missing dependency: {e}")
except NotImplementedError as e:
    print(f"Provider not implemented: {e}")
```
