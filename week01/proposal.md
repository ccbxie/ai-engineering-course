# Week 1 proposal: cut stage assistant input tokens by at least 20%

**Author:** cx
**Date:**
**Data:** 20 stage conversations, N turns (see `week01.ipynb`)

> This is a proposal only. Nothing here gets implemented in DataCurrentV3 as part of the course.

## 1. Baseline

| Bucket | Mean tokens / turn | % of input |
|---|---|---|
| System prompt | | |
| Tool definitions | | |
| History | | |
| Tool results | | |
| **Input total** | | 100% |
| Output | | n/a |

- Cache hit rate (definition: ___ ):
- Cost per turn: mean ___, median ___, p90 ___ (prices as of ___)
- Cost per turn with no caching (counterfactual):

## 2. Why tool definitions cost what they cost

Explain from first principles, using your numbers. At minimum cover:
- what gets serialized and sent on every request
- which tools dominate, and why (name, description, JSON schema size)
- how caching interacts with tool definitions, and what invalidates that cache

## 3. Proposed changes

For each change: what it is, which bucket it hits, the estimated saving in tokens and %, how you estimated it, and the risk to answer quality.

| # | Change | Bucket | Est. tokens saved / turn | % of input | Quality risk |
|---|---|---|---|---|---|
| 1 | | | | | |
| 2 | | | | | |
| 3 | | | | | |
| | **Total** | | | **≥ 20%** | |

### Change 1:

### Change 2:

### Change 3:

## 4. How you would prove it did not hurt quality

You cannot claim a saving without showing answers stayed correct. Describe the check you would run (this previews weeks 4 to 9).

## 5. What you could not measure

List the gaps in your data and how they limit the conclusions.
