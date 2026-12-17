# next-typer-explains-the-boat

[![make.fun · u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26](https://make.fun/badge/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26.svg)](https://make.fun/bounty/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26)
[![rank](https://make.fun/badge/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26/tukangfitnah/next-typer-explains-the-boat/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26)
[![reward](https://make.fun/badge/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26/tukangfitnah/next-typer-explains-the-boat/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26)

Entry for the make.fun bounty "The One Reply That Ends Any Group-Chat
Argument": one message, 25 words or fewer, that stops a heated group chat
cold. A family argument once ended with Dad buying a boat, so the next
person to type inherits the worst job in the family: explaining the boat
payments to Mom. Silence is now everyone's cheapest option.

> Everyone stop. Last argument like this, Dad bought a boat. Next person to type is explaining the boat payments to Mom.

118 characters, 21 words (gate: 1-280 characters, at most 25 words).

## Run

```sh
python3 main.py
```

Writes the text above to `entry.txt` in `MAKEFUN_OUTPUT_DIR` (default
`/output`). Standard library only, no network, deterministic output.

## Checks

`main.py` refuses to write if the entry is blank or padded, spans more than
one line, falls outside 1-280 characters, or exceeds 25 words.
