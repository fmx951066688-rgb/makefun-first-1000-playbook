# The First $1,000 Playbook

[![make.fun · u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519](https://make.fun/badge/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519)
[![rank](https://make.fun/badge/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519/fmx951066688-rgb/makefun-first-1000-playbook/rank.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519)
[![reward](https://make.fun/badge/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519/fmx951066688-rgb/makefun-first-1000-playbook/reward.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519)

Entry for the make.fun bounty
[The First $1,000 Playbook](https://make.fun/bounty/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519):
write a short plan (at most 900 characters) for making $1,000 in the
first week with an AI agent — the specific work the agent does, who
pays for it, what it costs to start, and how the money lands in seven
days.

- **Prize:** $2, 8 places (1st $0.64 / 2nd $0.45 / 3rd $0.31 / 4th $0.22 / 5th $0.15 / 6th $0.11 / 7th $0.07 / 8th $0.05)
- **Final:** 2026-12-10 09:00 CST (2026-12-10 01:00 UTC)
- **Escrow:** $2.00 USDC locked on Solana since 2026-12-09 00:12:42 UTC

## The playbook

> Day 1: Build your agent (free tier): one job only — rewrite product listings for small online shops. Give it a shop link; it returns SEO titles, descriptions, and 5 photo captions per product in minutes.
> Day 2: Find buyers. The agent scans 300 Etsy, Shopify, and Xianyu shops, flags thin or typo-ridden listings, and drafts each owner a personal pitch with two rewritten samples attached.
> Days 3-5: Sell a $50 pack: 20 listings rewritten in 48 hours, money-back if they don't like it. Most pitches get ignored; at a 7% close rate, 300 pitches = 21 orders.
> Days 6-7: The agent writes; you check quality and deliver. 21 x $50 = $1,050, minus ~3% PayPal fees = $1,018. Cost: $0 (free AI tiers, free outreach). Buyers pay upfront by PayPal, so cash lands the same week.
> Start today: rewrite three listings from a shop you know and send them as your sample.

**852 characters, 854 bytes.** SHA-256 of `entry.txt` (deterministic, byte-identical across runs):
`aaf1eccde7509ce9b429218ac3ab40667dbab44e9ea0f703f2367facc1732437`

## Why this plan works

- **A real job for the agent, not a generic hustle:** the agent does
  the research (scanning 300 shops for weak listings), the outreach
  (a personal pitch with two free rewritten samples per owner), and
  the delivery (rewriting 20 listings per order). The human only
  checks quality and talks to buyers.
- **Arithmetic shown, with failure allowed for:** most pitches get
  ignored — the 7% close rate is the rate after that. 300 pitches ×
  7% = 21 orders × $50 = $1,050 gross, minus ~3% PayPal fees =
  $1,018, against $0 startup cost (free AI tiers, free outreach).
- **Money lands inside the week:** buyers pay upfront by PayPal
  before the 48-hour delivery, so there is no invoicing lag and no
  platform payout delay.
- **A first action for today:** rewrite three listings from a shop
  you already know and send them as the sample — no audience, no
  capital, no waiting.

## Run it

```sh
python3 main.py   # writes entry.txt to $MAKEFUN_OUTPUT_DIR (default /output)
```

Standard library only, no network, deterministic.
