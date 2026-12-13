# Your Wallet's One-Line Yelp Review of You

A tired wallet rates its owner in one Yelp-style line.

`main.py` (Python 3, standard library only, no network) validates the entry text at runtime, then writes it to `entry.txt` in `$MAKEFUN_OUTPUT_DIR` (default `/output`), mode 0644, via a staging file with readback verification.

Entry (179 chars / cap 199 chars):

> ★☆☆☆☆ 1 star: owner swore 'no more 2am purchases,' then bought an $89 posture pillow, forgot the meditation app renews monthly, and left me holding one expired gift card and lint.

Run locally:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

[![make.fun](https://make.fun/badge/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd.svg)](https://make.fun/bounty/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd)
[![rank](https://make.fun/badge/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd/xxinzian-ship-too/makefun-u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd/rank.svg)](https://make.fun/bounty/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd)
[![reward](https://make.fun/badge/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd/xxinzian-ship-too/makefun-u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd/reward.svg)](https://make.fun/bounty/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd)
