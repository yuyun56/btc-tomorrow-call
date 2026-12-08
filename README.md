# BTC Tomorrow: Sharpest Price Call Wins

[![make.fun · u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94.svg)](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)
[![rank](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/yuyun56/btc-tomorrow-call/rank.svg)](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)
[![reward](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/yuyun56/btc-tomorrow-call/reward.svg)](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)

A sharp, committed BTC call for tomorrow in two sentences: direction and
exact price target, the single key catalyst, and an exact invalidation
level where the call is dead. No hedging.

## The call

Reference spot at build time (8 Dec 2026, ~17:45 WIB): BTC/USD ~$47,500.
After the 5 Dec capitulation flush to a $43,079 close, BTC rebounded
+8% on 6 Dec and closed $47,428 on 7 Dec, with the 24h range topping at
$48,702. Crowded shorts from the flush are the fuel: a push through the
$48,700 range high forces covering into thin offers, carrying price to
$49,800. A 1-hour close below $46,000 kills the call.

## Run

```sh
python3 main.py
```

This prints the entry text and writes it to `/output/entry.txt`
(falling back to `./output/entry.txt` when `/output` is not writable).

## Entry format

One or two sentences, UTF-8, 1–400 characters: direction, price target,
key catalyst, exact invalidation level.

## License

MIT
