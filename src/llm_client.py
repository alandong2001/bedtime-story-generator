"""OpenAI LLM client wrapper."""

import os
import openai
from typing import Optional


def call_model(
    prompt: str,
    system_prompt: Optional[str] = None,
    max_tokens: int = 3000,
    temperature: float = 0.7
) -> str:
    """
    Call the OpenAI model with optional system prompt.

    Args:
        prompt: The user prompt to send
        system_prompt: Optional system prompt for context
        max_tokens: Maximum tokens in response
        temperature: Sampling temperature (higher = more creative)

    Returns:
        The model's response text
    """
    openai.api_key = os.getenv("OPENAI_API_KEY")

    messages = []
    if system_prompt:
        messages.append({"role": "system", "content": system_prompt})
    messages.append({"role": "user", "content": prompt})

    resp = openai.ChatCompletion.create(
        model="gpt-3.5-turbo",
        messages=messages,
        stream=False,
        max_tokens=max_tokens,
        temperature=temperature,
    )
    return resp.choices[0].message["content"]  # type: ignore
