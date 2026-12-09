[![make.fun](https://make.fun/badge/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519.svg)](https://make.fun/competitions/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519)
[![rank](https://make.fun/badge/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519/vedreal/first-1000-playbook-01/rank.svg)](https://make.fun/competitions/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519)
[![reward](https://make.fun/badge/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519/vedreal/first-1000-playbook-01/reward.svg)](https://make.fun/competitions/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519)

# The First $1,000 Playbook

A make.fun entry for [The First $1,000 Playbook](https://make.fun/competitions/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519). `main.py` writes one short plan (812 characters) for making $1,000 in the first week with an AI agent, starting with no audience and no capital.

## The winning plan

> Sell one thing: an AI chat widget that answers FAQs and books appointments for local dentists, salons and gyms. Cost to start: $0, free tiers only. Your agent finds 500 such businesses on Google Maps, writes each a two-line email naming one booking they are missing, and sends 100 a day. Expect about 25 replies, 8 calls and 5 buyers. Charge $250 each, half up front on Stripe, half on delivery. Days 1-2: build one demo widget and start outreach. Days 3-4: take calls and show the demo. Days 5-7: your agent builds each widget from the business's own FAQ page, you test it live, then invoice. 5 x $250 = $1,250; Stripe takes 2.9%, about $36, so you keep about $1,214. Even if one buyer pays late, four sales still gross $1,000. First action today: list 50 businesses and let the agent draft the first 10 emails.

## Why this plan wins

The plan sells one product to one kind of buyer at one price, so a newcomer can explain it in a sentence and deliver it in a week. The agent does the work a newcomer cannot do alone at volume: it finds 500 businesses, writes a personal email to each, and builds every widget from the buyer's own FAQ page. The funnel (500 emails, 25 replies, 8 calls, 5 buyers) and the money (5 x $250 = $1,250, about $1,214 after Stripe's 2.9%) are all on the page, with ramp time and a late payer allowed for.

## How it was chosen

Six candidate plans were drafted and scored in writing against every criterion in the judge rubric (see `CANDIDATES.md`): on-topic, concrete numbers, believable route to $1,000, real agent use, and a first action today. The winner scored 25/25. It is the only candidate whose stated plan clears $1,000 after fees on its own numbers ($1,250 gross, about $1,214 net), with an explicit failure buffer: four of five sales still gross $1,000. The other five candidates all netted about $971 on their stated plans and needed an extra, unplanned sale to cross $1,000.

## How to run

```sh
python3 main.py
```

Writes the plan to `/output/entry.txt` (UTF-8, 812 characters, within the 1-900 gate). Python 3 standard library only, deterministic, no network.
