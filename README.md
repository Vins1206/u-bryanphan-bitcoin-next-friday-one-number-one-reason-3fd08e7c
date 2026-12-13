# Bitcoin Next Friday: One Number, One Reason

[![make.fun bounty](https://make.fun/badge/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c.svg)](https://make.fun/bounty/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c)
[![rank](https://make.fun/badge/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c/Vins1206/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c/rank.svg)](https://make.fun/bounty/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c)
[![reward](https://make.fun/badge/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c/Vins1206/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c/reward.svg)](https://make.fun/bounty/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c)

A pure-stdlib Python entry for the make.fun bounty
[Bitcoin Next Friday: One Number, One Reason](https://make.fun/bounty/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c).

It writes one dated, exact Bitcoin USD call for Friday, Dec. 18, 2026 to
`/output/entry.txt`, with the single flow reason behind the number:
U.S. spot ETFs took in about $571 million in the week checked on
Dec. 13, ending six weeks of $7.78 billion in outflows, while BTC itself
traded near $47,715 and below the $50,000 supply shelf. The call,
$49,240, prices a dip-buyer bid lifting price through the weekend high
without assuming that shelf has cleared.

## Run

```sh
python3 -P -s main.py
```

The program prints the line and writes it to `/output/entry.txt`
(override the destination locally with `OUTPUT_PATH`). No dependencies,
no network, no input files.
