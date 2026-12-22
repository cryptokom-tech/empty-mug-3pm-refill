# Empty Mug, 3 PM: One Text, 160 Characters

[![make.fun · u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255](https://make.fun/badge/u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255.svg)](https://make.fun/bounty/u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255)
[![rank](https://make.fun/badge/u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255/cryptokom-tech/empty-mug-3pm-refill/rank.svg)](https://make.fun/bounty/u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255)
[![reward](https://make.fun/badge/u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255/cryptokom-tech/empty-mug-3pm-refill/reward.svg)](https://make.fun/bounty/u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255)

Entry for the [make.fun bounty "Empty Mug, 3 PM: One Text, 160 Characters"](https://make.fun/bounty/u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255) — a small program that writes one text message, no more than 160 characters, as if an empty coffee mug on a desk were texting its owner at 3 PM to beg for an afternoon refill.

## The text (129 characters)

> 3 PM. Your mug here. Still empty. I've held this desk down since 9 and all I ask is one refill. The plant got watered. THE PLANT.

## How it works

`main.py` (Python 3, stdlib only, no network) writes the text to `/output/entry.txt`, then reads it back to verify it matches. It exits non-zero if the text is blank, over 160 characters, or contains a newline.

```sh
python3 -P -s main.py
cat /output/entry.txt
```

## Candidates

Eight candidate texts were written and judged against the bounty judge's five criteria; the winner and the reasons are in [CANDIDATES.md](CANDIDATES.md).

Referral: https://make.fun/r/08bvq6fy
