"""
LLM Configuration for AI Agents
"""
import os
from typing import Dict, List, Optional
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# LLM Provider Configuration
LLM_PROVIDERS = {
    "openai": {
        "api_key_env": "OPENAI_API_KEY",
        "models": [
            "gpt-4-turbo-preview",
            "gpt-4",
            "gpt-3.5-turbo",
            "gpt-3.5-turbo-16k"
        ],
        "default_model": "gpt-4-turbo-preview",
        "max_tokens": 4096,
        "temperature": 0.1
    },
    "anthropic": {
        "api_key_env": "ANTHROPIC_API_KEY",
        "models": [
            "claude-3-opus-20240229",
            "claude-3-sonnet-20240229",
            "claude-3-haiku-20240307",
            "claude-2.1"
        ],
        "default_model": "claude-3-sonnet-20240229",
        "max_tokens": 4096,
        "temperature": 0.1
    },
    "google": {
        "api_key_env": "GOOGLE_API_KEY",
        "models": [
            "gemini-pro",
            "gemini-pro-vision"
        ],
        "default_model": "gemini-pro",
        "max_tokens": 4096,
        "temperature": 0.1
    },
    "ollama": {
        "base_url": "http://localhost:11434",
        "models": [
            "llama2",
            "codellama",
            "mistral",
            "neural-chat"
        ],
        "default_model": "llama2",
        "max_tokens": 4096,
        "temperature": 0.1
    }
}

# Agent Configuration
AGENT_CONFIG = {
    "data_analyst": {
        "description": "Analyzes datasets and provides statistical insights",
        "preferred_models": ["gpt-4-turbo-preview", "claude-3-opus-20240229"],
        "max_context_length": 8000,
        "system_prompt_file": "prompts/data_analysis.txt"
    },
    "chart_interpreter": {
        "description": "Interprets charts and visualizations",
        "preferred_models": ["gpt-4-turbo-preview", "claude-3-sonnet-20240229"],
        "max_context_length": 6000,
        "system_prompt_file": "prompts/chart_interpretation.txt"
    },
    "insight_generator": {
        "description": "Generates business insights and recommendations",
        "preferred_models": ["gpt-4", "claude-3-opus-20240229"],
        "max_context_length": 10000,
        "system_prompt_file": "prompts/insight_generation.txt"
    },
    "report_writer": {
        "description": "Creates comprehensive analytical reports",
        "preferred_models": ["gpt-4-turbo-preview", "claude-3-sonnet-20240229"],
        "max_context_length": 12000,
        "system_prompt_file": "prompts/report_writing.txt"
    }
}

# Default Settings
DEFAULT_SETTINGS = {
    "provider": "openai",
    "model": "gpt-4-turbo-preview",
    "temperature": 0.1,
    "max_tokens": 4096,
    "stream": True,
    "timeout": 30
}

def get_api_key(provider: str) -> Optional[str]:
    """Get API key for a specific provider"""
    if provider in LLM_PROVIDERS:
        env_var = LLM_PROVIDERS[provider].get("api_key_env")
        if env_var:
            return os.getenv(env_var)
    return None

def get_available_models(provider: str) -> List[str]:
    """Get available models for a provider"""
    return LLM_PROVIDERS.get(provider, {}).get("models", [])

def get_provider_config(provider: str) -> Dict:
    """Get configuration for a specific provider"""
    return LLM_PROVIDERS.get(provider, {})

def is_provider_available(provider: str) -> bool:
    """Check if a provider is available (has API key or is local)"""
    if provider == "ollama":
        return True  # Assume local Ollama is available
    return get_api_key(provider) is not None

def get_available_providers() -> List[str]:
    """Get list of available providers"""
    return [provider for provider in LLM_PROVIDERS.keys() if is_provider_available(provider)]

# Cost tracking (approximate costs per 1K tokens)
COST_PER_1K_TOKENS = {
    "gpt-4-turbo-preview": {"input": 0.01, "output": 0.03},
    "gpt-4": {"input": 0.03, "output": 0.06},
    "gpt-3.5-turbo": {"input": 0.0015, "output": 0.002},
    "claude-3-opus-20240229": {"input": 0.015, "output": 0.075},
    "claude-3-sonnet-20240229": {"input": 0.003, "output": 0.015},
    "claude-3-haiku-20240307": {"input": 0.00025, "output": 0.00125},
    "gemini-pro": {"input": 0.0005, "output": 0.0015}
}

def estimate_cost(model: str, input_tokens: int, output_tokens: int) -> float:
    """Estimate cost for a model call"""
    if model not in COST_PER_1K_TOKENS:
        return 0.0
    
    costs = COST_PER_1K_TOKENS[model]
    input_cost = (input_tokens / 1000) * costs["input"]
    output_cost = (output_tokens / 1000) * costs["output"]
    return input_cost + output_cost
