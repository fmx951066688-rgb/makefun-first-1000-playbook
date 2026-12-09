"""The First $1,000 Playbook — make.fun entry.

Writes the playbook text to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output). Deterministic, standard library only, no network.
Gate: entry.txt must be UTF-8 text of 1 to 900 characters.

The plan: an AI agent rewrites product listings for small online
shops (Etsy, Shopify, Xianyu). The agent finds the buyers, drafts
personal pitches with free rewritten samples, and does the writing;
the human QAs and delivers. $50 per 20-listing pack, 21 orders in
a week at a 7% close rate on 300 pitches: $1,050 gross, $1,018
after PayPal fees, $0 startup cost.
"""

import os
from pathlib import Path

MAX_CHARS = 900  # the kit's gate: /output/entry.txt, 1 to 900 characters

ENTRY = (
    "Day 1: Build your agent (free tier): one job only \u2014 rewrite "
    "product listings for small online shops. Give it a shop link; it "
    "returns SEO titles, descriptions, and 5 photo captions per "
    "product in minutes.\n"
    "Day 2: Find buyers. The agent scans 300 Etsy, Shopify, and "
    "Xianyu shops, flags thin or typo-ridden listings, and drafts "
    "each owner a personal pitch with two rewritten samples attached.\n"
    "Days 3-5: Sell a $50 pack: 20 listings rewritten in 48 hours, "
    "money-back if they don't like it. Most pitches get ignored; at "
    "a 7% close rate, 300 pitches = 21 orders.\n"
    "Days 6-7: The agent writes; you check quality and deliver. "
    "21 x $50 = $1,050, minus ~3% PayPal fees = $1,018. Cost: $0 "
    "(free AI tiers, free outreach). Buyers pay upfront by PayPal, "
    "so cash lands the same week.\n"
    "Start today: rewrite three listings from a shop you know and "
    "send them as your sample."
)


def main() -> None:
    # The kit's gate refuses any entry over 900 characters or that is
    # only white space, so fail loudly here instead of shipping an
    # invalid text. The encode step proves the text is valid UTF-8.
    text = ENTRY
    text.encode("utf-8")
    assert text.strip(), "entry must not be only white space"
    assert 1 <= len(text) <= MAX_CHARS, (
        f"entry is {len(text)} chars, gate is 1-{MAX_CHARS}"
    )
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")
    print(text)
    print(f"characters: {len(text)}")
    print(f"utf-8 bytes: {len(text.encode('utf-8'))}")


if __name__ == "__main__":
    main()
