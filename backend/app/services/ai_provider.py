"""AI provider abstraction.

All supported providers expose an OpenAI-compatible chat completion endpoint,
so a single client wrapper is enough. New providers can be added by setting
their API key in the environment — see config.py.
"""
from __future__ import annotations

import logging
from typing import List

from flask import current_app
from openai import OpenAI

logger = logging.getLogger(__name__)


REWRITE_PROMPTS = {
    "mild": (
        "You are a writing assistant. Rewrite the following text to improve "
        "fluency and clarity while preserving the original meaning. Keep the "
        "tone academic and concise."
    ),
    "standard": (
        "You are a paraphrasing assistant. Rewrite the following text so that "
        "the surface form differs significantly from the original while keeping "
        "the meaning faithful. Use academic vocabulary."
    ),
    "aggressive": (
        "You are an aggressive paraphrasing assistant. Restructure the following "
        "text — change sentence order, word choice, and syntactic patterns — "
        "while strictly preserving the underlying meaning."
    ),
}


def get_available_providers() -> List[dict]:
    """Return the list of providers with a configured API key."""
    providers = current_app.config.get("AI_PROVIDERS", {}) or {}
    return [
        {"name": key, "display_name": cfg.get("display_name", key)}
        for key, cfg in providers.items()
    ]


def rewrite_text(text: str, provider_name: str, mode: str = "standard") -> str:
    """Send the text to the chosen provider and return the rewritten output."""
    providers = current_app.config.get("AI_PROVIDERS", {}) or {}
    cfg = providers.get(provider_name)
    if not cfg:
        raise ValueError(f"Provider '{provider_name}' is not configured.")

    system_prompt = REWRITE_PROMPTS.get(mode, REWRITE_PROMPTS["standard"])

    client = OpenAI(api_key=cfg["api_key"], base_url=cfg["base_url"])
    resp = client.chat.completions.create(
        model=cfg["model"],
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": text},
        ],
        temperature=0.7,
    )
    if not resp.choices:
        raise RuntimeError("Provider returned no choices.")
    return (resp.choices[0].message.content or "").strip()
