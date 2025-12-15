"""LLM configuration utilities."""

import os
from dataclasses import dataclass
from pathlib import Path

# Load .env file from project root
from dotenv import load_dotenv
env_path = Path(__file__).parent.parent / ".env"
load_dotenv(env_path)


@dataclass
class LLMConfig:
    """Configuration for LLM API access."""
    api_key: str
    api_base: str
    model_name: str


def get_llm_config() -> LLMConfig:
    """Get LLM configuration from environment variables.

    Environment variables:
        OPENAI_API_KEY: API key (required) - works with any OpenAI-compatible API
        OPENAI_API_BASE: Base URL (default: Gemini OpenAI-compatible endpoint)
        MODEL_NAME: Model to use (default: gemma-3-27b)

    Returns:
        LLMConfig with API settings

    Raises:
        ValueError: If OPENAI_API_KEY is not set
    """
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        raise ValueError("OPENAI_API_KEY environment variable is required")

    return LLMConfig(
        api_key=api_key,
        api_base=os.getenv("OPENAI_API_BASE", "https://generativelanguage.googleapis.com/v1beta/openai/"),
        model_name=os.getenv("MODEL_NAME", "gemma-3-27b"),
    )


def get_openai_client():
    """Get an OpenAI client configured from environment variables.

    Returns:
        OpenAI client instance
    """
    from openai import OpenAI

    config = get_llm_config()
    return OpenAI(
        api_key=config.api_key,
        base_url=config.api_base,
    )
