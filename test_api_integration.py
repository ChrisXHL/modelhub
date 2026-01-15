#!/usr/bin/env python3
"""
ModelHub API Integration Tests
===============================
Comprehensive integration tests for all 19 providers.

IMPORTANT: These tests make REAL API calls and may incur costs.
Set your API keys before running these tests.

Usage:
    # Set environment variables
    export DEEPSEEK_API_KEY="sk-..."
    export OPENAI_API_KEY="sk-..."
    export ANTHROPIC_API_KEY="sk-..."
    # ... etc for all providers

    # Run tests
    python test_api_integration.py --all           # Test all providers
    python test_api_integration.py --provider deepseek  # Test specific provider
    python test_api_integration.py --quick         # Quick smoke test
"""
import os
import sys
import json
import time
import argparse
from datetime import datetime
from typing import Dict, List, Optional, Tuple
from dataclasses import dataclass, field
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent / "src"))

from unified_client import UnifiedClient, Provider


@dataclass
class TestResult:
    """Result of a single test."""
    provider: str
    model: str
    success: bool
    response_time: float
    response_length: int
    error: Optional[str] = None
    response_preview: Optional[str] = None


@dataclass
class ProviderResult:
    """Aggregated result for a provider."""
    provider: str
    tests_run: int = 0
    tests_passed: int = 0
    tests_failed: int = 0
    avg_response_time: float = 0.0
    results: List[TestResult] = field(default_factory=list)


class APIIntegrationTester:
    """Comprehensive API integration testing for all providers."""
    
    # Test prompts for different scenarios
    TEST_PROMPTS = {
        "simple": "Respond with exactly one word: 'Hello'",
        "reasoning": "Solve this: What is 15 + 27? Show your reasoning step by step.",
        "coding": "Write a Python function that calculates fibonacci numbers.",
        "chinese": "用中文回答：你叫什么名字？",
        "creative": "Write a short poem about coding.",
    }
    
    # Provider configurations for testing
    PROVIDER_CONFIGS = {
        "deepseek": {
            "model": "deepseek-chat",
            "env_key": "DEEPSEEK_API_KEY",
            "test_prompts": ["simple", "reasoning", "creative"]
        },
        "openai": {
            "model": "gpt-4o",
            "env_key": "OPENAI_API_KEY",
            "test_prompts": ["simple", "reasoning", "coding"]
        },
        "anthropic": {
            "model": "claude-3-5-sonnet",
            "env_key": "ANTHROPIC_API_KEY",
            "test_prompts": ["simple", "reasoning", "creative"]
        },
        "google": {
            "model": "gemini-1.5-pro",
            "env_key": "GOOGLE_API_KEY",
            "test_prompts": ["simple", "reasoning"]
        },
        "cohere": {
            "model": "command-r-plus",
            "env_key": "COHERE_API_KEY",
            "test_prompts": ["simple", "reasoning"]
        },
        "azure": {
            "model": "azure-gpt-4o",
            "env_key": "AZURE_API_KEY",
            "test_prompts": ["simple", "reasoning"]
        },
        "bedrock": {
            "model": "bedrock-claude-35",
            "env_key": "AWS_ACCESS_KEY_ID",
            "test_prompts": ["simple", "reasoning"],
            "requires": ["AWS_SECRET_ACCESS_KEY", "AWS_REGION_NAME"]
        },
        "ollama": {
            "model": "llama3",
            "env_key": "OLLAMA_API_KEY",
            "test_prompts": ["simple", "chinese"],
            "note": "Requires Ollama to be running locally"
        },
        "zhipu": {
            "model": "glm-4-plus",
            "env_key": "ZHIPU_API_KEY",
            "test_prompts": ["simple", "chinese"]
        },
        "moonshot": {
            "model": "moonshot-v1-128k",
            "env_key": "MOONSHOT_API_KEY",
            "test_prompts": ["simple", "chinese"]
        },
        "alibaba": {
            "model": "qwen-max",
            "env_key": "ALIBABA_API_KEY",
            "test_prompts": ["simple", "chinese"]
        },
        "baidu": {
            "model": "ernie-bot-4-5",
            "env_key": "BAIDU_API_KEY",
            "test_prompts": ["simple", "chinese"]
        },
        "tencent": {
            "model": "hunyuan-a",
            "env_key": "TENCENT_API_KEY",
            "test_prompts": ["simple", "chinese"]
        },
        "minimax": {
            "model": "abab-6-5-chat",
            "env_key": "MINIMAX_API_KEY",
            "test_prompts": ["simple", "chinese"]
        },
        "lingyi": {
            "model": "yi-34b-chat",
            "env_key": "LINGYI_API_KEY",
            "test_prompts": ["simple", "chinese"]
        },
        "skywork": {
            "model": "skywork-13b",
            "env_key": "SKYWORK_API_KEY",
            "test_prompts": ["simple", "chinese"]
        },
        "doubao": {
            "model": "doubao-pro-32k",
            "env_key": "BYTEDANCE_API_KEY",
            "test_prompts": ["simple", "chinese"]
        },
        "stepfun": {
            "model": "step-1-vision",
            "env_key": "STEPFUN_API_KEY",
            "test_prompts": ["simple", "chinese"]
        }
    }
    
    def __init__(self):
        self.client = UnifiedClient()
        self.results: Dict[str, ProviderResult] = {}
    
    def check_api_key(self, provider: str) -> Tuple[bool, str]:
        """Check if API key is configured."""
        config = self.PROVIDER_CONFIGS.get(provider)
        if not config:
            return False, f"Unknown provider: {provider}"
        
        # Special cases
        if provider == "ollama":
            return True, "Ollama (local - no API key needed)"
        
        if provider == "bedrock":
            has_aws = all([
                os.environ.get("AWS_ACCESS_KEY_ID"),
                os.environ.get("AWS_SECRET_ACCESS_KEY"),
                os.environ.get("AWS_REGION_NAME")
            ])
            if has_aws:
                return True, "AWS credentials configured"
            return False, "AWS credentials not configured"
        
        # Check environment variable
        env_key = config.get("env_key")
        api_key = os.environ.get(env_key)
        
        if api_key and api_key.strip() and api_key != "your-api-key-here":
            return True, f"API key found: {env_key}"
        
        return False, f"API key not set: {env_key}"
    
    def test_provider(self, provider: str, model: str, prompt: str) -> TestResult:
        """Test a single provider with a prompt."""
        start_time = time.time()
        error = None
        response_preview = None
        response_length = 0
        
        try:
            response = self.client.complete(
                messages=[{"role": "user", "content": prompt}],
                provider=provider,
                model=model,
                max_tokens=500
            )
            
            response_length = len(response)
            response_preview = response[:200] + "..." if len(response) > 200 else response
            
        except Exception as e:
            error = str(e)
            response_preview = error
        
        response_time = time.time() - start_time
        
        return TestResult(
            provider=provider,
            model=model,
            success=error is None,
            response_time=response_time,
            response_length=response_length,
            error=error,
            response_preview=response_preview
        )
    
    def run_provider_tests(self, provider: str, test_prompts: List[str]) -> ProviderResult:
        """Run all tests for a provider."""
        result = ProviderResult(provider=provider)
        config = self.PROVIDER_CONFIGS[provider]
        model = config["model"]
        
        print(f"\n{'='*60}")
        print(f"Testing Provider: {provider}")
        print(f"Model: {model}")
        print(f"{'='*60}")
        
        # Check API key
        has_key, key_status = self.check_api_key(provider)
        if not has_key:
            print(f"\n⚠️  SKIPPED: {key_status}")
            result.tests_run = 1
            result.tests_failed = 1
            result.results.append(TestResult(
                provider=provider,
                model=model,
                success=False,
                response_time=0,
                response_length=0,
                error=key_status
            ))
            return result
        
        print(f"\n✓ {key_status}")
        print(f"Running {len(test_prompts)} test(s)...\n")
        
        for i, prompt_key in enumerate(test_prompts, 1):
            prompt = self.TEST_PROMPTS[prompt_key]
            print(f"  Test {i}/{len(test_prompts)} [{prompt_key}]: ", end="", flush=True)
            
            test_result = self.test_provider(provider, model, prompt)
            result.results.append(test_result)
            result.tests_run += 1
            
            if test_result.success:
                result.tests_passed += 1
                print(f"✓ {test_result.response_time:.2f}s | {test_result.response_length} chars")
            else:
                result.tests_failed += 1
                print(f"✗ {test_result.error[:50]}...")
        
        # Calculate stats
        if result.results:
            successful = [r for r in result.results if r.success]
            if successful:
                result.avg_response_time = sum(r.response_time for r in successful) / len(successful)
        
        return result
    
    def run_all_tests(self, providers: Optional[List[str]] = None) -> Dict[str, ProviderResult]:
        """Run tests for all or specified providers."""
        if providers is None:
            providers = list(self.PROVIDER_CONFIGS.keys())
        
        print("\n" + "="*80)
        print("MODELHUB API INTEGRATION TEST SUITE")
        print(f"Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        print(f"Providers to test: {len(providers)}")
        print("="*80)
        
        self.results = {}
        total_passed = 0
        total_failed = 0
        
        for provider in providers:
            if provider in self.PROVIDER_CONFIGS:
                config = self.PROVIDER_CONFIGS[provider]
                result = self.run_provider_tests(provider, config["test_prompts"])
                self.results[provider] = result
                total_passed += result.tests_passed
                total_failed += result.tests_failed
        
        # Print summary
        self.print_summary(total_passed, total_failed)
        
        return self.results
    
    def print_summary(self, total_passed: int, total_failed: int):
        """Print test summary."""
        print("\n" + "="*80)
        print("TEST SUMMARY")
        print("="*80)
        
        print(f"\n{'Provider':<15} {'Tests':<8} {'Passed':<8} {'Failed':<8} {'Avg Time':<10}")
        print("-"*55)
        
        for provider, result in self.results.items():
            status = "✓" if result.tests_failed == 0 else "⚠"
            print(f"{provider:<15} {result.tests_run:<8} {result.tests_passed:<8} {result.tests_failed:<8} {result.avg_response_time:.2f}s{'':<4}")
        
        print("-"*55)
        print(f"{'TOTAL':<15} {total_passed + total_failed:<8} {total_passed:<8} {total_failed:<8}")
        
        print("\n" + "="*80)
        print(f"RESULTS: {total_passed} passed, {total_failed} failed")
        print("="*80)
        
        # Save results
        self.save_results()
    
    def save_results(self):
        """Save test results to JSON file."""
        output = {
            "timestamp": datetime.now().isoformat(),
            "summary": {
                "total_providers": len(self.results),
                "total_tests": sum(r.tests_run for r in self.results.values()),
                "passed": sum(r.tests_passed for r in self.results.values()),
                "failed": sum(r.tests_failed for r in self.results.values())
            },
            "providers": {}
        }
        
        for provider, result in self.results.items():
            output["providers"][provider] = {
                "tests_run": result.tests_run,
                "tests_passed": result.tests_passed,
                "tests_failed": result.tests_failed,
                "avg_response_time": result.avg_response_time,
                "results": [
                    {
                        "model": r.model,
                        "success": r.success,
                        "response_time": r.response_time,
                        "response_length": r.response_length,
                        "error": r.error,
                        "preview": r.response_preview
                    }
                    for r in result.results
                ]
            }
        
        with open("test_results.json", "w", encoding="utf-8") as f:
            json.dump(output, f, indent=2, ensure_ascii=False)
        
        print(f"\n📄 Results saved to: test_results.json")
    
    def quick_test(self):
        """Run a quick smoke test with DeepSeek only."""
        print("\nRunning quick smoke test with DeepSeek...\n")
        
        has_key, status = self.check_api_key("deepseek")
        if not has_key:
            print(f"⚠️  DeepSeek API key not configured: {status}")
            print("\nTo run this test:")
            print("  export DEEPSEEK_API_KEY='sk-your-key'")
            print("  python test_api_integration.py --quick")
            return
        
        result = self.run_provider_tests("deepseek", ["simple"])
        
        if result.tests_passed > 0:
            print("\n✓ Quick test PASSED - DeepSeek is working!")
        else:
            print("\n✗ Quick test FAILED - Check your API key")
    
    def generate_report(self) -> str:
        """Generate a markdown report."""
        report = """# ModelHub API Integration Test Report

## Overview

"""
        if not self.results:
            return "No test results available. Run tests first."
        
        total = sum(r.tests_run for r in self.results.values())
        passed = sum(r.tests_passed for r in self.results.values())
        failed = sum(r.tests_failed for r in self.results.values())
        
        report += f"""
| Metric | Value |
|--------|-------|
| Providers Tested | {len(self.results)} |
| Total Tests | {total} |
| Passed | {passed} |
| Failed | {failed} |
| Pass Rate | {(passed/total*100) if total > 0 else 0:.1f}% |

## Provider Results

| Provider | Tests | Passed | Failed | Avg Time |
|----------|-------|--------|--------|----------|
"""
        
        for provider, result in self.results.items():
            status = "✅" if result.tests_failed == 0 else "⚠️"
            report += f"| {status} {provider:<12} | {result.tests_run:<5} | {result.tests_passed:<5} | {result.tests_failed:<5} | {result.avg_response_time:.2f}s |\n"
        
        report += "\n## Details\n\n"
        
        for provider, result in self.results.items():
            report += f"### {provider}\n\n"
            for r in result.results:
                if r.success:
                    report += f"- ✅ `{r.model}`: {r.response_time:.2f}s, {r.response_length} chars\n"
                else:
                    report += f"- ❌ `{r.model}`: {r.error}\n"
            report += "\n"
        
        return report


def main():
    parser = argparse.ArgumentParser(
        description="ModelHub API Integration Tests",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python test_api_integration.py --all           Test all providers
  python test_api_integration.py --provider openai  Test only OpenAI
  python test_api_integration.py --quick         Quick smoke test
  python test_api_integration.py --report        Generate markdown report
        """
    )
    
    parser.add_argument("--all", action="store_true", help="Test all providers")
    parser.add_argument("--provider", type=str, help="Test specific provider(s), comma-separated")
    parser.add_argument("--quick", action="store_true", help="Quick smoke test")
    parser.add_argument("--report", action="store_true", help="Generate markdown report")
    
    args = parser.parse_args()
    
    tester = APIIntegrationTester()
    
    if args.quick:
        tester.quick_test()
    elif args.report:
        print(tester.generate_report())
    elif args.provider:
        providers = [p.strip() for p in args.provider.split(",")]
        tester.run_all_tests(providers)
    elif args.all:
        tester.run_all_tests()
    else:
        # Default: show help
        parser.print_help()
        
        print("\n" + "="*60)
        print("QUICK STATUS CHECK")
        print("="*60)
        
        client = UnifiedClient()
        print(f"\nProviders configured: {len(client.get_available_providers())}")
        print(f"Models available: {len(client.get_available_models())}")
        
        print("\nAPI Key Status:")
        for provider, config in tester.PROVIDER_CONFIGS.items():
            has_key, status = tester.check_api_key(provider)
            icon = "✓" if has_key else "✗"
            print(f"  {icon} {provider:<12} {status}")


if __name__ == "__main__":
    main()
