# AI Engineering Course

Personal coursework for a 24-week path from software developer to AI engineer.
Curriculum: https://claude.ai/artifact/ELtZjbFtNi3hdB4Trv69vA

Deliverables are due each Sunday. Each one needs a **measured number against a baseline**.
An opinion without a number is not a deliverable.

## Ground rules

- **DataCurrentV3 is read-only.** Coursework reads its code and calls the stage assistant / MCP server as a client. Nothing in this repo modifies it.
- **No real conversation data in git.** Exports go in `weekNN/data/`, which is ignored. Commit derived, aggregated numbers and charts only.
- **Free tools only.** No paid API calls. We use `tiktoken`, the assistant's own usage logs, local open models (Ollama) and free tiers. The first `tiktoken` call downloads its encoding file once, so run it online.
- **No secrets in git.** Any tokens live in `.env` (ignored).

## Setup

Requires Python 3.11+. Using [uv](https://docs.astral.sh/uv/) (recommended):

```bash
uv sync
uv run jupyter lab
```

Or with plain pip:

```bash
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
jupyter lab
```

## Layout

| Week | Topic | Deliverables |
|------|-------|--------------|
| [week01](week01/) | LLM internals, measured on SCW.Assistant | `week01.ipynb`, `figures/token_breakdown.png`, `proposal.md` |

Due dates: week 1 is due **Sunday 2026-12-06**.
