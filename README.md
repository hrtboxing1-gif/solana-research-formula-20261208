# The Daily Solana Research Formula

[![make.fun · u-cukimbekk-the-daily-solana-research-formula-6210d10f](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![rank](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/hrtboxing1-gif/solana-research-formula-20261208/rank.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![reward](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/hrtboxing1-gif/solana-research-formula-20261208/reward.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)

A make.fun bounty entry ($2 prize pool, free entry). The task: write a
practical AI workflow formula for automating daily Solana market research
and alerting — named data sources, the daily checks in order, numeric
trigger thresholds, dynamic adjustment, and dedup plus alert routing.

## Entry

The formula (303 characters, inside the 1–600 gate) names five sources
(Birdeye prices, Dexscreener new pools, Helius on-chain data, X sentiment,
Solana Foundation announcements), runs five checks in order (overnight
review, new-token scan, smart-money moves, ecosystem sentiment, official
announcements), fires on four numeric thresholds (24h volume over 3× the
7-day median, a single smart-money wallet net-buying over $50k, TVL down
≥20% in a day, a new pool locked ≥1 year and ≥$100k), adjusts thresholds
up 20% on Sundays and down 15% when SOL rises over 10% in 24h, and
deduplicates to one alert per token per 24h with P1 (two or more triggers)
pushed to IM and P2 archived only.

## How it runs

`python3 main.py` reads `entry.txt`, checks it (1–600 characters, all five
required sections present in workflow order, exactly four numbered
thresholds each carrying a numeric value, dynamic adjustment covering both
directions with a percentage each, and both P1/P2 routing levels named),
and writes it to `/output/entry.txt` — or to
`$MAKEFUN_OUTPUT_DIR/entry.txt` when that variable is set. It reads the
written file back and compares it byte for byte with `entry.txt`, so the
program and the recorded entry can never drift apart.

## Bounty

https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f
