"""Token-counting helpers for week 1.

STUB. You implement these. Do not paste in someone else's tokenizer: the point
of week 1 is to know exactly where every input token comes from.

Reference: Anthropic token counting docs, and `client.messages.count_tokens(...)`
in the `anthropic` Python SDK. It accepts the same `system`, `tools` and
`messages` arguments as `messages.create` and returns `input_tokens`.
"""

from __future__ import annotations

import os
from dataclasses import dataclass, field
from typing import Any

from anthropic import Anthropic

MODEL = os.environ.get("COUNT_TOKENS_MODEL", "claude-sonnet-5-5")

# The five buckets every turn must be split into. Do not add an "other" bucket.
BUCKETS = ("system", "tools", "history", "tool_results", "output")


@dataclass
class TurnTokens:
    """Token counts for a single assistant turn."""

    conversation_id: str
    turn_index: int
    system: int = 0
    tools: int = 0
    history: int = 0
    tool_results: int = 0
    output: int = 0
    # What the logged usage said, so you can check your split adds up.
    logged_input_tokens: int | None = None
    logged_output_tokens: int | None = None
    logged_cache_read_tokens: int | None = None
    logged_cache_write_tokens: int | None = None
    notes: list[str] = field(default_factory=list)

    @property
    def input_total(self) -> int:
        return self.system + self.tools + self.history + self.tool_results


def get_client() -> Anthropic:
    """Return an Anthropic client. Reads ANTHROPIC_API_KEY from the environment."""
    return Anthropic()


def count_input_tokens(
    client: Anthropic,
    *,
    system: str | list[dict[str, Any]] | None = None,
    tools: list[dict[str, Any]] | None = None,
    messages: list[dict[str, Any]] | None = None,
    model: str = MODEL,
) -> int:
    """Return the input token count for one request shape.

    TODO: implement with client.messages.count_tokens.
    Think about: the API requires at least one message. How do you count
    `system` or `tools` on their own without that minimal message skewing
    your numbers?
    """
    raise NotImplementedError


def split_turn(
    client: Anthropic,
    *,
    conversation_id: str,
    turn_index: int,
    system: str | list[dict[str, Any]],
    tools: list[dict[str, Any]],
    messages: list[dict[str, Any]],
    output_text: str,
) -> TurnTokens:
    """Split one turn's tokens into the five BUCKETS.

    TODO: implement. Suggested approach is incremental differencing:
    count with nothing, then add system, then tools, then messages, and
    attribute each delta to a bucket. Tool results live inside `messages`
    as `tool_result` blocks, so you must separate them from plain history.

    Write down in the notebook why differencing is more honest than
    counting each piece in isolation.
    """
    raise NotImplementedError


def cache_hit_rate(cache_read_tokens: int, cache_write_tokens: int, uncached_input_tokens: int) -> float:
    """Return the cache hit rate for a set of turns.

    TODO: implement, and state your definition in the notebook.
    "Hit rate" can be defined over requests or over tokens. Pick one,
    justify it, and use it consistently.
    """
    raise NotImplementedError
