"""OpenAI LLM client wrapper."""

import os
from openai import OpenAI
from typing import Optional
from dotenv import load_dotenv

load_dotenv()

# Available models (default: gpt-3.5-turbo as per assignment requirement)
AVAILABLE_MODELS = {
    "gpt-3.5-turbo": "Fast and affordable (default)",
    "gpt-4o-mini": "Better quality, balanced cost",
    "gpt-4o": "Best quality, highest cost",
}

DEFAULT_MODEL = "gpt-3.5-turbo"

# Global model setting (can be changed at runtime)
_current_model = DEFAULT_MODEL


def set_model(model: str) -> None:
    """Set the model to use for story generation."""
    global _current_model
    if model in AVAILABLE_MODELS:
        _current_model = model
    else:
        raise ValueError(f"Invalid model. Choose from: {list(AVAILABLE_MODELS.keys())}")


def get_model() -> str:
    """Get the currently selected model."""
    return _current_model


def get_available_models() -> dict:
    """Get dict of available models and descriptions."""
    return AVAILABLE_MODELS


def call_model(
    prompt: str,
    system_prompt: Optional[str] = None,
    max_tokens: int = 3000,
    temperature: float = 0.7,
    model: Optional[str] = None
) -> str:
    """
    Call the OpenAI model with optional system prompt.

    Args:
        prompt: The user prompt to send
        system_prompt: Optional system prompt for context
        max_tokens: Maximum tokens in response
        temperature: Sampling temperature (higher = more creative)
        model: Optional model override (uses global setting if not specified)

    Returns:
        The model's response text
    """
    client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

    messages = []
    if system_prompt:
        messages.append({"role": "system", "content": system_prompt})
    messages.append({"role": "user", "content": prompt})

    use_model = model or _current_model

    resp = client.chat.completions.create(
        model=use_model,
        messages=messages,
        max_tokens=max_tokens,
        temperature=temperature,
    )
    return resp.choices[0].message.content
