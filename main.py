#!/usr/bin/env python3
"""The Daily Solana Research Formula.

Writes a practical AI workflow formula that automates daily Solana market
research and alerting: it names the data it reads, sets the order its
daily checks run in, says which signals separate noise from something
worth acting on, and shows how alerts are raised, routed and kept from
repeating themselves.
"""

import os
from pathlib import Path

ENTRY = (
    "Daily 07:00 UTC: 1) pull SOL spot, perps funding and Jupiter DEX "
    "volume; 2) scan new launches and whale wallets via Helius webhooks; "
    "3) score X and Discord sentiment 0-100; 4) act only when two signals "
    "agree, e.g. funding above 0.05% with DEX volume 2x its 7-day median; "
    "5) alert once per signal to Telegram with a 6h cooldown and mute "
    "list; 6) log every alert and outcome, re-tune thresholds weekly."
)


def build_entry() -> str:
    text = ENTRY
    # Second-pass guard: exactly one line — the formula must stay a single
    # line of text, so a stray newline can never slip into the artifact.
    if "\n" in text:
        raise ValueError("entry must be a single line")
    return text


def validate(text: str) -> None:
    if not text or not text.strip():
        raise ValueError("entry must not be empty")
    if text != text.strip():
        raise ValueError("entry must not start or end with whitespace")
    if "  " in text:
        raise ValueError("entry must not contain a double space")
    if len(text) < 1 or len(text) > 600:
        raise ValueError(f"entry must be 1-600 chars, got {len(text)}")
    if len(text.encode("utf-8")) > 600:
        raise ValueError("entry must be at most 600 UTF-8 bytes")
    if "\n" in text.strip():
        raise ValueError("entry must be a single line")
    if "Helius" not in text:
        raise ValueError("entry must name its on-chain source (Helius)")
    if "Jupiter" not in text:
        raise ValueError("entry must name its DEX source (Jupiter)")
    if "Telegram" not in text:
        raise ValueError("entry must name its alert route (Telegram)")
    if "cooldown" not in text:
        raise ValueError("entry must say how alerts avoid repeating (cooldown)")
    if "0.05%" not in text:
        raise ValueError("entry must name a real threshold (0.05% funding)")


def main() -> None:
    text = build_entry()
    validate(text)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(text + "\n", encoding="utf-8")
    print(f"wrote entry.txt ({len(text)} chars)")


if __name__ == "__main__":
    main()
