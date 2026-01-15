#!/usr/bin/env python3
"""
ModelHub Infrastructure Test Suite
Tests client initialization, provider configuration, and model availability.
"""
import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from unified_client import UnifiedClient, Provider
from datetime import datetime


def test_client_initialization():
    """Test 1: Client initialization"""
    client = UnifiedClient('config.yaml')
    assert client.config is not None, "Config not loaded"
    assert client.config.get('default_provider') == 'deepseek', "Wrong default provider"
    assert client.config.get('default_model') == 'deepseek-chat', "Wrong default model"
    print("[PASS] Test 1: Client initialization")


def test_provider_count():
    """Test 2: Provider count"""
    client = UnifiedClient('config.yaml')
    providers = client.get_available_providers()
    assert len(providers) >= 18, f"Expected 18+ providers, got {len(providers)}"
    print(f"[PASS] Test 2: Provider count ({len(providers)} providers)")


def test_model_count():
    """Test 3: Model count"""
    client = UnifiedClient('config.yaml')
    models = client.get_available_models()
    assert len(models) >= 50, f"Expected 50+ models, got {len(models)}"
    print(f"[PASS] Test 3: Model count ({len(models)} models)")


def test_stepfun_enum():
    """Test 4: STEPFUN enum"""
    assert hasattr(Provider, 'STEPFUN'), "Provider.STEPFUN not found"
    assert Provider.STEPFUN.value == 'stepfun', "STEPFUN value incorrect"
    print("[PASS] Test 4: STEPFUN enum")


def test_all_providers():
    """Test 5: All providers can be resolved (excluding LOCAL which has no models)"""
    client = UnifiedClient('config.yaml')
    providers = client.get_available_providers()
    models = client.get_available_models()
    
    for p in providers:
        if p == 'local':
            continue  # LOCAL has no default models
        provider_models = [m for m in models if client.DEFAULT_MODELS[m].provider.value == p]
        assert len(provider_models) > 0, f"No models for provider: {p}"
    
    print(f"[PASS] Test 5: All {len([p for p in providers if p != 'local'])} providers have models")


def test_environment_variables():
    """Test 6: Environment variables defined"""
    client = UnifiedClient('config.yaml')
    env_vars = set()
    for model_name, config in client.DEFAULT_MODELS.items():
        env_vars.add(config.api_key_env)
    assert len(env_vars) >= 18, f"Expected 18+ env vars, got {len(env_vars)}"
    print(f"[PASS] Test 6: Environment variables ({len(env_vars)} defined)")


def test_hot_models():
    """Test 7: Hot models configuration"""
    client = UnifiedClient('config.yaml')
    hot_models = [
        ('deepseek', 'deepseek-chat'),
        ('openai', 'gpt-4o'),
        ('anthropic', 'claude-3-5-sonnet'),
        ('zhipu', 'glm-4-plus'),
        ('moonshot', 'moonshot-v1-128k'),
        ('alibaba', 'qwen-max'),
    ]
    
    for provider, model in hot_models:
        assert model in client.DEFAULT_MODELS, f"Model not found: {model}"
        cfg = client.DEFAULT_MODELS[model]
        assert cfg.api_key_env, f"No API key env for {model}"
    
    print(f"[PASS] Test 7: Hot models ({len(hot_models)} models verified)")


def test_chinese_providers():
    """Test 8: Chinese providers"""
    client = UnifiedClient('config.yaml')
    cn_providers = ['zhipu', 'moonshot', 'alibaba', 'baidu', 'tencent', 
                   'minimax', 'lingyi', 'skywork', 'doubao', 'stepfun']
    
    for p in cn_providers:
        provider_enum = Provider(p)
        models = client.get_available_models()
        provider_models = [m for m in models if client.DEFAULT_MODELS[m].provider == provider_enum]
        assert len(provider_models) > 0, f"No models for Chinese provider: {p}"
    
    print(f"[PASS] Test 8: Chinese providers ({len(cn_providers)} providers)")


def main():
    """Run all tests"""
    print("="*80)
    print("MODELHUB INFRASTRUCTURE TEST SUITE")
    print(f"Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("="*80)
    print()
    
    tests = [
        test_client_initialization,
        test_provider_count,
        test_model_count,
        test_stepfun_enum,
        test_all_providers,
        test_environment_variables,
        test_hot_models,
        test_chinese_providers,
    ]
    
    passed = 0
    failed = 0
    
    for test in tests:
        try:
            test()
            passed += 1
        except AssertionError as e:
            print(f"[FAIL] {test.__name__}: {e}")
            failed += 1
        except Exception as e:
            print(f"[ERROR] {test.__name__}: {e}")
            failed += 1
    
    print()
    print("="*80)
    print(f"RESULTS: {passed} passed, {failed} failed")
    print("="*80)
    
    return failed == 0


if __name__ == '__main__':
    success = main()
    sys.exit(0 if success else 1)
