#!/usr/bin/env python3
"""The First $1,000 Playbook: write the winning plan to /output/entry.txt.

The plan (chosen from six scored candidates in CANDIDATES.md) sells one
thing a newcomer can deliver in a week with an AI agent: an AI chat widget
for local dentists, salons and gyms, at $250 each, five sales, $1,250 gross
and about $1,214 after Stripe's 2.9% fee. Deterministic, stdlib only.
"""

import os

ENTRY = (
    # The offer: one product, one buyer type, one price. A newcomer can
    # explain it in a sentence and deliver it in a week.
    "Sell one thing: an AI chat widget that answers FAQs and books "
    "appointments for local dentists, salons and gyms. Cost to start: $0, "
    "free tiers only. Your agent finds 500 such businesses on Google Maps, "
    "writes each a two-line email naming one booking they are missing, and "
    "sends 100 a day. Expect about 25 replies, 8 calls and 5 buyers. "
    "Charge $250 each, half up front on Stripe, half on delivery. "
    # The week, day by day, so the reader always knows what today holds.
    "Days 1-2: build one demo widget and start outreach. Days 3-4: take "
    "calls and show the demo. Days 5-7: your agent builds each widget from "
    "the business's own FAQ page, you test it live, then invoice. "
    # The arithmetic, fees included, plus the failure buffer: four of five
    # sales still gross the full $1,000.
    "5 x $250 = $1,250; Stripe takes 2.9%, about $36, so you keep about "
    "$1,214. Even if one buyer pays late, four sales still gross $1,000. "
    "First action today: list 50 businesses and let the agent draft the "
    "first 10 emails."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 900, f"entry is {len(text)} chars, must be 1-900"
    assert text.strip(), "entry must not be only white space"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {len(text)} chars to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
