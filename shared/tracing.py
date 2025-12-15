"""Langfuse tracing setup for each framework.

Tracing is optional - enabled only when LANGFUSE_PUBLIC_KEY is set.
"""

import os


def _is_tracing_enabled() -> bool:
    """Check if Langfuse tracing is configured."""
    return bool(os.getenv("LANGFUSE_PUBLIC_KEY"))


def setup_langchain_tracing():
    """Set up Langfuse tracing for LangChain.

    Returns:
        CallbackHandler if tracing enabled, None otherwise.
        Pass the handler to LangChain's config={"callbacks": [handler]}

    Example:
        handler = setup_langchain_tracing()
        chain.invoke({"input": task}, config={"callbacks": [handler]} if handler else {})
    """
    if not _is_tracing_enabled():
        return None

    from langfuse.langchain import CallbackHandler
    return CallbackHandler()


def setup_autogen_tracing():
    """Set up Langfuse tracing for AutoGen.

    Auto-instruments all AutoGen calls via OpenTelemetry.
    Call once at the start of your agent.

    Example:
        setup_autogen_tracing()
        # Then use AutoGen normally - all calls are traced
    """
    if not _is_tracing_enabled():
        return

    from langfuse import Langfuse
    import openlit

    langfuse = Langfuse()
    openlit.init(tracer=langfuse._otel_tracer, disable_batch=True)


def setup_openai_tracing():
    """Set up Langfuse tracing for OpenAI.

    Returns:
        Traced OpenAI client if tracing enabled, regular client otherwise.

    Example:
        client = setup_openai_tracing()
        client.chat.completions.create(...)  # Automatically traced
    """
    from shared.config import get_llm_config
    config = get_llm_config()

    # OpenRouter requires extra headers for free models
    default_headers = {}
    if "openrouter" in config.api_base:
        default_headers = {
            "HTTP-Referer": "https://github.com/all-agentic-architectures",
            "X-Title": "All Agentic Architectures",
        }

    if not _is_tracing_enabled():
        from openai import OpenAI
        return OpenAI(
            api_key=config.api_key,
            base_url=config.api_base,
            default_headers=default_headers if default_headers else None
        )

    from langfuse.openai import OpenAI
    return OpenAI(
        api_key=config.api_key,
        base_url=config.api_base,
        default_headers=default_headers if default_headers else None
    )
