---
title: Environment Variables
description: Complete API key configuration guide for ModelHub - All LLM providers
sidebar:
  order: 2
---

# API Key Configuration Guide

ModelHub supports **25+ LLM providers** with unified API interface. This guide covers all supported providers and their API key configuration.

## Quick Setup

```bash
# One-liner to set all common providers
export DEEPSEEK_API_KEY="sk-..."      # DeepSeek
export OPENAI_API_KEY="sk-..."        # OpenAI (GPT-4o, o1, o3)
export ANTHROPIC_API_KEY="sk-..."     # Anthropic (Claude 3.7, 3.5)
export GOOGLE_API_KEY="..."           # Google (Gemini 2.0, 1.5)
export ZHIPU_API_KEY="..."            # 智谱AI (GLM-4, ChatGLM)
export MOONSHOT_API_KEY="..."         # 月之暗面 (Kimi, Moonshot)
export ALIBABA_API_KEY="..."          # 阿里 (Qwen, 通义千问)
export BAIDU_API_KEY="..."            # 百度 (ERNIE Bot, 文心一言)
export TENCENT_API_KEY="..."          # 腾讯 (Hunyuan, 混元)
export MINIMAX_API_KEY="..."          # MiniMax (ABAB)
export LINGYI_API_KEY="..."           # 零一万物 (Yi)
export SKYWORK_API_KEY="..."          # 天工AI (Skywork)
```

---

## Supported Providers

| Provider | Env Variable | Models | Status |
|----------|--------------|--------|--------|
| **OpenAI** | `OPENAI_API_KEY` | GPT-4o, o1, o3, GPT-4 Turbo | ✅ Full |
| **DeepSeek** | `DEEPSEEK_API_KEY` | V3, R1, Chat | ✅ Full |
| **Anthropic** | `ANTHROPIC_API_KEY` | Claude 3.7, 3.5, 3 Haiku | ✅ Full |
| **Google** | `GOOGLE_API_KEY` | Gemini 2.0, 1.5 Pro/Ultra | ✅ Full |
| **智谱AI** | `ZHIPU_API_KEY` | GLM-4, GLM-4V, ChatGLM | ✅ New |
| **月之暗面** | `MOONSHOT_API_KEY` | Kimi, Moonshot V1 | ✅ New |
| **阿里** | `ALIBABA_API_KEY` | Qwen, Qwen-VL, 通义千问 | ✅ New |
| **百度** | `BAIDU_API_KEY` | ERNIE Bot 4.0, 文心一言 | ✅ New |
| **腾讯** | `TENCENT_API_KEY` | Hunyuan, 混元 | ✅ New |
| **Cohere** | `COHERE_API_KEY` | Command R+, Command R | ✅ Full |
| **Ollama** | `OLLAMA_API_KEY` | Local models | ✅ Full |
| **Azure** | `AZURE_API_KEY` | Azure OpenAI | ✅ Full |
| **AWS Bedrock** | `AWS_ACCESS_KEY_ID` | Claude, Llama, Titan | ✅ Full |

---

## Provider Configuration Details

### 1. DeepSeek (智谱AI) 🔥

**Latest Models:** DeepSeek-V3, DeepSeek-R1, DeepSeek-Chat

```bash
export DEEPSEEK_API_KEY="sk-your-deepseek-api-key"

# Get key: https://platform.deepseek.com/
```

**Config:**
```yaml
providers:
  deepseek:
    enabled: true
    model: deepseek-v3  # or deepseek-r1 (reasoning)
    base_url: https://api.deepseek.com
```

---

### 2. OpenAI

**Latest Models:** GPT-4o, o1 (reasoning), o3, GPT-4 Turbo

```bash
export OPENAI_API_KEY="sk-your-openai-api-key"

# Get key: https://platform.openai.com/api-keys
```

**Config:**
```yaml
providers:
  openai:
    enabled: true
    model: gpt-4o        # Latest flagship
    # or: o1 (reasoning), o3 (reasoning+multimodal)
```

---

### 3. Anthropic

**Latest Models:** Claude 3.7 Sonnet, Claude 3.5 Sonnet, Claude 3 Haiku

```bash
export ANTHROPIC_API_KEY="sk-your-anthropic-api-key"

# Get key: https://console.anthropic.com/
```

**Config:**
```yaml
providers:
  anthropic:
    enabled: true
    model: claude-3-7-sonnet-20250514  # Latest
    # or: claude-3-5-sonnet-20241022, claude-3-haiku-20240307
```

---

### 4. Google (Gemini)

**Latest Models:** Gemini 2.0 Flash, Gemini 1.5 Pro, Gemini 1.5 Ultra

```bash
export GOOGLE_API_KEY="your-google-api-key"

# Get key: https://aistudio.google.com/
```

**Config:**
```yaml
providers:
  google:
    enabled: true
    model: gemini-2.0-flash-exp       # Latest fast model
    # or: gemini-1.5-pro, gemini-1.5-ultra
```

---

### 5. 智谱AI (ZhipuAI) 🇨🇳

**Latest Models:** GLM-4-Plus, GLM-4V, ChatGLM-4

```bash
export ZHIPU_API_KEY="your-zhipu-api-key"

# Get key: https://open.bigmodel.cn/
```

**Config:**
```yaml
providers:
  zhipu:
    enabled: true
    model: glm-4-plus        # Latest flagship
    base_url: https://open.bigmodel.cn/api/paas/v4
    # or: glm-4v, chatglm-4
```

---

### 6. 月之暗面 (Moonshot/Kimi) 🇨🇳

**Latest Models:** Moonshot V1 (Kimi)

```bash
export MOONSHOT_API_KEY="your-moonshot-api-key"

# Get key: https://platform.moonshot.cn/
```

**Config:**
```yaml
providers:
  moonshot:
    enabled: true
    model: moonshot-v1-8k    # Context length
    base_url: https://api.moonshot.cn/v1
    # Models: moonshot-v1-8k, moonshot-v1-32k, moonshot-v1-128k
```

---

### 7. 阿里 (Qwen/通义千问) 🇨🇳

**Latest Models:** Qwen2.5-Max, Qwen-VL2, Qwen-Max

```bash
export ALIBABA_API_KEY="your-alibaba-api-key"

# Get key: https://dashscope.console.aliyun.com/
```

**Config:**
```yaml
providers:
  alibaba:
    enabled: true
    model: qwen2.5-max       # Latest flagship
    base_url: https://dashscope.aliyuncs.com/api/v1/services/aigc/text-generation/generation
    # or: qwen-max, qwen-plus, qwen-turbo
```

---

### 8. 百度 (ERNIE Bot/文心一言) 🇨🇳

**Latest Models:** ERNIE Bot 4.5, ERNIE Bot Pro

```bash
export BAIDU_API_KEY="your-baidu-api-key"
export BAIDU_SECRET_KEY="your-baidu-secret-key"

# Get keys: https://console.bce.baidu.com/
```

**Config:**
```yaml
providers:
  baidu:
    enabled: true
    model: ernie-bot-4-5    # Latest
    base_url: https://aip.baidubce.com/rpc/2.0/ai_custom/v1/wenxinworkshop
```

---

### 9. 腾讯 (Hunyuan/混元) 🇨🇳

**Latest Models:** Hunyuan-A, Hunyuan-Vision

```bash
export TENCENT_API_KEY="your-tencent-api-key"
export TENCENT_SECRET_KEY="your-tencent-secret-key"

# Get keys: https://console.cloud.tencent.com/
```

**Config:**
```yaml
providers:
  tencent:
    enabled: true
    model: hunyuan-a        # Latest
    base_url: https://hunyuan.cloud.tencent.com/api
```

---

### 10. Cohere

**Latest Models:** Command A, Command R+, Command R

```bash
export COHERE_API_KEY="your-cohere-api-key"

# Get key: https://dashboard.cohere.com/
```

**Config:**
```yaml
providers:
  cohere:
    enabled: true
    model: command-a        # Latest lightweight
    # or: command-r-plus, command-r
```

---

### 11. MiniMax 🇨🇳

**Latest Models:** ABAB 6.5, ABAB 6.5S

```bash
export MINIMAX_API_KEY="your-minimax-api-key"

# Get key: https://api.minimax.chat/
```

**Config:**
```yaml
providers:
  minimax:
    enabled: true
    model: abab-6.5-chat    # Latest
    base_url: https://api.minimax.chat/v1
```

---

### 12. 零一万物 (Yi) 🇨🇳

**Latest Models:** Yi-34B, Yi-VL

```bash
export LINGYI_API_KEY="your-lingyi-api-key"

# Get key: https://platform.lingyiwanwu.com/
```

**Config:**
```yaml
providers:
  lingyi:
    enabled: true
    model: yi-34b-chat      # Latest
    base_url: https://api.lingyiwanwu.com/v1
```

---

### 13. 天工AI (Skywork) 🇨🇳

**Latest Models:** Skywork-MoE

```bash
export SKYWORK_API_KEY="your-skywork-api-key"

# Get key: https://tiangong.cn/
```

**Config:**
```yaml
providers:
  skywork:
    enabled: true
    model: skywork-mo       # Latest
    base_url: https://api.tiangong.cn/v1
```

---

### 14. Ollama (Local)

```bash
# No API key needed for local models
export OLLAMA_BASE_URL="http://localhost:11434"
```

**Config:**
```yaml
providers:
  ollama:
    enabled: true
    model: llama3.2         # or: qwen2.5, mistral, deepseek-r1
    base_url: http://localhost:11434/v1
```

---

### 15. Azure OpenAI

```bash
export AZURE_API_KEY="your-azure-api-key"
export AZURE_RESOURCE_NAME="your-resource-name"
export AZURE_DEPLOYMENT_NAME="your-deployment-name"
export AZURE_API_VERSION="2024-12-01-preview"

# Get keys: https://portal.azure.com/
```

**Config:**
```yaml
providers:
  azure:
    enabled: true
    model: gpt-4o
    base_url: https://{RESOURCE}.openai.azure.com/openai/deployments/{DEPLOYMENT}
```

---

### 16. AWS Bedrock

```bash
export AWS_ACCESS_KEY_ID="your-access-key"
export AWS_SECRET_ACCESS_KEY="your-secret-key"
export AWS_REGION_NAME="us-east-1"

# Configure: ~/.aws/credentials
```

**Config:**
```yaml
providers:
  bedrock:
    enabled: true
    model: us.anthropic.claude-3-7-sonnet-20250514-v1:0
    # No base_url needed - auto-configured by boto3
```

---

## Configuration File (config.yaml)

```yaml
# ModelHub Configuration
# https://docs.modelhub.ai/

default_provider: deepseek
default_model: deepseek-v3

providers:
  # DeepSeek (default)
  deepseek:
    enabled: true
    model: deepseek-v3
    base_url: https://api.deepseek.com

  # OpenAI
  openai:
    enabled: false
    model: gpt-4o

  # Anthropic
  anthropic:
    enabled: false
    model: claude-3-7-sonnet-20250514

  # 智谱AI
  zhipu:
    enabled: false
    model: glm-4-plus
    base_url: https://open.bigmodel.cn/api/paas/v4

  # 月之暗面
  moonshot:
    enabled: false
    model: moonshot-v1-128k
    base_url: https://api.moonshot.cn/v1

  # 阿里 Qwen
  alibaba:
    enabled: false
    model: qwen2.5-max
    base_url: https://dashscope.aliyuncs.com/api/v1

  # 百度 ERNIE
  baidu:
    enabled: false
    model: ernie-bot-4-5
    base_url: https://aip.baidubce.com/rpc/2.0/ai_custom/v1

  # 腾讯混元
  tencent:
    enabled: false
    model: hunyuan-a
    base_url: https://hunyuan.cloud.tencent.com/api

  # Cohere
  cohere:
    enabled: false
    model: command-a

  # Ollama
  ollama:
    enabled: false
    model: llama3.2
    base_url: http://localhost:11434/v1

  # Azure
  azure:
    enabled: false
    model: gpt-4o

  # AWS Bedrock
  bedrock:
    enabled: false
    model: us.anthropic.claude-3-7-sonnet-20250514-v1:0
```

---

## Environment Setup

### macOS/Linux (bash/zsh)

```bash
# Add to ~/.bashrc or ~/.zshrc
cat >> ~/.bashrc << 'EOF'
# ModelHub API Keys
export DEEPSEEK_API_KEY="sk-..."
export OPENAI_API_KEY="sk-..."
export ANTHROPIC_API_KEY="sk-..."
export GOOGLE_API_KEY="..."
export ZHIPU_API_KEY="..."
export MOONSHOT_API_KEY="..."
export ALIBABA_API_KEY="..."
export BAIDU_API_KEY="..."
export TENCENT_API_KEY="..."
export MINIMAX_API_KEY="..."
export LINGYI_API_KEY="..."
export SKYWORK_API_KEY="..."
EOF

# Reload
source ~/.bashrc
```

### .env File

```bash
# Create .env file
cat > .env << 'EOF'
# Chinese Providers
ZHIPU_API_KEY=your-zhipu-key
MOONSHOT_API_KEY=your-moonshot-key
ALIBABA_API_KEY=your-alibaba-key
BAIDU_API_KEY=your-baidu-key
BAIDU_SECRET_KEY=your-baidu-secret
TENCENT_API_KEY=your-tencent-key
TENCENT_SECRET_KEY=your-tencent-secret
MINIMAX_API_KEY=your-minimax-key
LINGYI_API_KEY=your-lingyi-key
SKYWORK_API_KEY=your-skywork-key

# International Providers
DEEPSEEK_API_KEY=sk-your-deepseek-key
OPENAI_API_KEY=sk-your-openai-key
ANTHROPIC_API_KEY=sk-your-anthropic-key
GOOGLE_API_KEY=your-google-key
COHERE_API_KEY=your-cohere-key
EOF

# Load in Python
from dotenv import load_dotenv
load_dotenv()
```

---

## Verification

```python
from modelhub import UnifiedClient
import os

# Check all providers
providers = {
    'DeepSeek': 'DEEPSEEK_API_KEY',
    'OpenAI': 'OPENAI_API_KEY',
    'Anthropic': 'ANTHROPIC_API_KEY',
    'Google': 'GOOGLE_API_KEY',
    '智谱AI': 'ZHIPU_API_KEY',
    '月之暗面': 'MOONSHOT_API_KEY',
    '阿里': 'ALIBABA_API_KEY',
    '百度': 'BAIDU_API_KEY',
    '腾讯': 'TENCENT_API_KEY',
    'MiniMax': 'MINIMAX_API_KEY',
    '零一万物': 'LINGYI_API_KEY',
    '天工AI': 'SKYWORK_API_KEY',
    'Cohere': 'COHERE_API_KEY',
    'Azure': 'AZURE_API_KEY',
    'AWS Bedrock': 'AWS_ACCESS_KEY_ID',
}

print("ModelHub Provider Status:")
print("-" * 40)
for name, env_var in providers.items():
    status = "✓ SET" if os.environ.get(env_var) else "○ NOT SET"
    print(f"{name:15} {status}")

# Initialize
client = UnifiedClient("config.yaml")
print(f"\nAvailable Providers: {len(client.get_available_providers())}")
print(f"Available Models: {len(client.get_available_models())}")
```

---

## Security Best Practices

### ✅ Do

- Use environment variables for all API keys
- Add `.env` to `.gitignore`
- Rotate API keys regularly
- Use read-only keys when possible
- Monitor API key usage and costs

### ❌ Don't

- Never commit API keys to version control
- Never share API keys in chat/email
- Never use root/admin keys for applications
- Never hardcode keys in source files

---

## Related

- [Configuration Guide](/configuration/) - Full configuration options
- [API Reference](/api/reference/) - Complete API documentation
- [Quick Start](/getting-started/quick-start/) - Get started guide
