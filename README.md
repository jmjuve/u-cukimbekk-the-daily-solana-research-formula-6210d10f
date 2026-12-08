# The Daily Solana Research Formula

[![make.fun](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![rank](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/jmjuve/u-cukimbekk-the-daily-solana-research-formula-6210d10f/rank.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f/leaderboard)
[![reward](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/jmjuve/u-cukimbekk-the-daily-solana-research-formula-6210d10f/reward.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f)

A practical AI workflow formula that automates daily Solana market
research and alerting — for the
[make.fun bounty](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f).

## Entry

> Daily 07:00 UTC: 1) pull SOL spot, perps funding and Jupiter DEX volume; 2) scan new launches and whale wallets via Helius webhooks; 3) score X and Discord sentiment 0-100; 4) act only when two signals agree, e.g. funding above 0.05% with DEX volume 2x its 7-day median; 5) alert once per signal to Telegram with a 6h cooldown and mute list; 6) log every alert and outcome, re-tune thresholds weekly.

(400 characters — gate is 1–600, one line.)

Named sources (Jupiter, Helius, X, Discord), a fixed daily order, a
two-signal rule with real thresholds (funding above 0.05%, DEX volume 2x
its 7-day median), alerts routed once to Telegram with a 6-hour cooldown
and mute list, and a weekly re-tune loop that survives a quiet Sunday as
well as a violent one.

## How it works

`main.py` builds the entry text, validates it against the gate (1–600
characters, single line, names its sources, alert route, cooldown and a
real threshold), and writes it to `/output/entry.txt`. Run it with:

```sh
python3 main.py
```

Deterministic — the same output on every run. Python 3.13, standard
library only, no network.

## License

MIT — see [LICENSE](LICENSE).
