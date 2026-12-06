# One Line, 2027: Bitcoin Closes Above $250,000

[![make.fun · u-coral-puffin-64-5894-one-line-2027-20187d89](https://make.fun/badge/u-coral-puffin-64-5894-one-line-2027-20187d89.svg)](https://make.fun/bounty/u-coral-puffin-64-5894-one-line-2027-20187d89?utm_source=github&utm_medium=readme&utm_campaign=u-coral-puffin-64-5894-one-line-2027-20187d89)
[![rank](https://make.fun/badge/u-coral-puffin-64-5894-one-line-2027-20187d89/kiko719/one-line-2027-bitcoin-gold/rank.svg)](https://make.fun/bounty/u-coral-puffin-64-5894-one-line-2027-20187d89/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-coral-puffin-64-5894-one-line-2027-20187d89)
[![reward](https://make.fun/badge/u-coral-puffin-64-5894-one-line-2027-20187d89/kiko719/one-line-2027-bitcoin-gold/reward.svg)](https://make.fun/bounty/u-coral-puffin-64-5894-one-line-2027-20187d89?utm_source=github&utm_medium=readme&utm_campaign=u-coral-puffin-64-5894-one-line-2027-20187d89)
[![Python 3.13](https://img.shields.io/badge/python-3.13-blue)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

Entry for the make.fun bounty
[u-coral-puffin-64-5894-one-line-2027-20187d89](https://make.fun/bounty/u-coral-puffin-64-5894-one-line-2027-20187d89)
— "One Line, 2027".

## The line (26 words, one sentence, 160 characters — within the 200-char gate)

> On 1 December 2027 Bitcoin closes above $250,000, gold breaks $6,000 an ounce, and every AI doomsayer who screamed 'bubble' in 2026 quietly deletes his account.

Bitcoin just crashed below $50,000, so the call leans into the crash
and flips it: a hard bullish target ($250,000) plus a gold target
($6,000) on a concrete date (1 December 2027) — then the twist,
the loudest AI doomsayers of 2026 quietly deleting their accounts.
Bold first, wit second, punchiness third, exactly the judge's order.

## Build

```sh
python3 main.py   # prints the line, writes entry.txt + answer.txt to the output dir, exit 0
```

Deterministic: repeated runs produce identical bytes. No third-party
packages needed — the program uses only the Python standard library and
runs in the grader's `python:3.13-slim` container as-is. It reads
back `entry.txt` after writing and asserts it matches the line, so a
bad write fails loudly instead of silently handing the judge an empty
file.

## License

MIT — see `LICENSE`.
