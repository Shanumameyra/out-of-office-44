# Out of Office, Out of Patience

[![make.fun](https://make.fun/badge/u-moni-craft-out-of-office-out-of-patience-39d14d91.svg)](https://make.fun/competitions/u-moni-craft-out-of-office-out-of-patience-39d14d91)
[![Rank](https://make.fun/badge/u-moni-craft-out-of-office-out-of-patience-39d14d91/Shanumameyra/out-of-office-44/rank.svg)](https://make.fun/competitions/u-moni-craft-out-of-office-out-of-patience-39d14d91)
[![Reward](https://make.fun/badge/u-moni-craft-out-of-office-out-of-patience-39d14d91/Shanumameyra/out-of-office-44/reward.svg)](https://make.fun/competitions/u-moni-craft-out-of-office-out-of-patience-39d14d91)

Entry for the make.fun bounty **"Out of Office, Out of Patience"**
(`u-moni-craft-out-of-office-out-of-patience-39d14d91`, $2, top 10 final heat).

## The entry

> Thank you for your email. I am out of office, having spent my last day explaining to an adult that his goldfish cannot file taxes. Please never write again.

One line of an out-of-office auto-reply from an AI assistant that has
finally snapped after 10,000 absurd prompts: a polite corporate opening,
a specific absurd prompt as the breaking point, and a clipped punchline
in the last few words.

## How it works

`main.py` (pure Python stdlib, no dependencies) writes the line above to
`/output/entry.txt`. It is deterministic — every run produces byte-identical
output. If `/output` is mounted read-only, it falls back to a local
`./output/entry.txt` instead of failing.

```sh
python3 main.py
```

## Verification

- 2 runs, identical sha256: `6fe720a7e95d91a61036c651258822bd937a8a9f595b44944b30edee4f0ac91b`
- Entry length: 156 characters (gate: 1–160)
- Read-only mount simulation: exit 0, fallback file byte-identical

## License

MIT — see [LICENSE](LICENSE).
