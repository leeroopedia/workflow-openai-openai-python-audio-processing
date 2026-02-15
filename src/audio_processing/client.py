"""
OpenAI client initialization for audio processing.

Provides factory functions for creating synchronous and asynchronous
OpenAI clients configured for audio API usage.
"""

from __future__ import annotations

import logging
from typing import Optional

from openai import OpenAI, AsyncOpenAI

logger = logging.getLogger(__name__)


def create_client(
    api_key: Optional[str] = None,
    organization: Optional[str] = None,
    base_url: Optional[str] = None,
    max_retries: int = 2,
) -> OpenAI:
    """Create a synchronous OpenAI client.

    Args:
        api_key: OpenAI API key. Falls back to ``OPENAI_API_KEY`` env var.
        organization: Optional organization ID.
        base_url: Optional custom base URL for the API.
        max_retries: Maximum number of automatic retries on transient errors.

    Returns:
        A configured :class:`openai.OpenAI` client instance.
    """
    client = OpenAI(
        api_key=api_key,
        organization=organization,
        base_url=base_url,
        max_retries=max_retries,
    )
    logger.info("Initialized synchronous OpenAI client")
    return client


def create_async_client(
    api_key: Optional[str] = None,
    organization: Optional[str] = None,
    base_url: Optional[str] = None,
    max_retries: int = 2,
) -> AsyncOpenAI:
    """Create an asynchronous OpenAI client.

    Args:
        api_key: OpenAI API key. Falls back to ``OPENAI_API_KEY`` env var.
        organization: Optional organization ID.
        base_url: Optional custom base URL for the API.
        max_retries: Maximum number of automatic retries on transient errors.

    Returns:
        A configured :class:`openai.AsyncOpenAI` client instance.
    """
    client = AsyncOpenAI(
        api_key=api_key,
        organization=organization,
        base_url=base_url,
        max_retries=max_retries,
    )
    logger.info("Initialized asynchronous OpenAI client")
    return client
