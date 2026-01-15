#!/usr/bin/env python3
"""
ModelHub API Key Configuration & Validation System
===================================================
This script:
1. Validates all 19 provider configurations
2. Tests API key availability
3. Generates .env file with all required keys
4. Provides setup instructions for each provider

Usage:
    python setup_api_keys.py --validate  # Validate current configuration
    python setup_api_keys.py --setup     # Interactive setup wizard
    python setup_api_keys.py --test      # Test all providers
"""
import os
import sys
import json
import subprocess
from pathlib import Path
from typing import Dict, List, Optional, Tuple
from dataclasses import dataclass, field
from datetime import datetime

# Add src to path
sys.path.insert(0, str(Path(__file__).parent / "src"))

from unified_client import UnifiedClient, Provider, ModelConfig


@dataclass
class ProviderInfo:
    """Information about a model provider."""
    name: str
    display_name: str
    env_key: str
    description: str
    base_url: str
    enabled: bool = False
    configured: bool = False
    api_key: Optional[str] = None
    models: List[str] = field(default_factory=list)
    region: Optional[str] = None
    requires: List[str] = field(default_factory=list)


class APIKeyManager:
    """Manages API keys for all providers."""
    
    PROVIDERS: Dict[str, ProviderInfo] = {
        # International Providers
        "deepseek": ProviderInfo(
            name="deepseek",
            display_name="DeepSeek",
            env_key="DEEPSEEK_API_KEY",
            description="High-performance, cost-effective language model",
            base_url="https://api.deepseek.com",
            region="Global",
            models=["deepseek-chat", "deepseek-reasoner"]
        ),
        "openai": ProviderInfo(
            name="openai",
            display_name="OpenAI",
            env_key="OPENAI_API_KEY",
            description="Industry-leading GPT models",
            base_url="https://api.openai.com/v1",
            region="Global",
            models=["gpt-4o", "gpt-4-turbo", "gpt-3.5-turbo"]
        ),
        "anthropic": ProviderInfo(
            name="anthropic",
            display_name="Anthropic",
            env_key="ANTHROPIC_API_KEY",
            description="Safe and helpful AI assistants",
            base_url="https://api.anthropic.com",
            region="Global",
            models=["claude-3-5-sonnet", "claude-3-opus", "claude-3-haiku"]
        ),
        "google": ProviderInfo(
            name="google",
            display_name="Google",
            env_key="GOOGLE_API_KEY",
            description="Multimodal AI models from Google",
            base_url="https://generativelanguage.googleapis.com/v1",
            region="Global",
            models=["gemini-pro", "gemini-1.5-pro", "gemini-ultra"]
        ),
        "cohere": ProviderInfo(
            name="cohere",
            display_name="Cohere",
            env_key="COHERE_API_KEY",
            description="Enterprise-grade language models",
            base_url="https://api.cohere.ai/v1",
            region="Global",
            models=["command-r", "command-r-plus"]
        ),
        "azure": ProviderInfo(
            name="azure",
            display_name="Azure OpenAI",
            env_key="AZURE_API_KEY",
            description="Microsoft Azure OpenAI Service",
            base_url="",  # Custom per deployment
            region="Global",
            models=["azure-gpt-4o", "azure-gpt-4-turbo"],
            requires=["AZURE_RESOURCE_NAME", "AZURE_DEPLOYMENT_NAME"]
        ),
        "bedrock": ProviderInfo(
            name="bedrock",
            display_name="AWS Bedrock",
            env_key="AWS_ACCESS_KEY_ID",
            description="Amazon Bedrock with Claude models",
            base_url="",  # Auto-configured
            region="Global",
            models=["bedrock-claude-35", "bedrock-claude-3-opus"],
            requires=["AWS_SECRET_ACCESS_KEY", "AWS_REGION_NAME"]
        ),
        "ollama": ProviderInfo(
            name="ollama",
            display_name="Ollama",
            env_key="OLLAMA_API_KEY",
            description="Run models locally on your machine",
            base_url="http://localhost:11434/v1",
            region="Local",
            models=["llama3", "mistral", "qwen2"],
            requires=[]
        ),
        
        # Chinese Providers
        "zhipu": ProviderInfo(
            name="zhipu",
            display_name="智谱AI (ChatGLM)",
            env_key="ZHIPU_API_KEY",
            description="Chinese language model from Zhipu AI",
            base_url="https://open.bigmodel.cn/api/paas/v4",
            region="北京",
            models=["glm-4-plus", "glm-4v", "chatglm-4"]
        ),
        "moonshot": ProviderInfo(
            name="moonshot",
            display_name="月之暗面 (Kimi)",
            env_key="MOONSHOT_API_KEY",
            description="Long-context AI from Moonshot AI",
            base_url="https://api.moonshot.cn/v1",
            region="北京",
            models=["moonshot-v1-8k", "moonshot-v1-32k", "moonshot-v1-128k"]
        ),
        "alibaba": ProviderInfo(
            name="alibaba",
            display_name="阿里 (Qwen)",
            env_key="ALIBABA_API_KEY",
            description="Alibaba Cloud Qwen series models",
            base_url="https://dashscope.aliyuncs.com/api/v1/services/aigc/text-generation/generation",
            region="杭州",
            models=["qwen-max", "qwen-plus", "qwen-turbo"]
        ),
        "baidu": ProviderInfo(
            name="baidu",
            display_name="百度 (ERNIE)",
            env_key="BAIDU_API_KEY",
            description="Baidu's ERNIE Bot series",
            base_url="https://aip.baidubce.com/rpc/2.0/ai_custom/v1/wenxinworkshop/chat",
            region="北京",
            models=["ernie-bot-4-5", "ernie-bot-pro", "ernie-4-5-turbo"]
        ),
        "tencent": ProviderInfo(
            name="tencent",
            display_name="腾讯 (Hunyuan)",
            env_key="TENCENT_API_KEY",
            description="Tencent's Hunyuan large model",
            base_url="https://hunyuan.cloud.tencent.com/api",
            region="深圳",
            models=["hunyuan-a", "hunyuan-vision"]
        ),
        "minimax": ProviderInfo(
            name="minimax",
            display_name="MiniMax",
            env_key="MINIMAX_API_KEY",
            description="ABAB series from MiniMax",
            base_url="https://api.minimax.chat/v1",
            region="上海",
            models=["abab-6-5-chat", "abab-6-5s-chat", "abab-5-5-chat"]
        ),
        "lingyi": ProviderInfo(
            name="lingyi",
            display_name="零一万物 (Yi)",
            env_key="LINGYI_API_KEY",
            description="Yi series from 01.AI",
            base_url="https://api.lingyiwanwu.com/v1",
            region="北京",
            models=["yi-34b-chat", "yi-vl", "yi-34b"]
        ),
        "skywork": ProviderInfo(
            name="skywork",
            display_name="天工AI (Skywork)",
            env_key="SKYWORK_API_KEY",
            description="Skywork series from Kunlun Tech",
            base_url="https://api.tiangong.cn/v1",
            region="北京",
            models=["skywork-mo", "skywork-13b"]
        ),
        "doubao": ProviderInfo(
            name="doubao",
            display_name="字节跳动 (Doubao)",
            env_key="BYTEDANCE_API_KEY",
            description="ByteDance's Doubao large model",
            base_url="https://ark.cn-beijing.volces.com/api/v3",
            region="北京",
            models=["doubao-pro-32k", "doubao-pro-4k"]
        ),
        "stepfun": ProviderInfo(
            name="stepfun",
            display_name="阶跃星辰 (StepFun)",
            env_key="STEPFUN_API_KEY",
            description="StepFun's multimodal large model",
            base_url="https://api.stepfun.com/v1",
            region="上海",
            models=["step-1-vision"]
        ),
    }
    
    def __init__(self, config_path: str = "config.yaml"):
        self.config_path = config_path
        self.config = self._load_config()
        self._sync_with_unified_client()
    
    def _load_config(self) -> Dict:
        """Load configuration from YAML file."""
        if Path(self.config_path).exists():
            import yaml
            with open(self.config_path, 'r') as f:
                return yaml.safe_load(f) or {}
        return {}
    
    def _sync_with_unified_client(self):
        """Sync provider status with UnifiedClient's DEFAULT_MODELS."""
        client = UnifiedClient(self.config_path)
        
        for provider_name, provider_info in self.PROVIDERS.items():
            # Check if provider has models in UnifiedClient
            provider_models = [
                m for m, cfg in client.DEFAULT_MODELS.items()
                if cfg.provider.value == provider_name
            ]
            provider_info.models = provider_models
            
            # Check if enabled in config
            provider_config = self.config.get("providers", {}).get(provider_name, {})
            provider_info.enabled = provider_config.get("enabled", False)
            
            # Check API key in environment
            api_key = os.environ.get(provider_info.env_key)
            provider_info.configured = api_key is not None and api_key != ""
            provider_info.api_key = api_key
    
    def get_missing_keys(self) -> List[Tuple[ProviderInfo, str]]:
        """Get list of providers with missing API keys."""
        missing = []
        for provider_name, provider_info in self.PROVIDERS.items():
            if provider_info.enabled and not provider_info.configured:
                # Check if it's a special provider (Ollama, Bedrock)
                if provider_name == "ollama":
                    missing.append((provider_info, "Local installation required"))
                elif provider_name == "bedrock":
                    missing.append((provider_info, "AWS credentials required"))
                else:
                    missing.append((provider_info, f"Set {provider_info.env_key}"))
        return missing
    
    def generate_env_file(self, output_path: str = ".env") -> str:
        """Generate a .env file template with all required keys."""
        lines = [
            "# ModelHub Environment Variables",
            "# Generated by setup_api_keys.py",
            f"# Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}",
            "#",
            "# Set your API keys below. Keep this file private!",
            "#",
            "",
        ]
        
        for provider_name, provider_info in self.PROVIDERS.items():
            if provider_name in ["ollama", "bedrock"]:
                continue  # These don't use traditional API keys
            
            comment = f"# {provider_info.display_name}"
            if provider_info.region:
                comment += f" ({provider_info.region})"
            comment += f" - {provider_info.description}"
            lines.append(comment)
            
            if provider_name == "azure":
                lines.append(f"# {provider_info.env_key}=your-azure-key")
                lines.append("# AZURE_RESOURCE_NAME=your-resource-name")
                lines.append("# AZURE_DEPLOYMENT_NAME=your-deployment-name")
            elif provider_name == "bedrock":
                lines.append("# AWS_ACCESS_KEY_ID=your-access-key")
                lines.append("# AWS_SECRET_ACCESS_KEY=your-secret-key")
                lines.append("# AWS_REGION_NAME=us-east-1")
            else:
                lines.append(f"{provider_info.env_key}=your-api-key-here")
            
            # Add registration URL
            urls = {
                "deepseek": "https://platform.deepseek.com/",
                "openai": "https://platform.openai.com/api-keys",
                "anthropic": "https://console.anthropic.com/",
                "google": "https://aistudio.google.com/",
                "cohere": "https://dashboard.cohere.com/",
                "zhipu": "https://open.bigmodel.cn/",
                "moonshot": "https://api.moonshot.cn/",
                "alibaba": "https://dashscope.console.aliyun.com/",
                "baidu": "https://console.baidu.com/",
                "tencent": "https://console.cloud.tencent.com/",
                "minimax": "https://api.minimax.chat/",
                "lingyi": "https://api.lingyiwanwu.com/",
                "skywork": "https://www.tiangong.cn/",
                "doubao": "https://www.volcengine.com/",
                "stepfun": "https://platform.stepfun.com/",
            }
            if provider_name in urls:
                lines.append(f"# Register: {urls[provider_name]}")
            
            lines.append("")
        
        content = "\n".join(lines)
        with open(output_path, 'w') as f:
            f.write(content)
        
        return output_path
    
    def validate_configuration(self) -> Tuple[int, int, List[str]]:
        """Validate current configuration."""
        client = UnifiedClient(self.config_path)
        
        errors = []
        warnings = []
        
        # Check provider count
        available_providers = client.get_available_providers()
        if len(available_providers) < 18:
            errors.append(f"Expected 18+ providers, found {len(available_providers)}")
        
        # Check model count
        available_models = client.get_available_models()
        if len(available_models) < 50:
            errors.append(f"Expected 50+ models, found {len(available_models)}")
        
        # Check each provider has models
        for provider_name, provider_info in self.PROVIDERS.items():
            if provider_name == "local":
                continue
            provider_models = [m for m in available_models 
                             if provider_info.name in m.lower() or 
                             any(provider_info.name in cfg.provider.value 
                                 for m, cfg in client.DEFAULT_MODELS.items() 
                                 if m in available_models)]
            if not provider_models and provider_info.models:
                warnings.append(f"Provider '{provider_name}' has configured models but none found")
        
        # Check default provider
        default_provider = self.config.get("default_provider")
        if default_provider and default_provider not in available_providers:
            errors.append(f"Default provider '{default_provider}' not in available providers")
        
        return len(errors), len(warnings), errors + warnings
    
    def print_status(self):
        """Print configuration status."""
        print("\n" + "="*80)
        print("MODELHUB API KEY CONFIGURATION STATUS")
        print("="*80)
        print()
        
        configured = sum(1 for p in self.PROVIDERS.values() if p.configured)
        enabled = sum(1 for p in self.PROVIDERS.values() if p.enabled)
        total = len(self.PROVIDERS)
        
        print(f"Total Providers: {total}")
        print(f"Configured:      {configured}")
        print(f"Enabled:         {enabled}")
        print()
        
        # Print table header
        print(f"{'Provider':<25} {'Status':<12} {'Models':<8} {'Region':<10}")
        print("-"*60)
        
        for provider_name, provider_info in self.PROVIDERS.items():
            status = "✓ Configured" if provider_info.configured else "✗ Missing"
            if provider_info.enabled:
                status += " (enabled)"
            model_count = len(provider_info.models)
            region = provider_info.region or "-"
            
            name = provider_info.display_name
            print(f"{name:<25} {status:<12} {model_count:<8} {region:<10}")
        
        print()
        print("="*80)
        
        # Print missing keys
        missing = self.get_missing_keys()
        if missing:
            print(f"\n⚠️  Missing API Keys ({len(missing)} providers):")
            for provider_info, hint in missing:
                print(f"   • {provider_info.display_name}: {hint}")
        else:
            print("\n✓ All enabled providers have API keys configured")
        
        print()


def main():
    """Main entry point."""
    import argparse
    
    parser = argparse.ArgumentParser(
        description="ModelHub API Key Configuration & Validation"
    )
    parser.add_argument("--validate", action="store_true", help="Validate current configuration")
    parser.add_argument("--setup", action="store_true", help="Run interactive setup wizard")
    parser.add_argument("--test", action="store_true", help="Test all providers")
    parser.add_argument("--generate", action="store_true", help="Generate .env template")
    
    args = parser.parse_args()
    
    # Default: validate and show status
    if not any([args.validate, args.setup, args.test, args.generate]):
        args.validate = True
    
    manager = APIKeyManager()
    
    if args.validate:
        manager.print_status()
        error_count, warning_count, messages = manager.validate_configuration()
        
        if messages:
            print("\nValidation Results:")
            for msg in messages:
                print(f"   {'⚠️' if 'Warning' in msg else '❌'} {msg}")
        
        if error_count == 0:
            print(f"\n✓ Configuration valid ({warning_count} warnings)")
            return 0
        else:
            print(f"\n❌ Configuration has {error_count} errors")
            return 1
    
    if args.generate:
        env_file = manager.generate_env_file()
        print(f"✓ Generated .env template: {env_file}")
        print("   Edit the file and add your API keys")
        return 0
    
    if args.setup:
        print("Interactive setup not implemented yet.")
        print("Use --generate to create .env template, then edit it.")
        return 0
    
    if args.test:
        print("Testing all providers...")
        client = UnifiedClient()
        
        results = []
        for provider_name, provider_info in manager.PROVIDERS.items():
            try:
                if provider_info.configured:
                    results.append((provider_name, "✓", "API key present"))
                elif provider_name == "ollama":
                    results.append((provider_name, "?", "Local - install Ollama"))
                elif provider_name == "bedrock":
                    results.append((provider_name, "?", "AWS - configure credentials"))
                else:
                    results.append((provider_name, "✗", "API key missing"))
            except Exception as e:
                results.append((provider_name, "❌", str(e)))
        
        for name, status, msg in results:
            print(f"   {status} {name:<20} {msg}")
        
        return 0


if __name__ == "__main__":
    sys.exit(main())
