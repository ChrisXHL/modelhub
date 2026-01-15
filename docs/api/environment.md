---
title: Environment Variables
description: Managing API keys and environment configuration for AgentCompass
sidebar:
  order: 2
---

## API Key Management

AgentCompass supports multiple ways to manage API keys, from environment variables to configuration files.

## Environment Variables (Recommended)

The most secure way to manage API keys is using environment variables.

### Required Variables by Provider

```bash
# DeepSeek (default provider)
export DEEPSEEK_API_KEY="sk-your-deepseek-api-key"

# OpenAI (GPT-4, GPT-4o)
export OPENAI_API_KEY="sk-your-openai-api-key"

# Anthropic (Claude)
export ANTHROPIC_API_KEY="sk-your-anthropic-api-key"

# Google (Gemini)
export GOOGLE_API_KEY="your-google-api-key"

# Cohere (Command-R)
export COHERE_API_KEY="your-cohere-api-key"

# Azure OpenAI
export AZURE_API_KEY="your-azure-api-key"
export AZURE_RESOURCE_NAME="your-resource-name"
export AZURE_DEPLOYMENT_NAME="your-deployment-name"

# AWS Bedrock (uses AWS credentials)
export AWS_ACCESS_KEY_ID="your-access-key"
export AWS_SECRET_ACCESS_KEY="your-secret-key"
export AWS_REGION_NAME="us-east-1"
```

### Setting Environment Variables

**macOS/Linux (bash/zsh):**
```bash
# Add to ~/.bashrc or ~/.zshrc
echo 'export DEEPSEEK_API_KEY="sk-..."' >> ~/.bashrc
echo 'export OPENAI_API_KEY="sk-..."' >> ~/.bashrc
source ~/.bashrc
```

**Temporary (current session):**
```bash
export DEEPSEEK_API_KEY="sk-your-key"
```

**Using .env file:**
```bash
# Create .env file
cat > .env << EOF
DEEPSEEK_API_KEY=sk-your-deepseek-key
OPENAI_API_KEY=sk-your-openai-key
ANTHROPIC_API_KEY=sk-your-anthropic-key
EOF

# Load it
source .env
```

### Loading .env in Python

```python
from dotenv import load_dotenv
import os

# Load from .env file
load_dotenv()

# Access variables
api_key = os.environ.get("DEEPSEEK_API_KEY")
```

## Configuration File

### config.yaml

```yaml
# config.yaml
default_provider: deepseek
default_model: deepseek-chat

providers:
  deepseek:
    enabled: true
    model: deepseek-chat
    # Option 1: Use environment variable (recommended)
    # (leave api_key commented out)
    
    # Option 2: Hardcode here (less secure)
    # api_key: sk-your-key
```

### Priority Order

1. **Environment variable** (highest priority)
2. **Config file**
3. **Default values**

## Security Best Practices

### ✅ Do

- Use environment variables for all API keys
- Add `.env` to `.gitignore`
- Rotate API keys regularly
- Use read-only keys when possible
- Monitor API key usage

### ❌ Don't

- Never commit API keys to version control
- Never share API keys in chat/email
- Never use root/admin keys for applications
- Never hardcode keys in source files

### .gitignore Example

```gitignore
# Environment files
.env
.env.local
.env.*.local

# API keys and secrets
*.key
secrets/
credentials/
```

## Getting API Keys

### DeepSeek
1. Visit: https://platform.deepseek.com/
2. Sign up/Login
3. Go to API Keys section
4. Create new API key

### OpenAI
1. Visit: https://platform.openai.com/
2. Sign up/Login
3. Go to API Keys section
4. Create new API key

### Anthropic
1. Visit: https://console.anthropic.com/
2. Sign up/Login
3. Go to API Keys section
4. Create new API key

### Google
1. Visit: https://aistudio.google.com/
2. Sign up/Login
3. Enable Gemini API
4. Create API key

### Cohere
1. Visit: https://dashboard.cohere.com/
2. Sign up/Login
3. Go to API Keys section
4. Create new API key

## Verifying Your Setup

```python
from agentcompass import UnifiedClient
import os

# Check if API keys are set
print("DeepSeek API Key:", "SET" if os.environ.get("DEEPSEEK_API_KEY") else "NOT SET")
print("OpenAI API Key:", "SET" if os.environ.get("OPENAI_API_KEY") else "NOT SET")
print("Anthropic API Key:", "SET" if os.environ.get("ANTHROPIC_API_KEY") else "NOT SET")

# Initialize client
client = UnifiedClient("config.yaml")

# List available providers
print("\nAvailable providers:", client.get_available_providers())
print("Available models:", client.get_available_models())
```

## Troubleshooting

### "API key not found" Error

```bash
# Check if key is set
echo $DEEPSEEK_API_KEY

# If empty, set it
export DEEPSEEK_API_KEY="your-key"
```

### "Invalid API key" Error

- Verify key is correct
- Check key hasn't expired
- Ensure key has required permissions

### Rate Limit Errors

- Implement rate limiting
- Use appropriate delays between requests
- Consider upgrading your plan

## Related

- [Configuration Guide](/configuration/) - Full configuration options
- [API Reference](/api/reference/) - Complete API documentation
- [Basic Usage](/examples/basic-usage/) - Usage examples
