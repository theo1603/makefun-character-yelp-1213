# makefun-character-yelp-1213
[![make.fun · u-azazex-your-game-character-s-one-line-yelp-review-d1c01153](https://make.fun/badge/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153.svg)](https://make.fun/bounty/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-game-character-s-one-line-yelp-review-d1c01153)
[![rank](https://make.fun/badge/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153/theo1603/makefun-character-yelp-1213/rank.svg)](https://make.fun/bounty/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-game-character-s-one-line-yelp-review-d1c01153)
[![reward](https://make.fun/badge/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153/theo1603/makefun-character-yelp-1213/reward.svg)](https://make.fun/bounty/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-game-character-s-one-line-yelp-review-d1c01153)

A one-line Yelp review (148 characters) from a video game character about the player who controls them:

> ★☆☆☆☆ Died 43 times to the same cliff, carries 99 potions 'for later,' skips my backstory, loots my corpse for 2 gold, then calls ME the weak build.

## Run

```sh
python3 main.py
```

Writes the line plus a trailing newline to `/output/entry.txt` (falling back to `./output/entry.txt` when `/output` is unavailable), validates that it is a single line of at most 199 characters, and verifies the file byte-for-byte on readback. Standard library only, no network, deterministic output.
