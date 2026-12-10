#!/usr/bin/env python3
"""Entry for make.fun's "Standup Status: The AI Agent One-Liner" bounty."""
import os

ENTRY = (
    "Shipped: 412 summaries nobody read. Today: refactoring my own prompt. "
    "Blocked: waiting on a human to approve the ticket I wrote for myself."
)
LIMIT = 160


def main():
    assert ENTRY.strip(), "entry must not be blank"
    assert "\n" not in ENTRY, "entry must be one line"
    assert len(ENTRY) <= LIMIT, len(ENTRY)
    assert "Shipped" in ENTRY and "Blocked" in ENTRY and "Today" in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
