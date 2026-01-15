---
title: Basic Usage
description: Learn the basic usage patterns of AgentCompass
sidebar:
  order: 1
---

import { Steps } from '@astrojs/starlight/components';

## Quick Examples

### Example 1: Simple API Call

```python
from agentcompass import UnifiedClient

# Initialize the client
client = UnifiedClient("config.yaml")

# Make a simple request
response = client.complete(
    messages=[
        {"role": "user", "content": "What is Python programming language?"}
    ],
    provider="deepseek",
    model="deepseek-chat"
)

print(response)
```

### Example 2: Code Generation

```python
from agentcompass import UnifiedClient

client = UnifiedClient("config.yaml")

response = client.complete(
    messages=[
        {
            "role": "user",
            "content": "Write a Python function to calculate Fibonacci numbers using dynamic programming."
        }
    ],
    provider="deepseek",
    model="deepseek-chat",
    system_prompt="You are an expert Python developer. Write clean, well-commented code.",
    temperature=0.3
)

print(response)
```

### Example 3: Multi-turn Conversation

```python
from agentcompass import UnifiedClient

client = UnifiedClient("config.yaml")

# First message
response1 = client.complete(
    messages=[{"role": "user", "content": "What are the benefits of unit testing?"}],
    provider="deepseek"
)

# Second message (maintains context via conversation history)
response2 = client.complete(
    messages=[
        {"role": "user", "content": "What are the benefits of unit testing?"},
        {"role": "assistant", "content": response1},
        {"role": "user", "content": "Can you give me a concrete example in Python?"}
    ],
    provider="deepseek"
)

print(response2)
```

### Example 4: Using Different Providers

```python
from agentcompass import UnifiedClient

client = UnifiedClient("config.yaml")

# DeepSeek (cost-effective)
deepseek_response = client.complete(
    messages=[{"role": "user", "content": "Explain machine learning"}],
    provider="deepseek",
    model="deepseek-chat"
)

# OpenAI GPT-4o (high quality)
openai_response = client.complete(
    messages=[{"role": "user", "content": "Explain machine learning"}],
    provider="openai",
    model="gpt-4o"
)

# Anthropic Claude (balanced)
anthropic_response = client.complete(
    messages=[{"role": "user", "content": "Explain machine learning"}],
    provider="anthropic",
    model="claude-3-5-sonnet"
)

# Google Gemini
google_response = client.complete(
    messages=[{"role": "user", "content": "Explain machine learning"}],
    provider="google",
    model="gemini-1.5-pro"
)

# Cohere (enterprise)
cohere_response = client.complete(
    messages=[{"role": "user", "content": "Explain machine learning"}],
    provider="cohere",
    model="command-r-plus"
)
```

### Example 5: Custom System Prompt

```python
from agentcompass import UnifiedClient

client = UnifiedClient("config.yaml")

# Customize behavior with system prompt
response = client.complete(
    messages=[
        {"role": "user", "content": "Write a function to sort a list."}
    ],
    provider="deepseek",
    system_prompt="""You are a Python expert.
- Always use type hints
- Add docstrings in Google style
- Include error handling
- Write efficient, readable code"""
)

print(response)
```

### Example 6: Configuration-based Usage

```python
from agentcompass import UnifiedClient

# Use default configuration from config.yaml
client = UnifiedClient("config.yaml")

# Uses default_provider and default_model from config
response = client.complete(
    messages=[{"role": "user", "content": "Hello!"}]
)

print(response)
```

## Common Patterns

### Pattern 1: Retry Logic

```python
import time
from agentcompass import UnifiedClient

def complete_with_retry(messages, max_retries=3, delay=1):
    client = UnifiedClient("config.yaml")
    
    for attempt in range(max_retries):
        try:
            return client.complete(messages=messages)
        except Exception as e:
            if attempt == max_retries - 1:
                raise e
            time.sleep(delay * (attempt + 1))
    
    return None

response = complete_with_retry(
    messages=[{"role": "user", "content": "Hello"}]
)
```

### Pattern 2: Batch Processing

```python
from agentcompass import UnifiedClient

def batch_complete(prompts, provider="deepseek", model="deepseek-chat"):
    client = UnifiedClient("config.yaml")
    results = []
    
    for prompt in prompts:
        response = client.complete(
            messages=[{"role": "user", "content": prompt}],
            provider=provider,
            model=model
        )
        results.append(response)
    
    return results

# Process multiple prompts
responses = batch_complete([
    "What is AI?",
    "What is ML?",
    "What is Deep Learning?"
])

for i, response in enumerate(responses):
    print(f"Response {i+1}: {response[:100]}...")
```

### Pattern 3: Model Comparison

```python
from agentcompass import UnifiedClient

def compare_models(prompt, models):
    """Compare responses from different models."""
    client = UnifiedClient("config.yaml")
    results = {}
    
    for model in models:
        try:
            response = client.complete(
                messages=[{"role": "user", "content": prompt}],
                model=model
            )
            results[model] = response
        except Exception as e:
            results[model] = f"Error: {e}"
    
    return results

# Compare different models
comparisons = compare_models(
    "Explain quantum computing in 3 sentences",
    ["deepseek-chat", "gpt-4o", "claude-3-5-sonnet"]
)

for model, response in comparisons.items():
    print(f"\n=== {model} ===")
    print(response)
```

## Best Practices

1. **Use Environment Variables for API Keys**
   ```python
   # Never hardcode API keys in your code
   # Set them in your shell or .env file
   ```

2. **Handle Errors Gracefully**
   ```python
   try:
       response = client.complete(messages)
   except Exception as e:
       print(f"Error: {e}")
   ```

3. **Use Appropriate Temperature**
   - `temperature=0.3`: For deterministic, factual responses
   - `temperature=0.7`: For balanced responses (default)
   - `temperature=1.0`: For creative, varied responses

4. **Set Max Tokens Appropriately**
   - Avoid extremely high values to control costs
   - Match to your expected response length

## Related

- [Quick Start](/getting-started/quick-start/) - Get started guide
- [Configuration](/configuration/) - Configuration options
- [API Reference](/api/reference/) - Complete API documentation
- [Advanced Usage](/examples/advanced-usage/) - Advanced patterns
