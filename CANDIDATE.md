# CANDIDATE.md — Route B (range/confluence midpoint)

## Forecast text (verbatim, 270 characters, ≤ 280)

> BTC $43,232 at 21:00 WIB, 6 Dec 2026. Overnight range $41,334-$45,130 midpoints to (41,334+45,130)/2=43,232, beside the $43,163 largest single liquidation. Quantum-panic flush ($3.6B liqs) is done; price reverts to the range midpoint. 4h close below $41,334 invalidates.

- Character count: **270** (verified with Python `len()` on the exact string written to `entry.txt`).
- Price call: **BTC/USD $43,232 at 21:00 WIB (14:00 UTC) on 6 December 2026**.

## ⚠️ UNVERIFIED ASSUMPTION — target hour

The target hour **21:00 WIB on 6 Dec 2026** is an ASSUMPTION carried from the sister competition, NOT verified against this competition's RULES.txt: the new kit tarball failed an execution-risk check this run and was not opened, so the kit's RULES.txt could not be read. If the real target hour differs, the price call's derivation (range midpoint + confluence) still stands, but the hour in the entry text would need correcting before submission.

## Live price data (fetched fresh in THIS session)

All prices below were fetched by this builder in this session, 2026-12-05 16:23–16:25 UTC (Dec 6 00:23–00:25 CST), after the competition opened (16:02:36Z).

- **CoinGecko** simple price API (`api.coingecko.com/api/v3/simple/price?ids=bitcoin&vs_currencies=usd&include_24hr_change=true`): **BTC $42,389, −17.03% over 24h**, last updated 16:23 UTC.
- **Coinbase** spot API (`api.coinbase.com/v2/prices/BTC-USD/spot`): **$42,424.79**.
- **Kraken** ticker API (`api.kraken.com/0/public/Ticker?pair=XBTUSD`): last **$42,488.40**; 24h low **$40,702.60**, 24h high **$46,172.30**.
- Call vs live price: $43,232 is **+2.0%** above the CoinGecko live price at fetch time — a modest mean-reversion to the overnight range midpoint, not a reclaim of a distant level.

## The range, measured from data fetched in THIS session

CoinGecko hourly closes (`/coins/bitcoin/market_chart?vs_currency=usd&days=1&interval=hourly`, fetched 16:24 UTC), Dec 5 UTC:

| Hour (UTC) | Close |
|---|---|
| 06:00 | $44,245 |
| 07:00 | $44,912 |
| 08:00 | $44,805 |
| 09:00 | **$45,130** (bounce high) |
| 10:00 | $44,334 |
| 11:00 | $44,036 |
| 12:00 | $43,379 |
| 13:00 | **$41,334** (hourly low) |
| 14:00 | $42,240 |
| 15:00 | $42,899 |
| 16:00 | $42,218 |

- **Range floor: $41,334** (13:00 UTC hourly close, the lowest hourly close in the 24h window).
- **Range ceiling: $45,130** (09:00 UTC hourly close, the bounce high before the second leg down).
- **Midpoint: (41,334 + 45,130) / 2 = 86,464 / 2 = $43,232.**

## Confluence: the midpoint lands on a verifiable level

- The largest single liquidation of the crash was a **$52.40M BTCUSDT long on Binance, closed at $43,162.69** (CoinGlass data, reported by Crypto Times, CoinStats, Incrypted, TheStreet, 2026-12-05; verified by web search in this session).
- $43,232 sits **$69.31 (+0.16%) above $43,162.69** — the midpoint is not an arbitrary number; it coincides with the price where the single biggest forced seller was wiped out, a level the market has already printed and reacted around.
- Cross-checks on the range: Bitstamp intraday tick low $41,666 (6:09 p.m. ET Dec 4, TheStreet/CryptoMist); bounce to $45,500 by midnight UTC (CryptoMediaZone). The hourly-close range used here ($41,334–$45,130) brackets the same consolidation.

## Named driver

**The Dec 2 US post-quantum statement and the liquidation cascade it triggered.** On 2 December 2026 the NSA/CISA/White House post-quantum statement hit the market; Bitcoin flushed $59,640 → $50,730 (first wave, $2.27B liquidated), then broke lower on Dec 4–5: $47,969 hourly close → $44,700 within an hour → two waves on Dec 5 (Beijing time 06:45/07:05) $47,400 → $44,500, then $45,500 → $41,541. Total crypto liquidations $3.62–3.79B/24h across ~497,500–519,800 traders, ~86% longs; BTC longs $2.08–2.18B; $2.36B liquidated in a single hour. Glassnode: ~$4B realized losses on Dec 4 — the largest capitulation day in BTC history (vs $3.2B June 2022). Aggravating flows: US spot ETF outflows $715.6M on Dec 3 (biggest single-day since May; November −$6.2B, a record month), weak US jobs, AI-stock sell-off (Nvidia delayed filing, OpenAI revenue miss), Metaplanet possibly selling BTC. Fear & Greed 9. ATH $126,080 (Oct 6 2025); price is −64–65% from ATH and below ALL Glassnode cost-basis cohorts (STH $69,742, market avg $52,462, LTH $47,926).

Sources actually read this session (2026-12-05 ~16:25 UTC, web search):
- https://www.thestreet.com/crypto/markets/bitcoin-crashes-below-44000-in-worst-week-since-ftx — 500,000 traders liquidated; low $41,666 Bitstamp; $3.62B/24h; largest single position $52.4M BTC long on Binance; Glassnode $4B realized losses, largest capitulation day ever.
- https://www.cryptotimes.io/2026/12/05/bitcoin-price-crash-btc-plunges-17-to-43k-as-quantum-panic-3-79b-liquidations-hit/ — $3.79B liquidated, $2.18B BTC longs, 519,793 traders; largest single liquidation $52.40M BTCUSDT long closed at $43,162.69.
- https://coinstats.app/news/6ffb792340fa124622c70819ab0c6048a69ff474db201c727c2e82b733528efb_Crypto-Liquidations-Hit-39B-What-Triggered-the-Market-Crash/ — largest single order $52.40M BTCUSDT long, liquidation price $43,162.69.
- https://www.cryptomist.io/articles/bitcoin-price-crashes-to-42-000-as-3-6-billion-in-crypto-liquidations-hit — Bitstamp low $41,666; $3.6B liquidations, 497,530 traders; $2.36B in one hour; Fear & Greed 9 (CoinMarketCap 4 on Dec 4).

## Correction applied (do NOT reuse the old figures)

The sister competition's S6 record saying "BTC ~$53,800 at Dec 5 21:49 CST" is **wrong** (CoinGecko hourly: Dec 5 13:00 UTC $41,334; 14:00 UTC $42,240). The $50,730 low did NOT hold — it broke ~19:00 UTC Dec 4. This route uses **no** $53,800 figure, **no** "$50,730 holding" claim, and **no** $52,884 realized-price cap as a nearby level (it is now far above price).

## Reasoning chain (driver → positioning → price)

1. **Driver:** the Dec 2 quantum statement is about future cryptography, but the market treated it as a Bitcoin threat; the panic flushed $3.6B+ of leveraged positions, ~86% longs, printing a ~$41.3k low — the largest capitulation day on record. Forced selling of that scale is a one-off flush, not a slow bleed.
2. **Positioning:** after the flush, price consolidated overnight in a measurable range ($41,334–$45,130 hourly closes) instead of making new lows — sellers are exhausted at the range floor, buyers defended the low twice.
3. **Price:** with leverage gone and no new catalyst, price mean-reverts toward the range midpoint. The midpoint ($43,232) is exactly derived from the measured range and coincides (+0.16%) with the largest-single-liquidation price ($43,162.69), a level the market has already printed. Target: **$43,232 at 21:00 WIB, 6 Dec 2026** (~22h after the fetch), +2.0% above live.

## What would change / invalidate the call

- A **4-hour close below $41,334** (the verified range floor) invalidates the mean-reversion thesis — stated in the entry itself.
- A fresh quantum-related headline, a renewed ETF outflow day, or a Metaplanet BTC sale would renew the panic and push price down instead.
- Conversely, a strong bounce through $45,130 (the range ceiling) would put the midpoint call behind and point higher.
