#!/usr/bin/env python3
"""
Unified LLM Client for AgentCompass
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
    OPENAI = "openai"
    DEEPSEEK = "deepseek"
    ANTHROPIC = "anthropic"
    GOOGLE = "google"
    COHERE = "cohere"
    AZURE = "azure"
    BEDROCK = "bedrock"
    OLLAMA = "ollama"
    LOCAL = "local"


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
        """
        provider = provider or self.config.get("default_provider", "deepseek")
        model = model or self.config.get("default_model", "deepseek-chat")
        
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
