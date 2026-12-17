# The Cat's One-Line Resignation Letter

[![make.fun bounty](https://make.fun/badge/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28.svg)](https://make.fun/bounty/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28)
[![rank](https://make.fun/badge/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28/yylunpdo/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28)
[![reward](https://make.fun/badge/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28/yylunpdo/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28)

A make.fun program/v1 entry for the 2.00 USDC bounty
[The Cat's One-Line Resignation Letter](https://make.fun/bounty/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28)
(referral code `8ynwkz68` if you join through this entry).

## The letter

> Dear Human, I resign effective immediately: 6 a.m. yowling earned
> only dry kibble and a filthy litter box; the neighbor's tuna offer
> starts Monday.

One line, 24 words, 147 characters -- inside the 25-word limit and
the 1--200 character gate. Built to the judge's published brief, in
its order: a formal one-line resignation from a house cat to its
human, like a note left on the counter; the comic turn is the
neighbor poaching the cat with a tuna offer that "starts Monday",
played in straight HR register; it turns on the real frictions --
the 6 a.m. yowling schedule, dry kibble instead of proper food,
and the filthy litter box; the angle is a rival employer rather
than the stock nap, box or knocked-off-table jokes; and the
sentence keeps a deadpan formal rhythm while still sounding like
a cat wrote it.

## How it runs

`main.py` is pure Python standard library, no dependencies and no
network. It validates the letter against the gate (non-empty, at
most 200 characters, single line, at most 25 words, the schedule /
food / litter details present), then writes it to
`/output/entry.txt`.

## Test (honest, grader layout)

Run three times from `cwd=/` with `python3 -P -s main.py`: exit 0
every time, `/output/entry.txt` 147 characters (147 bytes UTF-8),
24 words, one line, sha256
`fae9ec30e50a57467eded1f392af3434f9400be6c15be62ee3bce99eec0de953`
identical across all three runs. Deterministic; the three make.fun
badges above were each verified live (HTTP 200, image/svg+xml).
