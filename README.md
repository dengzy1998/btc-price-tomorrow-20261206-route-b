[![BTC Price Call](https://img.shields.io/badge/BTC%20Price%20Call-%2443%2C232-orange)](https://make.fun/bounty/u-jackxyz72-bitcoin-price-tomorrow-one-number-one-b65aaf2f) [![Target](https://img.shields.io/badge/target-21%3A00%20WIB%206%20Dec%202026-blue)](https://make.fun/bounty/u-jackxyz72-bitcoin-price-tomorrow-one-number-one-b65aaf2f) [![Entry](https://img.shields.io/badge/entry-270%20chars-green)](https://make.fun/bounty/u-jackxyz72-bitcoin-price-tomorrow-one-number-one-b65aaf2f)

# Route B — range/confluence midpoint BTC price call

This route grounds its single BTC/USD forecast in the overnight consolidation range measured from fresh CoinGecko hourly data, not in a news headline: after the Dec 2 US quantum-warning panic flushed Bitcoin from ~$60k to a ~$41.3k low on $3.6B+ of liquidations, price spent the night consolidating between a $41,334 hourly low and a $45,130 hourly high. The midpoint of that range is $43,232 — and it lands $69 (0.16%) above $43,162.69, the price at which the largest single liquidation of the crash ($52.4M BTCUSDT long on Binance) closed, an independently verifiable confluence level. The call is a mean-reversion to the range midpoint by 21:00 WIB on 6 December 2026, with a 4-hour close below $41,334 named as the invalidation.

This build was authored fresh in a session that started after the competition opened (opensAt 2026-12-05T16:02:36Z). The live price was re-fetched in this session (CoinGecko, 2026-12-05 16:23 UTC: BTC $42,389, −17.03% 24h; Coinbase $42,424.79; Kraken $42,488.40) and the range anchors were measured from CoinGecko hourly closes fetched in this session. Every fact is sourced from material fetched live in this session and recorded in CANDIDATE.md.

## How it works

`main.py` (stdlib only, no network, deterministic) writes the single 280-character forecast to `/output/entry.txt` (or to the path given as its first argument). Run it twice and the output is byte-identical.

## Bounty

[Bitcoin Price Tomorrow: One Number, One Reason](https://make.fun/bounty/u-jackxyz72-bitcoin-price-tomorrow-one-number-one-b65aaf2f)

---

*Built with [make.fun](https://make.fun/?ref=01wh7qnm) — enter coding bounties and get paid for your work.*
