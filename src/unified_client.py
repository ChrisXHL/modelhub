#!/usr/bin/env python3
"""
Unified LLM Client for ModelHub
Supports multiple providers: OpenAI, DeepSeek, Anthropic, Google, and more.
"""
import os
from typing import Optional, Dict, Any, List
from dataclasses import dataclass
from enum import Enum
from pathlib import Path

try:
    from openai import OpenAI as OpenAIClient
    from anthropic import Anthropic as AnthropicClient
except ImportError:
    OpenAIClient = None
    AnthropicClient = None

try:
    import yaml
except ImportError:
    yaml = None


class Provider(Enum):
    """Supported LLM providers."""
    # International Providers
    OPENAI = "openai"
    DEEPSEEK = "deepseek"
    ANTHROPIC = "anthropic"
    GOOGLE = "google"
    COHERE = "cohere"
    AZURE = "azure"
    BEDROCK = "bedrock"
    OLLAMA = "ollama"
    LOCAL = "local"
    
    # Chinese Providers
    ZHIPU = "zhipu"           # 智谱AI (ChatGLM/GLM)
    MOONSHOT = "moonshot"     # 月之暗面 (Kimi)
    ALIBABA = "alibaba"       # 阿里 (Qwen/通义千问)
    BAIDU = "baidu"           # 百度 (ERNIE/文心一言)
    TENCENT = "tencent"       # 腾讯 (Hunyuan/混元)
    MINIMAX = "minimax"       # MiniMax (ABAB)
    LINGYI = "lingyi"         # 零一万物 (Yi)
    SKYWORK = "skywork"       # 天工AI (Skywork)
    BYTEDANCE = "doubao"      # 字节跳动 (豆包/Doubao)
    STEPFUN = "stepfun"       # 阶跃星辰 (Step into)


@dataclass
class ModelConfig:
    """Configuration for a specific model."""
    name: str
    provider: Provider
    model: str
    api_key_env: str
    base_url: Optional[str] = None
    max_tokens: int = 4096
    temperature: float = 0.7


class UnifiedClient:
    """
    Unified LLM client that supports multiple providers with a consistent interface.
    
    Usage:
        client = UnifiedClient("config.yaml")
        response = client.complete(
            provider="deepseek",
            model="deepseek-chat", 
            messages=[{"role": "user", "content": "Hello!"}]
        )
    """
    
    # Default model configurations
    DEFAULT_MODELS: Dict[str, ModelConfig] = {
        # DeepSeek (default, cost-effective)
        "deepseek-chat": ModelConfig(
            name="deepseek-chat",
            provider=Provider.DEEPSEEK,
            model="deepseek-chat",
            api_key_env="DEEPSEEK_API_KEY",
            base_url="https://api.deepseek.com"
        ),
        "deepseek-reasoner": ModelConfig(
            name="deepseek-reasoner",
            provider=Provider.DEEPSEEK,
            model="deepseek-reasoner",
            api_key_env="DEEPSEEK_API_KEY",
            base_url="https://api.deepseek.com"
        ),
        # OpenAI
        "gpt-4o": ModelConfig(
            name="gpt-4o",
            provider=Provider.OPENAI,
            model="gpt-4o",
            api_key_env="OPENAI_API_KEY"
        ),
        "gpt-4-turbo": ModelConfig(
            name="gpt-4-turbo",
            provider=Provider.OPENAI,
            model="gpt-4-turbo-preview",
            api_key_env="OPENAI_API_KEY"
        ),
        "gpt-3.5-turbo": ModelConfig(
            name="gpt-3.5-turbo",
            provider=Provider.OPENAI,
            model="gpt-3.5-turbo",
            api_key_env="OPENAI_API_KEY"
        ),
        # Anthropic
        "claude-3-5-sonnet": ModelConfig(
            name="claude-3-5-sonnet",
            provider=Provider.ANTHROPIC,
            model="claude-3-5-sonnet-20241022",
            api_key_env="ANTHROPIC_API_KEY"
        ),
        "claude-3-opus": ModelConfig(
            name="claude-3-opus",
            provider=Provider.ANTHROPIC,
            model="claude-3-opus-20240229",
            api_key_env="ANTHROPIC_API_KEY"
        ),
        "claude-3-haiku": ModelConfig(
            name="claude-3-haiku",
            provider=Provider.ANTHROPIC,
            model="claude-3-haiku-20240307",
            api_key_env="ANTHROPIC_API_KEY"
        ),
        # Google
        "gemini-pro": ModelConfig(
            name="gemini-pro",
            provider=Provider.GOOGLE,
            model="gemini-pro",
            api_key_env="GOOGLE_API_KEY"
        ),
        "gemini-1.5-pro": ModelConfig(
            name="gemini-1.5-pro",
            provider=Provider.GOOGLE,
            model="gemini-1.5-pro",
            api_key_env="GOOGLE_API_KEY"
        ),
        "gemini-ultra": ModelConfig(
            name="gemini-ultra",
            provider=Provider.GOOGLE,
            model="gemini-ultra",
            api_key_env="GOOGLE_API_KEY"
        ),
        # Cohere
        "command-r": ModelConfig(
            name="command-r",
            provider=Provider.COHERE,
            model="command-r",
            api_key_env="COHERE_API_KEY"
        ),
        "command-r-plus": ModelConfig(
            name="command-r-plus",
            provider=Provider.COHERE,
            model="command-r-plus",
            api_key_env="COHERE_API_KEY"
        ),
        # Ollama (local)
        "llama3": ModelConfig(
            name="llama3",
            provider=Provider.OLLAMA,
            model="llama3",
            api_key_env="OLLAMA_API_KEY",
            base_url="http://localhost:11434/v1"
        ),
        "mistral": ModelConfig(
            name="mistral",
            provider=Provider.OLLAMA,
            model="mistral",
            api_key_env="OLLAMA_API_KEY",
            base_url="http://localhost:11434/v1"
        ),
        "qwen2": ModelConfig(
            name="qwen2",
            provider=Provider.OLLAMA,
            model="qwen2",
            api_key_env="OLLAMA_API_KEY",
            base_url="http://localhost:11434/v1"
        ),
        # Azure OpenAI
        "azure-gpt-4o": ModelConfig(
            name="azure-gpt-4o",
            provider=Provider.AZURE,
            model="gpt-4o",
            api_key_env="AZURE_API_KEY",
            base_url=""  # Set in config.yaml
        ),
        "azure-gpt-4-turbo": ModelConfig(
            name="azure-gpt-4-turbo",
            provider=Provider.AZURE,
            model="gpt-4-turbo-preview",
            api_key_env="AZURE_API_KEY",
            base_url=""  # Set in config.yaml
        ),
        "azure-claude-35": ModelConfig(
            name="azure-claude-35",
            provider=Provider.AZURE,
            model="claude-3-5-sonnet-20241022",
            api_key_env="AZURE_API_KEY",
            base_url=""  # Set in config.yaml
        ),
        # AWS Bedrock (uses IAM credentials, no API key needed)
        "bedrock-claude-35": ModelConfig(
            name="bedrock-claude-35",
            provider=Provider.BEDROCK,
            model="anthropic.claude-3-5-sonnet-20241022-v1:0",
            api_key_env="AWS_ACCESS_KEY_ID",  # Uses AWS credentials
            base_url=""  # Automatically set by boto3
        ),
        "bedrock-claude-3-opus": ModelConfig(
            name="bedrock-claude-3-opus",
            provider=Provider.BEDROCK,
            model="anthropic.claude-3-opus-20240229-v1:0",
            api_key_env="AWS_ACCESS_KEY_ID",
            base_url=""
        ),
        "bedrock-llama3-70b": ModelConfig(
            name="bedrock-llama3-70b",
            provider=Provider.BEDROCK,
            model="meta.llama3-70b-instruct-v1:0",
            api_key_env="AWS_ACCESS_KEY_ID",
            base_url=""
        ),
        "bedrock-titan": ModelConfig(
            name="bedrock-titan",
            provider=Provider.BEDROCK,
            model="amazon.titan-text-premier-v1:0",
            api_key_env="AWS_ACCESS_KEY_ID",
            base_url=""
        ),
        
        # ===== Chinese Providers =====
        
        # 智谱AI (ZhipuAI / ChatGLM / GLM)
        "glm-4-plus": ModelConfig(
            name="glm-4-plus",
            provider=Provider.ZHIPU,
            model="glm-4-plus",
            api_key_env="ZHIPU_API_KEY",
            base_url="https://open.bigmodel.cn/api/paas/v4"
        ),
        "glm-4v": ModelConfig(
            name="glm-4v",
            provider=Provider.ZHIPU,
            model="glm-4v",
            api_key_env="ZHIPU_API_KEY",
            base_url="https://open.bigmodel.cn/api/paas/v4"
        ),
        "chatglm-4": ModelConfig(
            name="chatglm-4",
            provider=Provider.ZHIPU,
            model="chatglm-4",
            api_key_env="ZHIPU_API_KEY",
            base_url="https://open.bigmodel.cn/api/paas/v4"
        ),
        "glm-4-alltools": ModelConfig(
            name="glm-4-alltools",
            provider=Provider.ZHIPU,
            model="glm-4-alltools",
            api_key_env="ZHIPU_API_KEY",
            base_url="https://open.bigmodel.cn/api/paas/v4"
        ),
        
        # 月之暗面 (Moonshot AI / Kimi)
        "moonshot-v1-8k": ModelConfig(
            name="moonshot-v1-8k",
            provider=Provider.MOONSHOT,
            model="moonshot-v1-8k",
            api_key_env="MOONSHOT_API_KEY",
            base_url="https://api.moonshot.cn/v1"
        ),
        "moonshot-v1-32k": ModelConfig(
            name="moonshot-v1-32k",
            provider=Provider.MOONSHOT,
            model="moonshot-v1-32k",
            api_key_env="MOONSHOT_API_KEY",
            base_url="https://api.moonshot.cn/v1"
        ),
        "moonshot-v1-128k": ModelConfig(
            name="moonshot-v1-128k",
            provider=Provider.MOONSHOT,
            model="moonshot-v1-128k",
            api_key_env="MOONSHOT_API_KEY",
            base_url="https://api.moonshot.cn/v1"
        ),
        
        # 阿里 (Qwen / 通义千问)
        "qwen-max": ModelConfig(
            name="qwen-max",
            provider=Provider.ALIBABA,
            model="qwen-max",
            api_key_env="ALIBABA_API_KEY",
            base_url="https://dashscope.aliyuncs.com/api/v1/services/aigc/text-generation/generation"
        ),
        "qwen-plus": ModelConfig(
            name="qwen-plus",
            provider=Provider.ALIBABA,
            model="qwen-plus",
            api_key_env="ALIBABA_API_KEY",
            base_url="https://dashscope.aliyuncs.com/api/v1/services/aigc/text-generation/generation"
        ),
        "qwen-turbo": ModelConfig(
            name="qwen-turbo",
            provider=Provider.ALIBABA,
            model="qwen-turbo",
            api_key_env="ALIBABA_API_KEY",
            base_url="https://dashscope.aliyuncs.com/api/v1/services/aigc/text-generation/generation"
        ),
        "qwen2-5-max": ModelConfig(
            name="qwen2-5-max",
            provider=Provider.ALIBABA,
            model="qwen2.5-max",
            api_key_env="ALIBABA_API_KEY",
            base_url="https://dashscope.aliyuncs.com/api/v1/services/aigc/text-generation/generation"
        ),
        
        # 百度 (ERNIE Bot / 文心一言)
        "ernie-bot-4-5": ModelConfig(
            name="ernie-bot-4-5",
            provider=Provider.BAIDU,
            model="ernie-bot-4-5",
            api_key_env="BAIDU_API_KEY",
            base_url="https://aip.baidubce.com/rpc/2.0/ai_custom/v1/wenxinworkshop/chat"
        ),
        "ernie-bot-pro": ModelConfig(
            name="ernie-bot-pro",
            provider=Provider.BAIDU,
            model="ernie-bot-pro",
            api_key_env="BAIDU_API_KEY",
            base_url="https://aip.baidubce.com/rpc/2.0/ai_custom/v1/wenxinworkshop/chat"
        ),
        "ernie-4-5-turbo": ModelConfig(
            name="ernie-4-5-turbo",
            provider=Provider.BAIDU,
            model="ernie-4-5-turbo-8k",
            api_key_env="BAIDU_API_KEY",
            base_url="https://aip.baidubce.com/rpc/2.0/ai_custom/v1/wenxinworkshop/chat"
        ),
        
        # 腾讯 (Hunyuan / 混元)
        "hunyuan-a": ModelConfig(
            name="hunyuan-a",
            provider=Provider.TENCENT,
            model="hunyuan-a",
            api_key_env="TENCENT_API_KEY",
            base_url="https://hunyuan.cloud.tencent.com/api"
        ),
        "hunyuan-vision": ModelConfig(
            name="hunyuan-vision",
            provider=Provider.TENCENT,
            model="hunyuan-vision",
            api_key_env="TENCENT_API_KEY",
            base_url="https://hunyuan.cloud.tencent.com/api"
        ),
        
        # MiniMax (ABAB)
        "abab-6-5-chat": ModelConfig(
            name="abab-6-5-chat",
            provider=Provider.MINIMAX,
            model="abab-6.5-chat",
            api_key_env="MINIMAX_API_KEY",
            base_url="https://api.minimax.chat/v1"
        ),
        "abab-6-5s-chat": ModelConfig(
            name="abab-6-5s-chat",
            provider=Provider.MINIMAX,
            model="abab-6.5s-chat",
            api_key_env="MINIMAX_API_KEY",
            base_url="https://api.minimax.chat/v1"
        ),
        "abab-5-5-chat": ModelConfig(
            name="abab-5-5-chat",
            provider=Provider.MINIMAX,
            model="abab-5.5-chat",
            api_key_env="MINIMAX_API_KEY",
            base_url="https://api.minimax.chat/v1"
        ),
        
        # 零一万物 (Yi)
        "yi-34b-chat": ModelConfig(
            name="yi-34b-chat",
            provider=Provider.LINGYI,
            model="yi-34b-chat",
            api_key_env="LINGYI_API_KEY",
            base_url="https://api.lingyiwanwu.com/v1"
        ),
        "yi-vl": ModelConfig(
            name="yi-vl",
            provider=Provider.LINGYI,
            model="yi-vl",
            api_key_env="LINGYI_API_KEY",
            base_url="https://api.lingyiwanwu.com/v1"
        ),
        "yi-34b": ModelConfig(
            name="yi-34b",
            provider=Provider.LINGYI,
            model="yi-34b",
            api_key_env="LINGYI_API_KEY",
            base_url="https://api.lingyiwanwu.com/v1"
        ),
        
        # 天工AI (Skywork)
        "skywork-mo": ModelConfig(
            name="skywork-mo",
            provider=Provider.SKYWORK,
            model="skywork-mo",
            api_key_env="SKYWORK_API_KEY",
            base_url="https://api.tiangong.cn/v1"
        ),
        "skywork-13b": ModelConfig(
            name="skywork-13b",
            provider=Provider.SKYWORK,
            model="skywork-13b-chat",
            api_key_env="SKYWORK_API_KEY",
            base_url="https://api.tiangong.cn/v1"
        ),
        
        # 字节跳动 (Doubao / 豆包)
        "doubao-pro-32k": ModelConfig(
            name="doubao-pro-32k",
            provider=Provider.BYTEDANCE,
            model="Doubao-pro-32k",
            api_key_env="BYTEDANCE_API_KEY",
            base_url="https://ark.cn-beijing.volces.com/api/v3"
        ),
        "doubao-pro-4k": ModelConfig(
            name="doubao-pro-4k",
            provider=Provider.BYTEDANCE,
            model="Doubao-pro-4k",
            api_key_env="BYTEDANCE_API_KEY",
            base_url="https://ark.cn-beijing.volces.com/api/v3"
        ),
        
        # 阶跃星辰 (Step into)
        "step-1-vision": ModelConfig(
            name="step-1-vision",
            provider=Provider.STEPFUN,
            model="step-1-vision",
            api_key_env="STEPFUN_API_KEY",
            base_url="https://api.stepfun.com/v1"
        ),
    }
    
    def __init__(self, config_path: str = "config.yaml"):
        """
        Initialize the unified client.
        
        Args:
            config_path: Path to configuration file (YAML or JSON)
        """
        self.config_path = config_path
        self.config = self._load_config()
        self._clients: Dict[Provider, Any] = {}
        
    def _load_config(self) -> Dict[str, Any]:
        """Load configuration from file or use defaults."""
        config = {
            "providers": {},
            "default_provider": "deepseek",
            "default_model": "deepseek-chat",
        }
        
        if self.config_path and Path(self.config_path).exists():
            if yaml:
                with open(self.config_path, 'r') as f:
                    user_config = yaml.safe_load(f) or {}
                config.update(user_config)
            else:
                # Fallback to JSON-like parsing
                import json
                with open(self.config_path, 'r') as f:
                    config = json.load(f)
                    
        return config
    
    def _get_api_key(self, provider: Provider, api_key_env: str) -> str:
        """Get API key from environment or config."""
        # Check environment variable
        api_key = os.environ.get(api_key_env)
        if api_key:
            return api_key
            
        # Check config file
        provider_config = self.config.get("providers", {}).get(provider.value, {})
        api_key = provider_config.get("api_key") or provider_config.get("api_key_env")
        if api_key and not api_key.startswith("os.environ/"):  # Not an env reference
            return api_key
            
        raise ValueError(
            f"API key not found for {provider.value}. "
            f"Set {api_key_env} environment variable or add it to config.yaml"
        )
    
    def _get_client(self, provider: Provider) -> Any:
        """Get or create client for a specific provider."""
        if provider in self._clients:
            return self._clients[provider]
            
        if provider == Provider.OPENAI or provider == Provider.DEEPSEEK:
            # DeepSeek uses OpenAI-compatible API
            if not OpenAIClient:
                raise ImportError(
                    "OpenAI SDK not installed. Run: pip install openai"
                )
            
            model_config = self.DEFAULT_MODELS.get(
                self.config.get("default_model", "deepseek-chat"),
                self.DEFAULT_MODELS["deepseek-chat"]
            )
            
            if provider == Provider.DEEPSEEK:
                base_url = model_config.base_url
            else:
                base_url = None
                
            self._clients[provider] = OpenAIClient(
                api_key=self._get_api_key(provider, model_config.api_key_env),
                base_url=base_url
            )
            
        elif provider == Provider.ANTHROPIC:
            if not AnthropicClient:
                raise ImportError(
                    "Anthropic SDK not installed. Run: pip install anthropic"
                )
            self._clients[provider] = AnthropicClient(
                api_key=self._get_api_key(provider, "ANTHROPIC_API_KEY")
            )
        else:
            raise NotImplementedError(f"Provider {provider} not yet implemented")
            
        return self._clients[provider]
    
    def complete(
        self,
        messages: List[Dict[str, str]],
        provider: Optional[str] = None,
        model: Optional[str] = None,
        system_prompt: Optional[str] = None,
        **kwargs
    ) -> str:
        """
        Send a completion request to the specified provider.
        
        Args:
            messages: List of message dictionaries with 'role' and 'content'
            provider: Provider name (openai, deepseek, anthropic, google)
            model: Model name (defaults to configured default)
            system_prompt: Optional system prompt
            **kwargs: Additional arguments (temperature, max_tokens, etc.)
            
        Returns:
            The model's response text
            
        Raises:
            ValueError: If provider or model is not configured properly
        """
        # Get provider from args or config with fallback
        provider = provider or self.config.get("default_provider")
        if not provider:
            raise ValueError(
                "No default provider configured. "
                "Set 'default_provider' in config.yaml or pass 'provider' argument."
            )
        
        # Get model from args or config with fallback
        model = model or self.config.get("default_model")
        if not model:
            # Try to get a default model for this provider
            default_models = [m for m in self.DEFAULT_MODELS 
                             if self.DEFAULT_MODELS[m].provider.value == provider]
            if default_models:
                model = default_models[0]
            else:
                raise ValueError(
                    f"No default model for provider '{provider}'. "
                    f"Available models: {list(self.DEFAULT_MODELS.keys())}"
                )
        
        # Resolve provider enum
        try:
            provider_enum = Provider(provider)
        except ValueError:
            raise ValueError(f"Unknown provider: {provider}. Choose from: {[p.value for p in Provider]}")
        
        # Get model configuration
        model_config = self.DEFAULT_MODELS.get(model)
        if not model_config:
            # Use default config for unknown models
            model_config = ModelConfig(
                name=model,
                provider=provider_enum,
                model=model,
                api_key_env=f"{provider.upper()}_API_KEY"
            )
        
        # Build messages
        all_messages = []
        if system_prompt:
            all_messages.append({"role": "system", "content": system_prompt})
        all_messages.extend(messages)
        
        # Get client
        client = self._get_client(provider_enum)
        
        # Make request based on provider
        if provider_enum in [Provider.OPENAI, Provider.DEEPSEEK]:
            response = client.chat.completions.create(
                model=model_config.model,
                messages=all_messages,
                temperature=kwargs.get("temperature", model_config.temperature),
                max_tokens=kwargs.get("max_tokens", model_config.max_tokens),
                stream=False
            )
            return response.choices[0].message.content.strip()
            
        elif provider_enum == Provider.ANTHROPIC:
            response = client.messages.create(
                model=model_config.model,
                max_tokens=kwargs.get("max_tokens", model_config.max_tokens),
                temperature=kwargs.get("temperature", model_config.temperature),
                messages=[
                    {"role": msg["role"], "content": msg["content"]}
                    for msg in all_messages
                ]
            )
            return response.content[0].text
            
        else:
            raise NotImplementedError(f"Completion not implemented for {provider}")
    
    def get_available_models(self) -> List[str]:
        """Get list of available models."""
        return list(self.DEFAULT_MODELS.keys())
    
    def get_available_providers(self) -> List[str]:
        """Get list of available providers."""
        return [p.value for p in Provider]


# Backward compatibility alias
class DeepSeekClient(UnifiedClient):
    """Backward compatibility wrapper for DeepSeekClient."""
    
    def __init__(self, config_path: str = "config.yaml"):
        super().__init__(config_path)
        self.model = self.config.get("model", "deepseek-chat")
        
        # Set deepseek as default
        if "providers" not in self.config:
            self.config["providers"] = {}
        if "deepseek" not in self.config["providers"]:
            self.config["providers"]["deepseek"] = {
                "api_key": os.environ.get("DEEPSEEK_API_KEY", ""),
                "base_url": "https://api.deepseek.com",
                "model": "deepseek-chat"
            }
        self.config["default_provider"] = "deepseek"
        self.config["default_model"] = "deepseek-chat"


if __name__ == "__main__":
    # Test the unified client
    client = UnifiedClient()
    
    print("Available models:", client.get_available_models())
    print("Available providers:", client.get_available_providers())
    
    # Test completion (will fail without API key, but shows usage)
    try:
        response = client.complete(
            messages=[{"role": "user", "content": "Say hello!"}],
            provider="deepseek"
        )
        print(f"Response: {response}")
    except ValueError as e:
        print(f"Expected error (no API key): {e}")
