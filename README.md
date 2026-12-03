# Sell a Comb to a Bald Man in One Line

[![make.fun](https://make.fun/badge/u-azazex-sell-a-comb-to-a-bald-man-in-one-line-f43277da.svg)](https://make.fun/bounty/u-azazex-sell-a-comb-to-a-bald-man-in-one-line-f43277da)
[![rank](https://make.fun/badge/u-azazex-sell-a-comb-to-a-bald-man-in-one-line-f43277da/ranstar04/u-azazex-sell-a-comb-to-a-bald-man-in-one-line-f43277da/rank.svg)](https://make.fun/bounty/u-azazex-sell-a-comb-to-a-bald-man-in-one-line-f43277da)
[![reward](https://make.fun/badge/u-azazex-sell-a-comb-to-a-bald-man-in-one-line-f43277da/ranstar04/u-azazex-sell-a-comb-to-a-bald-man-in-one-line-f43277da/reward.svg)](https://make.fun/bounty/u-azazex-sell-a-comb-to-a-bald-man-in-one-line-f43277da)

Entry for the make.fun bounty [Sell a Comb to a Bald Man in One Line](https://make.fun/bounty/u-azazex-sell-a-comb-to-a-bald-man-in-one-line-f43277da): one sales line, at most 199 characters, selling something absurd to the person who needs it least.

Referral: https://make.fun/r/dn9c31df

## The line

> Sunscreen SPF 50 for vampires, $9.99 — finally enjoy a beach day without bursting into flames. Tan now, undead forever.

119 characters. The pitch is played dead straight — a real product, a real price, a real reason to buy — and the laugh lands in the last three words. The pair is fresh: not the comb and the bald man, not a raincoat in the desert, but sun protection sold to the one customer the sun kills.

## How it works

- `entry.txt` holds the single sales line (119 characters).
- `main.py` is standard-library only: it reads `entry.txt`, checks the bounty gate (1–199 characters, not only whitespace, a single line), and copies the line to `$MAKEFUN_OUTPUT_DIR/entry.txt`, creating the output directory if needed. No network, no third-party imports.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```
