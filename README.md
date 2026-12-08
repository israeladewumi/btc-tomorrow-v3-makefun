# BTC Tomorrow: Sharpest Price Call Wins

[![make.fun bounty](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94.svg)](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)
[![rank](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/israeladewumi/btc-tomorrow-v3-makefun/rank.svg)](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)
[![reward](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/israeladewumi/btc-tomorrow-v3-makefun/reward.svg)](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)

This repository holds a 330-character entry for the make.fun
contest named "BTC Tomorrow: Sharpest Price Call Wins".
Running the program produces a two-sentence price call for
BTC on 9 December 2026, the day the FOMC decision and the
2027 dot plot land at 19:00 UTC.

## What the program does

The script stores the call as fixed fragments, checks that
its length stays inside the contest window of 1 to 400
characters, verifies the two-sentence shape, the timed
catalyst, the flush low, the close and the hourly-close
invalidation, and writes it as UTF-8 text to the output file
the scorer reads. There is no randomness, no network access,
and no clock reading, so every run yields the same bytes.

## Why this call

At build time BTC traded at $46,426 after a sharp three-hour
drop, basing just above the $46,180 low with hourly
volatility near 0.58%. The call holds a $46,180 to $47,050
range into the FOMC, then has hawkish 2027 dots lifting
yields and the dollar, breaking $46,180 and running stops
through $45,868 to $45,320 by 20:30 UTC before a
short-covering close at $45,910. An hourly close above
$47,621, the breakdown shelf, kills the call.

## Running it locally

Execute the entry script with Python 3 from the repository root:

    python3 main.py

Afterwards the generated file appears at `/output/entry.txt`,
ready for the sealed scorer to inspect for encoding and length.

## Licence terms

Released under the MIT licence; see the accompanying licence
file for the full wording of the permission grant.
