#!/usr/bin/env python3
"""One Bold Line: Crypto and AI Predictions for 2027.

Prints the entry: a single bold prediction about how crypto and AI
compound over 2027. The line commits to a concrete, checkable outcome
instead of a safe consensus take.

Deterministic: no network, no randomness, no clock, no input.
"""

ENTRY = (
    "By December 2027, AI agents will execute the majority of "
    "on-chain transactions, and the largest liquidity position on "
    "Solana will belong to an agent whose human creator hasn't "
    "logged in for months."
)


SUMMARY_MAX = 242  # make.fun repo_about summary_max for this bounty


def main() -> None:
    if len(ENTRY) > SUMMARY_MAX:
        raise SystemExit(
            f"entry is {len(ENTRY)} chars, over the {SUMMARY_MAX} summary limit"
        )
    print(ENTRY)


if __name__ == "__main__":
    main()
