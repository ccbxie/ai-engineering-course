"""Token-counting helpers for week 1.

STUB. You implement these.

Free tools only: no paid API calls anywhere in this course.
- If the stage conversations you sample ran on an OpenAI model (Azure OpenAI),
  `tiktoken` gives exact counts offline. Find the model's encoding with
  `tiktoken.encoding_for_model(...)` and confirm it matches the deployment.
- If they ran on Claude (Anthropic Foundry), Claude's tokenizer is not public.
  Use the billed usage the assistant already logs as ground truth, and split it
  into buckets by differencing (see `split_turn_from_usage`). Label every
  Claude bucket split as an estimate.

Either way, the logged usage is the reference your numbers must reconcile to.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

import tiktoken

# The five buckets every turn must be split into. Do not add an "other" bucket.
BUCKETS = ("system", "tools", "history", "tool_results", "output")


@dataclass
class TurnTokens:
    """Token counts for a single assistant turn."""

    conversation_id: str
    turn_index: int
    model: str = ""
    method: str = ""  # "tiktoken-exact" or "usage-differencing-estimate"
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


def get_encoding(model: str) -> tiktoken.Encoding:
    """Return the tiktoken encoding for an OpenAI model name.

    TODO: implement. Azure deployment names are not model names. Map the
    deployment the assistant uses to the underlying model first.
    """
    raise NotImplementedError


def count_text(enc: tiktoken.Encoding, text: str) -> int:
    """Return the token count of a plain string.

    TODO: implement.
    """
    raise NotImplementedError


def count_chat_overhead(enc: tiktoken.Encoding, messages: list[dict[str, Any]]) -> int:
    """Return the tokens the chat format adds on top of message content.

    TODO: implement. Each message carries role and separator tokens that are
    billed but never appear in your text. Find out how many per message for
    your model, and prove it by reconciling against logged usage.
    """
    raise NotImplementedError


def count_tool_definitions(enc: tiktoken.Encoding, tools: list[dict[str, Any]]) -> int:
    """Return the tokens the tool definitions cost on one request.

    TODO: implement. The provider serializes your JSON schemas into the
    prompt in its own format, so counting `json.dumps(tools)` is only an
    approximation. Measure how far off it is against the logs and explain why.
    """
    raise NotImplementedError


def split_turn_tiktoken(
    enc: tiktoken.Encoding,
    *,
    conversation_id: str,
    turn_index: int,
    system: str,
    tools: list[dict[str, Any]],
    messages: list[dict[str, Any]],
    output_text: str,
) -> TurnTokens:
    """Exact split for OpenAI-model turns. Tool results are messages with
    role "tool": separate them from plain history.

    TODO: implement.
    """
    raise NotImplementedError


def split_turn_from_usage(
    *,
    conversation_id: str,
    turn_index: int,
    calls: list[dict[str, Any]],
) -> TurnTokens:
    """Estimated split for Claude turns, from logged usage only.

    `calls` are the logged API calls that made up one turn, in order, each
    with its input/output/cache token counts.

    TODO: implement. Hints:
    - The first call of the first turn holds system + tools + the first user
      message. What does that baseline tell you?
    - Between consecutive calls inside a turn, the input grows by the previous
      output plus the tool result. That delta is measurable.
    - Splitting system from tools needs one more assumption. State it, and
      say how wrong it could be.
    """
    raise NotImplementedError


def cache_hit_rate(cache_read_tokens: int, cache_write_tokens: int, uncached_input_tokens: int) -> float:
    """Return the cache hit rate for a set of turns.

    TODO: implement, and state your definition in the notebook.
    "Hit rate" can be defined over requests or over tokens. Pick one,
    justify it, and use it consistently.
    """
    raise NotImplementedError
