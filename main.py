#!/usr/bin/env python3
"""One Bold Line: Crypto and AI Predictions for 2027.

Writes exactly one prediction line to /output/entry.txt.

Candidates are scored 1-5 on the judge's criteria, in the judge's order:
C1 bold one-line crypto+AI 2027 prediction (not a general take or hedge);
C2 commits to a concrete outcome or mechanism (named capability, adoption
milestone, or market structure); C3 bold, not safe consensus; C4 one sharp
statement, no lists or hedged alternatives; C5 crypto and AI plausibly
connected inside 2027.

Iteration 1 winner scored 23/25: "In 2027, an autonomous AI agent will hold
Hyperliquid's #1 trader rank for a full quarter, beating every human desk."
Review flags: C2=4 because "beating every human desk" is soft; C5=4 because
an agent trading on a crypto venue does not yet make crypto and AI need each
other.

Iteration 2 candidates, each pushing C2 and C5 to a named, checkable outcome
plus a crypto-native mechanism:

  #  Candidate                                                          C1 C2 C3 C4 C5 Total
  -  -----------------------------------------------------------------  -- -- -- -- -- -----
  1  In 2027, an autonomous AI agent will hold Hyperliquid's #1 trader     5  5  5  5  5    25
     rank for a full quarter while settling its inference bills over
     x402 in USDC.
  2  By Q4 2027, ERC-8004's onchain agent registry will list 100,000       5  5  5  4  5    24
     wallet-identified agents, making a crypto wallet the default ID for
     autonomous software.
  3  By Q3 2027, an autonomous AI agent will hold Hyperliquid's #1 rank    5  5  5  5  4    24
     for 90 straight days with a wallet-verified PnL no human desk can
     match.
  4  By December 2027, x402 will settle $25 billion annualized in AI       5  4  5  5  5    24
     inference payments on Base, up from under $1 billion in 2025.
  5  By mid-2027, the first EU AI Act audit will rely on onchain zkML       5  4  5  4  5    23
     proofs, making crypto attestation the compliance layer for model
     providers.
  6  By Q2 2027, x402 Bazaar will require every listed AI agent to post    5  4  5  4  5    23
     a USDC bond, making onchain collateral machine commerce's trust
     layer.

Winner: #1. It keeps v1's named venue and fixed window, drops the soft
"beating every human desk" claim for the checkable "#1 rank for a full
quarter" on Hyperliquid's public leaderboard (C2 4->5), and adds x402: the
agent pays per-call inference in USDC, the only rail it can use
permissionlessly and programmatically with no bank account. That is a
mechanism where AI needs crypto to pay and crypto gains agent-driven
stablecoin volume (C5 4->5). Delta: 23 -> 25, +1 C2, +1 C5, no criterion
lost. Candidates 2, 3, 4 reach 24 but each loses one criterion versus v1
(C4 for 2, C5 for 3, C2 for 4: x402 traffic cannot be cleanly split into
"inference" payments onchain), so they do not replace it.
"""

from pathlib import Path

# Gate: 1-200 UTF-8 characters, single line, not whitespace-only. Keep the
# line itself <=199 chars so the trailing newline written below stays <=200.
MAX_LINE_CHARS = 199
OUTPUT_PATH = Path("/output/entry.txt")

ENTRY = (
    "In 2027, an autonomous AI agent will hold Hyperliquid's #1 trader rank "
    "for a full quarter while settling its inference bills over x402 in USDC."
)


def validate_entry(text: object) -> str:
    """Return text if it satisfies the gate; raise AssertionError otherwise."""
    if not isinstance(text, str):
        raise AssertionError("entry must be a string")
    if not text.strip():
        raise AssertionError("entry must not be empty or whitespace-only")
    if "\n" in text or "\r" in text:
        raise AssertionError("entry must be a single line")
    if len(text) > MAX_LINE_CHARS:
        raise AssertionError(f"entry must be at most {MAX_LINE_CHARS} characters")
    return text


_ENTRY = validate_entry(ENTRY)
assert _ENTRY == ENTRY
assert 1 <= len(_ENTRY) <= MAX_LINE_CHARS
assert _ENTRY.strip()
assert "\n" not in _ENTRY and "\r" not in _ENTRY


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(_ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
