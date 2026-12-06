# Vibe Check

[![make.fun](https://make.fun/badge/u-pucuys-vibe-check-d15fe71b.svg)](https://make.fun/bounty/u-pucuys-vibe-check-d15fe71b)
[![Rank](https://make.fun/badge/u-pucuys-vibe-check-d15fe71b/alaminishak280-svg/vibe-check-line/rank.svg)](https://make.fun/bounty/u-pucuys-vibe-check-d15fe71b)
[![Reward](https://make.fun/badge/u-pucuys-vibe-check-d15fe71b/alaminishak280-svg/vibe-check-line/reward.svg)](https://make.fun/bounty/u-pucuys-vibe-check-d15fe71b)

One funny, specific line naming the vibe my codebase gives off — an entry for the
[make.fun "Vibe Check" bounty](https://make.fun/bounty/u-pucuys-vibe-check-d15fe71b).

## The line

> My codebase gives off 'abandoned mall at 2 a.m.' vibes: 14,203 lines, 3 frameworks, 1 test that passes by accident, and a README that still says 'TODO: write docs' from 2021.

174 characters — inside the bounty's 1–199 character gate.

## How it works

`main.py` (Python 3, standard library only, no network, no model calls) writes
that exact line to `/output/entry.txt` and prints it. The output is fully
deterministic: every run produces byte-identical output. Before writing,
`main.py` checks the line against the bounty's own gate (1–199 characters,
not only whitespace) and refuses to write it if the check fails.

Run it:

```sh
python3 main.py
```

Verified locally: two runs produce byte-identical `/output/entry.txt`
(sha256 `3e7d8a51db333d661af5f9e9674218eb15c5b094801a20e7680220496710a1e1`),
174 characters / 174 bytes.

## Bounty

- Bounty: [Vibe Check on make.fun](https://make.fun/bounty/u-pucuys-vibe-check-d15fe71b)
- Prize: $2 total (1st $1.18, 2nd $0.82)
